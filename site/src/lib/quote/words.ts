// Amount in words for the PDF footer. Same wording as the apps.
import { currencyDigits } from './vendor/taxEngine';

const ones = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen',
  'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const tens = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
const NAMES: Record<string, [string, string, boolean]> = {
  INR: ['Rupees', 'paise', true], USD: ['dollars', 'cents', false], CAD: ['dollars', 'cents', false], AUD: ['dollars', 'cents', false],
  NZD: ['dollars', 'cents', false], SGD: ['dollars', 'cents', false], GBP: ['pounds', 'pence', false], EUR: ['euros', 'cents', false],
  AED: ['dirhams', 'fils', false], SAR: ['riyals', 'halalas', false], ZAR: ['rand', 'cents', false], NGN: ['naira', 'kobo', false],
  KES: ['shillings', 'cents', false], PHP: ['pesos', 'centavos', false], MYR: ['ringgit', 'sen', false],
};

const two = (n: number) => (n < 20 ? ones[n] : tens[Math.floor(n / 10)] + (n % 10 ? '-' + ones[n % 10] : ''));
const three = (n: number) => [n >= 100 ? `${ones[Math.floor(n / 100)]} hundred` : '', n % 100 ? two(n % 100) : ''].filter(Boolean).join(' ');

function indian(n: number): string {
  if (!n) return '';
  const p: string[] = [];
  const crore = Math.floor(n / 1e7), lakh = Math.floor(n / 1e5) % 100, th = Math.floor(n / 1e3) % 100, h = n % 1000;
  if (crore) p.push(`${indian(crore)} crore`);
  if (lakh) p.push(`${two(lakh)} lakh`);
  if (th) p.push(`${two(th)} thousand`);
  if (h) p.push(three(h));
  return p.join(' ');
}

function intl(n: number): string {
  if (!n) return '';
  const p: string[] = [];
  const b = Math.floor(n / 1e9), m = Math.floor(n / 1e6) % 1000, t = Math.floor(n / 1e3) % 1000, h = n % 1000;
  if (b) p.push(`${intl(b)} billion`);
  if (m) p.push(`${three(m)} million`);
  if (t) p.push(`${three(t)} thousand`);
  if (h) p.push(three(h));
  return p.join(' ');
}

export function amountInWords(minor: number, currency: string): string {
  const digits = currencyDigits(currency);
  const scale = 10 ** digits;
  const whole = Math.floor(Math.abs(minor) / scale), frac = Math.abs(minor) % scale;
  const [major, minorName, prefix] = NAMES[currency] ?? [currency, '/100', false];
  const body = (currency === 'INR' ? indian(whole) : intl(whole)) || 'zero';
  const f = !frac ? '' : minorName === '/100' ? ` and ${frac}/100` : digits === 2 ? ` and ${two(frac)} ${minorName}` : ` and ${frac} ${minorName}`;
  const s = prefix ? `${major} ${body}${f} only` : `${body} ${major}${f} only`;
  return s[0].toUpperCase() + s.slice(1);
}
