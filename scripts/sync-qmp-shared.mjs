// Copy the app's shared tax engine + profiles into the website, so the free quote maker
// totals every document exactly like the Android/iOS apps.
// Usage: node scripts/sync-qmp-shared.mjs ../qmp-android
import { cpSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
const src = process.argv[2];
if (!src) { console.error('usage: node scripts/sync-qmp-shared.mjs <path-to-qmp-android>'); process.exit(1); }
const dst = new URL('../site/src/lib/quote/vendor/', import.meta.url);
const engine = readFileSync(join(src, 'shared/ts/taxEngine.ts'), 'utf8');
writeFileSync(new URL('taxEngine.ts', dst), `// VENDORED from sankarhansdah/qmp-android shared/ts/taxEngine.ts — do not edit here.\n// Update with: node scripts/sync-qmp-shared.mjs <path-to-qmp-android>\n${engine}`);
cpSync(join(src, 'shared/tax-profiles.json'), new URL('tax-profiles.json', dst));
cpSync(join(src, 'shared/test-vectors/totals.json'), new URL('totals.json', dst));
console.log('synced shared tax engine into site/src/lib/quote/vendor');
