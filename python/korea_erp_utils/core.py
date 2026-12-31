"""korea_erp_utils — Zero-dependency South Korea ERP, Hometax, MFDS UDI & Labor utilities.

Maintained by Anyeong Soft (Incheon, South Korea).
Canonical English technical guides: https://en.anyeong-soft.com/integrations/
"""
from __future__ import annotations
from datetime import date
import re
from typing import Dict, Optional


def validate_brn(brn: str) -> Dict[str, object]:
    """Validate a 10-digit South Korea NTS Business Registration Number (사업자등록번호)."""
    digits = re.sub(r'[^0-9]', '', brn or '')
    if len(digits) != 10:
        return {'valid': False, 'formatted': digits, 'reason': 'Must contain exactly 10 digits'}
    nums = [int(c) for c in digits]
    weights = [1, 3, 7, 1, 3, 7, 1, 3, 5]
    total = sum(nums[i] * weights[i] for i in range(9)) + (nums[8] * 5) // 10
    check = (10 - (total % 10)) % 10
    valid = (check == nums[9])
    formatted = f'{digits[:3]}-{digits[3:5]}-{digits[5:]}'
    return {
        'valid': valid,
        'formatted': formatted,
        'expected_check_digit': check,
        'actual_check_digit': nums[9],
        'reason': 'OK' if valid else 'Checksum mismatch'
    }


def parse_gs1_udi(barcode: str) -> Dict[str, Optional[str]]:
    """Parse a Korean MFDS UDI GS1-128 barcode string into DI/PI fields."""
    s = (barcode or '').strip()
    out: Dict[str, Optional[str]] = {'gtin_01': None, 'expiry_17': None, 'lot_10': None, 'serial_21': None}
    if '(' in s and ')' in s:
        for ai, val in re.findall(r'\((\d{2})\)([^\(]+)', s):
            if ai == '01':
                out['gtin_01'] = val.strip()
            elif ai == '17':
                out['expiry_17'] = val.strip()
            elif ai == '10':
                out['lot_10'] = val.strip()
            elif ai == '21':
                out['serial_21'] = val.strip()
        return out
    idx = 0
    if s.startswith('01') and len(s) >= 16:
        out['gtin_01'] = s[2:16]
        idx = 16
    if s[idx:idx+2] == '17' and len(s) >= idx + 8:
        out['expiry_17'] = s[idx+2:idx+8]
        idx += 8
    rem = s[idx:]
    if rem:
        for part in rem.split('\x1d'):
            if part.startswith('10') and not out['lot_10']:
                out['lot_10'] = part[2:]
            elif part.startswith('21') and not out['serial_21']:
                out['serial_21'] = part[2:]
    return out


def etax_deadline(supply_date: date) -> Dict[str, object]:
    """Return the Korean VAT Act e-Tax Invoice issuance deadline (10th of following month)."""
    y, m = supply_date.year, supply_date.month
    deadline = date(y + 1, 1, 10) if m == 12 else date(y, m + 1, 10)
    return {
        'supply_date': supply_date.isoformat(),
        'statutory_deadline': deadline.isoformat(),
        'late_issuance_penalty_rate': 0.01,
        'non_issuance_penalty_rate': 0.02,
        'note': 'If the 10th falls on a Korean weekend or public holiday, the deadline extends to the next business day.'
    }


def calculate_severance_krw(
    wages_last_3_months_krw: float,
    days_in_last_3_months: int,
    total_service_days: int,
    annual_bonus_krw: float = 0.0,
    unused_annual_leave_krw: float = 0.0,
) -> Dict[str, float]:
    """Estimate South Korea statutory severance pay (퇴직금) under the Labor Standards Act."""
    if total_service_days < 365 or days_in_last_3_months <= 0:
        return {'eligible': 0.0, 'daily_average_wage_krw': 0.0, 'severance_krw': 0.0}
    total_3m = wages_last_3_months_krw + (annual_bonus_krw * 3.0 / 12.0) + (unused_annual_leave_krw * 3.0 / 12.0)
    daily_avg = total_3m / float(days_in_last_3_months)
    severance = daily_avg * 30.0 * (float(total_service_days) / 365.0)
    return {
        'eligible': 1.0,
        'daily_average_wage_krw': round(daily_avg, 2),
        'severance_krw': round(severance, 0)
    }
