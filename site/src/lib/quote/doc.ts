// Free quote maker document model: same fields and totals rules as the app's Document,
// kept in the visitor's browser only.
import { calculateTotals, currencyDigits, type Totals } from './vendor/taxEngine';
import { preset, taxProfile } from './countries';

export type DocKind = 'QUOTE' | 'INVOICE' | 'PROFORMA';
export const DOC_KINDS: { id: DocKind; label: string; prefix: string }[] = [
  { id: 'QUOTE', label: 'Quote', prefix: 'Q' },
  { id: 'INVOICE', label: 'Invoice', prefix: 'INV' },
  { id: 'PROFORMA', label: 'Proforma', prefix: 'PI' },
];

export interface Line { d: string; desc?: string; q: string; unit?: string; p: string; rate: string; code?: string; hsn?: string }
export interface Charge { label: string; amount: string; taxable: boolean }

export interface QuoteDoc {
  id: string;
  kind: DocKind;
  country: string;
  docTitle: string;
  number: string;
  currency: string;
  date: string;
  validUntil: string;
  bizName: string; bizAddress: string; bizContact: string; bizTaxId: string; logo?: string;
  clientName: string; clientAddress: string; clientTaxId: string;
  sameRegion: boolean;
  inclusive: boolean;
  items: Line[];
  discount: string; discountType: 'pct' | 'flat';
  charges: Charge[];
  roundTotal: boolean;
  notes: string;
  bank: string; upi: string;
  paper: 'a4' | 'letter';
  template: 'modern' | 'classic';
  updatedAt: number;
}

export const num = (v: unknown) => { const x = parseFloat(String(v ?? '').replace(/,/g, '')); return Number.isFinite(x) ? x : 0; };

/** "1,250.50" -> 125050 minor units */
export function toMinor(v: string, currency: string): number {
  const digits = currencyDigits(currency);
  const clean = String(v ?? '').replace(/[^0-9.]/g, '');
  if (!clean) return 0;
  const [i, f = ''] = clean.split('.');
  const frac = (f + '0'.repeat(digits)).slice(0, digits + 1);
  let n = Number(i || '0') * 10 ** digits + Number(frac.slice(0, digits) || '0');
  if (Number(frac[digits] ?? '0') >= 5) n += 1;
  return n;
}

export function blankDoc(country: string, kind: DocKind = 'QUOTE'): QuoteDoc {
  const c = preset(country);
  const tax = taxProfile(c.taxProfileId);
  const today = new Date();
  const iso = (d: Date) => d.toISOString().slice(0, 10);
  return {
    id: Math.random().toString(36).slice(2, 10),
    kind, country,
    docTitle: kind === 'QUOTE' ? c.term : kind === 'INVOICE' ? 'Invoice' : 'Proforma invoice',
    number: '',
    currency: c.currency,
    date: iso(today),
    validUntil: iso(new Date(+today + 30 * 864e5)),
    bizName: '', bizAddress: '', bizContact: '', bizTaxId: '',
    clientName: '', clientAddress: '', clientTaxId: '',
    sameRegion: true,
    inclusive: tax.pricesIncludeTaxDefault,
    items: [{ d: '', q: '1', p: '', rate: String(tax.defaultRate ?? 0) }],
    discount: '', discountType: 'pct',
    charges: [],
    roundTotal: tax.roundTotalDefault,
    notes: kind === 'INVOICE' ? 'Payment due within 15 days. Thank you for your business.' : '50% deposit to book the work, balance on completion.',
    bank: '', upi: '',
    paper: c.paper, template: 'modern',
    updatedAt: Date.now(),
  };
}

export function totals(doc: QuoteDoc): Totals {
  const c = preset(doc.country);
  const profile = taxProfile(c.taxProfileId);
  const disc = num(doc.discount);
  return calculateTotals({
    currency: doc.currency,
    lines: doc.items.map((l) => ({ qty: l.q || '0', unitPrice: toMinor(l.p, doc.currency), taxRate: l.rate || '0', taxCode: l.code || null })),
    pricesIncludeTax: doc.inclusive,
    discount: disc > 0 ? (doc.discountType === 'pct' ? { type: 'PERCENT', value: String(disc) } : { type: 'FLAT', value: toMinor(doc.discount, doc.currency) }) : null,
    charges: doc.charges.map((ch) => ({ label: ch.label, amount: toMinor(ch.amount, doc.currency), taxable: ch.taxable, taxRate: ch.taxable ? String(profile.defaultRate ?? 0) : '0' })),
    sameRegion: doc.sameRegion,
    roundTotal: doc.roundTotal,
  }, profile);
}

export function money(currency: string, locale: string) {
  let f: Intl.NumberFormat;
  try { f = new Intl.NumberFormat(locale, { style: 'currency', currency }); } catch { f = new Intl.NumberFormat('en', { style: 'currency', currency: 'USD' }); }
  const digits = currencyDigits(currency);
  return (minor: number) => f.format(minor / 10 ** digits).replace(/[  ]/g, ' ').replace(/^-/, '−');
}

// ---------------------------------------------------------------- saved in this browser

const KEY = 'qmp-quote-maker-v2';
const OLD_KEY = 'qmp-quote-maker-v1';

export interface Saved { current: string; docs: QuoteDoc[]; profile: Partial<QuoteDoc> }

export function loadSaved(): Saved {
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (s?.docs) return s;
    // migrate the v1 single-quote format
    const old = JSON.parse(localStorage.getItem(OLD_KEY) || 'null');
    if (old) {
      const d = { ...blankDoc(old.country || 'global'), ...old, items: (old.items || []).map((i: any) => ({ ...i, rate: String(old.rate1 || '0') })) };
      return { current: d.id, docs: [d], profile: pickProfile(d) };
    }
  } catch { /* private mode etc. */ }
  return { current: '', docs: [], profile: {} };
}

export function save(s: Saved) {
  try { localStorage.setItem(KEY, JSON.stringify(s)); } catch { /* quota or private mode: the PDF still works */ }
}

/** The bits that carry over to the next quote. */
export function pickProfile(d: QuoteDoc): Partial<QuoteDoc> {
  const { bizName, bizAddress, bizContact, bizTaxId, logo, bank, upi, country, currency, template, paper } = d;
  return { bizName, bizAddress, bizContact, bizTaxId, logo, bank, upi, country, currency, template, paper };
}

/** Next number in the series: Q-001, Q-002… per document kind. */
export function nextNumber(docs: QuoteDoc[], kind: DocKind): string {
  const prefix = DOC_KINDS.find((k) => k.id === kind)!.prefix;
  const max = docs.filter((d) => d.kind === kind)
    .map((d) => Number((d.number.match(/(\d+)\s*$/) || [])[1] || 0))
    .reduce((a, b) => Math.max(a, b), 0);
  return `${prefix}-${String(max + 1).padStart(3, '0')}`;
}
