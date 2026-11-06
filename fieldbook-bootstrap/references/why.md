# Why Fieldbook works this way

Fieldbook grew from an analysis by its author of how people and AI systems work together: what
makes an agent's work good in practice, what that asks of the people around it, and why they so
often fail to give it. This page sets out that analysis and how the method answers it, so a reader
can see why each part is shaped as it is, and change it knowingly.

The running example is a small online shop.

## The gap: efficacy and effectiveness

- **Efficacy** is what an agent can do under good conditions: a clear task, the facts it needs, a
  reviewer who knows what good looks like.
- **Effectiveness** is what it does in your repository, on an ordinary day, with whatever it was
  told and whatever it could find.

The distance between the two is not closed by a better model alone. It is bridged by **the
co-operation of the people who work with it**: what they write down, and how well.

## What we ask of people: externalization

Externalizing is putting what you know outside your head, where someone else can use it. An agent
can only act on what was externalized; everything else it guesses. Four kinds of knowledge matter:

- **Semantic:** what our words mean. "A basket is what a shopper has chosen but not paid for; an
  order is what was paid for."
- **Procedural:** how things are done here. "Money is integer cents; time is passed in, never read
  from the clock."
- **Situational:** where this work stands now, and why. "Codes don't stack: the owner wants one
  promotion per order. The checkout piece is merged; refunds are next."
- **Tacit:** what an experienced person knows but rarely says. "This will hurt when we add a second
  currency." It surfaces only when someone asks, or when it is contradicted.

Better and more detailed externalization gives better results. Each kind has a home in Fieldbook:

    kind of knowledge                               where it lives
    ────────────────────────────────────────────    ───────────────────────────────────────────
    semantic     what our words mean           ──►  the lexicon: one entry per term
    procedural   how we do things here         ──►  the skills; AGENTS.md; the code profile
    situational  where the work stands, why    ──►  books: the brief, plans, history entries
    tacit        what we know but don't say    ──►  drawn out by "How we ask for judgment";
                                                    crystallized into ADRs and history entries

- **Semantic** knowledge is settled once, in the lexicon, so code, tests and talk use one word.
- **Procedural** knowledge is written once, as a skill or a standing rule, so nobody repeats it in
  every prompt.
- **Situational** knowledge is the book: anyone can pick up the work from it alone.
- **Tacit** knowledge cannot be asked for directly; nobody can list what they don't know they know.
  It is drawn out by questions with options side by side: seeing a concrete choice, the owner says
  "no, because…", and the "because" is the tacit part. Recorded as a decision, it becomes
  explicit for the next reader.

## The failure chain

Asking for more detail does not, by itself, get it. Detail without scaffolding fails in a chain:

    detail asked for,         cognitive               resistance
    no scaffolding     ──►    load         ──►        (skipping, deferring,
                                                       "I'll explain later")
                                                             │
                                                             ▼
    bad results        ◄──    poor, laid-back externalization
         │                    (half a brief, a word left fuzzy)
         └──► "we need more detail" ──► back to the start

- **Load:** a blank page asks for everything at once. Which parts matter? In what order? How much?
- **Resistance:** load makes people put it off, or write the minimum.
- **Poor externalization:** the brief misses the one rule that mattered; the term stays fuzzy.
- **Bad results:** the agent guesses, guesses wrong, and the reaction is to demand more detail,
  which closes the loop.

### How Fieldbook breaks it

Fieldbook keeps the detail and removes the load, at each link:

    detail + no scaffolding ──► load ──► resistance ──► poor externalization ──► bad results
              ▲                  ▲           ▲
         templates          the ladder   recommendations;
         examples                         one-line answers

- **Templates are scaffolding.** A history entry is not "write what happened"; it is a date, a
  kind, what happened, the evidence. Each heading asks one small question.
- **Examples carry the meaning.** Every rule and term comes with one concrete case; it says more
  than a paragraph of definition, and it shows the expected size of an answer.
- **The ladder limits how much at once.** A team sets up books first, and words and decisions
  later (see "The ladder" below).
- **Recommendations make answering cheap.** Questions arrive numbered, each with a recommendation,
  so the owner can reply "1 agree, 2 as you recommend". Agreeing costs a word; disagreeing is
  where the tacit knowledge comes out.

## Two frames: an apprentice, or a teachable repository

**The apprentice frame:** a person trains the agent, correcting it session by session. The
knowledge lives in a conversation and leaves with it; the next agent, or the next person, starts
again.

**Fieldbook's frame:** build **teaching affordances** into the repository itself. An affordance is
a feature whose form suggests its use: a handle invites pulling. A template's heading invites its
answer; a "Don't say" line invites the right word; a plan's Touches invites staying inside it. The
result is a **teachable repository**: it teaches every agent and every person who reads it, the
same way, every time.

The documents are the interface. Read, they **elicit a mental model** (what this is, how the parts
fit) and **a behaviour** (what to do next, and how):

    the repository's documents ──► elicit ──► a mental model    what this is; how it fits
    templates, AGENTS.md, books,               a behaviour       what to do next; how
    the lexicon, ADRs                                │
                                                     ▼
              understanding · crystallization · patience · empathy · alignment

These five effects are what Fieldbook is for, and how to tell it is working:

- **Understanding:** a reader, person or agent, knows what a thing is and why it is that way.
- **Crystallization:** loose knowledge sets into a lasting form: a term, an ADR, a history entry.
- **Patience:** people keep externalizing, because each step is small and pays back visibly.
- **Empathy:** writers write for the next reader; people and agents see each other's constraints.
- **Alignment:** everyone acts on the same words, the same decisions, the same brief.

## In a software factory: the book is the memory

In a software factory many agents work at once, around the clock, and hand work to each other. A
person looks in now and then. Here agents are often both the **writer** and the **reader** of a
book, and no session lasts as long as the work.

    session 1          session 2          session 3              the owner, on Friday
    agent A            agent B            agent A (fresh)        reads the book
       │ writes           │ reads, writes     │ reads, writes          │ judges
       ▼                  ▼                   ▼                        ▼
    ════════════════════════ the book ══════════════════════════════════════════
       brief · plans · history · what was assumed · what was verified · decisions

- **The memory between sessions is the book, not the agent.** An agent's context ends with its
  session; compaction keeps a summary only for that session. What the next session needs must be
  in the book: why, what was decided, what is next.
- **Externalization runs both ways.** A person externalizes to agents; in a factory, agents
  externalize to each other and to the person. An agent writes down what it assumed, what it
  tried, and what it actually verified, so the next agent doesn't redo or undo it, and the owner
  can trust or correct it without replaying the work.
- **Requested, attempted, confirmed.** A history entry keeps these apart. "Asked to add refunds;
  wrote the refund flow; tests for partial refunds pass, full refunds untested" lets the next
  session start in the right place.
- **The owner judges from the book.** Looking in now and then works only if the book says what
  happened while they were away, including what was decided on their behalf and why.
- **The same templates serve both readers.** Nothing extra is needed for agents: a book written so
  a person can follow it is one an agent can follow too.

Example: Agent A pauses the discount-codes work at a `wip:` commit and writes "stacking refused by
design; expiry check written, not yet tested". Agent B, a day later, starts from that line: it
doesn't rewrite the stacking rule, and it tests expiry first.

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

## The ladder

The ladder is how Fieldbook manages complexity: it never asks for everything at once. The
bootstrap sets the method up in three rungs; each is useful on its own, and a team can stop at any
of them and climb later by running the bootstrap again.

    rung 3   contracts · the code profile · parallel streams
                what code guarantees; how it is built; work side by side
       ▲
    rung 2   the lexicon · decisions (ADRs) · explorations
                shared words; lasting choices; a space to play
       ▲
    rung 1   books and their history · how we work · how we ask for judgment
                the record of work, and how it reaches the owner

The ladder answers four tensions:

- **Cognitive complexity:** each rung teaches only its own parts, so a person holds a few ideas at
  a time, not all of them.
- **Progressive disclosure, with surveys:** the bootstrap surveys the repository first, teaches
  only what the rung needs, and asks only what the survey could not settle.
- **Autonomy and guidance:** every question comes with a recommendation (guidance), and the
  person's answer is the rule (autonomy). The team decides when to climb; the skills read the rung
  reached and don't push past it.
- **Abstract and concrete:** each lesson leads with an example from a typical project, then names
  the rule. The rungs climb the same way: rung 1 is the most concrete (this item, this history);
  rung 3 the most abstract (guarantees, design heuristics).

## The freeform space: explorations as play

Scaffolding helps until it is in the way. A person mid-thought, or a power user who knows exactly
what they want to try, needs a space with no templates at all. In Fieldbook that space is
**explorations**.

An exploration is like clay in a child's hands, or a sandbox:

- **anything can be shaped:** notes, comparisons, a rough plan, a spike, a wild idea;
- **nothing there is binding:** it is never authoritative;
- **nothing depends on it:** no brief, contract or ADR links into it;
- **what proves useful moves out,** into a book, in the book's own words.

The rule "nothing depends on an exploration" is what keeps play free. If something could depend on
a draft, the draft would need structure and review, and play would stop.

## The four parts of guidance

The analysis divides what a person gives a system into four parts. Fieldbook has each:

| Part                  | In Fieldbook                               |
| --------------------- | ------------------------------------------ |
| What to capture       | the templates' headings                    |
| How to think and act  | the skills; `AGENTS.md`                    |
| Domain-specific rules | a book's Rules; the repository's own layer |
| Freeform, the escape  | explorations                               |

The first three are written as the triad. The fourth is free by design.

## The measure: effortless flow

When the method works, the next step is obvious and costs little: an agent picks up a book and
continues without asking what the work is; the owner answers in one line; a word means the same
thing in code, tests and talk; nobody "fixes" a decision they didn't know about. The work flows,
and it comes out good, on time and within budget.
