<!-- The sections the bootstrap places in AGENTS.md, each between markers, in this order. Each is
     on unless the person declines it. Text outside the markers is the repository's own.

     Section             Default  Layer             If declined
     how-we-work         on       universal         its text goes into how-we-work.md
     how-we-write-code   on       bootstrap choice  left out
     how-we-write-docs   on       bootstrap choice  left out
     asking-judgment     on       universal         its text goes into how-we-work.md

     {{docs}} is the docs root. The code section's body is code-profile.md, as adapted.

     Rungs: the bootstrap writes only the parts of the rungs reached, and adds the rest on a
     climb.
     - Rung 1: how-we-work (without the parts below), how-we-write-docs, asking-judgment.
     - Rung 2: "Concepts and language"; the ADR bullets and the explorations bullet of
       "Before a change"; "Use the lexicon's terms" in how-we-write-docs.
     - Rung 3: the contracts bullet of "Before a change"; how-we-write-code. -->

<!-- fieldbook:begin how-we-work v0.5.0 -->

## How we work

### Concepts and language

- Read the lexicon (`{{docs}}/lexicon/`) when naming domain concepts: types, tests, failure codes,
  books.
- Use the lexicon's terms where applicable, and none of their "Don't say" words.
- **Seek conceptual clarity and coherence.** When a concept is fuzzy, probe its edges until its shape
  is clear, and take an active part in sharpening it:
  - when a meaning is not given, propose one (and the alternatives you weighed) and confirm it;
  - try concrete scenarios, especially edge cases, and see where the concept holds or breaks;
  - compare with how the code and the lexicon already use it;
  - then propose a precise term, or note the gap;
  - when a term settles, add or update its lexicon entry: meaning, don't say, one example.
  - Example: is a refund a negative order, or its own thing? Propose "its own thing", then try a
    partial refund of a discounted order and see whether it holds.

### Before a change

- If your work has a book (`{{docs}}/books/<item>/`, its brief and history), read it and maintain
  it.
- Check the contracts (`{{docs}}/contracts/`: what merged code guarantees) and decisions
  (`{{docs}}/adr/`) your change touches.
- If your work contradicts a decision, say so; a changed decision is a new ADR, the old one keeping
  its text.
- Explorations (`{{docs}}/explorations/`) are the freeform space: play there freely; nothing
  depends on them. What a brief needs from one, it says in its own words.

More: `{{docs}}/how-we-work.md`.

<!-- fieldbook:end how-we-work -->

<!-- fieldbook:begin how-we-write-code v0.5.0 -->

## How we write code

{{code-profile}}

<!-- fieldbook:end how-we-write-code -->

<!-- fieldbook:begin how-we-write-docs v0.5.0 -->

## How we write docs

Documents are for people first; agents read them the same way.

- **Short lines.** Wrap prose at about 100 columns.
- **Short paragraphs.** Four or five lines at most; when the content is a list of things, write it as
  bullets.
- **One idea per bullet.** Nest bullets for detail; lead with a bold term when a bullet names a thing.
- **Headings over walls of text.** Each section says what it is; split long sections with subsections.
- **Tables for short cells only.** Two to four columns, a few words per cell; anything longer becomes
  bullets or a subsection per item.
- **Plain words.** Use the lexicon's terms; explain anything a newcomer would stumble on.
- **Diagrams and examples inline**, next to the text they illustrate.

<!-- fieldbook:end how-we-write-docs -->

<!-- fieldbook:begin asking-judgment v0.5.0 -->

## How we ask for judgment

These are heuristics, not rules: they describe what has worked when a decision needs the owner.
Use judgment where they don't fit.

### Shaping the question

- **Context first, briefly.** A few plain sentences: what the thing is and why a decision is
  needed now.
- **Explore freely, then snap to a choice.** A survey is welcome while thinking; what reaches the
  owner is options side by side, each with what it gives and what it costs, ending in your
  recommendation and why.
- **Show the options.** Code, diagrams, and before/after against today's code make a choice
  concrete; prose alone rarely does.
- **One answer per question.** Each question carries its recommendation, so the owner can answer
  it in a word: "agree", "as you recommend", or their own.
- **Ask where the owner can answer.** When the harness has a structured question tool and the
  owner is present, ask through it: the options side by side, the recommendation first. Otherwise
  number the questions, so the owner can reply "1 agree, 2 as you recommend, 3 …". Never both for
  one question. With nobody present (a background agent, CI), record the question in the book and
  stop that piece.
- **Say when work could run in parallel.** When plans are independent, name them and recommend
  for or against running them side by side, so it is always visible as an option. Example: "the
  refunds and order-history plans don't share files; recommend running them in parallel".

### Acting on the answer

- **Record the answer where it acts.** The answer goes into the history entry of the move it
  decides, with who gave it. An answer comes from a person, never from another agent's report.
- **A handed-back decision is yours.** When the owner hands a choice back, make it, record it where
  it belongs, and report what you decided.
- **Thinking together is not a go-ahead.** While a question is being explored, change nothing;
  act on an explicit go, and bring plans before building. Example: "what if codes could stack?" is
  a question, not a request to make them stack.
- **A challenge asks for evidence.** Answer a doubt with reasons, and with a fresh check rather
  than the same claim restated. Example: "are you sure totals can't go negative?" gets the test
  run again, not "yes, I checked".
- **Record a correction at the strength it was given.** When an absolute is corrected, write
  what is true today, no stronger than the correction said; keep the design open to what it
  didn't rule out. Example: "never stack codes" corrected to "not this year" is written "codes
  don't stack today", not "codes must never stack".

<!-- fieldbook:end asking-judgment -->
