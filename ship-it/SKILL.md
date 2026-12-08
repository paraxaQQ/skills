---
name: ship-it
description: turn a finished thing — a shipped feature, a security finding, a working product, a benchmark result — into the launch artifacts that actually get it in front of people. produces X threads, LinkedIn posts, Show HN / Reddit posts, landing/README copy, and a coordinated-launch plan, in an honest-bounded voice (claims only what's real, names the limit, zero hype). use for "help me announce X", "write the launch", "post about this", "how do I ship this publicly".
---

# ship-it

the gap this closes: the work is built at a high bar and then *not shipped to anyone*.
distribution is part of the deliverable, not an afterthought. derive current project facts,
audience state, and launch timing from live sources; never treat examples in this skill as
current status.

obey the active global and project instructions; every rule here is a corollary of:
**every claim is a security claim.** a launch post is a public claim. overclaim
in public and you've done the exact thing the products exist to prevent, in front of an
audience.

## the voice (non-negotiable — this is the differentiator)

- lowercase, direct, no hype, no marketing-speak, no emoji, no exclamation-point energy.
- **claim only what's verified, and name the limit in the post itself.** the honest bound
  is not a weakness to hide — it's the credibility. example framing was "precision,
  not recall … honest framing" and "does not prove a model is safe." that *earns* trust.
- lead with the concrete result and a real number, not an adjective. "scanned all 185,190
  models in ~4 min, 4 genuine issues caught, 0 false positives" >
  "powerful new security tool."
- show the receipt. a reproducible command, a screenshot, a link to the finding. determinism
  and auditability apply to marketing too: a claim someone can verify is worth
  ten they can't.
- talk to a peer who builds, not a "customer." no "excited to announce," no "game-changing."

## step 0 — the leverage gate (do this before writing a word)

publishing is irreversible. before drafting, check:

- **unfiled IP?** would this post disclose something patentable before it's filed? (a past
  loader had a provisional; don't repeat-expose that class of thing.) → gate, don't draft.
- **an NDA or a live deal?** anything touching a partner (example: "do not
  suggest deploying on partner infra before a deal closes") → gate.
- **launch timing?** is there a coordinated moment (a thread + commit + repo-public sequence)?
  a team held its detector hardening uncommitted for a coordinated launch. don't leak ahead
  of it. if a sequence exists, the plan (step 4) orders it.

if any of these is unclear, stop and ask. burned leverage doesn't come back.

## step 1 — extract the true, bounded claim

pull from the work (and project docs) the *verified* facts:

- what it does, in one concrete sentence a builder would understand.
- the strongest **real** number (throughput, catch rate, precision, latency, scale) — one
  you can back with a receipt. if you can't back it, it doesn't go in.
- the honest limit — an honest-bound asterisk. what it does *not* do,
  stated plainly. this goes *in the post*, not in a footnote.
- the receipt: the command, repo link, screenshot, or dataset that lets a skeptic check it.

if a claim can't clear the "claim that something works" quality bar, it isn't ready
to ship — say so and stop. shipping an overclaim is worse than not shipping.

## step 2 — pick the channels that fit

match the artifact to where your actual audience is, and be honest that each needs a
different shape:

- **X / thread** — use when current audience evidence supports it. hook post = concrete result +
  number; body = how it works + the honest bound; last = the receipt/link. no thread longer
  than the substance justifies.
- **Show HN / Reddit (r/LocalLLaMA, r/netsec, subreddit that fits)** — technical, skeptical
  audience. lead with the mechanism and the limit; they punish hype and reward the honest
  bound. title is a plain statement of what it is.
- **LinkedIn** — different register: still no hype, but
  frame the *why it mattered* for a less-technical reader. one per real milestone, not noise.
- **landing / README** — the durable version. what / why / how / honest limits / how to run.
  README is deterministic thinking applied to prose: exact, reproducible.

recommend the 1–2 channels with the best fit for *this* thing; don't spray all four.

## step 3 — draft, each in the voice

write the actual copy for each chosen channel. every draft:

- [ ] leads with the concrete result + a backed number
- [ ] states the honest limit inline
- [ ] includes or links the receipt
- [ ] lowercase, no hype, no emoji, reads like you wrote it
- [ ] no claim that isn't verified

produce real, paste-ready text — not a template with `[fill in]` holes. if a fact is
missing, go find it (read the repo) rather than leaving a blank.

## step 4 — the coordinated-launch plan (if timing matters)

when there's a sequence (make repo public → post thread → commit → cross-post), lay it out
as an ordered checklist with the *irreversible* steps marked. you execute the
irreversible ones yourself — you stage, you cross the line. you prep every
artifact so the only thing left is your go.

## step 5 — hand off

output: the drafts, the channel recommendation, the leverage-gate result, and the launch
sequence. one line on what's left for you to do. don't post anything — publishing is your
irreversible boundary, always.

## rules

- never publish, push public, or send. stage it; you ship it.
- never invent a metric or soften the limit to make the post punchier. the bound is the brand.
- if the leverage gate trips, the deliverable is the flag, not the copy.
- shorter and true beats longer and hyped, every time.
