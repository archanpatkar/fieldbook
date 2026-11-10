---
status: accepted
---

# The owner is a role, held by named people

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

The method names one owner, who takes up, lands, decides and, in this repository, commits. A
team has several people, owners can be away, and these powers are often held by different people.
The stress test showed "owner" was standing for three things: judging work, committing it, and
answering for a book.

## Decision

Five fixed roles: **proposer** (anyone), **owner** (takes up, lands, accepts ADRs; per
repository, overridable per book, possibly several people), **committer**, **coordinator** (runs
parallel streams) and **delegate** (stands in for an owner, by a recorded `delegated` move). The
move table names roles, never people; the named settings say who holds each.

## Why

Roles let one table serve a solo repository and a team without new moves. A fixed set keeps the
guarantees uniform; who holds a role is the only variation.

## Considered options

- **One owner, as today:** simplest; fails any team, and any absence.
- **Configurable approval rules** (quorums, chains): expressive; turns the core into a workflow
  engine whose guarantees vary per repository. Excluded: a team that needs quorum writes it as a
  book's Constraint.

## Consequences

- An absent owner hands over by a `delegated` entry; work no longer stops.
- Two owners who disagree are not resolved by the method; the book records the open question.
- "Decided by" records who the agent was told decided; an answer comes from a person, never from
  another agent's report.
