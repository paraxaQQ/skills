---
name: llm-council
description: run a bounded five-advisor council for consequential decisions with real tradeoffs. use only when the user explicitly asks for "llm council", "run the council", "council this", or "war room this". do not trigger from generic questions such as "should i", "which option", or "i'm torn".
---

# LLM Council

Run only after explicit invocation for a meaningful decision with stakes and real tradeoffs.

## Trigger Phrases
- `/llm-council`
- "council this"
- "run the council"
- "i need council"
- "war room this"
Do not infer invocation from ordinary decision language. For factual lookups, trivial choices,
or low-stakes prompts, answer normally.

## Required Process
1. Frame the question from the user's context plus a bounded scan of applicable project instructions, referenced files, and any explicitly named prior council transcript.
2. Run 5 advisors: Contrarian, First Principles Thinker, Expansionist, Outsider, Executor. Use available concurrency in batches; never claim all five ran in parallel when the client cannot do that.
3. Keep each advisor response 150 to 300 words.
4. Anonymize advisor outputs to A-E.
5. Have one independent chairman compare the anonymized outputs for the strongest response, biggest blind spot, and what all missed. Do not launch five additional peer-review calls unless the user explicitly asks for the full ten-pass format.
6. Chairman synthesizes with exact headings:
   - Where the Council Agrees
   - Where the Council Clashes
   - Blind Spots the Council Caught
   - The Recommendation
   - The One Thing to Do First
7. Return the council inline by default. Create HTML or transcript artifacts only when the user asks for files.
8. Start or open a localhost preview only when the user explicitly asks to preview an HTML report. Stop the server after verification unless the user asks to keep it running.

## Non-Negotiables
- Explicit user invocation
- Five distinct advisor lenses, batched to available concurrency
- Anonymous peer review
- Clear recommendation (not "it depends")
- No artifacts, browser launch, or persistent server unless requested
