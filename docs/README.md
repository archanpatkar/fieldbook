# Fieldbook documentation

<!-- The bootstrap keeps the rows for the rungs set up, and adds the rest when the repository
     climbs: books and how we work (rung 1); the lexicon, ADRs and explorations (rung 2);
     contracts (rung 3). -->

The entry point to every document. Start with [how we work](how-we-work.md) for how work moves,
and the [lexicon](lexicon/README.md) for the shared language.

## Kinds of document

| Kind           | Where                               | What it is                                       |
| -------------- | ----------------------------------- | ------------------------------------------------ |
| How we work    | [`how-we-work.md`](how-we-work.md)  | How work moves, and what wins when docs disagree |
| Book           | [`books/`](books/README.md)         | One item of work, from proposed to landed        |
| Lexicon        | [`lexicon/`](lexicon/README.md)     | One entry per term: meaning, don't say, example  |
| Decision (ADR) | [`adr/`](adr/README.md)             | One hard-to-reverse decision and why             |
| Contract       | [`contracts/`](contracts/README.md) | What merged code guarantees                      |

How we write docs, and how we ask for judgment, are in `AGENTS.md` at the repository root.

**Drafts:** explorations, in [`explorations/`](explorations/README.md) or a book's `explorations/`;
the freeform space, never authoritative, and kept local (git-ignored).
