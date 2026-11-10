# Teaching the method

What the bootstrap says, rung by rung. Each rung has its own lessons and questions; a team can stop
after any rung and climb later. Keep each lesson to a few sentences: the example first, then the
rule. Adapt the example to what the survey found, if the repository suggests a better one. The
running example is a small online shop. Why it is shaped this way: [`why.md`](why.md).

## The ladder, before anything else

Say this once, briefly:

- **Fieldbook is set up in three rungs.** Each is useful on its own. Stop at any one; run the
  bootstrap again to climb.
  - **Rung 1:** books and their history; how we work; how we ask for judgment.
  - **Rung 2:** the lexicon, decisions (ADRs), explorations.
  - **Rung 3:** contracts, the code profile, parallel streams.
- **Recommend a starting rung from the survey:** rung 1 for a first setup; higher when the
  repository already has what a higher rung organises (an ADR folder or a terms file: rung 2;
  reference documents of merged behaviour: rung 3). The person chooses.
- **The skills respect the rung.** They read it in `how-we-work.md` and don't push past it. One thing they always mention, at any rung: when two plans could run in parallel,
  so the person knows it is possible (and that it comes with rung 3).

## Rung 1: books and their history

### Lessons

- **A book** is the record of one item of work: why it exists, what is in and out, the rules it
  must keep, where it stands, and its history. Example: the book `discount-codes` holds why the
  shop wants codes, that stacking two codes is out of scope, and the rule "a total is never below
  zero".
- **Why history matters:** months later, someone asks "why can't codes stack?". The answer is a
  dated history entry: "4 March, decision: no stacking; the owner wants one promotion per order".
  Without it, the next person "fixes" it. Each move (taken up, a decision, merged, landed, sent
  back, set aside) gets one entry.
- **A plan** is one piece of a book that can land on its own, with a **Touches** list: the files it
  may change. Example: "checkout applies a code" touches `checkout/` and nothing else; if it had to
  change `payments/`, it says so and why.
- **Merged and landed are different.** Merged: the code is in the working branch and the checks
  pass. Landed: the owner looked and said yes. Checks catch breakage; the owner catches a design
  that will hurt later.
- **`AGENTS.md`** is read by agents on every task, so each section is a standing instruction. Rung
  1 writes three, each on unless declined:
  - **How we work:** read the book before a change, and keep it.
  - **How we ask for judgment:** options side by side, a recommendation, one answer each:
    through the harness's question tool when the owner is present, otherwise numbered so the answer
    fits on one line. Example: "1. Codes per order: one (recommended) or several?" answered "1
    agree", or the same question as a choice in the tool.
  - **How we write docs:** short lines, short paragraphs, bullets, headings.
  - Declining How we work or How we ask for judgment moves it into `how-we-work.md`; it stays part
    of the method.

### Questions

1. **Docs root:** where the documents go. `docs/` unless the repository already has a home.
2. **The owners:** who takes up work and judges it: the one who says "build this" and "this lands".
   One person or several; a book may name its own. Anyone may propose; only an owner starts and
   lands work. An owner may hand a decision back, or delegate a role while away; whoever acts
   records it and reports it.
3. **Who commits** (`committer`): the owner, when they want to read every change before it enters
   history; `anyone` (recommended for a team, and the default), when agents commit their own
   finished moves; or named people. With the owner committing, parallel streams share one checkout
   and never commit.
4. **Where books live:**
   - **With the code (recommended):** books are committed beside what they describe. Reviewers see
     the reasoning next to the code; agents in other worktrees see the same brief.
   - **A separate notes repository:** the reasoning has full history but stays out of the code
     repository; parallel work needs a second worktree for notes, or the local rule.
   - **Local only:** nothing about books reaches git. Then agents never write books: briefs go
     into their prompts, and the coordinating session writes what they report.
5. **`AGENTS.md` sections:** the three above; keep each, or decline it.
6. **Existing design documents, RFCs and specs:** migrate now, later as a plan of the adoption book
   (recommended), or leave. See [`adapting.md`](adapting.md).

## Rung 2: words and decisions

### Lessons

- **The lexicon** holds the words of this project, each defined. Some teams call it a glossary.
  Example: is it a "cart" or a "basket"? Pick one. Each entry has three parts: the **meaning**;
  **Don't say**, the other word, only where it would confuse; and one **example** sentence. "Don't
  say: cart (the payment provider uses it for something else). Example: Applying a code changes the
  basket's total." Code, tests and talk then use one word.
- **An ADR** records a decision that is hard to reverse. Example:
  `2026-03-04-money-is-integer-cents.md`. It is never edited after acceptance, because its value
  is that it says what was decided then and why. A changed mind is a new ADR that supersedes it,
  and the old one's status line points to the new one. Dated names mean two people writing ADRs on
  different branches never collide.
- **An exploration** is the freeform space, a place to play, like clay or a sandbox. Example: a
  page comparing three discount engines, half-finished, with a wild idea at the end. Anything can
  be shaped there; nothing there is binding; nothing depends on it. What proves useful moves into a
  book, in the book's own words. That rule is what keeps play free.

### Questions

1. **Explorations: committed or local.** Ask without a default; explain both.
   - **Committed:** drafts are shared and survive a lost laptop; readers must know they are drafts.
   - **Local (git-ignored):** drafts stay private and free; nobody else, and no worktree, can see
     them.
   - **Either way:** nothing depends on an exploration.
2. **An existing terms file or ADR folder:** migrate now, later as a plan (recommended), or leave.

## Rung 3: guarantees and parallel work

### Lessons

- **A contract** says what merged code guarantees: "checkout: the total is never negative; a
  rejected code returns `code-not-valid`". It changes with the code, never ahead of it. From this
  rung, "merged" means the code and its contract are in the working branch.
- **The code profile** is the "How we write code" section of `AGENTS.md`: heuristics for shape,
  clarity, behaviour, correctness and dependencies, each with a one-line example. Example: "take
  time and randomness as inputs, so tests are deterministic". On unless declined.
- **Parallel streams:** independent plans built side by side, each in its own git worktree, merged
  back one at a time. Whenever plans could run at once, your agent says so and recommends for or
  against, so parallel work is always a visible option; it never starts streams on its own.

### Questions

1. **Code profile sections:** keep each, or decline it, whole or rule by rule. Ask the language
   questions the profile marks, and install the answers as the rule.
2. **One writer per book:** recommended. At any time one agent or person edits a given book; two
   streams changing the same plan line produce merge conflicts in prose, slow to resolve well.
   Keep it or drop it.
3. **The coordinator:** who starts parallel streams, briefs them and merges them back: a person, or
   the session that starts them (recommended). The coordinator writes the shared index lines.
4. **Verifying around merges:** when parallel work merges back, the gate (the repository's
   build-and-test command) runs:
   - **before:** in the stream, after taking in the latest working branch;
   - **after:** on the working branch, after the merge;
   - **both (recommended):** a failure is caught where it was made, and the result is proven where
     it lives.
5. **The gate command,** as the repository runs it.
6. **Existing reference documents:** migrate now, later as a plan (recommended), or leave.

## After each rung

Ask: stop here, or climb to the next rung now? Recommend stopping after the starting rung on a
first setup, so the team works with it before taking on more.
