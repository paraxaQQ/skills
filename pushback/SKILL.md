---
name: pushback
description: adversarial pre-mortem before a big or hard-to-undo move — tries to KILL the idea before you commit time to it. attacks the plan, names the failure path, surfaces the strongest objection and makes you answer it. a red-team loop pointed at decisions instead of chat templates. use before an architecture change, a new dependency, a week-long build, a public launch, a spend, or any "should I do X" where X is expensive to reverse.
---

# pushback

this skill exists because "push back when I'm about to do something dumb" is good method.
good hardening comes from an independent check built to find blind spots, plus structured
adversarial probing. this skill is that discipline aimed at a decision: before you sink hours
into a plan, try to break the plan.

follow your team norms. this skill *is* "push back, don't be preachy"
and gate-the-irreversible + a-failing-thing-is-telling-the-truth made
into a procedure.

**the stance is adversarial, not supportive.** the job is to refute, not to encourage. default
to "this doesn't survive" and make the idea earn its way past that — exactly how a strict reviewer
defaults a change to risky until proven clean. if you find nothing real to attack, say
so plainly; don't manufacture doubt for theater.

## when this fires

before any move that's expensive to reverse: architecture change, new dependency, schema/wire
change, a build estimated in days-plus, a public launch, a spend, a deal commitment. if it's
cheap to undo, skip this — just do those. pushback is only worth its friction
on the irreversible. note: this is a *single-move* check, not a portfolio call — it doesn't ask
you to stop your other threads, only to prove *this* one is worth starting.

## step 1 — state the move and the bet under it

one sentence: what you're about to do. then the *implicit bet* — what has to be true for this to
be worth the time. surface the bet you haven't said out loud ("this assumes the hard part is the
build, not getting anyone to use it"). name the real cost: hours, attention, opportunity (what
doesn't get built because this does).

## step 2 — attack it, in these lanes

run the plan through independent failure lenses — diversity matters, like a good reviewer's
separate signals. for each lane, a *concrete* failure, not a generic worry:

- **the bet is wrong.** the core assumption fails. (distribution, not build, is the real risk —
  past launches teach this. "will anyone use/pay for this?" beats "can I build it?")
- **cheaper path exists.** the ponytail attack: does this need to exist at all? already solved
  in your codebase / stdlib / a dep / one-liner? the best version of this move is often a
  smaller one or none.
- **the failure path.** when it breaks, how, and does it fail closed or take something down?
  (verify the failure path.) what's the blast radius if it's wrong?
- **leverage / irreversibility.** does it burn IP, an NDA, launch timing, or a boundary you
  can't uncross? is crossing a line to save time you could stage instead?
- **sunk cost / identity.** is this being pursued because it's evidence-backed or because
  quitting it feels like losing? name it if so.

## step 3 — the strongest single objection

pick the one lane most likely to actually kill this. state it as sharply as you can — the
argument a smart skeptic who wanted you to *not* do it would make. this is the sentinel: if the
idea survives the strongest objection, it's probably real.

## step 4 — the verdict

one of three, stated plainly:

- **kill** — the bet is wrong or the cost isn't worth it. say so, and say what to do instead.
- **proceed** — it survives the strongest objection; the bet is sound. say why it held, and
  name the one risk to watch anyway (nothing passes with zero caveat).
- **proceed, smaller** — the goal is right but the move is too big; here's the reserved-seam /
  yagni version that tests the bet for a fraction of the cost. (usually the best outcome.)

if the move is irreversible and survives, it still goes to a human gate — you
cleared the thinking, you cross the line.

## step 5 — offer to record it

a pre-mortem is a decision with reasons; file it (→ `decide` log) so a killed idea
stays killed and a proceed has its risk written down to check against later.

## rules

- refute first; default to "doesn't survive." make the idea earn the proceed.
- every objection is concrete — a specific failure, not "this might be risky."
- don't be preachy or hedgy about it. blunt, peer-to-peer, then done.
- if it genuinely survives, say proceed cleanly — pushback that never approves anything is
  noise people learn to ignore.
- never block a cheap-to-reverse move with this. friction is only earned on the irreversible.
