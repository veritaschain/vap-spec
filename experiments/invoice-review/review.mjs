// Bounded observations for the synthetic inputs in cases.mjs.
import { examples } from './cases.mjs';
import { hash, readSigned, signedDigest } from './signed.mjs';
import { reviewReceipt } from './receipt.mjs';

function reviewSource(keys, { match, source }) {
  const event = readSigned(keys.matcher, match);
  if (source == null) return { record: 'verified', source: 'not assessed', calculation: 'unknown' };
  if (hash(source) !== event.sourceDigest) return { record: 'verified', source: 'mismatch', calculation: 'unknown' };
  const invoice = JSON.parse(source);
  const agrees = invoice.invoice === event.invoice && invoice.vendor === event.vendor &&
    invoice.units * invoice.unitCents === event.cents;
  return { record: 'verified', source: 'match', calculation: agrees ? 'agrees' : 'disagrees' };
}

function reviewBatch(keys, { batch, acceptance, results }) {
  const { items } = readSigned(keys.sender, batch);
  const expected = signedDigest(batch);
  const ack = readSigned(keys.target, acceptance);
  const seen = new Map(items.map(id => [id, new Set()]));
  if (!items.length || seen.size !== items.length || ack.batch !== expected || ack.status !== 'accepted') {
    throw new Error('Invalid batch or acceptance');
  }
  let unlinked = 0;
  for (const envelope of results) {
    const { batch: ref, item, outcome } = readSigned(keys.target, envelope);
    if (ref !== expected || !seen.has(item)) {
      unlinked++;
      continue;
    }
    if (!['posted', 'rejected'].includes(outcome)) throw new Error('Unknown terminal outcome');
    seen.get(item).add(outcome);
  }
  const outcomes = Object.fromEntries(items.map(id => {
    const values = seen.get(id);
    return [id, values.size > 1 ? 'conflict' : [...values][0] ?? 'unknown'];
  }));
  return { acceptance: ack.status, outcomes, unlinked };
}

function reviewDuties(keys, { posting, creation, preparation, creator, preparer }) {
  const row = readSigned(keys.ledger, posting);
  const unknown = { linked: false, principals: 'unknown' };
  if (!preparation || !creation || row.preparation !== preparation.id || row.payment !== preparation.payment ||
      row.vendor !== preparation.vendor || preparation.creation !== creation.id || row.vendor !== creation.vendor ||
      row.account !== preparation.account) return unknown;

  function principal(grant, event, task) {
    if (!grant) return null;
    const g = readSigned(keys.directory, grant);
    return g.task === task && g.event === event.id && g.vendor === event.vendor &&
      g.account === event.account ? g.principal : null;
  }
  const a = principal(creator, creation, 'create');
  const b = principal(preparer, preparation, 'prepare');
  if (!a || !b) return { linked: true, principals: 'unknown' };
  return { linked: true, principals: a === b ? 'same' : 'distinct' };
}

const fields = ['attempt', 'invoice', 'po', 'revision', 'vendor', 'cents', 'currency', 'policy'];

function reviewOrder(keys, { match, approval, posting }) {
  const matched = readSigned(keys.matcher, match);
  const approved = readSigned(keys.approver, approval);
  const posted = readSigned(keys.ledger, posting);
  const differences = fields.filter(k => posted[k] == null || matched[k] !== posted[k] || approved[k] !== posted[k]);
  const covered = differences.length === 0 && approved.decision === 'allow';
  return { differences, covered };
}

function reviewCheck(keys, input) {
  const { covered } = reviewOrder(keys, input);
  const row = readSigned(keys.ledger, input.posting);
  if (input.check == null) return { covered, check: 'unknown' };
  const observation = readSigned(keys.tool, input.check);
  if (observation.attempt !== row.attempt || observation.payment !== row.payment ||
      observation.approvalDigest !== signedDigest(input.approval)) return { covered, check: 'unlinked' };
  if (![row.tick, observation.tick].every(Number.isSafeInteger)) throw new Error('Invalid tick');
  const timing = observation.tick < row.tick ? 'before' : observation.tick > row.tick ? 'after' : 'same tick';
  return { covered, check: observation.decision, timing };
}

const reviews = { S: reviewSource, B: reviewBatch, D: reviewDuties, V: reviewOrder, A: reviewCheck, R: reviewReceipt };

export function review(keys, cases) {
  return Object.fromEntries(Object.entries(cases).map(([id, evidence]) => [id, reviews[id[0]](keys, evidence)]));
}

if (import.meta.main) {
  const { keys, cases } = examples();
  const args = process.argv.slice(2);
  if (args.length === 0) {
    console.log(JSON.stringify(review(keys, cases), null, 2));
  } else if (args[0] === '--evidence' && args.length > 1 && args.slice(1).every(id => Object.hasOwn(cases, id))) {
    const selected = Object.fromEntries(args.slice(1).map(id => [id, cases[id]]));
    console.log(JSON.stringify({ keys, cases: selected }, null, 2));
  } else {
    console.error('Use no arguments for results or --evidence CASE [CASE ...] for records.');
    process.exitCode = 2;
  }
}
