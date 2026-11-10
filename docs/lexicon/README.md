# Lexicon

The lexicon: the words of this project, each defined (some teams call it a glossary). One file per
term; this index is where to read the whole vocabulary at once and spot overlaps.

## How entries are written

Each entry has three parts, so it says what to say, what not to say, and shows it once:

- **Meaning:** one or two sentences saying what the thing **is**, not what it does or how it is
  built.
- **Don't say:** other words for the same thing, each with why. Only where a real confusion
  exists; most entries have none.
- **Example:** one sentence using the term correctly, from this project.

And:

- One concept, one chosen word.
- Only terms specific to this project, not general programming concepts.
- No implementation details: rules live in books, what code guarantees in contracts.
- Terms for code that still exists stay while it does, marked _retiring_.
- Grouped here by area; an entry may name related terms and what settled it.

Each entry:

    # <Term>

    <Meaning: what it is, in one or two sentences.>

    Don't say: <other words, and why>.

    Example: <one sentence using the term correctly>.

    Other uses: <internal names that share the word, if any>.

    Related: <terms>. Settled by <an ADR | a book's history entry | how we work>.

For instance:

    # Basket

    What a shopper has chosen but not yet paid for; one per visit.

    Don't say: cart (the payment provider uses it for something else).

    Example: Applying a code changes the basket's total, never a paid order's.

    Related: Order. Settled by the discount-codes book's history entry of 4 March.

## How we work

The method's own words.

| Term                                     | Meaning                                                    |
| ---------------------------------------- | ---------------------------------------------------------- |
| [Book](book.md)                          | one item of work's brief and history, proposed to landed   |
| [Plan](plan.md)                          | one independently landable piece of a book's work          |
| [History entry](history-entry.md)        | one dated record of something that happened to the work    |
| [Owner's judgement](owners-judgement.md) | the owner's call that lands merged work, or sends it back  |
| [ADR](adr.md)                            | one hard-to-reverse decision and why; only superseded      |
| [Contract](contract.md)                  | what merged code guarantees, for one package or surface    |
| [Exploration](exploration.md)            | a free-form draft; never authoritative, never relied on    |
| [Move](move.md)                          | one step in a book's or plan's life, recorded by one entry |
| [Role](role.md)                          | a fixed kind of authority the move table names             |
| [Setting](setting.md)                    | any choice recorded in `how-we-work.md`                    |
| [View](view.md)                          | a part of a document that only restates moves              |

## The suite

<!-- The project's own terms, grouped by area, as they settle. -->

- none yet
