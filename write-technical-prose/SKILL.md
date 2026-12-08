---
name: write-technical-prose
description: >-
  Write, rewrite, or audit technical documentation where clarity and execution
  accuracy matter. Use for procedures, runbooks, error messages, incident
  reports, release notes, API documentation, and README setup instructions.
  Also use when the user explicitly asks to de-slop technical prose, prepare
  documentation for translation or non-native readers, or apply Simplified
  Technical English. Do not use for ordinary chat, marketing, brand writing,
  blog posts, code, or general copyediting.
---

# Write technical prose

Make technical text difficult to misread without making it robotic.

## Workflow

1. Identify the audience, purpose, and required action.
2. Classify each section as procedural or descriptive.
3. Preserve all facts, uncertainty, requirements, and technical names.
4. Use normal mode unless the user explicitly requests STE.
5. Rewrite or audit the text.
6. Run the validation pass before delivery.

## Normal mode

- Put the actor, action, object, and result in a clear order.
- Use one term for one concept. Keep distinct terms when their meanings differ.
- Prefer concrete verbs over abstract noun phrases.
- Remove filler, repetition, hype, and decorative transitions.
- Keep legitimate uncertainty. Do not manufacture certainty.
- Preserve the difference between `must`, `should`, `can`, and `might`.
- Preserve useful technical vocabulary.
- Do not ban contractions, gerunds, passive voice, or compound sentences automatically.
- Split a sentence when it contains separate facts or actions that can be misread.
- Keep evidence, limits, and provenance next to the claims they bound.

### Procedures

- Write executable actions in the imperative.
- Put one independent action in each numbered step.
- Put a required condition before the action when execution order matters.
- Put a warning before the action that creates the risk.
- State the expected result when the reader must verify the action.

### Descriptions

- Keep one main topic in each paragraph.
- Name the responsible actor when it is known and useful.
- State causes and effects directly.
- Replace qualitative claims with measurements when the source provides them.

## Trust boundaries

Never change these items inside supplied text:

- code blocks or inline code
- identifiers, commands, flags, paths, and configuration keys
- quoted errors or log lines
- product and API names
- numbers, dates, measurements, hashes, or causal claims

Do not add a fact that the source does not contain. Do not collapse two terms
only because they look similar. If the source is ambiguous, report the ambiguity
instead of silently resolving it.

## Document patterns

Read `references/document-patterns.md` only for error messages, runbooks,
incident reports, security findings, or breaking release notes.

## Strict STE mode

Use strict mode only when the user explicitly names STE, Simplified Technical
English, ASD-STE100, or formal compliance. Read `references/strict-ste.md`
completely before writing or auditing.

State that the result is an unofficial aid. Full vocabulary compliance requires
the official ASD-STE100 dictionary.

## Validation

Before delivery, make sure that:

- all source facts remain intact
- recurring concepts use consistent names
- procedural steps are independently executable
- each condition appears before the action it controls when order matters
- warnings identify both the risky action and its consequence
- filler and unsupported claims are absent
- technical names remain exact

For file-backed Markdown or plain text, run the checker from this skill directory:

`python <skill-directory>/scripts/check_prose.py <path>`

Pass `-` as the path to check text from standard input, including a committed
Git blob, without creating or changing a working-tree file.

Treat script findings as review signals. Inspect each finding in context. Do not
rewrite text only to make the checker pass.

## Delivery

For a rewrite, return the rewritten text without commentary unless requested.

For an audit, report the original text, the concrete problem, and a proposed
rewrite. Separate correctness problems from optional style improvements.
