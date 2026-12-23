// The R-only command and its archived output stay byte-compatible.
import { readFileSync, readdirSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { replay, verifyFiles } from './m-series/verify.mjs';
import { H, hex } from './codec.mjs';

const base = fileURLToPath(new URL('.', import.meta.url));
const mode = process.argv[2] ?? 'all';
if (process.argv.length > 3 || !['all', 'm'].includes(mode)) {
  console.error('Usage: node run-round.mjs [all|m]');
  process.exit(2);
}
const axes = ['historicalAuthorization', 'currentAdmissibility', 'preservation'];
const name = 'LTEP-ROUND-2027-01-M-v0';
const files = join(base, 'm-series', 'fixtures');
const counts = () => ({ MATCH: 0, DIVERGE: 0, UNCONFIRMED: 0 });
const result = c => c.DIVERGE ? 'DIVERGED' : c.UNCONFIRMED ? 'PARTIAL_UNCONFIRMED' : 'ALL_EXPECTATIONS_MATCH';
const facts = [
  'R01 signed registration and receipt bytes, synthetic trust pins and registration epoch from the R-series',
  'Separate synthetic millisecond timeline with supplied initial bound, authority pins and complete signer inventory',
  'The grant status and specified preservation route both require the successor. No external time or independent custody.'
];

function runM() {
  const ids = ['M01-control', 'M01-variant', 'M02-control', 'M02-variant'];
  const inventory = [...ids.map(id => id + '.json'), 'context.json'].sort();
  if (JSON.stringify(readdirSync(files).sort()) !== JSON.stringify(inventory))
    throw Error('M fixture inventory mismatch');
  const shared = replay();
  const observations = ids.map(id => ({ case_id: id, ...verifyFiles(
    join(files, id + '.json'), join(files, 'context.json'), shared) }));
  const expected = JSON.parse(readFileSync(join(base, 'm-series/expected.json')));
  if (expected.contract !== name || JSON.stringify(Object.keys(expected.cases).sort()) !== JSON.stringify(ids))
    throw Error('M expectation inventory mismatch');
  const checks = counts();
  for (const row of observations) {
    for (const axis of axes) {
      const check = row[axis];
      const [outcome, reason] = expected.cases[row.case_id][axis];
      check.expected = outcome;
      check.expected_reason = reason;
      check.comparison = check.execution !== 'EXECUTED' ? 'UNCONFIRMED'
        : check.outcome === outcome && check.reason === reason ? 'MATCH' : 'DIVERGE';
      checks[check.comparison]++;
    }
  }
  return { contract: name, input_shape: 'R01 plus two pairs of signed public JSON records',
    facts_taken_as_given: facts, checks, result: result(checks), observations };
}

function runR() {
  const child = spawnSync(process.execPath, [join(base, 'run.mjs')], { encoding: 'utf8', timeout: 60000 });
  if (child.error || ![0, 1, 2].includes(child.status) || !child.stdout)
    throw Error('No R-series report');
  const report = JSON.parse(child.stdout);
  if (report.observations.length !== 13 || Object.values(report.checks).reduce((a,b) => a+b) !== 26)
    throw Error('R-series inventory mismatch');
  return report;
}

function observed(code, count, fn) {
  try { return fn(); }
  catch (error) {
    console.error(code, error.message);
    return { execution: 'ERROR', outcome: null, reason: 'NO_COMPLETE_SERIES_REPORT',
      checks: { ...counts(), UNCONFIRMED: count }, result: 'PARTIAL_UNCONFIRMED' };
  }
}

// Check only the frozen inputs and expectations used by this run. Keep differences visible.
function inputMismatches() {
  const problems = [];
  const listed = new Set();
  const manifest = readFileSync(join(base, 'SHA256SUMS'), 'utf8').trimEnd().split('\n');
  for (const entry of manifest) {
    const [hash, file] = entry.split('  ');
    const common = file === 'fixtures/context.json' || file.startsWith('fixtures/R01-complete/');
    const r = mode === 'all' && (file.startsWith('fixtures/') || file === 'expected.json');
    if (!common && !r && !file.startsWith('m-series/fixtures/') && file !== 'm-series/expected.json') continue;
    listed.add(file);
    try { if (hex(H(readFileSync(join(base, file)))) !== hash) problems.push(file); }
    catch { problems.push(file); }
  }
  // R: 47 files plus expectations. M: five files plus expectations, reusing five R files.
  if (listed.size !== (mode === 'all' ? 54 : 11)) problems.push('SHA256SUMS');
  return problems;
}
const input_identity_failures = inputMismatches();
const series = {};
if (mode === 'all') series.R = observed('R', 26, runR);
series.M = observed('M', 12, runM);
const checks = counts();
for (const report of Object.values(series)) {
  for (const key of Object.keys(checks)) checks[key] += report.checks[key];
}
const status = input_identity_failures.length ? 'INPUT_IDENTITY_FAILED' : result(checks);
console.log(JSON.stringify({ round: '2027-01', mode, input_identity_failures, series, checks, result: status }, null, 2));
process.exitCode = checks.DIVERGE ? 1 : checks.UNCONFIRMED || input_identity_failures.length ? 2 : 0;
