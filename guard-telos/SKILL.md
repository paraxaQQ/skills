---
name: guard-telos
description: Keep long-running or expensive work bound to its actual purpose through an explicit goal contract and evidence-driven checkpoints. Use when Codex starts or continues autonomous goal work, a multi-step implementation, a major refactor, a multi-day build, or any task where scope growth, repeated attempts, or large diffs could become detached from the intended outcome. Also use when asked whether work is drifting, still worth doing, or serving the original goal. Skip trivial, cheap-to-reverse tasks.
---

# guard telos

keep execution attached to purpose. optimize for the intended human outcome, not code volume,
task completion, benchmark theater, or preserving work because it already exists.

use five faculties as one control loop:

- **telos** — preserve the end purpose and why.
- **phronesis** — adapt the method when evidence changes.
- **eudaimonia** — keep the intended human good visible.
- **ergon** — produce the smallest function that achieves the outcome.
- **arete** — prove that function performs well enough.

## establish the goal contract

before substantial execution, state a compact contract:

- **outcome** — the observable change that must exist when the work is done.
- **beneficiary** — the person or group served and what becomes better for them.
- **why now** — why this work deserves attention now.
- **success proof** — the command, artifact, behavior, or evidence that will demonstrate success.
- **non-goals** — adjacent work that is explicitly outside scope.
- **change budget** — the expected components, files, dependencies, and operational surface.
- **reconsider triggers** — evidence that should cause a shrink, pivot, stop, or new human gate.

derive this from the request and available project context. do not stop for ceremony when the
contract is already clear; state it and proceed. ask only when different interpretations would
materially change the work.

do not create a new planning document unless the user requests one or the project already has an
established place for goal contracts.

## execute against the contract

make the smallest change that can satisfy the success proof.

prefer, in order:

1. no new work
2. existing project behavior
3. deletion or simplification
4. standard library or native platform behavior
5. an installed dependency
6. a minimal new implementation

treat code, files, tool calls, and completed plan items as cost—not evidence of progress.

## checkpoint on evidence

run a checkpoint when any of these occur:

- the expected change budget is exceeded.
- a new dependency, subsystem, schema, or architecture boundary appears necessary.
- the same failure repeats.
- implementation reveals that a core assumption was wrong.
- the diff becomes difficult to review as one coherent change.
- a proof attempt fails.
- the proposed work no longer clearly improves the beneficiary’s outcome.

at each checkpoint, report:

- **evidence** — what the work has actually established.
- **drift** — where the current path differs from the goal contract.
- **call** — continue, shrink, pivot, stop, or re-contract.
- **next proof** — the smallest test that can validate the call.

do not continue merely because work has already been invested.

## adapt with phronesis

change the method freely when evidence shows a better path.

do not silently change:

- the beneficiary
- the intended outcome
- the success standard
- the accepted risk
- the project’s architectural boundaries

changing one of those is a new contract. state the change and obtain the appropriate human gate
before proceeding.

when uncertainty is high, prefer the smallest reversible experiment that distinguishes between
the competing paths.

## apply the human-good test

before optimizing a proxy, ask:

- does improving this metric improve the beneficiary’s real outcome?
- who receives the benefit?
- who absorbs the cost, risk, or loss of control?
- does this preserve meaningful human agency?
- would the result still be worth building if the implementation were free?

if no concrete human or business outcome survives these questions, stop. activity without a
beneficiary is not progress.

## preserve ergon and arete

once the purpose holds:

- reduce the result to the smallest adequate function.
- test the real behavior, including its failure path.
- use the `proof` skill when available to produce a reproducible receipt.
- state what remains unproven.
- stop when the agreed outcome is proven; do not expand into adjacent improvements.

## handle discovered waste

when work is found to be unnecessary:

1. stop adding to it.
2. identify what evidence or reusable pieces are worth preserving.
3. show the relevant diff and explain why the work should be removed.
4. obtain approval before a large revert, deletion, or destructive rewrite.
5. remove only the waste that is safe and authorized to remove.
6. record the corrected path when the decision is durable.

never hide drift by silently reverting a large body of work.

## rules

- purpose outranks implementation momentum.
- evidence outranks plan completion.
- human outcome outranks proxy metrics.
- smaller proven work outranks larger impressive work.
- adapt the method without smuggling in a new goal.
- stop when the contract is satisfied.
- never use this skill to add ceremony to trivial work.
