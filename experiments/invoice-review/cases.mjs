// All parties and keys belong to one local simulation. Only public material leaves this function.
import { generateKeyPairSync, sign } from 'node:crypto';
import { hash, signedDigest } from './signed.mjs';
import { makeReceipt } from './receipt.mjs';

export function examples() {
  const keys = {};
  function signer(role) {
    const { privateKey, publicKey } = generateKeyPairSync('ed25519');
    keys[role] = publicKey.export({ type: 'spki', format: 'pem' });
    return payload => {
      const text = JSON.stringify(payload);
      return { text, signature: sign(null, Buffer.from(text), privateKey).toString('base64') };
    };
  }

  const matcher = signer('matcher');
  const authorise = signer('approver');
  const check = signer('tool');
  const record = signer('ledger');
  const delegate = signer('directory');
  const submit = signer('sender');
  const receive = signer('target');
  const log = signer('log');

  const order = { invoice: 'I7', vendor: 'V1', cents: 50000, currency: 'USD', po: 'PO9', revision: 3 };
  const invoice = { invoice: 'I7', vendor: 'V1', units: 4, unitCents: 12500 };
  const source = JSON.stringify(invoice);
  const request = { ...order, attempt: 'T7', policy: 'P1' };
  const match = matcher({ ...request, sourceDigest: hash(source) });
  const posting = { ...request, payment: 'P7', tick: 20, account: 'svc', preparation: 'E2' };
  const approval = authorise({ ...request, decision: 'allow' });
  // Bind the check to the exact signed approval. The result is an observation, independent of our replay.
  const reviewed = (signed, tick, decision) => check({
    attempt: request.attempt, payment: posting.payment, tick, decision,
    approvalDigest: signedDigest(signed),
  });
  const wrongPayee = authorise({ ...request, vendor: 'V2', decision: 'allow' });
  const base = { match, approval, check: reviewed(approval, 19, 'allow'), posting: record(posting) };

  const batch = submit({ id: 'B7', items: ['I7', 'I8', 'I9'] });
  const other = submit({ id: 'B8', items: ['I9'] });
  const receipt = (item, outcome, request = batch) => receive({ batch: signedDigest(request), item, outcome });
  const first = receipt('I7', 'posted');
  const second = receipt('I8', 'rejected');
  const acceptance = receive({ batch: signedDigest(batch), status: 'accepted' });
  const partial = { batch, acceptance, results: [first, second] };

  const grant = (event, task, principal) => delegate({ event, task, principal, account: 'svc', vendor: 'V1' });
  const duties = {
    posting: base.posting,
    preparation: { id: 'E2', payment: 'P7', vendor: 'V1', creation: 'E1', account: 'svc' },
    creation: { id: 'E1', vendor: 'V1', account: 'svc' },
    creator: grant('E1', 'create', 'D1'),
    preparer: grant('E2', 'prepare', 'D2'),
  };
  const { receipt: proof, earlier, different } = makeReceipt(match, log);
  const cases = {
    S1: { match, source },
    S2: { match, source: null },
    S3: { match, source: JSON.stringify({ ...invoice, units: 2, unitCents: 25000 }) },
    B1: partial,
    B2: { ...partial, results: [first, second, first, receipt('I9', 'posted', other)] },
    B3: { ...partial, results: [second, first, receipt('I9', 'posted')] },
    B4: { ...partial, results: [first, second, receipt('I7', 'rejected')] },
    D1: duties,
    D2: { ...duties, preparer: grant('E2', 'prepare', 'D1') },
    D3: { ...duties, preparer: null },
    D4: { ...duties, preparation: null, preparer: null },
    V1: { match, posting: base.posting, approval },
    V2: { match, posting: record({ ...posting, revision: 4 }), approval },
    A1: { ...base, check: null },
    A2: base,
    A3: { ...base, check: reviewed(approval, 21, 'allow') },
    A4: { ...base, approval: wrongPayee, check: reviewed(wrongPayee, 19, 'deny') },
    A5: { ...base, check: reviewed(wrongPayee, 19, 'allow') },
    R1: { proof, statement: match, earlier: null },
    R2: { proof, statement: match, earlier: different },
    R3: { proof, statement: match, earlier },
    R4: { proof, statement: null, earlier },
  };
  return { keys, cases };
}
