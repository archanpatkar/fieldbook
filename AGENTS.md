<!-- fieldbook:begin how-we-work v0.5.1 sha:41420df6b973 -->

## How we work

### Concepts and language

- Read the lexicon (`docs/lexicon/`) when naming domain concepts: types, tests, failure codes,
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

- If your work has a book (`docs/books/<item>/`, its brief and history), read it and maintain
  it.
- Check the contracts (`docs/contracts/`: what merged code guarantees) and decisions
  (`docs/adr/`) your change touches.
- If your work contradicts a decision, say so; a changed decision is a new ADR, the old one keeping
  its text.
- Explorations (`docs/explorations/`) are the freeform space: play there freely; nothing
  depends on them. What a brief needs from one, it says in its own words.

More: `docs/how-we-work.md`.

<!-- fieldbook:end how-we-work -->

<!-- fieldbook:begin how-we-write-code v0.5.1 sha:04d5ca59df9f -->

## How we write code

Applies to `scripts/` and `skills/*/scripts/`: Python, standard library only.

### Opening

These are heuristics, not hard rules. They describe what good code looks like here. When following
one would make a change worse, use judgment and say why in the change.

Choose reasonable defaults and make them visible: nothing a reader or user depends on should be
assumed silently. Solve problems at their cause, deliberately rather than ad hoc; avoid workarounds,
hacks and second-best paths.

### Shape

- **Cohesive units**. Group collaborating computations behind one interface (function,
  closure, class or module). Example: pricing, tax and rounding behind one `priceBasket`, not three
  calls every caller must order correctly.
- **Composable units**. Design each unit to work the same wherever it's combined:
  explicit inputs and outputs, no implicit shared state, no assumptions about its neighbours.
  Example: the discount function takes the basket and returns a total; it reads no global
  "current user".
- **Separate concerns**. Keep definition, validation, runtime behaviour and inspection
  apart. Example: a discount code's shape, the check that it is valid, and applying it are three
  places, not one function.
- **Split and group**.
  - Functions are usually 20–50 lines, rarely past about 100.
  - Split when a function does two things; don't scatter one idea across one-line helpers.
  - One file, one responsibility.
  - With growth, nest related parts into sub-units rather than leaving a long flat list.
- **Clear boundaries**. At every scale (function, class, file, folder, package), expose
  a small, stable entry point and keep internals inside. Depend on stable abstractions, never on
  another unit's internals. Example: checkout imports `payments`' entry point, never
  `payments/internal/stripe-client`.

### Clarity

- **Readable first**. Names say what things are in the domain; the code should make sense
  without its comments. Example: `basketTotal`, not `calc2`.
- **Comments explain why**, not what.
- **Follow the surrounding code**. Stay consistent with existing patterns unless there's
  a clear reason not to; point out why in the change.

### Behaviour

- **Minimal mutation**. Keep the mutation surface as small as practical, ideally none.
  Local mutation that doesn't escape is fine. Example: applying a code returns a new basket; it
  does not change the one passed in.
- **Expected outcomes are values:** findings yielded, states returned, exit 1 with one line per
  finding; exceptions are for programming errors. Example: a broken link is a finding the gate
  prints; it does not raise.
- **Parse at the boundary**. Decode untrusted input once, then work with typed domain
  values. Example: the request's `"12.50"` becomes `Money(1250)` at the handler, and nothing
  inside sees a string.
- **Effects at the edges**. Take time, IDs, randomness and I/O as injected inputs instead
  of reaching for globals, so code stays deterministic under test.

### Correctness

- **Specify before you build**. For protocols and lifecycles, state the rules precisely
  (a model or explicit invariants) before or alongside the code, and test the code against them.
  Example: write the order states and their allowed moves (paid, shipped, refunded) before the
  handlers.
- **Make illegal states unrepresentable:** one explicit state field with guarded transitions.
  Example: a file's stamp state is one of `unstamped`, `unedited` or `edited`, and nothing else.
- **Complexity needs coverage**. Complex, untested code is the riskiest code. Prefer
  simplifying a function to excusing it.
- **Don't overfit**. Dead code and speculative edge cases are risk too. Handle the cases
  that can happen and that the spec names; cut everything else.
- **Promise only what you specify**. Anything an interface does that it doesn't state
  will be depended on (sharing, ordering, a default coupling). Keep incidental behaviour out of
  reach; if it can't be avoided, state it. Example: if the order list is not promised sorted,
  don't return it sorted by accident; callers will rely on it.
- **Test invariants, not implementations**. One test per rule,
  property tests where a rule is general. Example: "a total is never
  negative" as one property test over random baskets, not a test of the rounding helper.
- **Prefer clean breaks**. Change the design, don't shim it. If the blast radius is
  large, ask first. Example: rename `cart` to `basket` everywhere, rather than keeping an alias.

### Operability

- **Accommodate stochasticity**. Mark where outcomes may vary on critical paths. Define
  acceptance criteria and bounded responses to uncertainty, governed by policy where needed.
  Example: the shipping quote service may time out; after two tries, show the flat rate.
- **Policy is first-class**. Selection, permissions and resilience are explicit inputs to
  reusable mechanisms, with defaults set but not hard-coded. Example: the retry count is a
  parameter of the HTTP client with a default of two, not a constant inside it.
- **Pitch abstractions at the right height**. Not so generic it says nothing, not so
  specific it closes off what users may need later. Don't build in constraints the problem doesn't
  require; leave them to the user's policy and configuration. Example: a `Discount` with a rule and
  an amount, not `TenPercentOffShoesDiscount`, nor a general rules engine.
- **Make execution inspectable**.
  - Use proportionate logging, tracing, metrics and structured events at stable boundaries, through
    injected instrumentation.
  - Preserve enough identity, context and causal links to explain consequential decisions, outcomes
    and effects.
  - Keep requested behaviour, attempted work and confirmed effects distinguishable.
  - Example: the log says "refund requested", "refund sent to provider", "refund confirmed" as three
    events.

### Dependencies

- **Fewer is better**.
- **Depend toward the abstract**. Concrete code may depend on abstract code, never the
  reverse; that holds for tests too. Example: the `PaymentGateway` interface never imports the
  provider's client; the provider's adapter imports the interface.
- **Don't port by reflex**. Adapters in the same package may use each other directly,
  and a trivial helper needs no port: an interface with one implementation and no second use is dead
  indirection. When it is unclear whether something will be reused or swapped later, ask.
  Example: a helper that formats prices needs no `PriceFormatter` port.

<!-- fieldbook:end how-we-write-code -->

<!-- fieldbook:begin how-we-write-docs v0.5.1 sha:e539e08bc1cd -->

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

<!-- fieldbook:begin asking-judgment v0.5.1 sha:6d8d66cdb9a4 -->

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
