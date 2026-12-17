# Frozen byte contract (experimental v0)

## Input shape and trust boundary

Each case directory carries exact binary files: statement.cbor (bare tagged COSE_Sign1), receipt.cbor (detached COSE_Sign1 + one proof), historical-policy.cbor (authority-signed policy), issuer-auth.cbor (authority-signed public-key association). Absence is represented by absence of the file only. The separate fixtures/context.json is caller-selected synthetic context, not evidence authenticated by the receipt. Never import missing files from another case or infer them from the generation script, expected results, current documents or key seeds. Verify file identity with SHA256SUMS; a runner's unintended download loss is an input integrity failure, not an intended withheld-evidence vector.

The caller supplies registration epoch 50, review epoch 150, expected historical policy p1 and key k1, expected issuer urn:ltep:round:issuer, service/authority DER SPKI pins and exact geometry 3/2. Epochs are abstract, with p1/k1 valid on [0,100) and p2/k2 on [100,200); no authenticated time or actual rollover event. Authority roots are stipulated, not discovered. Trust in the service, policy and issuer-authentication root is taken as given for each check. Current credentials are not substitutes for historical evidence. We do not measure log consistency, independently obtain the tree size/index, prove non-equivocation or actual registration.

## Serialization

All objects use definite-length CBOR with minimal integer/length representations. Supported types: integer, byte string, printable ASCII text, null, array and map with unique text/integer keys, maps sorted by lexicographic encoded key bytes. Tag 18 (0xd2) wraps [protected-bytes, unprotected-map, attached-payload-or-null, signature-bytes]. Do not reserialize protected or payload bytes before signature verification. Only this bounded subset is tested, not a general CBOR library. All signatures use Ed25519, COSE alg -8 (local choice), 64-byte signature. Key identifiers are SHA-256 over DER SubjectPublicKeyInfo (not standardized key thumbprints).

For a role r and DER public key K, protected header map:
1: -8; 3: "application/cbor" (service: "application/octet-stream"); 4: SHA256(K) as bstr; 15: {1:"urn:ltep:round:"+r, 2:"urn:ltep:round:evidence"}. For service only also 395:1. Roles are issuer, policy, issuer-auth, service. Protected headers must match encoding exactly. Non-service unprotected map is empty. The signature input is exact deterministic CBOR array ["Signature1", protected-bytes, empty-byte-string, payload-bytes]; attached payload for non-service, reconstructed 32-byte root for service. Verify with caller-selected key, not an embedded key trusted circularly.

## Inclusion check

For leaf index 2 of 3, compute:
* leaf = SHA256(0x00 || exact complete statement.cbor)
* read proof from receipt unprotected map {396:{-1:[bstr(CBOR([3,2,[sibling]]))]}}. Require single 32-byte sibling and geometry matching caller context.
* root = SHA256(0x01 || sibling || leaf)
* verify service's detached COSE signature over root. Do not take a precomputed root or Boolean result from the fixtures. Missing receipt/statement => INDETERMINATE. Demonstrated malformed proof, header or signature mismatch => INVALID. Valid detached signature over reconstructed root => VALID for inclusion only. The proof is in unprotected header; the signature does not by itself authenticate geometry.
This is a single fixed RFC 9162-style path and an RFC 9942-inspired structure, using a local entry rule; not a complete SCITT verifier.

## Registration replay (separate from inclusion)

1. Decode and validate the historical-policy attached CBOR map (id, from, to, allowed_type, issuer). Verify its signature with pinned policy-authority key and require id and issuer match context and from <= registration_epoch < to. Missing policy => INDETERMINATE; known signed but nonapplicable policy or bad signature => INVALID. Do not substitute p2; a valid p1 signature authenticates its own rule, not its truth.
2. Decode historical issuer-authentication attached map (issuer, key_id, from, to, spki). Verify issuer-auth authority signature under its pinned root; require matching issuer and key_id and historical interval. Missing => INDETERMINATE; contradictory association or signature => INVALID. Use precisely the authenticated spki for issuer signature verification; wrong key cannot match issuer header/signature.
3. Parse attached statement CBOR map (type, subject, ca01_sha256, lab_batch_commitment); expected digest fields are 32-byte bstrs. Source references in the payload do not prove underlying application facts. With available authenticated issuer association, verify statement COSE signature. With applicable authenticated policy, check type equals allowed_type and subject equals policy issuer. Receipt is not an input to these checks.
4. Keep subcheck results. If any required available check demonstrates INVALID, registration replay is INVALID. Otherwise missing/unavailable prerequisite means INDETERMINATE; all checks succeed => VALID. An internal dependent subcheck may be NOT_RUN because a prerequisite check failed/was missing even though the *registration replay check itself executed*. If the entire replay check was not invoked, top-level execution NOT_RUN and outcome null, not INDETERMINATE. Infrastructure error without a report is ERROR/unconfirmed. No valid registration replay demonstrates actual enforcement, historic service decision, historical identity ownership or authentication chain beyond the fixture trust.
No CRL/OCSP, issuer DID/PKIX resolution, real timestamps, algorithm retirement or remote registration service are implemented. The declared historical epoch and expected policy/key assignment are explicit supplied facts. Historical applicability and authorization are actually recomputed from the signed inputs; source keys, scope and epoch are assumed.

## Reproduction of bytes

Generation uses deterministic Ed25519 keys with repeated byte seeds 11 (old issuer), 12 (new issuer), 13 (service), 14 (policy authority), 15 (issuer-auth authority). These are public TEST keys only. Sibling is hash of left subtree built from "lab-left-0" and "lab-left-1" using domain prefixes. Signed payload references recomputed SHA-256 of upstream CA01 file and the upstream deterministic LAB sample batch commitment. No randomness and no network. Published inputs, not the generator, are the source for a run. A separate generator is for provenance and regeneration; never regenerate an omitted object during verification.
