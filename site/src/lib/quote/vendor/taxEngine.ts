// VENDORED from sankarhansdah/qmp-android shared/ts/taxEngine.ts — do not edit here.
// Update with: node scripts/sync-qmp-shared.mjs <path-to-qmp-android>
// TypeScript implementation of shared/README.md calculateTotals, for the web tool and
// Cloud Functions. Must pass shared/test-vectors/totals.json (see taxEngine.test.ts).
// Money is integer minor units. Rates/qty are decimal strings or numbers; maths uses
// scaled BigInt so there is no float drift.

export type Applies = 'ALWAYS' | 'SAME_REGION' | 'OTHER_REGION';
export interface TaxPart { key: string; rate: number | string }
export interface TaxRateEntry { label: string; value: number | string; code?: string; parts?: TaxPart[] }
export interface TaxProfile {
  id: string; displayName: string; country: string | null;
  pricesIncludeTaxDefault: boolean; customRateAllowed: boolean; defaultRate: number;
  rates: TaxRateEntry[];
  components: { key: string; share: number | string; when: Applies }[];
  regionField: string | null; itemCodeLabel: string | null; reverseChargeSupported: boolean;
  roundingMode: 'LINE' | 'TOTAL'; roundTotalDefault: boolean; requiredDocFields: string[];
}
export interface TaxLine { qty: number | string; unitPrice: number; taxRate: number | string; taxCode?: string | null }
export interface TaxCharge { label: string; amount: number; taxable: boolean; taxRate?: number | string; taxCode?: string | null }
export interface TotalsInput {
  currency: string;
  lines: TaxLine[];
  pricesIncludeTax: boolean;
  discount?: { type: 'PERCENT' | 'FLAT'; value: number | string } | null;
  charges?: TaxCharge[];
  sameRegion?: boolean;
  roundTotal?: boolean;
}
export interface TaxRow { key: string; rate: string; taxable: number; amount: number }
export interface Totals {
  currency: string; subtotal: number; discount: number; taxableTotal: number; taxBreakdown: TaxRow[];
  taxTotal: number; nonTaxableCharges: number; roundOff: number; grandTotal: number; lineAmounts: number[];
}

// ---- exact decimals: value = n / 10^SCALE ----
const SCALE = 12;
const ONE = 10n ** BigInt(SCALE);
type Dec = bigint;
function dec(v: number | string): Dec {
  const s = typeof v === 'number' ? (Number.isInteger(v) ? String(v) : v.toPrecision(15)) : v.trim();
  const m = /^(-?)(\d*)(?:\.(\d*))?(?:e([+-]?\d+))?$/i.exec(s);
  if (!m) throw new Error(`Bad decimal: ${v}`);
  const [, sign, ip = '', fp = '', ex = '0'] = m;
  let digits = (ip || '0') + fp;
  let point = (ip || '0').length + parseInt(ex, 10);
  const frac = digits.length - point; // digits after the point
  let n: bigint;
  if (frac <= SCALE) n = BigInt(digits) * 10n ** BigInt(SCALE - frac);
  else n = BigInt(digits.slice(0, digits.length - (frac - SCALE))); // truncate beyond 1e-12 (never hit by real rates)
  return sign === '-' ? -n : n;
}
const fromInt = (i: number | bigint) => BigInt(i) * ONE;
const mul = (a: Dec, b: Dec) => (a * b) / ONE;
const div = (a: Dec, b: Dec) => (a * ONE) / b;
/** (R): half-up away from zero to an integer. */
function round(a: Dec): number {
  const neg = a < 0n; const x = neg ? -a : a;
  const q = x / ONE; const r = x % ONE;
  const v = r * 2n >= ONE ? q + 1n : q;
  return Number(neg ? -v : v);
}
function decStr(a: Dec): string {
  const neg = a < 0n; const x = neg ? -a : a;
  const ip = x / ONE; let fp = (x % ONE).toString().padStart(SCALE, '0').replace(/0+$/, '');
  return (neg ? '-' : '') + ip.toString() + (fp ? '.' + fp : '');
}
const HUNDRED = fromInt(100);

export function currencyDigits(currency: string): number {
  try { return new Intl.NumberFormat('en', { style: 'currency', currency }).resolvedOptions().maximumFractionDigits ?? 2; }
  catch { return 2; }
}

/** Largest remainder; ties to the lower index. Parts always sum to total. */
export function allocate(total: number, weights: number[]): number[] {
  const sum = weights.reduce((a, b) => a + b, 0);
  if (!sum || !total) return weights.map(() => 0);
  const T = BigInt(total), S = BigInt(sum);
  const floors = weights.map((w) => (T * BigInt(w)) / S);
  const rems = weights.map((w, i) => (T * BigInt(w)) - floors[i] * S);
  let rest = T - floors.reduce((a, b) => a + b, 0n);
  const order = weights.map((_, i) => i).sort((a, b) => (rems[b] > rems[a] ? 1 : rems[b] < rems[a] ? -1 : a - b));
  for (const i of order) { if (rest <= 0n) break; floors[i]++; rest--; }
  return floors.map(Number);
}

function partsFor(p: TaxProfile, rate: Dec, code: string | null | undefined, sameRegion: boolean): { key: string; rate: Dec }[] {
  const entry = (code ? p.rates.find((e) => e.code === code) : undefined) ?? p.rates.find((e) => dec(e.value) === rate);
  if (entry?.parts) return entry.parts.map((x) => ({ key: x.key, rate: dec(x.rate) }));
  return p.components
    .filter((c) => c.when === 'ALWAYS' || (c.when === 'SAME_REGION' ? sameRegion : !sameRegion))
    .map((c) => ({ key: c.key, rate: mul(rate, dec(c.share)) }));
}

function taxOne(base: number, parts: { rate: Dec }[], inclusive: boolean): [number, number[]] {
  const total = parts.reduce((a, x) => a + x.rate, 0n);
  if (total === 0n) return [base, parts.map(() => 0)];
  const b = fromInt(base);
  if (inclusive) {
    const est = fromInt(round(div(mul(b, HUNDRED), HUNDRED + total)));
    const amts = parts.map((x) => round(div(mul(est, x.rate), HUNDRED)));
    return [base - amts.reduce((a, c) => a + c, 0), amts];
  }
  return [base, parts.map((x) => round(div(mul(b, x.rate), HUNDRED)))];
}

export function calculateTotals(input: TotalsInput, profile: TaxProfile): Totals {
  const amounts = input.lines.map((l) => round(mul(dec(l.qty), fromInt(l.unitPrice))));
  const subtotal = amounts.reduce((a, b) => a + b, 0);
  let discount = 0;
  if (input.discount) {
    const v = dec(input.discount.value);
    discount = input.discount.type === 'PERCENT' ? round(div(mul(fromInt(subtotal), v), HUNDRED)) : round(v);
    discount = Math.max(0, Math.min(Math.max(0, subtotal), discount));
  }
  const ld = allocate(discount, amounts.map((a) => Math.max(0, a)));
  type E = { rate: Dec; code: string | null; base: number };
  const entries: E[] = input.lines.map((l, i) => ({ rate: dec(l.taxRate), code: l.taxCode ?? null, base: amounts[i] - ld[i] }));
  for (const c of input.charges ?? []) if (c.taxable) entries.push({ rate: dec(c.taxRate ?? 0), code: c.taxCode ?? null, base: c.amount });
  const nonTaxable = (input.charges ?? []).filter((c) => !c.taxable).reduce((a, c) => a + c.amount, 0);

  const groups = new Map<string, E[]>();
  for (const e of entries) { const k = e.code ?? decStr(e.rate); (groups.get(k) ?? groups.set(k, []).get(k)!).push(e); }
  const ordered = [...groups.values()].sort((a, b) =>
    a[0].rate < b[0].rate ? -1 : a[0].rate > b[0].rate ? 1 : (a[0].code ?? '').localeCompare(b[0].code ?? ''));

  let taxableTotal = 0;
  const rows = new Map<string, TaxRow>();
  for (const g of ordered) {
    const parts = partsFor(profile, g[0].rate, g[0].code, input.sameRegion ?? true);
    const chunks = profile.roundingMode === 'LINE' ? g.map((e) => e.base) : [g.reduce((a, e) => a + e.base, 0)];
    for (const base of chunks) {
      const [taxable, amts] = taxOne(base, parts, input.pricesIncludeTax);
      taxableTotal += taxable;
      parts.forEach((p, j) => {
        const rate = decStr(p.rate); const k = `${p.key}@${rate}`;
        const row = rows.get(k) ?? rows.set(k, { key: p.key, rate, taxable: 0, amount: 0 }).get(k)!;
        row.taxable += taxable; row.amount += amts[j];
      });
    }
  }
  const taxBreakdown = [...rows.values()].filter((r) => dec(r.rate) !== 0n);
  const taxTotal = taxBreakdown.reduce((a, r) => a + r.amount, 0);
  const raw = taxableTotal + taxTotal + nonTaxable;
  const digits = currencyDigits(input.currency);
  let roundOff = 0;
  if (input.roundTotal && digits > 0) { const s = 10 ** digits; roundOff = round(div(fromInt(raw), fromInt(s))) * s - raw; }
  return { currency: input.currency, subtotal, discount, taxableTotal, taxBreakdown, taxTotal, nonTaxableCharges: nonTaxable, roundOff, grandTotal: raw + roundOff, lineAmounts: amounts };
}

/** "CGST 9%" */
export const taxRowLabel = (r: TaxRow) => `${r.key} ${r.rate}%`;
