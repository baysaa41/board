// Nomad Labs-ын үлдэгдэл. Түлхүүрийг хэвлэхгүй.
import { readFileSync } from 'node:fs'; import { homedir } from 'node:os';
const k = readFileSync(homedir() + '/.nomad.env', 'utf8').match(/^NOMAD_API_KEY=(.+)$/m)[1].trim();
const r = await fetch('https://api.nomadlabs.mn/v1/account', { headers: { Authorization: 'Bearer ' + k } });
if (!r.ok) { console.error('алдаа', r.status); process.exit(1); }
console.log('үлдэгдэл', (await r.json()).wallet.balance);
