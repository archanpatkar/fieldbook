# Why entries have three parts

An excerpt from Fieldbook's "Why Fieldbook works this way", kept with this skill so it stands
alone. Sections below are copied word for word from that page; change them together.

Naming is **semantic externalization**: putting what our words mean outside our heads, where every
person and agent can use it. Asked for without scaffolding, it fails: the meaning stays fuzzy, and
each reader guesses. The entry's three parts are the scaffold.

## The triad: do, don't, example

Every rule and every term in Fieldbook has one shape, a **behavioural specification** in three
parts. It is outcome-oriented: it says what good looks like, not how to think your way there.

    ┌──────────────── a rule or a term ─────────────────┐
    │  Do        what to say or do                      │   the centre
    │  Don't     the near miss that causes confusion    │   the edge
    │  Example   one concrete case, done right          │   the anchor
    └───────────────────────────────────────────────────┘

- **Do alone is abstract.** Readers fill the gaps differently, and each is sure they read it right.
- **Don't marks the edge,** where a real confusion lives. It is written only where one exists; a
  list of every wrong word is noise.
- **The example anchors it.** It shows the rule applied once, so the abstract has something
  concrete to stand on.

A lexicon entry is the triad in its plainest form:

    # Basket

    What a shopper has chosen but not yet paid for; one per visit.

    Don't say: cart (the payment provider uses it for something else).

    Example: Applying a code changes the basket's total, never a paid order's.

The same shape runs through the rest. A heuristic in "How we write code" states the rule, often
with its "never" built in ("depend on stable abstractions, never on another unit's internals"),
and an abstract one gets a one-line example. A history entry's "what happened" is the example a
later rule was drawn from.
