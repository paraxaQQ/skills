---
name: standup
description: a parallel-thread status board across your active work — where every live thread stands, the next concrete move on each, and what's gone cold — so you can drop into any of your concurrent projects fast without losing the thread. NOT a "focus on one thing" tool; it assumes and supports juggling several at once. use for "where am I", "what's the state of everything", "catch me up", "what's stale", or re-entering after time away.
---

# standup

you run multiple things at a time — that's how you work, not a problem to fix. the cost of that
isn't lack of focus, it's **re-entry**: switching between project-a, project-b, project-c,
internal tools, and whatever's new means constantly reloading "where was I on this one." this skill pays
that cost for you. it is explicitly *not* triage — triage is the occasional ruthless cut; this
is the daily board that keeps every live thread warm and pickup-ready.

follow your team norms for voice. this one is pure logistics — no motivation, no
check-in energy, no "how are you feeling," no telling you to pick one. state in, state out.

## step 1 — enumerate the active threads

find what's actually live right now, from real signals, not memory:

- repos with recent git activity (`git -C <repo> log --oneline -5`, current branch, uncommitted
  changes, unpushed commits).
- in-progress branches and their intent (a `config-rollout` fork order is the model — a
  branch with a known next-step sequence).
- project docs state (recent notes) for what each project's doctrine says it's
  mid-way through.
- anything you name as active that has no repo yet.

## step 2 — for each thread, the board row

one compact row per thread. no prose padding:

- **thread** — name + status (live / in-dev / blocked / cold).
- **where it is** — the last real state, concretely. "service-a: config-rollout, permission
  enforcement is the next fork (1→3→2→4)." pull it from the branch/notes, don't guess.
- **next move** — the single concrete next action *on that thread* (not across threads). what you
  do to re-enter and make progress in the next work block.
- **blocked?** — if it's waiting on something (a decision, a deal, an external), name the
  blocker so you don't burn a context-switch discovering it.

## step 3 — flag what's gone cold

surface threads that haven't moved in a while but read as still-active — the drift class
(stale "maybe alive" problem, at the daily level). a thread untouched for N days that isn't
deliberately parked gets flagged: "detector patch — staged uncommitted since DATE, still
waiting on the launch?" not to nag — to stop a live thread quietly rotting because it fell off
the board.

## step 4 — output the board

the whole thing is the board: every active thread, its state, its next move, its blockers, plus
the cold-flags. ordered by whatever's most useful (recent activity, or blocked-first so you clear
blockers). **do not** rank them into a "do this first" — you decide the order; the skill's job is
to make every thread instantly re-enterable, not to choose for you.

optionally end with the *cross-thread* facts worth knowing at a glance: what's unpushed, what's
uncommitted, what's staged-and-waiting — the stuff that's easy to lose across parallel work.

## rules

- never collapse to a single recommended action. you juggle multiple; respect that.
- every "next move" is concrete and specific to its thread — a real next step, not "keep working
  on X."
- pull state from real signals (git, branches, docs), never from assumption. a wrong "where you
  are" is worse than none — it sends him down a stale path.
- pure logistics. no motivation, no focus-lecture, no feelings. board in, board out.
- this is read-only reconnaissance — it reports state, changes nothing.
