# Fieldbook

### The situation

More and more code is written by people and coding agents together. An agent can be very capable,
but it acts on what it is told and what it can find. Most of what a team knows isn't written
anywhere: why a choice was made, what a word means here, what was tried and dropped, where a piece
of work stands today. The agent guesses, and people correct it, one conversation at a time. Then
the conversation ends and the knowledge leaves with it.

This matters even more in a **software factory**, where many agents work at once and around the
clock, hand work to each other, and a person looks in only now and then. No single session lasts
as long as the work. An agent starting today needs what an agent learned yesterday, and the person
reviewing needs to see what was decided while they were away. The knowledge has to live somewhere
that outlasts every session: in the repository itself.

### The idea

A field book is what a researcher keeps on site: dated notes in plain words, written as the work
happens, so someone who wasn't there can follow what was done and why.

Fieldbook brings that habit to a code repository. Knowledge is written down where both people and
agents read it, in small, familiar shapes, as the work goes rather than after it. Over time, the
repository itself teaches whoever reads it, person or agent, today or months from now.

### Books: living records of work

Each piece of work gets a **book**. A book is a living thing:

    proposed ──► taken up ──► merged ──► landed ──► archived
     born         grows        matures              rests

- It **remembers:** its history is dated entries, never rewritten.
- It **knows where it stands:** its front page is kept current.
- It is **tended by the work itself,** so it never falls behind.

Anyone, person or agent, can pick the work up from its book alone, in any session.

### Around the books

- **A lexicon:** the words of this project, each defined once, with an example.
- **Decisions (ADRs):** hard-to-reverse choices, dated, never rewritten, only superseded.
- **Contracts:** what finished code guarantees.
- **Explorations:** a sandbox for ideas, where nothing is binding.
- **The owner's judgement:** checks passing is necessary; the owner decides when work has landed.

You don't take it all at once: Fieldbook is set up in three rungs, starting with books alone (see
[the ladder](#the-ladder)).

### How it comes to you

Seven agent skills in the open [Agent Skills](https://agentskills.io/specification) format. Your
agent uses them as it works; you run one, `fieldbook-bootstrap`, to set things up.

### Why Fieldbook works this way

Agents act on what people externalize, what they put outside their heads: what words mean
(semantic), how things are done (procedural), where work stands and why (situational), and what an
expert knows but never says (tacit). More detail gives better results, but detail without
scaffolding fails in a chain:

    detail, no scaffolding ──► load ──► resistance ──► poor externalization ──► bad results

Fieldbook breaks the chain and makes the repository itself teach:

- **Each kind of knowledge has a home:** the lexicon (semantic), the skills and `AGENTS.md`
  (procedural), books (situational), questions and decisions (tacit).
- **Scaffolding:** templates whose headings each ask one small question; recommendations so an
  answer fits on one line.
- **The triad:** every rule and term is do, don't, and one example.
- **The ladder:** three rungs, set up one at a time; stop at any.
- **A space to play:** explorations, free of every template, and nothing depends on them.

The measure is in the people and agents using it: understanding, crystallization, patience,
empathy, alignment, and work that flows. The analysis behind this, by Fieldbook's author, in full:
[`why.md`](skills/fieldbook-bootstrap/references/why.md).

### The ladder

    rung 3   contracts · the code profile · parallel streams
    rung 2   the lexicon · decisions (ADRs) · explorations
    rung 1   books and their history · how we work · how we ask for judgment

The bootstrap sets up one rung at a time, teaching as it asks; run it again to climb. The skills
read the rung a repository reached and don't push past it.

### Rules and procedures

- **The repository holds the rules:** `AGENTS.md`, `how-we-work.md`, the templates and READMEs,
  installed once by `fieldbook-bootstrap` and owned by the repository from then on.
- **The skills hold the procedures.** Each reads the repository's own documents first, and falls
  back to the templates it bundles only where the repository has none.
- **Each skill is self-contained.** Every file it needs is inside its own folder. Where one hands
  off to another, it still works alone and says what to do without it.

### The skills

| Skill                 | Invoked by        | Produces                                         |
| --------------------- | ----------------- | ------------------------------------------------ |
| `fieldbook-bootstrap` | user              | `AGENTS.md` sections, the docs, rung by rung     |
| `fieldbook-manage`    | agent             | books, plans, history entries, status moves      |
| `fieldbook-decide`    | agent             | an ADR, or a superseding one                     |
| `fieldbook-lexicon`   | agent             | a settled term: its entry and index line         |
| `fieldbook-audit`     | agent             | findings on a change: blocking, owner's, nits    |
| `fieldbook-archive`   | agent, on request | a book moved to the archive, with its last entry |
| `fieldbook-parallel`  | user              | worktree streams, merged back and verified       |

- **User-invoked** skills say so in their description ("use only when the user asks"); the format
  has no field for it.
- **`fieldbook-archive`** runs only when the owner, or an agent the owner instructed, asks.

The running example in the skills and templates is a small online shop.

### Layout

    skills/
      fieldbook-bootstrap/   SKILL.md
                             references/   core.md (canonical), why.md, method.md, teaching.md,
                                           adapting.md
                             scripts/      stamps.py
                             assets/       AGENTS-sections.md, code-profile.md,
                                           docs/ (the docs tree as installed, with the first book)
      fieldbook-manage/      SKILL.md; assets/books/ (index, book, plan, history-entry templates);
                             scripts/ (books_index.py, stamps.py)
      fieldbook-decide/      SKILL.md; assets/adr/ (README, template), assets/books/templates/
                             (history entry); scripts/stamps.py
      fieldbook-lexicon/     SKILL.md; references/why.md (an excerpt); assets/entry.md;
                             scripts/stamps.py
      fieldbook-audit/       SKILL.md
      fieldbook-archive/     SKILL.md; assets/books/archive/README.md; scripts/stamps.py
      fieldbook-parallel/    SKILL.md; assets/stream-brief.md, assets/books/templates/ (history
                             entry)

    Every skill also carries references/core.md, the shared rules, identical to bootstrap's.
    Scripts are optional: each states its rule, which an agent follows by hand without Python.

### Install

Fieldbook is installed per repository, so the version a repository uses is in its own history.

1. Copy the skills into the repository's `.agents/skills/` or `.claude/skills/`.
2. Commit the skills, then ask an agent to set up Fieldbook. `fieldbook-bootstrap` teaches each
   choice as it asks, shows its plan, and writes `AGENTS.md` and the docs once you confirm.

### Upgrade

1. Copy the folders again, replacing the old ones.
2. Ask for Fieldbook to be set up again. The bootstrap finds the markers it left in `AGENTS.md`,
   shows the new text beside anything the repository edited, drafts an ADR for any changed rule,
   and records the upgrade in the repository's how-we-work book.

### Versioning

- **One version for the suite.** Every `SKILL.md` carries it in `metadata.version`, and every
  `AGENTS.md` section the bootstrap writes carries it in its markers
  (`<!-- fieldbook:begin how-we-work v0.5.0 -->`).
- **A release changes them together.** The markers tell a rerun which version a repository's docs
  came from.
- **This release:** 0.5.0.