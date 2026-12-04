# Hardened experimental implementation prerelease candidate

**Status:** preparation only, not published. Proposed tag:
`vap-interop-demo-v0.2.1`. The local contract identifier remains
`vap-interop-demo/0.2.0`. Name both implementation commit and contract-text
revision in reports. The stricter input policy from #68 is local to the demo,
not a new normative VAP requirement or full subgroup guarantee.

The immutable 8 November release at `cbd4502a0a6d1cd9b7b9d611a849888272d14abb`,
its five assets, the original eight-vector dataset and separate security vector
are retained. The existing challenge baseline is not silently replaced.

## Reproduce the candidate

From a clean checkout with the historical commits available, with Python 3.12
and Node 24:

```sh
python3.12 -m venv /tmp/vap-candidate-env
. /tmp/vap-candidate-env/bin/activate
python -m pip install -r interop/vap-evidence-pack-demo/requirements.txt \
  -c interop/vap-evidence-pack-demo/release-preparation/2026-11-07/constraints.txt
python interop/vap-evidence-pack-demo/release-preparation/2026-11-30-v0.2.1/prepare.py \
  --output /tmp/vap-interop-demo-v0.2.1-candidate
```

CI runs on the exact PR head, checks the fixed corpora against the named
historical commits and file manifests, runs the existing test suite and
separately runs every original vector and the security pair with both trust
choices in both CLIs. The candidate source ZIP is made by git archive of the
exact tested commit, limited to the demo directory and LICENSE.
The generated first-party artifact includes raw stdout/stderr, commands,
environment, results, SOURCE.json and SHA256SUMS. SOURCE.json excludes its
own hash; SHA256SUMS covers it and the other generated files.

## Publication gate (not executed here)

- [ ] Review exact-source CI and archive checksums; if publishing a different
      commit (including a merge commit), rerun preparation on that commit.
- [ ] Approve proposed implementation tag and prerelease title separately.
- [ ] Attach only the approved run's files, never edit the old tag or assets.
- [ ] Record the exact source, scope, limitations and relationship to the
      original external challenge.

## Proposed release notes (not applied)

This supplemental experimental implementation contains the Ed25519 public-key,
signature-point and scalar screening absent from the 8 November release.
The local contract identifier remains 0.2.0; the historical datasets remain
unchanged. Authenticating the trust input remains a separate requirement.
The new results are first-party synthetic checks, not independent reproduction,
full VAP conformance, production readiness, trusted time, completeness,
certification or a normative VAP adoption.
