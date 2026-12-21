// A fixed four-entry teaching example. Each path must reach the same signed checkpoint.
import { hash, readSigned, signedDigest } from './signed.mjs';

function bytes(hex) {
  if (typeof hex !== 'string' || !/^[a-f0-9]{64}$/.test(hex)) throw new Error('Malformed digest');
  return Buffer.from(hex, 'hex');
}

const leaf = digest => hash(Buffer.concat([Buffer.of(0), bytes(digest)]));
const pair = (left, right) => hash(Buffer.concat([Buffer.of(1), bytes(left), bytes(right)]));
const log = 'demo-4';

export function makeReceipt(statement, signRoot) {
  const [a, b, c] = ['entry A', 'entry B', 'entry C'].map(text => leaf(hash(text)));
  const digest = signedDigest(statement);
  const ab = pair(a, b);
  const cd = pair(c, leaf(digest));
  return {
    receipt: {
      checkpoint: signRoot({ log, size: 4, root: pair(ab, cd) }),
      inclusion: { digest, c, ab },
      consistency: [{ size: 1, a, b, cd }, { size: 2, a, b, cd }],
    },
    earlier: signRoot({ log, size: 2, root: ab }),
    different: signRoot({ log, size: 2, root: pair(a, leaf(hash('other B'))) }),
  };
}

export function reviewReceipt(keys, { proof, statement, earlier }) {
  const now = readSigned(keys.log, proof.checkpoint);
  const { inclusion, consistency } = proof;
  if (now.log !== log || now.size !== 4 || !inclusion || !Array.isArray(consistency) ||
      consistency.length !== 2 || new Set(consistency.map(p => p.size)).size !== 2 ||
      !consistency.every(p => p.size === 1 || p.size === 2)) {
    throw new Error('Outside fixed proof shape');
  }
  const current = pair(inclusion.ab, pair(inclusion.c, leaf(inclusion.digest)));
  if (current !== now.root) throw new Error('Inclusion path disagrees with checkpoint');
  const prefixes = new Map();
  for (const p of consistency) {
    const ab = pair(p.a, p.b);
    if (pair(ab, p.cd) !== now.root) throw new Error('Consistency path disagrees with checkpoint');
    prefixes.set(p.size, p.size === 1 ? p.a : ab);
  }

  let included = 'not assessed';
  let consistent = 'not assessed';
  if (statement != null) {
    readSigned(keys.matcher, statement);
    included = signedDigest(statement) === inclusion.digest ? 'match' : 'mismatch';
  }
  if (earlier != null) {
    const prior = readSigned(keys.log, earlier);
    if (prior.log !== log || !prefixes.has(prior.size)) throw new Error('Unrelated checkpoint');
    bytes(prior.root);
    consistent = prefixes.get(prior.size) === prior.root ? 'match' : 'mismatch';
  }
  return { inclusion: included, consistency: consistent };
}
