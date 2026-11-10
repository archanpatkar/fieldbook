# fieldbook-lexicon

The skill [`fieldbook-lexicon`](../../skills/fieldbook-lexicon/SKILL.md) settles one term with the
owner and writes it into the project lexicon: its entry and its index line. Book:
[skill-contracts](../books/skill-contracts/). ADRs: none.

Shared rules: the skill's [core](../../skills/fieldbook-lexicon/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Lexicon:** the project's terms, one file per term, with an **index** of meanings grouped by
  area, in `<lexicon>/README.md`.
- **Entry:** `<lexicon>/<term-slug>.md`, built on the **triad** Meaning / Don't say / Example, plus
  _Other uses_, _Related_ and _Settled by_ where they have something to say. The bundled format is
  [`assets/entry.md`](../../skills/fieldbook-lexicon/assets/entry.md).
- **Neighbours:** existing entries whose meaning touches the word, and its uses in code,
  contracts and open books.
- **Settled:** the owner has confirmed the meaning, the word and the example.
- **Retiring:** a term whose code still exists; its entry stays, marked.
- **The rung:** the lexicon belongs to rung 2.

The skill runs four steps: find the neighbours, sharpen, write, follow through. Example: "basket"
is fuzzy; the skill finds "cart" in the payment code, proposes "what a shopper has chosen but not
yet paid for; one per visit", tries a paid order as the case just outside, and on the owner's
confirmation writes `basket.md` with "Don't say: cart" and its index line.

## Guarantees

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none. (SKILL.md, opening: "read its
  lexicon README first; only where there is none, use `assets/entry.md`".)
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - At rung 1, an open question instead of an entry (SKILL.md, The rung).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it. (SKILL.md links only
  [`references/why.md`](../../skills/fieldbook-lexicon/references/why.md) and `assets/entry.md`,
  both in its folder; its one pointer elsewhere, "rerun the bootstrap to climb", comes with what
  to do now: the open question in the book.)
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - A gap with no book to hold it is taken to the owner (SKILL.md, §2, "Done when").
- **G5 No entry at rung 1:** where `how-we-work.md` records rung 1, the skill writes no entry; it
  puts the term and its proposed meaning as an open question in the book it belongs to, and says
  the lexicon comes with rung 2. Where no rung is recorded, all rungs apply. (SKILL.md,
  "The rung".)
- **G6 Neighbours before meaning:** before proposing a meaning, the skill reads the index and lists
  the entries whose meaning touches the word and every use of it in code, contracts and open
  books, until it can say how each differs. (SKILL.md, §1 Find the neighbours.)
- **G7 The owner confirms:** the meaning is proposed, in one or two sentences with alternatives
  weighed, and confirmed by the owner, never assumed; nothing is written until the owner confirms
  the meaning, the word and the example, or the gap becomes an open question in its book.
  (SKILL.md, §2 Sharpen.)
- **G8 Code disagreements are named:** where the code and the proposed meaning disagree, the skill
  says so, naming the file, and asks which holds. (SKILL.md, §2 Sharpen.)
- **G9 One word, edge cases tried:** the skill tries scenarios, including one just inside and one
  just outside the boundary, and chooses one word; another word goes under _Don't say_, with why,
  only where a real confusion exists. (SKILL.md, §2 Sharpen.)
- **G10 Entry and index line together:** a settled term gets its entry in the README's format and
  its index line, in its area, with the meaning only; where no lexicon exists, the skill creates
  `<docs>/lexicon/README.md` complete: a title, the entry format and an index table, stamped,
  beside the entry. (SKILL.md, §3
  Write.)
- **G11 Written as it settles:** each entry is written the moment it settles, not batched at the
  end. (SKILL.md, §3 Write.)
- **G12 Changes keep their record:** a retiring term keeps its entry, marked, while code using it
  exists; a changed meaning updates the entry and its example, and why is recorded in the history
  of the book where it settled. (SKILL.md, §3 Write.)
- **G13 Follow through:** every document and identifier the change makes inaccurate is updated in
  the same change or listed for the owner. (SKILL.md, §4 Follow through.)
- **G14 ADRs are not edited:** an ADR's text is never edited for a renamed term; the entry names
  the old word under _Don't say_. (SKILL.md, §4 Follow through.)
- **G15 Every gap has a home:** an open question goes to the book of the current work; with
  none, the owner is asked; a changed meaning settled by an ADR or how we work is recorded in the
  book of the current work (SKILL.md, §2 "Done when"; §3).
- **G16 Only domain words:** the skill applies to a domain word, and to a name for a type, test,
  failure code or book only where that name uses one; a name made of general programming words
  needs no entry, as the lexicon holds only terms specific to the project. (SKILL.md,
  description: "or when a name for a type, test, failure code or book uses a domain word".)

## Failures

The skill has no error codes; it ends in one of these outcomes instead of an entry:

- **Rung 1:** no entry; the term and proposed meaning go to the book as an open question, with a
  note that the lexicon comes with rung 2 (G5). Retrying helps only after the bootstrap climbs.
- **Not settled:** the owner does not confirm the meaning, the word or the example; the gap is an
  open question in the book it belongs to, and no entry is written (G7). Retrying helps once the
  owner decides.
- **Inaccuracies left:** documents or identifiers the change makes inaccurate that are not
  updated in the same change are listed for the owner (G13).

## Not promised

- **All three shared guarantees are made;** none is absent.
- **No decision without the owner:** the skill does not settle a term on its own judgement (G7).
- **No commit:** the skill writes files; it does not commit them.
- **No climbing:** it does not raise the rung; it only says the bootstrap does.
- **Not every inaccuracy fixed:** follow-through updates or lists; a listed item may stay open.
- **No ADR edits** for a renamed term (G14), and no ADR written: _Settled by_ may name an ADR,
  but recording one is not this skill's job.
- **No fixed location** for the lexicon beyond `<docs>/lexicon/` when it creates one; otherwise
  it uses the repository's own.

## Limits

- **One term at a time:** the four steps settle one term; several terms are each written as they
  settle (G11).
- **Meaning:** one or two sentences, saying what the thing is.
- **Example:** exactly one sentence, from this project.
- **One word** per concept; _Don't say_ only where a real confusion exists.
- **One file per term,** one index line per entry.
- No performance claims; the skill runs no scripts.
