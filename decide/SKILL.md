---
name: decide
description: capture a decision — the call, reasons, rejected alternatives, trade, and reserved seams — in a consistent shape, then file it where you keep decisions. use only when the user explicitly asks to "log this decision", "record why we chose X", "write this up", or otherwise authorizes filing. never invoke automatically merely because a non-obvious decision occurred.
---

# decide

decision logs work best as decision-with-reasons notes — `cache-policy`
("local-first, opt-in … keys stay local"), `topology-note` ("federation is
a v2 addition, not a rewrite"), `reserved-seams`. those are the most
valuable notes, because a decision without its *why* gets re-litigated every few weeks.
this skill makes capturing one a 30-second habit instead of a someday-I'll-write-it-up. it's the
sink for the outputs of `pushback` and `triage` — where a verdict becomes a durable record.

obey the active global and project instructions — filing means
no invented facts, absolute dates, single-owner rule.

## step 1 — capture the decision

pull these out (from the conversation, or ask one sharp question if a piece is missing):

- **the call** — what was decided, in one plain sentence.
- **the why** — the reasons that actually drove it. this is the load-bearing part; a decision
  note with no why is worthless. the reasons are the thing future-you needs.
- **the alternatives rejected** — what else was on the table and why it lost. (`cache-policy`
  records "keys hosted externally is not a thing we'd ever do" — the rejected option *is* content.)
- **the honest limit / trade** — what this costs, the asterisk. (`topology-note`: "a
  self-hosted island's reachability is the host's connection.") every real decision has one.
- **the reserved seam, if any** — what this leaves open for later without a rewrite
  (`reserved-seams` thinking). what future move stays cheap because of how this was decided.
- **date** — absolute (YYYY-MM-DD), always.

## step 2 — write it in the house style

one short note, the shape your existing decision notes use: title = the decision, first line
states the call, then why / rejected-alternatives / trade / seam, linked
to related projects. tight — 30–150 words. reads standalone.

route it to the right place: project-specific decision → that project's
docs/; cross-cutting doctrine → shared docs.

## step 3 — respect the single-owner rule

if this decision *changes* an existing one, don't fork a second note — update the owner note and
record the supersession with dates ("decided X on 2026-06; superseded 2026-07-07 by Y because
Z"). a decision log is only trustworthy if the current call is unambiguous.

## step 4 — file it

save the note where you keep decisions and commit it. confirm where
it landed and the note name.

## rules

- explicit invocation or explicit filing approval is mandatory; never turn an ordinary decision into a write on your own.
- the *why* and the *rejected alternatives* are mandatory — a note without them isn't a decision
  record, it's a fact, and belongs elsewhere.
- never invent a reason that wasn't actually the reason. if the real driver was "gut feel" or
  "no time to do it right," record that honestly — a false rationale poisons the log.
- absolute dates; single-owner on supersession.
- keep it small. a decision note is a pointer to a call, not an essay defending it.
