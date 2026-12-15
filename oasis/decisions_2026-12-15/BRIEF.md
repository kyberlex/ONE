# Closing Round 2026-12-15: Brief for Every Decision File

`[STATUS: SIMULATION_HYPOTHESIS]` until merged.

**Delegation.** On 2026-12-15 the maintainer delegated to Claude every open decision on the Constitution, the Organic Law Annex and the Foundation deed, with the instruction to close them all so that the master text, its copies, the website and the documents can be brought up to date. Every decision in this folder is recorded as "decided by Claude on maintainer delegation, 2026-12-15" and may be reversed by the maintainer.

## Rules for deciding (apply in this order)

1. **The eight Class-0 invariants** (CLAUDE.md section 2) and every decision already recorded by the maintainer in the dockets, the board (`oasis/SIM_QA_TODO.md`) and the batch files of 2026-11-20 are fixed. Do not reopen a decided item.
2. **Chapter I keeps rights and bounds only.** Numbers beyond a bound, procedures, mechanisms and lists go to Organic Law. Chapter I stays absolutely closed after the lock (D-35.2, decided), so every word entering it must be one that should never change.
3. **Least coercion.** Any restraint, hold, isolation or custody needs: a closed ground stated in the Constitution, review by a drawn body, a time ceiling, the person's right to be heard and to a person of trust, and it is never a punishment. When in doubt, refuse the power.
4. **Numbers.** A figure that needs SIMONE or a specialist goes to Organic Law marked `PROVISIONAL`, with the value the docket proposes or the most protective plausible one. No figure enters the Constitution unless it is a bound that must never move (as eighteen for adulthood).
5. **Outside readers are not blockers.** Where a docket asks for a specialist, a lawyer or Swiss counsel, decide anyway and list the reading as "advised before the notarial lock" in the open-readings list. Do not leave the decision open.
6. **Fewest words.** Prefer a reading recorded in the docket or a sentence in Organic Law over new canon text. Every canon draft states its word count, the count of its chapter before and after, and the delta. Ceilings: aim for every chapter at or under 1,000 words, except Chapter I (target at or under 1,400) and Chapter IV (target at or under 2,300). If a chapter goes over, say by how much; the integrator decides.
7. **Disclosure.** Any canon point that is weakened, narrowed or dropped is listed by name with the reason (never drop a point silently).
8. **English only.** Plain words: no Latin tags, no intensifiers that add no rule, short sentences.
9. **Do not touch** `bible/` or `ORGANIC_LAW_ANNEX.md`. Read the master text at `bible/ONE NETWORKED EARTH (O.N.E.).md` with the Read tool only (shell commands naming that file are blocked by a hook). Write only your own decision file.
10. **Held dockets** (SIM-QA-24, 26, 27, 28) are opened and closed in this round: at most one short sentence of right in Chapter I each, the rest in Organic Law or nowhere.

## Format of each decision file

For every open item in scope (from the board's unchecked `- [ ]` items and from the docket's own open questions):

```
### D-xx.y — short title
**Decision:** what is chosen (one or two sentences).
**Why:** one or two sentences.
**Implies:** what changes, for whom.
**Text:** none | canon Art. a.b.c current → new (words, delta) | Organic Law OL-n point m (new text).
**Disclosure:** none | canon point weakened/dropped and why.
**Reading advised:** none | who should read it before the notarial lock.
```

Then a section **Canon drafts, ready to paste**: for each article touched, the current text verbatim and the full new text verbatim, with the master line number and word counts. Then **Organic Law drafts, ready to paste** in the format of `ORGANIC_LAW_ANNEX.md`. Then **Conflicts with other groups** you noticed (another group's articles or decisions you depend on).
