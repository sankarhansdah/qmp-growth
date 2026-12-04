// Country presets for the free quote maker. Tax maths comes from the app's shared tax profiles
// (vendor/tax-profiles.json), so a quote made here totals exactly like one made in the app.
import profilesFile from './vendor/tax-profiles.json';
import type { TaxProfile } from './vendor/taxEngine';

export type Paper = 'a4' | 'letter';

export interface CountryPreset {
  name: string;
  term: string; // default quote title
  currency: string;
  locale: string;
  paper: Paper;
  idLabel: string;
  taxProfileId: string;
  regionLabel?: string;
  hint: string;
  link?: string;
  linkText?: string;
}

export const COUNTRIES: Record<string, CountryPreset> = {
  us: { name: 'United States', term: 'Estimate', currency: 'USD', locale: 'en-US', paper: 'letter', idLabel: 'License or tax ID', taxProfileId: 'us-sales',
    hint: 'Sales tax rates are set by your state and city, and some services are not taxed. Enter your combined rate.' },
  gb: { name: 'United Kingdom', term: 'Quote', currency: 'GBP', locale: 'en-GB', paper: 'a4', idLabel: 'VAT number', taxProfileId: 'gb-vat',
    hint: 'Only VAT-registered businesses charge VAT.', link: 'https://www.gov.uk/vat-rates', linkText: 'VAT rates on GOV.UK' },
  ca: { name: 'Canada', term: 'Quote', currency: 'CAD', locale: 'en-CA', paper: 'letter', idLabel: 'GST/HST number', taxProfileId: 'ca-gst-hst', regionLabel: 'Province',
    hint: 'Pick the rate for the province where you supply. GST + PST provinces print two lines.',
    link: 'https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html', linkText: 'GST/HST rates (CRA)' },
  au: { name: 'Australia', term: 'Quote', currency: 'AUD', locale: 'en-AU', paper: 'a4', idLabel: 'ABN', taxProfileId: 'au-gst',
    hint: 'Only GST-registered businesses charge GST. Australian prices usually include GST.',
    link: 'https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst', linkText: 'GST (ATO)' },
  in: { name: 'India', term: 'Quotation', currency: 'INR', locale: 'en-IN', paper: 'a4', idLabel: 'GSTIN', taxProfileId: 'in-gst', regionLabel: 'State',
    hint: 'GST slabs are 5%, 18% and 40% (plus 0%). Same-state clients get CGST + SGST; other states get IGST.',
    link: 'https://cbic-gst.gov.in/gst-goods-services-rates.html', linkText: 'GST rates on CBIC' },
  ae: { name: 'UAE', term: 'Quotation', currency: 'AED', locale: 'en-AE', paper: 'a4', idLabel: 'TRN', taxProfileId: 'ae-vat',
    hint: 'Only VAT-registered businesses charge VAT.', link: 'https://tax.gov.ae', linkText: 'Federal Tax Authority' },
  sa: { name: 'Saudi Arabia', term: 'Quotation', currency: 'SAR', locale: 'en-SA', paper: 'a4', idLabel: 'VAT number', taxProfileId: 'sa-vat',
    hint: 'Only VAT-registered businesses charge VAT.' },
  de: { name: 'Germany', term: 'Quote', currency: 'EUR', locale: 'de-DE', paper: 'a4', idLabel: 'USt-IdNr.', taxProfileId: 'eu-vat-de', hint: '19% standard, 7% reduced.' },
  fr: { name: 'France', term: 'Quote', currency: 'EUR', locale: 'fr-FR', paper: 'a4', idLabel: 'N° TVA', taxProfileId: 'eu-vat-fr', hint: '20% standard; 10%, 5.5% and 2.1% reduced.' },
  es: { name: 'Spain', term: 'Quote', currency: 'EUR', locale: 'es-ES', paper: 'a4', idLabel: 'NIF', taxProfileId: 'eu-vat-es', hint: '21% standard; 10% and 4% reduced.' },
  global: { name: 'Other', term: 'Quote', currency: 'USD', locale: 'en', paper: 'a4', idLabel: 'Tax ID', taxProfileId: 'generic-vat',
    hint: 'Enter the rate your local tax authority sets, or 0 for no tax.' },
};

export const CURRENCIES = ['USD', 'GBP', 'EUR', 'CAD', 'AUD', 'INR', 'AED', 'SAR', 'SGD', 'NZD', 'ZAR', 'NGN', 'KES', 'PHP', 'MYR'];

const PROFILES = new Map((profilesFile.profiles as unknown as TaxProfile[]).map((p) => [p.id, p]));
export const taxProfile = (id: string): TaxProfile => PROFILES.get(id) ?? PROFILES.get('generic-vat')!;
export const preset = (code: string): CountryPreset => COUNTRIES[code] || COUNTRIES.global;

/** "GST", "VAT", "Sales tax"… */
export const taxWord = (p: TaxProfile) => (p.id === 'generic-vat' || p.id === 'none' ? 'Tax' : p.displayName.split(' (')[0]);

export function guessCountry(tz = ''): string {
  if (!tz) { try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch { tz = ''; } }
  if (/^Asia\/(Kolkata|Calcutta)/.test(tz)) return 'in';
  if (tz === 'Asia/Dubai') return 'ae';
  if (tz === 'Asia/Riyadh') return 'sa';
  if (tz === 'Europe/London') return 'gb';
  if (tz === 'Europe/Berlin') return 'de';
  if (tz === 'Europe/Paris') return 'fr';
  if (tz === 'Europe/Madrid') return 'es';
  if (tz.startsWith('Australia/')) return 'au';
  if (/^America\/(Toronto|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Montreal)/.test(tz)) return 'ca';
  if (tz.startsWith('America/')) return 'us';
  return 'global';
}
