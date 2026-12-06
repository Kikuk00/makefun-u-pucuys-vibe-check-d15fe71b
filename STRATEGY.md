# STRATEGY — Vibe Check

## The line

> A filing cabinet of repos all named makefun-\<slug\>, where the only file anyone trusts is a markdown log no one dares to delete — and the README badges outnumber the tests.

## The angle

The joke is aimed at our own codebase: a make.fun bounty pipeline that
spawns a new throwaway repo for every bounty. Three concrete, lived-in
details stack up to one image, and the punch lands in the final clause:

1. **The filing cabinet** — hundreds of tiny one-liner entries, every repo
   named `makefun-<slug>`, identical drawers in a row.
2. **The markdown log nobody dares to delete** — `pipeline-status.md` is
   the only file anyone actually trusts; the real source of truth is a
   hand-kept log, not the code.
3. **The badges outnumber the tests** — the punch. Every repo ships four
   make.fun badges in its README and zero tests. Anyone who has shipped a
   bounty entry recognises it instantly.

## How it hits the judging criteria

1. **Vibe** — the whole sentence is a vibe: a filing cabinet, not a mood
   anyone could claim.
2. **Specificity** — `makefun-<slug>`, the markdown status log, the badge
   count: habits and files only this codebase would have.
3. **Humor** — recognition humour. The last clause flips the filing
   cabinet image into a self-own; the em-dash pause sets the punch up.
4. **Truth** — anyone who has worked in this pipeline nods: the log really
   is the source of truth, and the repos really do carry badges and no
   tests.
5. **Freshness** — no spaghetti, no legacy code, no TODO comments. The
   stock lines are avoided entirely; the "source of truth is a log file"
   trope is bent into a filing-cabinet joke about bounty farming.

## Constraints

- 171 characters, comfortably inside the 1–199 gate with margin.
- One sentence, one line, valid UTF-8, deterministic output.
- Python 3.13 standard library only; no network, no secrets, no
  environment-dependent behaviour.
