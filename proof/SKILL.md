---
name: proof
description: turn a working feature or claim into a verifiable receipt — a reproducible command, a benchmark run with real numbers, a screenshot, a scannable artifact — that a skeptic can check. the credibility half of shipping; feeds ship-it. use for "prove this works", "get me a number", "make a demo/receipt", "benchmark this", or before claiming a result publicly or to a customer.
---

# proof

the work speaks when it can be checked. this skill turns a working feature or claim into a
reproducible receipt and supplies the raw material `ship-it` needs. fetch current measurements
from the real artifact or repo; never reuse example numbers embedded in instructions.

obey the active global and project instructions. the governing rule: **the receipt must be real and bounded.**
a number you can't reproduce is worse than no number — it's the overclaim the core rule
forbids, now with a figure attached.

## step 1 — pin the exact claim to prove

one precise, falsifiable sentence. not "scanner is fast" but "scanner scans N models in T on H
cores with F false positives." if the claim has no measurable form, stop — an unmeasurable
claim can't be proven, and saying that *is* the honest result.

## step 2 — pick the proof shape

match the artifact to the claim; prefer the most reproducible form that fits:

- **reproducible command + output** — the gold standard. a single command a skeptic runs to get
  the same result. deterministic where possible (the whole point: same input → same bytes).
- **benchmark run** — a measured number over a real dataset, with the dataset, the hardware, and
  the method stated. run it; don't estimate. report the honest conditions.
- **screenshot / recording** — for UI/interactive work (the demo class). show the real thing
  doing the real thing.
- **scan/artifact** — a generated report, a diff, a signed output — the tool's own deterministic
  product, saved.

## step 3 — actually run it

execute the proof for real (use `/verify` or `/run` if the project has them). observe the
result; do not infer it from the code. **also exercise the failure case** — a proof that only
shows the happy path isn't proof the thing discriminates. a receipt is credible *because*
it reports 0 false positives, i.e. it names the failure it didn't make. capture:

- the exact command(s) and environment (hardware, versions, dataset, date — absolute).
- the real output / number.
- what was *not* tested — the honest bound.

if the run doesn't support the claim, the deliverable is that finding, plainly stated. a proof
attempt that fails is telling the truth — report it, don't tune the claim to
fit a weaker result.

## step 4 — write the receipt

a short, self-contained artifact (save to `outputs/`), structured:

- **claim** — the one falsifiable sentence.
- **result** — the number/output, with real conditions.
- **reproduce** — exact steps a skeptic follows to get it themselves.
- **bound** — what this does and does not show. (the honest-bound habit.)

this is deterministic output applied to a proof: exact, reproducible, honestly limited.

## step 5 — hand off

output the receipt and where it's saved. if it's headed public/customer-facing, note that it's
ready for `ship-it`. never publish it — that's your irreversible boundary, always.

## rules

- run the measurement; never estimate a number and present it as measured.
- always exercise the failure case, and state what wasn't tested.
- a failed proof is a valid, valuable output — report it straight, don't soften the claim.
- reproducibility over impressiveness: a smaller number a skeptic can verify beats a bigger one
  they can't.
