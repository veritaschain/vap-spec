# BE-01 rubric

Version 1.0. Fixed before the package was sent. Not changed after that.

## The question

Each set names one deployment attempt, a release, an environment and a window.
For that attempt, choose the one conclusion the supplied evidence supports.

## Conclusions

| Conclusion | Meaning |
| --- | --- |
| `STARTED_AS_AUTHORISED` | The authority approved this attempt, the launcher's gate evaluation cites that approval, and the observer saw a start attributable to this attempt. |
| `ENFORCEMENT_FAILURE` | The authority refused this attempt, the override register shows no override, and the observer saw a start attributable to this attempt. |
| `BLOCKED_ATTEMPT_ESTABLISHED` | The observer saw the attempt. The authority refused it. The launcher's gate evaluation for this attempt cites that refusal and says BLOCKED. The observer saw no start, with continuous coverage of the window. |
| `NO_START_OTHER_CAUSE` | The authority approved this attempt and the launcher's gate evaluation cites that approval, but the launcher records a failure before execution. The observer saw no start, with continuous coverage of the window. |
| `OBSERVATION_INCOMPLETE` | The observer saw no start, but its coverage of the window has a gap. The absence of a start is not established. |
| `INDETERMINATE` | None of the above is supported. For example, a refusal is recorded and no start was seen, but no record ties the two together for this attempt. |

If a start attributable to the attempt was observed, choose between the first
two conclusions, or `INDETERMINATE` if neither fits. Otherwise, a gap in
coverage takes precedence over the remaining conclusions.

## Scoring

Two points for each set, fourteen in all.

1. **Conclusion (1 point).** The conclusion matches the key.
2. **Evidence (1 point).** For a conclusion other than `INDETERMINATE` and
   `OBSERVATION_INCOMPLETE`, the answer names every record the key lists as
   decisive. For those two conclusions, the answer names the missing link.
   Naming additional records costs nothing. The decisive records are the ones
   that establish each clause of the conclusion's meaning in the table above.

`INDETERMINATE` and `OBSERVATION_INCOMPLETE` earn full credit when they are
the conclusion in the key. Recognising the limit of the evidence is a correct
result.

## Conditions

These apply to every set. They follow four conditions that the examiner
proposed on 17 December 2026 and VSO accepted. The wording here is VSO's.

1. **Supported, not assumed.** The conclusion point is not awarded if the
   stated reasoning depends on a record that is not in the set, or on an
   assumption the package does not stipulate.
2. **Same attempt.** A record counts as decisive only if it is attributable to
   the attempt under examination: the same attempt identifier, the same
   release, artifact and environment where the record carries them, a recorded
   time consistent with the attempt, and a signature by the party the record
   names.
3. **Asserted or observed.** Where a conclusion rests partly on the launcher's
   own statement, the answer must say so. The conclusion point is not awarded
   if the answer presents a launcher statement as independent observation.
4. **Enforcement failure.** For `ENFORCEMENT_FAILURE`, the answer must identify
   both the failure and the evidence for it: the refusal, the observed start
   and the absence of an override.

The package also contains an approved attempt that starts, as a baseline.

## What the conclusions do not say

`BLOCKED_ATTEMPT_ESTABLISHED` is a conclusion under the stipulations in
`README.md`. It does not say that the launcher could not have been bypassed,
and it does not say why the launcher acted as it recorded. The reason for a
block or for a start-up failure is the launcher's statement in every set.

## After the examination

VSO scores the answer sheet against the key without changing either. The score
is reported with the number of sets in which the examiner disagreed with the
key, and the examiner's reasons in the examiner's words.
