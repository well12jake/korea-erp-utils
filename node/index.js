/**
 * korea-erp-utils (Node.js / TypeScript)
 * Zero-dependency South Korea ERP compliance utilities by Anyeong Soft.
 * Docs: https://en.anyeong-soft.com/integrations/
 */

function validateBRN(brn) {
  const digits = String(brn || '').replace(/[^0-9]/g, '');
  if (digits.length !== 10) return { valid: false, formatted: digits, reason: 'Must contain 10 digits' };
  const n = digits.split('').map(Number);
  const w = [1, 3, 7, 1, 3, 7, 1, 3, 5];
  let total = 0;
  for (let i = 0; i < 9; i++) total += n[i] * w[i];
  total += Math.floor((n[8] * 5) / 10);
  const check = (10 - (total % 10)) % 10;
  return {
    valid: check === n[9],
    formatted: `${digits.slice(0, 3)}-${digits.slice(3, 5)}-${digits.slice(5)}`,
    expectedCheckDigit: check,
    actualCheckDigit: n[9]
  };
}

function parseGS1UDI(barcode) {
  const s = String(barcode || '').trim();
  const out = { gtin_01: null, expiry_17: null, lot_10: null, serial_21: null };
  const re = /\((\d{2})\)([^\(]+)/g;
  let m;
  while ((m = re.exec(s)) !== null) {
    if (m[1] === '01') out.gtin_01 = m[2].trim();
    if (m[1] === '17') out.expiry_17 = m[2].trim();
    if (m[1] === '10') out.lot_10 = m[2].trim();
    if (m[1] === '21') out.serial_21 = m[2].trim();
  }
  return out;
}

module.exports = { validateBRN, parseGS1UDI };
