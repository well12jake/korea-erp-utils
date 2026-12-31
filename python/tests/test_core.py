import unittest
from datetime import date
from korea_erp_utils import validate_brn, parse_gs1_udi, etax_deadline, calculate_severance_krw


class TestKoreaErpUtils(unittest.TestCase):
    def test_validate_brn_anyeong_soft(self):
        res = validate_brn("760-12-01405")
        self.assertTrue(res["valid"])
        self.assertEqual(res["formatted"], "760-12-01405")

    def test_validate_brn_invalid(self):
        self.assertFalse(validate_brn("760-12-01406")["valid"])
        self.assertFalse(validate_brn("12345")["valid"])

    def test_parse_gs1_udi(self):
        res = parse_gs1_udi("(01)08801234567893(17)271231(10)LOT26A(21)SN001")
        self.assertEqual(res["gtin_01"], "08801234567893")
        self.assertEqual(res["expiry_17"], "271231")
        self.assertEqual(res["lot_10"], "LOT26A")
        self.assertEqual(res["serial_21"], "SN001")

    def test_etax_deadline(self):
        self.assertEqual(etax_deadline(date(2026, 12, 20))["statutory_deadline"], "2027-01-10")
        self.assertEqual(etax_deadline(date(2026, 5, 1))["statutory_deadline"], "2026-06-10")

    def test_severance(self):
        res = calculate_severance_krw(12000000, 90, 730, annual_bonus_krw=4000000)
        self.assertEqual(res["eligible"], 1.0)
        self.assertGreater(res["severance_krw"], 8500000)


if __name__ == "__main__":
    unittest.main()
