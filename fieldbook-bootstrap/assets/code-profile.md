# Code profile

The "How we write code" section of `AGENTS.md`. Offered at bootstrap and **on by default**: it is
installed unless the person declines it, whole or rule by rule. Each rule is tagged with what it
binds to:

- **universal:** holds in any language and architecture;
- **architecture:** assumes ports and adapters with one composition root;
- **domain:** strongest where models, networks or users make outcomes vary;
- **language:** reads differently by language; the bootstrap asks how, and installs the answer.

The tags and the "Adapting" notes are for the bootstrap; they are not installed. The profile names
no tool, and sets no measured floor: those are the repository's own.

An abstract rule carries a one-line example, so each reads as rule, edge and example (Fieldbook's
triad); the examples are installed with their rules, and the bootstrap may swap in one from the
repository.

The profile is rung 3: the bootstrap offers it only when the repository climbs that far.

## Opening (universal)

These are heuristics, not hard rules. They describe what good code looks like here. When following
one would make a change worse, use judgment and say why in the change.

Choose reasonable defaults and make them visible: nothing a reader or user depends on should be
assumed silently. Solve problems at their cause, deliberately rather than ad hoc; avoid workarounds,
hacks and second-best paths.

## Shape

- **Cohesive units** (universal). Group collaborating computations behind one interface (function,
  closure, class or module). Example: pricing, tax and rounding behind one `priceBasket`, not three
  calls every caller must order correctly.
- **Composable units** (universal). Design each unit to work the same wherever it's combined:
  explicit inputs and outputs, no implicit shared state, no assumptions about its neighbours.
  Example: the discount function takes the basket and returns a total; it reads no global
  "current user".
- **Separate concerns** (universal). Keep definition, validation, runtime behaviour and inspection
  apart. Example: a discount code's shape, the check that it is valid, and applying it are three
  places, not one function.
- **Split and group** (universal).
  - Functions are usually 20–50 lines, rarely past about 100.
  - Split when a function does two things; don't scatter one idea across one-line helpers.
  - One file, one responsibility.
  - With growth, nest related parts into sub-units rather than leaving a long flat list.
- **Clear boundaries** (universal). At every scale (function, class, file, folder, package), expose
  a small, stable entry point and keep internals inside. Depend on stable abstractions, never on
  another unit's internals. Example: checkout imports `payments`' entry point, never
  `payments/internal/stripe-client`.

Adapting: the function sizes are a default, shown to the person; languages with heavy ceremony may
raise them.

## Clarity

- **Readable first** (universal). Names say what things are in the domain; the code should make sense
  without its comments. Example: `basketTotal`, not `calc2`.
- **Comments explain why** (universal), not what.
- **Follow the surrounding code** (universal). Stay consistent with existing patterns unless there's
  a clear reason not to; point out why in the change.

## Behaviour

- **Minimal mutation** (universal). Keep the mutation surface as small as practical, ideally none.
  Local mutation that doesn't escape is fine. Example: applying a code returns a new basket; it
  does not change the one passed in.
- **Keep hot paths cheap** (language). Expensive checks belong in development mode. Example: the
  full invariant check of every basket runs in tests and development, not on each request.
- **Expected outcomes are values** (language): results and failures; exceptions are for programming
  errors. Example: an expired code returns the failure `code-expired`; it does not throw.
- **Parse at the boundary** (universal). Decode untrusted input once, then work with typed domain
  values. Example: the request's `"12.50"` becomes `Money(1250)` at the handler, and nothing
  inside sees a string.
- **Effects at the edges** (universal). Take time, IDs, randomness and I/O as injected inputs instead
  of reaching for globals, so code stays deterministic under test.

Adapting:

- **Hot paths:** needs a development/production distinction; name the repository's.
- **Outcomes as values:** natural with a result type. Where exceptions are idiomatic, ask: adopt a
  result type, or keep exceptions for expected failures, typed and documented. Install the answer.
- **Parse at the boundary:** without static types, "typed" means a validated domain object.

## Correctness

- **Specify before you build** (universal). For protocols and lifecycles, state the rules precisely
  (a model or explicit invariants) before or alongside the code, and test the code against them.
  Example: write the order states and their allowed moves (paid, shipped, refunded) before the
  handlers.
- **Make illegal states unrepresentable** (language). Model distinct phases as an explicit state
  machine with typed states and events. Example: a shipped order has a tracking number by type;
  an unpaid one cannot.
- **Complexity needs coverage** (universal). Complex, untested code is the riskiest code. Prefer
  simplifying a function to excusing it.
- **Don't overfit** (universal). Dead code and speculative edge cases are risk too. Handle the cases
  that can happen and that the spec names; cut everything else.
- **Promise only what you specify** (universal). Anything an interface does that it doesn't state
  will be depended on (sharing, ordering, a default coupling). Keep incidental behaviour out of
  reach; if it can't be avoided, state it. Example: if the order list is not promised sorted,
  don't return it sorted by accident; callers will rely on it.
- **Test invariants, not implementations** (universal; type tests are language). One test per rule,
  property tests where a rule is general, type tests for public types. Example: "a total is never
  negative" as one property test over random baskets, not a test of the rounding helper.
- **Prefer clean breaks** (universal). Change the design, don't shim it. If the blast radius is
  large, ask first. Example: rename `cart` to `basket` everywhere, rather than keeping an alias.

Adapting: without static types, "illegal states unrepresentable" becomes one explicit state field
with guarded transitions, and type tests drop out.

## Operability

- **Accommodate stochasticity** (domain). Mark where outcomes may vary on critical paths. Define
  acceptance criteria and bounded responses to uncertainty, governed by policy where needed.
  Example: the shipping quote service may time out; after two tries, show the flat rate.
- **Policy is first-class** (domain). Selection, permissions and resilience are explicit inputs to
  reusable mechanisms, with defaults set but not hard-coded. Example: the retry count is a
  parameter of the HTTP client with a default of two, not a constant inside it.
- **Pitch abstractions at the right height** (universal). Not so generic it says nothing, not so
  specific it closes off what users may need later. Don't build in constraints the problem doesn't
  require; leave them to the user's policy and configuration. Example: a `Discount` with a rule and
  an amount, not `TenPercentOffShoesDiscount`, nor a general rules engine.
- **Make execution inspectable** (universal).
  - Use proportionate logging, tracing, metrics and structured events at stable boundaries, through
    injected instrumentation.
  - Preserve enough identity, context and causal links to explain consequential decisions, outcomes
    and effects.
  - Keep requested behaviour, attempted work and confirmed effects distinguishable.
  - Example: the log says "refund requested", "refund sent to provider", "refund confirmed" as three
    events.

## Dependencies

- **Fewer is better** (universal).
- **Only the root composes** (architecture). Libraries and adapters depend on ports, never on another
  package's adapter by accident: the application or test at the root chooses the adapters and wires
  them in. An adapter may build on another by design, when both contracts say so. A port belongs to
  the code that needs it. Example: checkout asks for a `PaymentGateway`; `main` passes the real one,
  tests a fake.
- **Depend toward the abstract** (universal). Concrete code may depend on abstract code, never the
  reverse; that holds for tests too. Example: the `PaymentGateway` interface never imports the
  provider's client; the provider's adapter imports the interface.
- **Don't port by reflex** (architecture). Adapters in the same package may use each other directly,
  and a trivial helper needs no port: an interface with one implementation and no second use is dead
  indirection. When it is unclear whether something will be reused or swapped later, ask.
  Example: a helper that formats prices needs no `PriceFormatter` port.

Adapting: in a single application, "only the root composes" reads as "only `main` and tests choose
implementations"; it may not apply to a plugin or a script collection. Offer architecture rules
separately.

## Not in the profile

The repository's own, added outside the markers if it wants: the libraries that realise these
rules, its tools and their thresholds, its file names and layouts.
