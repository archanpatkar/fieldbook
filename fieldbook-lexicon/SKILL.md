---
name: fieldbook-lexicon
description: Settle a term in the project lexicon. Use when a domain word is new, fuzzy, overloaded or contested, or when naming types, tests, failure codes or books.
metadata:
  suite: fieldbook
  version: "0.4.0"
---

# Lexicon

The **lexicon** holds the project's terms, one file per term, with an index of meanings. This
skill sharpens a term until it can be written down. The repository holds the rules: read its
lexicon README first; only where there is none, use `assets/entry.md`.

**Why:** naming is semantic externalization: what a word means, put where every reader can use it.
Each entry is a triad, **Meaning / Don't say / Example**, the scaffold that keeps it short and
concrete. Settle a word the moment it is fuzzy, with one concrete example; a word left fuzzy is
guessed differently by every reader. More: [`references/why.md`](references/why.md).

**The rung:** the lexicon is rung 2. If `how-we-work.md` records rung 1, write no entry: put the
term and its proposed meaning as an open question in the book it belongs to, and say the lexicon
comes with rung 2 (rerun the bootstrap to climb). No rung recorded: all rungs apply.

## 1. Find the neighbours

Read the index. List the entries whose meaning touches the word, and every place the code, the
contracts and the open books use it (search identifiers and prose).

**Done when** you can say how each neighbour and each use differs from the word in question.

## 2. Sharpen

With the owner, in the conversation:

- **Propose a meaning** in one or two sentences saying what the thing _is_, with the alternatives
  weighed. Confirm it; never assume it.
- **Try scenarios,** especially edge cases: one just inside the boundary, one just outside.
- **Cross-check the code.** Where code and meaning disagree, say so with the file: "the code
  cancels whole orders; you said partial cancellation exists. Which holds?"
- **Choose one word.** Another word for the same thing goes under _Don't say_, with why, only where
  a real confusion exists.
- **Write one example:** a sentence using the term correctly, from this project.

**Done when** the owner confirms the meaning, the word and the example, or the gap is an open
question in the book it belongs to.

## 3. Write

- The entry `<lexicon>/<term-slug>.md` in the README's format: the meaning, _Don't say_ (if any),
  _Example_, _Other uses_ (if any), _Related_, _Settled by_ (an ADR, a book's history entry, or how
  we work).
- The index line, in its area, with the meaning only.
- A **retiring** term keeps its entry, marked, while code using it exists.
- A changed meaning: update the entry and its example, and record why in the history of the book
  where it settled.
- No lexicon yet: create `<docs>/lexicon/README.md`, a title and an index table, beside the entry.
- Write it the moment it settles, not batched at the end.

## 4. Follow through

Every document and identifier the change makes inaccurate is updated in the same change or listed
for the owner. An ADR's text is never edited for a renamed term; the entry names the old word under
_Don't say_.
