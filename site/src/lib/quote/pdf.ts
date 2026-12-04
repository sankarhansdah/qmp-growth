// Real PDF (vector text, selectable, small) built in the browser with jsPDF. Nothing is uploaded.
// Same layout rules as the app: A4/Letter, the item table continues on new pages with its header,
// totals never split, tax rows from the shared engine, HSN column only when used, UPI QR for INR.
import type { jsPDF as JsPDF } from 'jspdf';
import type { Totals } from './vendor/taxEngine';
import { preset, taxProfile, taxWord } from './countries';
import { money, num, toMinor, type QuoteDoc } from './doc';
import { amountInWords } from './words';

let fontCache: { regular: string; bold: string } | null = null;

async function fonts() {
  if (fontCache) return fontCache;
  const b64 = async (url: string) => {
    const buf = new Uint8Array(await (await fetch(url)).arrayBuffer());
    let s = '';
    for (let i = 0; i < buf.length; i += 0x8000) s += String.fromCharCode(...buf.subarray(i, i + 0x8000));
    return btoa(s);
  };
  // Noto Sans subset (Latin + ₹ € £ ¥ …), OFL. jsPDF's built-in fonts have no ₹.
  const [regular, bold] = await Promise.all([b64('/fonts/pdf/NotoSans-Regular.ttf'), b64('/fonts/pdf/NotoSans-Bold.ttf')]);
  fontCache = { regular, bold };
  return fontCache;
}

export async function buildPdf(d: QuoteDoc, t: Totals): Promise<JsPDF> {
  const [{ jsPDF }, f, QR] = await Promise.all([import('jspdf'), fonts(), import('qrcode')]);
  const pdf = new jsPDF({ unit: 'pt', format: d.paper === 'letter' ? 'letter' : 'a4' });
  pdf.addFileToVFS('NotoSans-Regular.ttf', f.regular); pdf.addFont('NotoSans-Regular.ttf', 'Noto', 'normal');
  pdf.addFileToVFS('NotoSans-Bold.ttf', f.bold); pdf.addFont('NotoSans-Bold.ttf', 'Noto', 'bold');

  const c = preset(d.country);
  const prof = taxProfile(c.taxProfileId);
  const fmt = money(d.currency, c.locale);
  const W = pdf.internal.pageSize.getWidth(), H = pdf.internal.pageSize.getHeight();
  const M = 40, footerTop = H - 44;
  const classic = d.template === 'classic';
  const accent: [number, number, number] = [11, 122, 92];
  const ink: [number, number, number] = [18, 22, 28], muted: [number, number, number] = [91, 100, 114], faint: [number, number, number] = [138, 146, 158];
  const priced = true;
  const codeLabel = prof.itemCodeLabel;
  const showCode = !!codeLabel && d.items.some((l) => (l.hsn || '').trim());
  const rates = new Set(d.items.map((l) => l.rate));
  const showTaxCol = t.taxBreakdown.length > 0 && rates.size > 1;
  const title = (d.docTitle || 'Quote').trim();
  let page = 1;
  let y = M;

  const text = (s: string, x: number, yy: number, size: number, opt: { bold?: boolean; color?: [number, number, number]; align?: 'left' | 'right' | 'center' } = {}) => {
    pdf.setFont('Noto', opt.bold ? 'bold' : 'normal');
    pdf.setFontSize(size);
    pdf.setTextColor(...(opt.color ?? ink));
    pdf.text(s, x, yy, { align: opt.align ?? 'left', baseline: 'top' });
  };
  const wrap = (s: string, width: number, size: number, bold = false): string[] => {
    if (!s.trim()) return [];
    pdf.setFont('Noto', bold ? 'bold' : 'normal'); pdf.setFontSize(size);
    return s.split('\n').flatMap((p) => (p.trim() ? (pdf.splitTextToSize(p, width) as string[]) : []));
  };
  const rule = (x1: number, y1: number, x2: number, color: [number, number, number], w: number) => {
    pdf.setDrawColor(...color); pdf.setLineWidth(w); pdf.line(x1, y1, x2, y1);
  };
  const footer = () => {
    text(`Page ${page}`, W - M, H - 30, 7.5, { color: faint, align: 'right' });
    text('Made with Quotation Maker Pro · quotationmaker.pro', M, H - 30, 7.5, { color: faint });
  };
  const newPage = () => {
    footer(); pdf.addPage(); page++; y = M;
    if (!classic) { pdf.setFillColor(...accent); pdf.rect(0, 0, W, 6, 'F'); }
    text(`${title} ${d.number} · continued`, M, y, 8, { color: faint }); y += 22;
  };
  const ensure = (h: number, header = false) => { if (y + h > footerTop) { newPage(); if (header) tableHeader(); } };

  // columns
  const xNo = M + 6, xDesc = M + 26, xAmount = W - M - 6, xTax = xAmount - 78;
  const xRate = showTaxCol ? xTax - 44 : xAmount - 86, xQty = xRate - 74, xCode = xQty - 62;
  const descW = (showCode ? xCode - 54 : xQty - 50) - xDesc;

  // ---------------------------------------------------------------- header
  if (!classic) { pdf.setFillColor(...accent); pdf.rect(0, 0, W, 6, 'F'); }
  let tx = M;
  if (d.logo) {
    try { pdf.addImage(d.logo, M, y, 48, 48, undefined, 'FAST'); tx = M + 60; } catch { /* unsupported image: skip */ }
  }
  text(d.bizName || 'Your business name', tx, y, classic ? 15 : 13.5, { bold: true });
  let ly = y + 19;
  for (const l of wrap(d.bizAddress, 230, 8.5)) { text(l, tx, ly, 8.5, { color: muted }); ly += 10.5; }
  if (d.bizContact) { text(d.bizContact, tx, ly, 8.5, { color: muted }); ly += 10.5; }
  if (d.bizTaxId) { text(`${c.idLabel}: ${d.bizTaxId}`, tx, ly, 8.5, { bold: true, color: muted }); ly += 10.5; }
  text(title.toUpperCase(), W - M, y, classic ? 14 : 15, { bold: true, color: classic ? ink : accent, align: 'right' });
  if (d.number) text(d.number, W - M, y + 18, 9.5, { align: 'right' });
  let ry = y + 32;
  const date = (v: string) => { const dt = new Date(v + 'T00:00:00'); return isNaN(+dt) ? v : dt.toLocaleDateString(c.locale, { day: 'numeric', month: 'short', year: 'numeric' }); };
  if (d.date) { text(`Date: ${date(d.date)}`, W - M, ry, 8.5, { color: muted, align: 'right' }); ry += 11; }
  if (d.validUntil) { text(`${d.kind === 'INVOICE' ? 'Due' : 'Valid until'}: ${date(d.validUntil)}`, W - M, ry, 8.5, { color: muted, align: 'right' }); ry += 11; }
  y = Math.max(ly, ry, d.logo ? y + 56 : 0) + 12;
  if (classic) { rule(M, y, W - M, ink, 1.6); y += 12; }

  // ---------------------------------------------------------------- parties
  const colW = (W - 2 * M - 14) / 2;
  const cl = [...wrap(d.clientAddress, colW - 24, 8.5), ...(d.clientTaxId ? [`${c.idLabel}: ${d.clientTaxId}`] : [])];
  const boxH = 36 + cl.length * 10.5;
  if (classic) { pdf.setDrawColor(201, 207, 216); pdf.setLineWidth(1); pdf.rect(M, y, colW, boxH); pdf.rect(M + colW + 14, y, colW, boxH); }
  else { pdf.setFillColor(245, 246, 248); pdf.roundedRect(M, y, colW, boxH, 8, 8, 'F'); pdf.setFillColor(229, 242, 238); pdf.roundedRect(M + colW + 14, y, colW, boxH, 8, 8, 'F'); }
  text(d.kind === 'QUOTE' ? 'PREPARED FOR' : 'BILL TO', M + 12, y + 8, 7.5, { bold: true, color: faint });
  text(d.clientName || 'Client name', M + 12, y + 20, 10.5, { bold: true });
  let cy = y + 34;
  for (const l of cl) { text(l, M + 12, cy, 8.5, { color: muted }); cy += 10.5; }
  text('TOTAL', M + colW + 26, y + 8, 7.5, { bold: true, color: classic ? faint : accent });
  text(fmt(t.grandTotal), M + colW + 26, y + 22, 18, { bold: true, color: classic ? ink : accent });
  y += boxH + 18;

  // ---------------------------------------------------------------- table
  function tableHeader() {
    const h = 20;
    if (classic) { pdf.setFillColor(239, 241, 244); pdf.rect(M, y, W - 2 * M, h, 'F'); pdf.setDrawColor(...ink); pdf.rect(M, y, W - 2 * M, h); }
    else { pdf.setFillColor(...accent); pdf.roundedRect(M, y, W - 2 * M, h, 4, 4, 'F'); }
    const col: [number, number, number] = classic ? ink : [255, 255, 255];
    const ty = y + 6;
    text('#', xNo, ty, 7.5, { bold: true, color: col });
    text('DESCRIPTION', xDesc, ty, 7.5, { bold: true, color: col });
    if (showCode) text(codeLabel!.toUpperCase(), xCode, ty, 7.5, { bold: true, color: col, align: 'right' });
    text('QTY', xQty, ty, 7.5, { bold: true, color: col, align: 'right' });
    if (priced) {
      text('RATE', xRate, ty, 7.5, { bold: true, color: col, align: 'right' });
      if (showTaxCol) text(`${taxWord(prof).toUpperCase()} %`, xTax, ty, 7.5, { bold: true, color: col, align: 'right' });
      text('AMOUNT', xAmount, ty, 7.5, { bold: true, color: col, align: 'right' });
    }
    y += h;
  }
  tableHeader();
  const lineAmount = (i: number) => t.lineAmounts[i] ?? 0;
  d.items.forEach((l, i) => {
    if (!l.d && !num(l.p)) return;
    const names = wrap(l.d || '—', descW, 9.5, !classic);
    const descs = wrap(l.desc || '', descW, 8);
    const h = 8 + names.length * 12 + descs.length * 10 + 4;
    ensure(h, true);
    const ty = y + 5;
    text(String(i + 1), xNo, ty, 9);
    names.forEach((s, k) => text(s, xDesc, ty + k * 12, 9.5, { bold: !classic }));
    descs.forEach((s, k) => text(s, xDesc, ty + names.length * 12 + k * 10, 8, { color: muted }));
    if (showCode) text(l.hsn || '', xCode, ty, 8.5, { align: 'right' });
    text(`${l.q || '0'} ${l.unit || ''}`.trim(), xQty, ty, 9, { align: 'right' });
    text(fmt(toMinor(l.p, d.currency)).replace(/[^\d.,\s−-]/g, '').trim(), xRate, ty, 9, { align: 'right' });
    if (showTaxCol) text(`${l.rate || 0}%`, xTax, ty, 9, { align: 'right' });
    text(fmt(lineAmount(i)).replace(/[^\d.,\s−-]/g, '').trim(), xAmount, ty, 9, { align: 'right' });
    y += h;
    rule(M, y, W - M, [227, 230, 234], 0.6);
  });

  // ---------------------------------------------------------------- totals
  y += 10;
  const rows: [string, number][] = [['Subtotal', t.subtotal]];
  if (t.discount) rows.push(['Discount', -t.discount]);
  if (t.taxBreakdown.length && (t.discount || d.inclusive || d.charges.some((c) => toMinor(c.amount, d.currency)))) rows.push([d.inclusive ? 'Amount before tax' : 'Taxable amount', t.taxableTotal]);
  for (const r of t.taxBreakdown) rows.push([`${r.key} ${r.rate}%${d.inclusive ? ' (incl.)' : ''}`, r.amount]);
  for (const ch of d.charges) if (!ch.taxable && toMinor(ch.amount, d.currency)) rows.push([ch.label || 'Other charges', toMinor(ch.amount, d.currency)]);
  if (t.roundOff) rows.push(['Round off', t.roundOff]);
  ensure(rows.length * 14 + 40);
  const lx = W - M - 230;
  for (const [l, v] of rows) {
    text(l, lx, y, 9, { color: muted });
    text(v < 0 ? '−' + fmt(-v) : fmt(v), W - M, y, 9, { color: muted, align: 'right' });
    y += 14;
  }
  y += 6;
  if (classic) { pdf.setFillColor(239, 241, 244); pdf.rect(lx - 8, y - 4, W - M - lx + 8, 22, 'F'); } else rule(lx, y - 4, W - M, ink, 1);
  text(classic ? 'GRAND TOTAL' : 'Total', lx, y + 1, 10.5, { bold: true });
  text(fmt(t.grandTotal), W - M, y, 12.5, { bold: true, align: 'right' });
  y += 26;
  const words = wrap(amountInWords(t.grandTotal, d.currency), W - 2 * M, 8.5);
  ensure(words.length * 11 + 8);
  for (const w of words) { text(w, M, y, 8.5, { color: [62, 70, 79] }); y += 11; }
  y += 10;

  // ---------------------------------------------------------------- payment, notes, sign-off
  const leftW = W - 2 * M - 150;
  const upi = d.country === 'in' && d.currency === 'INR' ? d.upi.trim() : '';
  const notes = wrap(d.notes, leftW, 8.5);
  const pay = wrap(d.bank, leftW, 8.5);
  const leftH = (notes.length ? 16 + notes.length * 11 : 0) + (pay.length ? 22 + pay.length * 11 : 0);
  ensure(Math.max(leftH, (upi ? 104 : 0) + 70));
  const top = y;
  if (pay.length) { text('PAYMENT DETAILS', M, y, 7.5, { bold: true, color: faint }); y += 14; for (const l of pay) { text(l, M, y, 8.5, { color: [62, 70, 79] }); y += 11; } y += 6; }
  if (notes.length) { text('NOTES AND TERMS', M, y, 7.5, { bold: true, color: faint }); y += 14; for (const l of notes) { text(l, M, y, 8.5, { color: [62, 70, 79] }); y += 11; } }
  let sy = top;
  const qx = W - M - 110;
  if (upi) {
    const am = (t.grandTotal / 100).toFixed(2);
    const url = `upi://pay?pa=${encodeURIComponent(upi)}&pn=${encodeURIComponent(d.bizName || 'Payee')}&am=${am}&cu=INR&tn=${encodeURIComponent(`${title} ${d.number}`.trim())}`;
    const png = await QR.toDataURL(url, { margin: 0, width: 320, errorCorrectionLevel: 'M' });
    pdf.addImage(png, 'PNG', qx + 15, sy + 4, 80, 80);
    text('Scan to pay with any UPI app', qx + 55, sy + 88, 7, { color: muted, align: 'center' });
    sy += 106;
  }
  sy = Math.max(sy + 30, y + 30);
  rule(qx, sy, W - M, ink, 0.8);
  text('Authorised signatory', qx, sy + 4, 8, { color: muted });
  if (d.bizName) text(d.bizName, qx, sy + 15, 8, { bold: true });
  footer();
  return pdf;
}

export function fileName(d: QuoteDoc) {
  return [d.docTitle || 'Quote', d.number, d.clientName].filter(Boolean).join(' ').replace(/[\\/:*?"<>|]+/g, '-').trim() + '.pdf';
}
