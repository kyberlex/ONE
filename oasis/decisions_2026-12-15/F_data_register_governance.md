# Closing Round 2026-12-15, Group F: Data, Civic Register and Governance Procedure

`[STATUS: SIMULATION_HYPOTHESIS]` until merged. Every decision below is **decided by Claude on maintainer delegation, 2026-12-15**, and may be reversed by the maintainer. Rules applied: `BRIEF.md` of this folder, CLAUDE.md section 2. No file other than this one was written; `bible/` and `ORGANIC_LAW_ANNEX.md` are untouched.

**Scope.** SIM-QA-41 (D-41.2, D-41.5 to D-41.9, board line of section D; D-41.4 belongs to group A, my preferred reading is given); SIM-QA-29 (D-29.4, D-29.6 to D-29.9); Chapter IV gaps D-G.1 to D-G.3; SIM-QA-22 residuals (canon wording of D-1 to D-7 and of the language provision, the five weakened points, brackets of OL-13 to OL-21, the D-8 roadmap placement; D-15 is group C's); SIM-QA-18 residuals; the Chapter IV ceiling; the Y-13 open bounds P-3, P-4, P-7, P-10; the open terms T-4, T-11 to T-14; entry of Part D of `chapter_iv_placement_2026-11-13.md` as Chapter IV; the plain-language pass of Chapters II to XI.

**Counting method.** Tokens containing a letter or a digit, headings included (board instruction 10a). The script reproduces Part D of the placement file at 2,017 words, as recorded. Master chapters were read with the Read tool and copied by hand into a scratch file for counting; Chapter VII is taken at its recorded 712 (no merge into it since).

## Word counts at a glance

| Chapter | Master today | After this file | Delta | Target | Status |
| :--- | ---: | ---: | ---: | ---: | :--- |
| III | 928 | 931 | +3 | 1,000 | under |
| IV | 931 | **2,296** | +1,365 | 2,300 | **under by 4** (see conflict 1: the transitional clause drafted by the amending-body group would put it about 95 over) |
| V | 903 | 999 | +96 | 1,000 | under by 1 |
| VII | 712 | **1,000** | +288 | 1,000 | **at the ceiling, no room left** |
| X | 877 | 932 | +55 | 1,000 | under |
| I (group A decides) | group A's count | — | +54 if D-4, D-5 and the Art. 1.4.1 phrase enter as drafted here | 1,400 | group A |
| VIII (fallback only; SIM-QA-37 rewords D-3) | 946 | 986 | +40 | 1,000 | under |

Delta of the texts this file decides outright (III, IV, V, VII, X): **+1,807 words** on the whole. With the Chapter I and VIII fallbacks: +1,901.

---

## A. SIM-QA-41, A General Rule on Personal Data

### D-41.2 — The seven points of section 5.4 as the revised direction
**Decision:** Accepted, with point 6 as changed by the conflicts batch of 2026-11-20 (conflict 6: training on personal data with consent, anonymised, above a minimum cell, rare cases pooled or with a second consent) and with the line of conflict 10 (acts of bodies are public; records about a person are held by that person; recording what is done to oneself is not profiling).
**Why:** Each point survived the red team as `NARROWED`; the maintainer already settled the two points that were contested (5 and 6). Only the principle needs canon words; the rest is Organic Law.
**Implies:** One new point in Chapter VII (Art. 7.4.6), one widened clause in Art. 3.4.4, and a new Organic Law, OL-[F1]. Bodies and guilds publish their purpose before taking data; ledgers and published files never show one person; persons hold the links between their own uses.
**Text:** canon Art. 7.4.6 new (86 words); canon Art. 3.4.4 "individual domestic profiling" → "profiling of a person, by anyone" (+3); Organic Law OL-[F1] (new).
**Disclosure:** Art. 3.6.1 "Physical ledgers and thermodynamic balance sheets are public" is **qualified**: public per node or facility, never showing one person, with small counts published only at the next level up. Art. 3.3.3 "all toolpaths ... automatically published" is **qualified**: personal data inside a file is left out (D-41.7). Art. 4.3.5 "open civic register" is **qualified**: endorsements under a pseudonym per use. Art. 5.5.3 neuro-telemetry is **qualified** in Organic Law: by session consent, on the clinic's device, never a condition of care. None is dropped.
**Reading advised:** a data-protection lawyer and a privacy specialist, before the notarial lock.

### D-41.4 — Reading of Art. 1.2.2 (decided by group A; my preferred reading)
**Decision:** Not mine to decide. Preferred reading: "involuntary" governs every item of the list (decided as direction on 2026-11-20, batch item 5). Suggested wording for group A: "Genetic alteration, biometric tracking, neurological monitoring, pharmacological intervention and physical restraint without the person's free consent are permanently prohibited as structural violations of personal integrity." I add one point group A should keep in view: consent given as a condition of care, or under a dependence the person cannot leave, is not free consent. OL-[F1] point 8 relies on that reading.
**Why:** The strict reading voids Art. 5.5.3 and bars a person from agreeing to their own medication.
**Implies:** Art. 5.5.3 stands, under consent per session.
**Text:** none here (group A).
**Disclosure:** the strict reading (barred even with consent) is narrowed; recorded in SIM-QA-41 section 5.6 row 1.
**Reading advised:** a clinician in psychiatry and a medical-law reader.

### D-41.5 — Links between a person's uses
**Decision:** Adopted. By default no link between a person's pseudonyms exists outside the person's own key. A link is held in escrow only for uses that can harm others, each added to the list by 75% (removed by 60%), opened only by a drawn jury, logged, told to the person afterwards, and counted in public. The first and only entry: use of a machine class listed as hazardous under Arts. 1.4.3 and 8.1.3 (OL-1 classes).
**Why:** What is not held cannot be seized, leaked or handed to a state during the transition (RED-11). The 75% threshold must sit in the Constitution, since a 60% Organic Law could repeal its own higher threshold (placement test).
**Implies:** One sentence in Art. 7.4.6; OL-[F1] point 6.
**Text:** within Art. 7.4.6; OL-[F1] point 6.
**Disclosure:** none (no canon point narrowed).
**Reading advised:** a cryptographer (escrow design), before the notarial lock.

### D-41.6 — The two design proposals
**Decision:** Both adopted as the direction. Limits kept in the device were decided on 2026-11-20 (conflict 5). Proof held by the person: the roster gives a signed attestation of each shift, countersigned by a fellow worker on the same shift; the person proves the period's obligation is met without showing the shifts; no body keeps a record per person. **Fallback** until a cryptographer confirms the method: the node's roster keeps attestations per person, sealed, readable only by the Local Mediation Panel in a case under Art. 5.2.2, erased at the end of each period.
**Why:** It serves Art. 5.2.2, the hiatus of Art. 4.3.3 and the endorsement allowance of Art. 4.3.5 with no per-person file; the countersignature narrows the roster keeper who signs for a friend (SIM-QA-29 RED-11).
**Implies:** OL-[F1] points 3 and 4; OL-[F2] for time balances.
**Text:** Organic Law only.
**Disclosure:** none.
**Reading advised:** a cryptographer.

### D-41.7 — Personal data inside a fab-lab file
**Decision:** Left out, not exempted. The file is published without the personal data it carries (body scans, measurements, names, likenesses); where the design cannot be separated from them, the design is published as a parametric file with the personal values withheld. The maker's name is published only by choice. The same rule answers the open question of OL-2 point 3 (personal artworks).
**Why:** Exempting whole files would reopen the clandestine commercial use that Art. 3.3.3 closes; leaving out only the personal part keeps the publication rule.
**Implies:** covered by the Art. 7.4.6 sentence "Ledgers and files the commons publishes never show one person"; detail in OL-[F1] point 7.
**Text:** within Art. 7.4.6; OL-[F1] point 7.
**Disclosure:** Art. 3.3.3 **weakened** for the personal part of a file only.
**Reading advised:** none beyond the privacy reading above.

### D-41.8 — Are drawn members named, are their votes public?
**Decision:** Each member's vote is secret and only counts are published. No body publishes the names of members of sortition bodies; a member may disclose their own service. Members are seen by those they hear in session; Evidence Panel members already serve under a case pseudonym (SIM-QA-20).
**Why:** A public individual vote is what lets a buyer check that a bought vote was delivered (Art. 4.1.3); a drawn member faces no re-election, so naming adds pressure without adding accountability. The decision record stays public, and Art. 4.1.3 voids a bought vote.
**Implies:** One sentence in Art. 4.3.1 (counted in Chapter IV). Tallies are signed and public. Hiatus is checked by proof held by the person (D-41.6), not by a public list.
**Text:** canon Art. 4.3.1, added sentence (24 words), inside the Chapter IV text below.
**Disclosure:** no canon point weakened (the canon said nothing); this is a new limit on transparency, recorded here so the maintainer sees it.
**Reading advised:** a reader in deliberative democracy (citizens' assemblies practice).

### D-41.9 — Systematic profiling by persons and associations
**Decision:** Yes, an act under SIM-QA-33. Art. 3.4.4 is widened: "profiling of a person, by anyone" replaces "individual domestic profiling". Profiling means following or recording one person over time, or joining records of different uses, to describe that person. Speech and writing about the public acts of bodies, or of members in their function, and recording what is done to oneself, are not profiling.
**Why:** Public ledgers can be joined by anyone (RED-1, RED-14); a rule binding only bodies protects little.
**Implies:** Art. 3.4.4 +3 words; the definition in OL-[F1] point 11. The tribunal must have jurisdiction (see conflict 3: Art. 8.4.4 limits tribunals to physical harms).
**Text:** canon Art. 3.4.4 (27 → 30 words, Chapter III 928 → 931, +3).
**Disclosure:** none (strengthened).
**Reading advised:** a free-speech reader, on the line between profiling and reporting.

### Board line, SIM-QA-41 (section D): Chapter I ceiling, small nodes, fraud detection
**Decision:** (1) Chapter I ceiling: moot, the principle lives in Chapter VII (D-41.3, decided). (2) Small nodes: residual accepted; the guard is the minimum cell of ten with coarse times and a one-month delay below it (OL-[F1] point 2). In a node of fifty the neighbours know; no rule on records changes that. (3) Fraud that hides: node accounts are found by the physical audit of Art. 3.4.5, which needs no personal data; shifts by proof held by the person with countersignature (D-41.6); ledger and shift fraud go on the SIM-QA-33 list (conflict 3).
**Why:** As found by the red team, section 5.2.
**Implies:** nothing beyond the texts above.
**Text:** none.
**Disclosure:** none.
**Reading advised:** none.

---

## B. SIM-QA-29, Civic Register

### D-29.4 — OL-22 parameters and the roster rules
**Decision:** Docket values kept, except one: custodians [three (3)] from three nodes, threshold [two (2)] plus the jury's share (point 5); the young person's secret at [fourteen (14)] (point 7; the docket range was fourteen to sixteen); sign of life [five (5) years] (point 9); sample audit [one percent (1%)] (point 10); review window [thirty (30) days], new key within [seven (7) days] (point 11); minimum cell [ten (10)] (point 1). Roster rules (RED-11): extra hours go to a local balance with a ceiling of [forty (40) hours], usable only against the person's own future shifts; each hour is certified by the roster and countersigned by a fellow worker on the same shift. All `PROVISIONAL`.
**Why:** Fourteen matches the floor of Art. 8.4.4 and gives the young person their own petition voice earlier; before the secret exists the row has no key, so no one can act in the young person's name. A forty-hour ceiling (one working week) stops hoarding without voiding ordinary overtime.
**Implies:** OL-22 points 1, 5, 7, 9, 10, 11 with values set; new OL-[F2] for time balances and travel.
**Text:** Organic Law OL-22 (changed points) and OL-[F2] (new).
**Disclosure:** none.
**Reading advised:** a child-rights practitioner on the age of fourteen.

### D-29.6 — Narrowing of Art. 7.4.4 and the move of H5 and H6
**Decision:** Accepted. Art. 7.4.4 allows personal identity data only in the sealed records of Art. 7.4.5; H5 (time balances) and H6 (travel) go to Organic Law under the roster rules of Chapter V (OL-[F2]).
**Why:** A register that closes a row at death and restores a lost key has to keep something linkable; sealing it and naming who may open it is the narrowest form.
**Implies:** Art. 7.4.4 +4 words ("save under point 5").
**Text:** canon Art. 7.4.4 (27 → 31 words).
**Disclosure:** Art. 7.4.4 "without harvesting ... personal identity data" **weakened** for the sealed records only (SIM-QA-29 section 5.4 row 1). H5 and H6 **moved**, not dropped.
**Reading advised:** the privacy reading above.

### D-29.7 — Seat substitution without photographs
**Decision:** Option O-1 adopted, in Organic Law. At the first session of a body of 101 or more, two residents of the member's node drawn by lot confirm in closed session that the person seated is the person they know. Where no drawn resident knows the member, the drawn verifier who last saw them in person (OL-22 point 9) confirms.
**Why:** Without it, a person can be substituted at a seat in a large body and nothing checks (`RED_WINS` on RED-5). The cost is a small loss of privacy toward two neighbours.
**Implies:** OL-22 new point 19.
**Text:** Organic Law only.
**Disclosure:** none.
**Reading advised:** none.

### D-29.8 — Do Advocates' agenda items need co-endorsement?
**Decision:** No. Advocates speak for persons who cannot endorse. Their items enter the slot lottery of Art. 4.3.5 with a cap of [one (1)] item per session for each Advocate pool.
**Why:** Co-endorsement would silence the represented group; the cap and the lottery answer capture of the agenda (RED-12).
**Implies:** OL-22 point 15 gains the cap.
**Text:** Organic Law only.
**Disclosure:** none.
**Reading advised:** none.

### D-29.9 — Minimum cell for the per-stratum rates of Art. 4.3.1
**Decision:** Yes. The minimum cell of OL-22 point 1 governs the publication of refusal, withdrawal and excusal rates; below it, rates are reported only inside the bioregion's total.
**Why:** RED-10 measured that small cells name people.
**Implies:** OL-22 point 1 already says so; Art. 4.3.1 "without identifying persons" is the canon bound.
**Text:** none new.
**Disclosure:** none.
**Reading advised:** none.

### Revised Art. 7.4.5 (version B, as decided by D-29.5)
**Decision:** The SIM-QA-29 draft is entered in a shorter form (166 → 143 words) so that Chapter VII holds the data principle, D-6 and D-7 within 1,000.
**Disclosure:** "No mark is placed on the body" is **not carried**: it rests on Art. 1.2.3 (no civic mandate may violate the physical substrate of any person) and on D-4 if group A enters it. "never by an authority" removed as words only: the two doors (birth, drawn jury) are a closed list. "The civic register of Article 4.3.1" becomes "The civic register", since Art. 4.3.1 now names one universal civic register (T-12).

---

## C. Chapter IV gaps

### D-G.1 — G-22: who decides that a proposal is "complex"
**Decision:** OL-9 point 7 (60% vote) does **not** close the gap well: a majority could deny evidence to a proposal it favours. One third of the jurors certify a proposal as complex; the cap per session stays in OL-9 point 7.
**Why:** The right to evidence protects the minority; a voting threshold stays in the Constitution (placement test).
**Implies:** Art. 4.4.2 lead changes; merged OL-9 point 7 first bullet must change ("certified by a 60% vote" → "certified by one third of the jurors, Art. 4.4.2").
**Text:** inside Art. 4.4.2 of the Chapter IV text (+9 words).
**Disclosure:** the merged Annex line OL-9.7 (60%) is replaced; more panels may be called; the cap limits load.
**Reading advised:** none.

### D-G.2 — G-10 and G-20: restore the lost docket wording
**Decision:** Restored: "no less than one month before the mandate ends" (Art. 4.2 closing) and "within a window of no less than thirty (30) days from its adoption" (Art. 4.3.6).
**Text:** inside the Chapter IV text.
**Disclosure:** none.
**Reading advised:** none.

### D-G.3 — G-5, G-27, G-29
**Decision:** Settled now in the Chapter IV text, not by a new docket. **G-5:** a member who accepts a forbidden payment, nomination or instruction loses the seat, and a decision that member's vote carried is taken again; an outside panel of three rules (OL-9 new point 9). **G-27:** a decision that no Article assigns to a threshold requires the Qualified Majority; the lists of Art. 3.6.2 and other chapters assign their matters. **G-29:** the simple majority is "more than half" of all seated members: 8 of 15, 51 of 101.
**Why:** Each gap changes outcomes (★); Chapter IV enters the master now, so the cheapest fix is in the same text.
**Implies:** Art. 4.1.3, Art. 4.5 lead, Art. 4.5.3 label, Art. 4.5.4.
**Text:** inside the Chapter IV text.
**Disclosure:** "constitutes a structural assault on the civic commons" (Art. 4.1.3) is **replaced** by its named consequence; a label goes, a rule comes. The worked examples of Art. 4.5.4 ("e.g. 9 and 12 of 15; 61 and 76 of 101") move to Organic Law (Y-13 row 30, accepted 2026-11-13). Other chapters keep their label "50%+1 Simple Majority" until the plain-language pass; it reads as "more than half".
**Reading advised:** none.

---

## D. SIM-QA-22 residuals

### SIM-QA-22 (1) — Canon wording of D-1 to D-7 and of the language provision
**Decision:** Entered as drafted in section 8 of the docket, shortened where a chapter ceiling required it:
* **D-1** (Art. 4.5.5, amendment): as drafted, 47 words. Expansions of rights count as a "change to this Constitution" (open point A-4 answered by the wording). The transition (who amends before a Global Commons Assembly exists) is the amending-body group's (conflict 1).
* **D-2** (Art. 10.3.3, forum before decoupling): as drafted, keeping the sentence already in the master ("Decoupling never withholds what Tier 1 requires"); the Latin tag goes (words only). 40 → 95 words.
* **D-3** (Art. 8.5.4): fallback only, as drafted (40 words); SIM-QA-37 rewords it (conflict 4).
* **D-4** (Art. 1.2.4) and **D-5** (Art. 1.3.2 list item and a new point, now Art. 1.3.6 since 1.3.4 and 1.3.5 are taken): as drafted, for group A to place (conflict 2).
* **D-6** (Art. 7.6.1, appended): shortened, 38 → 18 words, same points.
* **D-7** (Art. 7.5.4): shortened, 55 → 37 words.
* **Languages**: Art. 1.4.1 phrase "including the use of one's own language" (+7, group A); Art. 5.3.3 new (96 words, shortened from 133 without dropping a point).
**Why:** All were restored in principle on 2026-11-12 and 2026-11-16 and red-teamed; only the wording was open.
**Implies:** Chapters IV, V, VII, X change here; I and VIII through groups A and SIM-QA-37.
**Text:** see Canon drafts.
**Disclosure:** **D-7:** "Media offered as evidence to any assembly or jury carries a verifiable record of its origin" is **moved** from the canon sentence to OL-16 new point 4, resting on the forensic audit of Art. 8.4.5; the canon keeps marking and a record of origin for machine-made media presented as real. **Art. 5.3.3:** "as a second tongue" and "Methods, hours and the transition are fixed by Organic Law" removed as words only (Art. 10.6.4 covers the second); "No deliberation or vote depends solely on machine translation; a human route always exists" becomes "a human interpreter is always available", the same point in fewer words.
**Reading advised:** a language-education specialist (mother-tongue schooling evidence) before the lock.

### SIM-QA-22 (4) — The five weakened or uncarried v1.0 points
**Decision:** All five accepted as weakened, each with a residue: (a) unaugmented "without subtle marginalization" (D-4): informal pressure is not reachable by law; residue "no right or baseline service". (b) 24-hour public commitment of flaws (D-6): kept as a sealed, time-stamped commitment within 24 hours, published after the fix (OL-15 points 1 and 2). (c) Watermark on all generative output (D-7): kept for systems of the commons in OL-16 point 1; canon covers media presented as real. (d) Ethicists on restraint review (D-3): not carried; drawn citizens review and may call evidence under Art. 4.4. (e) "High-standard" care (D-5): not carried; no measure.
**Why:** Each full form fails a recorded red-team vector (H-1 for (c), E-2 for (a), G-2 for (b)).
**Disclosure:** these five, as listed.
**Reading advised:** none.

### SIM-QA-22 (5) — Brackets of OL-13 to OL-21
**Decision:** Docket values kept, with two changes: OL-15 point 2, systems of the Tier 1 baseline are fixed within [thirty (30) days] (others ninety); OL-19 gains a transition point (its point 4 was `RED_WINS` on timing). All `PROVISIONAL`.
**Text:** Organic Law drafts below.
**Disclosure:** none.
**Reading advised:** a security-disclosure practitioner (OL-15); a palliative-care clinician (OL-17).

### SIM-QA-22 (6) — Roadmap placement of D-8 (legacy arsenals)
**Decision:** A new section of `roadmap/roadmap.md` after Phase 3, titled "Accession of States and Regions (outlook, not a plan)", holding the section 8.10 text unchanged.
**Why:** No accession phase exists; an outlook section says so honestly.
**Text:** roadmap entry below.
**Disclosure:** none.
**Reading advised:** an arms-control reader.

### SIM-QA-22 (2), (3), (7)
(2) Chapter I ceiling: suspended since 2026-11-20; group A counts. (3) Chapter IV with D-1: counted below (2,296). (7) D-15 option: group C.

---

## E. SIM-QA-18 residuals (board section B)

### Council petition capacity under the 1.5-hour budget
**Decision:** X-4 and Set B stand. A petition placed on the agenda is heard within an allotment of [one (1) hour] of each member's time; merged petitions are heard together; a body may extend a hearing by procedural vote, counted against the next session's slots (OL-9 point 3).
**Why:** The re-run found that one-hour dockets are the lever that touches no accepted decision (about 1.5 dockets a week against about 1.6 qualified petitions a week in the model, synthetic).
**Implies:** OL-9 point 3 changes.
**Text:** Organic Law only.
**Disclosure:** none.
**Reading advised:** a SIMONE re-run with one-hour dockets (synthetic) and petition rates from the first seed nodes.

### Y-3 numbers and D-1f
**Decision:** OL-9.13 adopted with the docket numbers (at most [fifteen (15)] halls of at least [fifty-one (51)] members; postponement at most [seventy-two (72) hours]; a cut-off hall's signed tally counted within [seven (7) days]). D-1f: it applies to the Continental Chamber of 301 too, with halls of at least [thirty-one (31)]. The canon bound enters Art. 4.3.2 (20 words).
**Why:** A 60% majority that defined "in person" as a video call would empty the in-person rule (placement test).
**Text:** inside Art. 4.3.2; OL-9.13.
**Disclosure:** none.
**Reading advised:** none.

### Y-12 form check and E-4
**Decision:** Y-12 entered in Art. 4.5.3 (22 words, shortened: "takes effect only after that ratification"). The 48-hour form check by an outside panel of three is adopted, and the decree waits meanwhile. E-4: the reserve mobilization of Art. 3.6.2 is **not** extended; repeated use of reserves in repeated disasters is their purpose, and Art. 3.5.3 bars their diversion.
**Text:** inside Art. 4.5.3; OL-9 new point 10.
**Disclosure:** none.
**Reading advised:** none.

### Excusal duration (section 11.2)
**Decision:** Confirmed: an excusal lasts as long as its self-certified ground; the person may end it at any time; a lasting ground is re-certified by the person every [two (2) years]. OL-9 new point 8.
**Disclosure:** none.

---

## F. Chapter IV ceiling, Y-13 bounds, open terms

### Chapter IV ceiling (Z-3, K-7)
**Decision:** Chapter IV, with every accepted patch, the decisions of this file and D-1, counts **2,296 words, under the 2,300 target by 4**. I propose the ceiling be set at 2,300 by the integrator. The transitional clause of the amending-body group does not fit (conflict 1).
**Why:** Y-12 and Y-3, the conditions of K-7, are now decided.
**Disclosure:** none.

### P-3 — Ceiling on the service share
**Decision:** "never more than half" of a working week; a raised share for a named complex matter "never to full time".
**Why:** Set B's largest share is one half; "never full-time" alone allowed 95%.
**Text:** inside Art. 4.3.2. **Disclosure:** none.

### P-4 — Maximum drawn mandate
**Decision:** "never longer than eighteen (18) months".
**Why:** Covers Set B (6 to 12 months at 1,001) and the reserve Set C (9 to 15); bars a semi-permanent class (Art. 4.1.2).
**Text:** inside the closing paragraph of Art. 4.2.
**Disclosure:** the master's two-year mandate of the Global Commons Assembly (Art. 4.2.5) gives way to drawn lengths of at most eighteen months.

### P-7 — Twelve-month delay for criteria; no removal of admitted entries
**Decision:** Both enter Art. 4.4.6 (+18 words): "A change of criteria takes effect twelve (12) months after its adoption and never removes an admitted entry." A fraudulent entry is still removed by a jury on the evidence.
**Why:** Otherwise a 60% majority can write thresholds only one guild meets and apply them at once.
**Disclosure:** none.

### P-10 — Ceiling on the co-endorsement share
**Decision:** "never more than five percent (5%)" of constituents. OL-9 today sets max(3, 2%) with a fast lane at 10%, which is a priority, not a threshold.
**Text:** inside Art. 4.3.5. **Disclosure:** none.

### T-4 — "Juror" in Art. 4.4
**Decision:** Kept in Art. 4.4 only; "member" there means a member of the Evidence Panel. **Text:** none.

### T-11 — Watershed and bioregion
**Decision:** One unit: the Bioregional Watershed of Art. 10.1.2, governed by a Bioregional Citizen Assembly. "Watershed", "basin" and "bioregion" name that unit unless qualified (micro-basin, neighborhood). Recorded as a reading; the wording is left to the plain-language pass.
**Implies:** "watersheds not party" (Art. 4.6.2) and "the same bioregion" (Art. 4.2.1) draw from the same kind of unit. **Text:** none.

### T-12 — One register or two
**Decision:** Two things, two words. "The civic register" is the roll of persons (Arts. 4.3.1, 7.4.5); petitions are published on "the open petition register" (Art. 4.3.5).
**Text:** inside Arts. 4.3.1 and 4.3.5. **Disclosure:** "universal civic registers" (plural) becomes "the universal civic register".

### T-13 — Request or petition
**Decision:** "Petition" throughout. A Second Reading is asked for by petition under Art. 4.3.5 with its co-endorsement; once it reaches the share it takes the next agenda slot without the lottery (OL-9.9).
**Text:** inside Arts. 4.3.5 and 4.3.6.

### T-14 — Withheld or suspended
**Decision:** One thing, one word: approval is "withheld". "Confusion or disagreement alone is never a ground to withhold approval. Withholding never interrupts ...".
**Text:** inside Art. 4.4.5.

---

## G. Entry of Part D as Chapter IV

### Part D of `chapter_iv_placement_2026-11-13.md`
**Decision:** **Enter it now**, consolidated: Part D (approved 2026-11-13) in the Part C layout; Arts. 4.4.2 and 4.4.6 as revised by SIM-QA-20 revision 4 and K-6 (2026-11-16); D-1 as Art. 4.5.5; Y-12 and the Y-3 bound; and the decisions of this file (D-G.1 to D-G.3, P-3, P-4, P-7, P-10, T-12 to T-14, D-41.8). The full text is below, ready to paste over master lines 199 to 249.
**Why:** Every part of it was accepted in principle; the ceiling decision that held it back (K-7) waited only for Y-3 and Y-12. Leaving the master at 931 words while 2,296 are accepted blocks the update of the copies and the website.
**Implies:** Chapter IV goes from 931 to 2,296 words. Article titles become plain (Part D). Organic Law OL-9 extended points and OL-10, OL-11 drafts must enter the Annex at the same time, or the canon cross-references point at nothing.
**Text:** full chapter below.
**Disclosure:** the moves and bounds of the Y-13 clause table (rows 1 to 31, accepted 2026-11-13) and the SIM-QA-20 compression table (section 11.5, rows 3, 4 and 7 weakened by Decision I) apply as recorded there. Added in this round: the items disclosed under D-G.3, P-4, T-12 and D-41.8 above. Latin tags (*Provocatio*, *Custodes Constitutionis*, *In dubio pro natura et vita*) are gone as in Part D (instruction 11, rule 1).
**Reading advised:** the specialist privacy review and the external deliberation critic that SIM-QA-20 named, before the notarial lock.

### Plain-language pass for Chapters II to XI (board work list, orders 3 to 11)
**Decision:** **Deferred.** It is not a blocker for this update.
**Why:** The pass is one chapter per commit with a review of each before the next (instruction 11); run now it would mix wording changes with this round's changes of substance in the same chapters (III, V, VII, X), and no reviewer could tell one from the other. Chapter IV is already done (Part D) and Chapter I is waiting on the maintainer. The open terms T-11 and later are recorded as readings so the pass can apply them.
**Implies:** the canon keeps its intensifiers and Latin tags outside Chapter IV until the pass runs after this update.
**Disclosure:** none.

---

## Canon drafts, ready to paste

Line numbers are those of the master as read on 2026-12-15 (627 lines). Counts by the method above.

### 1. Chapter IV, whole chapter (master lines 199 to 249)
**Current text, verbatim** (931 words; separator lines omitted, they carry no words):

```markdown
# **CHAPTER IV: GOVERNANCE BY LOT: THE SORTITION ARCHITECTURE**

### **Article 4.1 — The Principle of the Lot (Demarchy) and Abolition of Oligarchy**
1. All sovereign legislative, deliberative, and constitutional authority emanates exclusively from assemblies of citizens chosen by statistically stratified random lottery (sortition).
2. Electoral party politics, campaign financing, corporate lobbying, and permanent parliamentary classes are abolished as vectors of oligarchic capture.
3. Citizens remain free to associate and advocate (Article 1.4), but no association may finance, nominate, instruct, or reward sortition delegates; any such act is void and constitutes a structural assault on the civic commons.

### **Article 4.2 — Tiered Assembly Architecture and Invariant Odd Parity**
Deliberative authority is structured through concentric citizen chambers matched to bioregional scales, each in strict odd-number parity to prevent ties and deadlock:
1. **Local Mediation Panels:** Three (3) citizens, serving three-month mandates, for neighborhood conflicts, domestic safety, and housing restitution.
   * *Subsidiarity Scale for Emerging Nodes (< 50 Pop):* Nascent settlements with fewer than fifty (50) adult residents vest sovereign municipal administration in the Local Mediation Panel (3 citizens). To prevent clan capture, no first-degree kin or domestic partners may serve concurrently. Every party to a ruling holds a right of appeal (*Provocatio*) to a cross-watershed blind panel of fifteen (15) citizens; appeals against the same ruling are joined. A 75% matter failing unanimity in a three-person panel escalates to a plebiscite of all adult node residents at the same threshold.
2. **Neighborhood Sortition Councils:** Fifteen (15) citizens, serving six-month mandates, overseeing local commons, utilities, and facilities (triggered automatically upon reaching fifty adult residents).
3. **Bioregional Citizen Assemblies:** One hundred and one (101) delegates, serving one-year staggered mandates, governing watershed ecological balances, industrial zoning, and inter-node agreements.
4. **Continental Governance Chambers:** Three hundred and one (301) citizens, serving eighteen-month staggered mandates, coordinating continental backbones, regeneration corridors, and macro-balances.
5. **Global Commons Assembly:** One thousand and one (1,001) citizens, serving two-year staggered mandates, setting planetary thermodynamic boundaries and ratifying cross-continental covenants.

### **Article 4.3 — Stratified Selection, Universal Service, and Anti-Bureaucratic Rotation**
1. Jurors for all sortition bodies are selected from universal civic registers through open, publicly verifiable cryptographic and mechanical lotteries. Stratification mirrors the population across age, gender, and geography.
2. Civic service by lot is a universal prerogative and inviolable duty. Citizens summoned receive full release from routine labor and replacement of domestic support.
3. Anti-Entrenchment Mandate: No citizen may serve consecutive terms in the same tier; each mandate is followed by a hiatus of twice its length.
4. Prevention of Shadow Bureaucracies: Assembly staff serve on strictly temporary, rotating contracts; framing agendas, filtering citizen questions, or covertly influencing jurors is an impeachable offense. Agenda authority rests with sortition delegates.
5. Petition Intake and Deliberative Capacity: Any person may publish any petition on the open civic register, unfiltered. Agenda placement requires co-endorsement by a fixed share of the assembly's constituents; each person holds an equal, periodically renewed endorsement allowance, never conditioned on labor, conduct, or opinion. Each assembly fixes finite agenda slots per session, filled by public lottery weighted by distinct support. A rotating Triage Panel of three (3) citizens drawn by lot merges identical requests and checks form, never merit. Parameters are fixed by Organic Law.

### **Article 4.4 — Adversarial Expert Testimony and Intelligible Decision-Making**
1. Sortition jurors deliberate as the ethical conscience of the commons; technical advisors serve strictly in an evidentiary, non-voting capacity.
2. Mandatory Adversarial Cross-Examination: On complex proposals, two independent rival expert panels, free from corporate grants or debt, cross-examine each other’s assumptions and biases in open session.
3. The Practical Intelligibility Mandate: Experts bear the burden of translating their models into plain-language consequences, trade-offs, and failure scenarios.
4. Epistemic Filibuster and Precautionary Invariant: If rival panels introduce manufactured confusion or bad-faith gridlock, the assembly invokes the Precautionary Principle (*In dubio pro natura et vita*), withholding approval. Precautionary suspension applies strictly to novel structural interventions; it shall never interrupt certified routine maintenance or critical life support. Persistent deadlocks pass to a sortition panel of scientific practitioners from non-contiguous watersheds.

### **Article 4.5 — Deliberative Protocols and Graduated Voting Thresholds**
Deliberative assemblies vote exclusively through graduated thresholds:
1. **75% Constitutional Supermajority:** Required exclusively for structural amendments to this Constitution, expansions (never diminutions, Article 1.7) of Invariant Rights, declarations of de-commodification, restorative measures under Article 1.8.6, or modifications to the biological survival baseline.
2. **60% Qualified Majority:** Required for multi-year bioregional development plans, foundational resource allocations, inter-watershed treaties, and the enactment of general regulatory statutes.
3. **50%+1 Simple Majority:** Permitted exclusively for routine administrative scheduling, procedural assembly motions, and immediate emergency disaster responses. Emergency decrees passed by simple majority carry an automatic, unextendable thirty (30) day sunset clause, requiring subsequent ratification under the sixty percent (60%) qualified threshold.
4. **Threshold Arithmetic:** Every percentage threshold denotes the smallest whole number of votes equal to or exceeding that share of all seated members, not merely of those present (e.g. 9 and 12 of 15; 61 and 76 of 101).

### **Article 4.6 — Constitutional Review (*Custodes Constitutionis*)**
1. Any citizen, assembly, or Guardian of the Biosphere may petition for review of any enactment, decree, algorithm, or Organic Law alleged to violate this Constitution.
2. A single-case Constitutional Review Jury (*Custodes Constitutionis*) of one hundred and one (101) citizens, drawn by lot from watersheds not party to the dispute and deliberating under Article 4.4, voids an act by a sixty percent (60%) qualified majority, resolving doubts under Chapter I in favor of the person. Each party may appeal once to a fresh jury of three hundred and one (301) citizens.
3. Review juries declare conformity or nullity only; they may neither draft nor amend law.
```

**New text, verbatim** (2,296 words; Chapter IV 931 → 2,296, delta +1,365):

```markdown
# **CHAPTER IV: GOVERNANCE BY LOT**

### **Article 4.1 — Authority by Lot**
1. All sovereign legislative, deliberative, and constitutional authority emanates exclusively from assemblies of citizens drawn by stratified lot (sortition), and from the assemblies of all adult residents of Article 4.2.1.
2. Electoral party politics, campaign financing, corporate lobbying, and permanent parliamentary classes are abolished as vectors of oligarchic capture.
3. Citizens remain free to associate and advocate (Article 1.4), but no association may finance, nominate, instruct, or reward members of sortition bodies. Any such act is void; a member who accepts it loses the seat, and a decision that member's vote carried is taken again.

---

### **Article 4.2 — Tiers of Sortition Bodies**
Deliberative authority is structured through concentric citizen chambers matched to bioregional scales, each in odd-number parity to prevent ties and deadlock:
1. **Local Mediation Panels:** Three (3) citizens, drawn for each dispute and dissolved when they rule, for neighborhood disputes, domestic safety, and housing restitution.
   * *Nodes Below the Council Threshold:* A node below the council threshold holds no drawn governing body.
     * *Internal matters:* its work rosters, water, food growing, the local energy grid, allocation of free dwellings, and settling of newcomers admitted under Article 10.4, within limits fixed by Organic Law, are decided by the assembly of all adult residents. A rule of the larger node does not bind the node on these matters.
     * *The assembly:* it votes by secret ballot at the request of any one resident and always on dwellings, newcomers and disputes, under a chair drawn by lot for each session; thresholds there are counted on votes cast, with a quorum fixed by Organic Law and never below one third of adult residents.
     * *Other matters:* all other matters belong to the Neighborhood Sortition Council of the nearest larger node of the same bioregion, whose draw includes the node's residents and which hears the node's assembly on matters concerning it specifically.
     * *Disputes:* disputes between residents are heard by outside panels of three (3); a dispute over whether a matter is internal, by the same kind of panel, with one appeal to a cross-watershed blind panel of fifteen (15); the node holds the same appeal against any decision of that Council concerning it alone.
     * *Founding nodes:* until a larger node exists, the assembly alone governs; no first-degree kin or domestic partners serve together on its panels.
2. **Neighborhood Sortition Councils:** Fifteen (15) citizens, overseeing local commons, utilities, and facilities. A Council is constituted when a node sustains for twelve months a threshold fixed by Organic Law between one hundred (100) and two hundred (200) adult residents. It is dissolved only after twelve months below a lower point fixed there.
3. **Bioregional Citizen Assemblies:** One hundred and one (101) citizens, governing watershed ecological balances, industrial zoning, and inter-node agreements.
4. **Continental Governance Chambers:** Three hundred and one (301) citizens, coordinating continental backbones, regeneration corridors, and macro-balances.
5. **Global Commons Assembly:** One thousand and one (1,001) citizens, setting planetary thermodynamic boundaries and ratifying cross-continental covenants.

Members of tiers 2 to 5 serve mandates whose length the public draw also draws, within ranges fixed by Organic Law, never longer than eighteen (18) months. The length is sealed verifiably at the draw. It is disclosed to the member and the body together, no less than one month before the mandate ends, and three months where service is at least half a working week. Panels of three (3) and councils of fifteen (15) are juries, not statistical samples; representativeness is claimed only from one hundred and one (101) seats, with its margin of error. Panels of three (3) are drawn for one dispute or request and dissolved when they rule; they hold no mandate. A panel required to be drawn from outside comes from nodes that are neither a party nor in a party's draw pool. Each panel member observes the hiatus of Article 4.3.3, counted on the length of service.

---

### **Article 4.3 — Selection, Service and Rotation**
1. Members of all sortition bodies are selected from the universal civic register through open, publicly verifiable draws. Stratification mirrors the population across age, gender, and geography; alternates of the same stratum fill vacated seats. Refusal, withdrawal and excusal rates are published per stratum without identifying persons, and a high rate triggers review of service conditions, never of persons. Each member's vote is secret and only counts are published; no body publishes the names of members, and a member may disclose their own.
2. Civic service by lot is a universal prerogative and a civic duty to answer the summons.
   * *Summons:* a summoned citizen attends an orientation at a first mandate and may then withdraw without penalty, stigma, or loss of any right (Article 5.2.3), and may defer one summons without stating a reason; excusal on grounds listed in Organic Law is self-certified and never judged on merit.
   * *Hours and release:* service occupies a share of a working week fixed by Organic Law for each tier, never more than half; citizens who serve receive release from routine labor in proportion to the hours served, and replacement of domestic and care support, arranged before service begins. A body may raise its share for a named complex matter within the limit of Organic Law, never to full time, with release raised in proportion.
   * *Sessions:* local bodies meet in person; higher tiers may deliberate remotely, meeting in person at the ratio of Organic Law. A session in person gathers members physically, in one hall or in regional halls linked together as Organic Law provides. At every tier, decisions whose substance requires sixty percent (60%) or seventy-five percent (75%) are deliberated and voted only in person; only the procedural votes listed in Organic Law and the ratification of an emergency decree may be voted remotely.
   * *Remote safeguards:* remote sessions offer a civic room to any member; final votes outside a session in person are cast in a protected civic booth, and a public terminal serves any member without connectivity.
3. Rotation: No citizen may serve consecutive mandates in the same tier; each mandate is followed by a hiatus of twice its length.
4. Assembly Staff: Assembly staff serve on temporary, rotating contracts; framing agendas, filtering citizen questions, or covertly influencing members is an impeachable offense. Agenda authority rests with members of sortition bodies.
5. Petitions: Any person may publish any petition on the open petition register, unfiltered. Agenda placement requires co-endorsement by a fixed share of the assembly's constituents, never more than five percent (5%); each person holds an equal, periodically renewed endorsement allowance, never conditioned on labor, conduct, or opinion. Each assembly fixes finite agenda slots per session, filled by public draw weighted by distinct support. A rotating Triage Panel of three (3) citizens drawn by lot merges identical petitions and checks form, never merit. Parameters are fixed by Organic Law.
6. **Second Reading:** A sixty percent (60%) decision of a Neighborhood Sortition Council may be re-examined once, on petition under Article 4.3.5 within a window of no less than thirty (30) days from its adoption. The re-examination is made by the same Council after the lot has replaced the number of its members fixed by Organic Law, never fewer than a majority. The decision stays in force meanwhile. Only a decision certified irreversible under the closed list of Organic Law by an outside panel of three (3) waits. Certification is decided within a time fixed there, never more than thirty (30) days, failing which the decision takes effect. A confirmed decision cannot be re-examined again but remains open to ordinary repeal. No new body and no plebiscite is created. This does not apply to bodies of one hundred and one (101) or more, to emergency decrees, or to certified routine maintenance.

---

### **Article 4.4 — Expert Evidence**
1. Sortition jurors deliberate as the ethical conscience of the commons; technical advisors serve in an evidentiary, non-voting capacity.
2. **Evidence Panels:** On a proposal that one third of the jurors certify as complex, an Evidence Panel is drawn by lot from the Practitioner Register, free from corporate grants or debt.
   * *Subject matters:* the panel covers the subject matters the jurors name; any party may ask, before the draw, that one be added.
   * *Filters:* the draw applies only filters of subject matter, place, hiatus, conflict of interest and diversity of source, defined by Organic Law on countable facts, never on opinion; the conflict-of-interest filter is never relaxed. Place is proven, never recorded; the result shows only that the place shares are met.
   * *Language:* language is never a filter; each member's own text is authentic and drawn interpreters translate it.
   * *Term:* a panel serves one proposal and is dissolved when it reports; no standing expert body exists and no office follows from service, which is civic service under Article 4.3.2. Members serve under a pseudonym per case; release from rosters states no reason. Members observe the hiatus of Article 4.3.3 for that subject matter.
3. **Plain-Language Brief:** The Evidence Panel files a plain-language brief stating the consequences, trade-offs and failure scenarios of the proposal and of inaction. The brief states what its members agree on, where they differ, and which observation would change each member's position. Each member signs individually; dissent is annexed in full and given the same length and place as the majority text.
4. **Questioning:** Proponents and opponents then speak as declared parties. Jurors conduct the questioning, may call further witnesses, and deliberate without experts or parties present; written questions during deliberation are answered on the public record. Procedure follows the Fact-Centric Inquiry of Article 8.4.3.
5. **Precaution:** Approval of a novel structural intervention is withheld where the record shows a specific, plausible pathway to irreversible harm to life or ecosystems that the proposal does not close. Confusion or disagreement alone is never a ground to withhold approval. Withholding never interrupts certified routine maintenance or critical life support. Persistent disputes of fact pass to a fresh Evidence Panel from non-contiguous watersheds, which reports; the jurors decide.
6. **The Practitioner Register:** One Practitioner Register serves every assembly; no parallel register exists, and it is separate from the civic register.
   * *Criteria:* one set of admission criteria applies, written in advance, countable and documentary, never judgments of quality. Categories are listed in Organic Law; anyone may propose one by petition. A change of criteria takes effect twelve (12) months after its adoption and never removes an admitted entry.
   * *Entry:* entry is voluntary and the Register never gathers evidence about a person on its own initiative (Article 3.4.4). A verifiable work, an attestation by the party that received the work, never by peers, and a diploma recorded by its school stand on the same footing, with thresholds enacted together; none is required and any one suffices. No title, guild or professional body gatekeeps admission.
   * *Identity:* each person holds at most one entry, proven without revealing identity; a name is published only by the person's choice, and the person may withdraw at any time.
   * *Sealed evidence:* evidence is seen only by drawn juries; the public sees that the criteria are met, and aggregates. Attestations state only countable facts; a signer proven to be a real person may stay anonymous, and clients are heard in closed session.
   * *Decisions:* no model rejects an entry or decides a challenge (Articles 7.1.2, 7.5.3); doubtful filings and challenges go to juries drawn from outside the field, which rule only on the evidence and the criteria, never on opinions. Anyone may ask such a jury to re-check an entry on a stated ground; the entry stays eligible meanwhile. No entry serves a proposal published before it was filed.
   * *Use:* Register data serve only draws and challenges; no public body analyses attestation networks. The Register is replicated so that no single site or key controls it.

---

### **Article 4.5 — Voting Thresholds**
Deliberative assemblies vote exclusively through graduated thresholds. A decision that no Article assigns to a threshold requires the Qualified Majority.
1. **75% Supermajority:** Required exclusively for structural amendments to this Constitution, expansions (never diminutions, Article 1.7) of fundamental rights, declarations of de-commodification, modifications to the biological survival baseline, or restorative measures under Article 1.8.6.
2. **60% Qualified Majority:** Required for multi-year bioregional development plans, foundational resource allocations, inter-watershed treaties, and the enactment of general regulatory statutes.
3. **Simple Majority (more than half):** Permitted exclusively for routine administrative scheduling, procedural assembly motions, and immediate emergency disaster responses. Emergency decrees passed by simple majority carry an automatic, unextendable thirty (30) day sunset clause, requiring subsequent ratification under the sixty percent (60%) qualified majority. A second emergency decree on the same matter within twelve (12) months of an earlier one takes effect only after that ratification.
4. **Counting Votes:** Every threshold denotes the smallest whole number of votes equal to or exceeding that share of all seated members, not of those present. In the assemblies of Article 4.2.1, the share is of votes cast.
5. **Amendment:** A change to this Constitution passes two votes of the Global Commons Assembly, each by the 75% Supermajority. The second, held by newly drawn members who did not sit for the first, follows a cooling period of one to three years set by Organic Law.

---

### **Article 4.6 — Constitutional Review**
1. Any citizen, assembly, or Guardian of the Biosphere may petition for review of any enactment, decree, algorithm, or Organic Law alleged to violate this Constitution.
2. A single-case Constitutional Review Jury of one hundred and one (101) citizens is drawn by lot from watersheds not party to the dispute and deliberates under Article 4.4. It voids an act by a sixty percent (60%) qualified majority, resolving doubts under Chapter I in favor of the person. Each party may appeal once to a fresh jury of three hundred and one (301) citizens.
3. Review juries declare conformity or nullity only; they may neither draft nor amend law.
```

### 2. Art. 3.4.4 (master line 174)
**Current** (27 words): 4. Invariant Privacy Mandate: Sensor networks are strictly confined to abiotic and macro-ecological variables. Algorithmic surveillance, biometric tracking, or individual domestic profiling is an absolute constitutional crime.

**New** (30 words, +3; Chapter III 928 → 931): 4. Invariant Privacy Mandate: Sensor networks are strictly confined to abiotic and macro-ecological variables. Algorithmic surveillance, biometric tracking, or profiling of a person, by anyone, is an absolute constitutional crime.

### 3. Art. 5.3, new point 3 (insert after master line 279)
**Current:** none.

**New** (96 words; Chapter V 903 → 999, +96): 3. Languages: Every child may be schooled in the language of their family or community; communities choose the languages of their schools, and the commons keeps open archives of every human language. Every child also learns one common language, the same everywhere, that is no people's national language and is owned by no one, chosen or changed only by seventy-five percent (75%) of the Global Commons Assembly. Fluency in it never conditions sortition, any register or any office. Everyone may use their own language in every assembly and panel, and a human interpreter is always available.

### 4. Art. 7.4.4 (master line 389)
**Current** (27 words): 4. Civic participation, petitioning, and sortition registry access rely on Zero-Knowledge Proof-of-Personhood (ZK-PoP), verifying living human individuality without harvesting biometric traits, facial imagery, or personal identity data.

**New** (31 words, +4): 4. Civic participation, petitioning, and sortition registry access rely on Zero-Knowledge Proof-of-Personhood (ZK-PoP), verifying living human individuality without harvesting biometric traits, facial imagery, or personal identity data, save under point 5.

### 5. Art. 7.4.5 and Art. 7.4.6, new (insert after master line 389)
**Current:** none.

**New** (143 + 86 = 229 words):

5. Civic Register: The civic register holds one row per person, entered at birth or, for a person whose birth no register holds, by a drawn jury. It is never read row by row; draws run under seal and only aggregates are published. Data that keep one row per person, close it at death or restore a lost key stay in a sealed local record that only a drawn jury opens, on grounds listed in Organic Law. Lacking or losing a row never affects Articles 1.3 or 10.4.3. Only the person, or their legal representative with a medical opinion, may ask an outside panel for exemption from the draw; it removes only the draw and ends at the person's request. Advocates drawn by lot speak for persons who cannot be drawn, place agenda items and hold standing under Article 4.6.1, without a vote.

6. Personal Data: Data about a person is taken only for a stated purpose, in the least amount needed, and no vote opens another use without the person's consent. Ledgers and files the commons publishes never show one person. Only the person holds the links between their uses, save uses that can harm others, each listed by seventy-five percent (75%) and opened only by a drawn jury. Each person may see, correct and erase data about them, save as Organic Law lists for a stated time.

### 6. Art. 7.5.4, new (insert after master line 396)
**Current:** none.

**New** (37 words): 4. Synthetic Media: Media made or altered by machine and presented as a record of real persons or events is marked as such and carries a verifiable record of its origin, which need not name its author.

### 7. Art. 7.6.1 (master line 401), sentence appended
**Current** (31 words): 1. Deliberative assemblies shall permanently endow independent, public red-team bounties with dedicated computational exergy and material support, conducting continuous adversarial penetration testing to discover security vulnerabilities, covert backdoors, and centralization vectors.

**New** (31 + 18 = 49 words, +18): 1. Deliberative assemblies shall permanently endow independent, public red-team bounties with dedicated computational exergy and material support, conducting continuous adversarial penetration testing to discover security vulnerabilities, covert backdoors, and centralization vectors. Flaws found in common infrastructure are reported as Organic Law sets, fixed, then published; none is kept unreported.

*Chapter VII: 712 → 1,000 (+4 +143 +86 +37 +18 = +288).*

### 8. Art. 10.3.3 (master line 541)
**Current** (40 words): 3. Hoarding life-support resources, forming cartels, or cutting off downstream water triggers automatic Systemic Decoupling (*Disiunctio Reticularis*): immediate suspension of inter-basin grid interties, transit corridors, and advanced medical buffers until reciprocity is restored. Decoupling never withholds what Tier 1 requires.

**New** (95 words, +55; Chapter X 877 → 932): 3. A dispute between basins over shared flows goes first to a forum drawn by lot from basins with no stake in it, which rules within a time set by Organic Law, never more than thirty (30) days. Until it rules, no basin cuts any flow below the survival baseline of Article 1.3. Hoarding life-support resources, forming cartels, or cutting off downstream water in defiance of its ruling triggers automatic Systemic Decoupling: immediate suspension of inter-basin grid interties, transit corridors, and advanced medical buffers until reciprocity is restored. Decoupling never withholds what Tier 1 requires.

### 9. Chapter I fallbacks (group A places and counts them)
* **Art. 1.2, new point 4** (insert after master line 32; 21 words): 4. No right or baseline service depends on accepting a technology on or in one's body; every person may remain unaugmented.
* **Art. 1.3.2, list item** (master line 42; 6 → 15 words, +9). Current: `* Comprehensive primary, preventative, and emergency healthcare;` New: `* Comprehensive primary, preventative, emergency, palliative, rehabilitative, and geriatric healthcare, with care and support for disability;`
* **Art. 1.3, new point 6** (insert after master line 47; 17 words; numbered 6 because points 4 and 5 are taken): 6. Care of the ill, the aged, and the disabled is never cut to raise output elsewhere.
* **Art. 1.4.1** (master line 52; 19 → 26 words, +7). Current: 1. Every individual and association possesses unconditional freedom of thought, conscience, speech, peaceful assembly, voluntary association, and cultural expression. New: 1. Every individual and association possesses unconditional freedom of thought, conscience, speech, peaceful assembly, voluntary association, and cultural expression, including the use of one's own language.

Chapter I delta if all enter: +54.

### 10. Chapter VIII fallback (SIM-QA-37 rewords it)
* **Art. 8.5, new point 4** (insert after master line 458; 40 words; Chapter VIII 946 → 986): 4. Every safety intervention is entered in a public log that names no restrained person. A panel of citizens drawn by lot reviews each physical restraint. Guilds may separate a person from immediate danger but hold no power to detain.

---

## Organic Law drafts, ready to paste

Numbers marked `OL-[F1]` and `OL-[F2]` are placeholders: the integrator assigns free numbers (OL-10 to OL-23 are taken by docket drafts, OL-24 and OL-25 by the Annex). Every number in brackets is `PROVISIONAL`. Status line for each: `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation, 2026-12-15; no specialist review.

### **OL-[F1] — Personal Data** *(implements Arts. 3.3.3, 3.4.4, 3.6.1, 4.3.1, 5.5.3, 7.4.6; `PROPOSED (needs 60%)`; source: SIM-QA-41; no specialist review)*
1. **Purpose.** A body, guild or system of the commons that takes personal data publishes beforehand its purpose, the data it takes and how long it keeps them. Personal data is any data that can be tied to one person, alone or joined with other records.
2. **Minimum cell.** A figure published from a ledger, roster, booking or file counts at least [ten (10)] persons. Below that it is published only inside the total of the next level up, with times coarsened to [one month] and a delay of [one month]. The same minimum governs OL-22 point 1.
3. **Limits kept in the device.** A limit on a dwelling or a person is enforced by the meter on the spot, which reports only the total of its branch. No meter per dwelling reports.
4. **Proof held by the person.** The roster gives each person a signed attestation of each shift, countersigned by a fellow worker of the same shift. The person proves that the obligation of the period is met without showing the shifts. Access to Tier 3 (Art. 5.2.2), the hiatus (Art. 4.3.3) and the endorsement allowance (Art. 4.3.5) use the same proof; no body keeps a record per person. *Until a cryptographer confirms the method:* the node's roster keeps attestations per person, sealed, readable only by the Local Mediation Panel in a case under Art. 5.2.2, and erases them at the end of each period.
5. **Drawn members.** Votes of members of sortition bodies are cast in secret; tallies are signed and public. A draw publishes commitments, never names. A member may disclose their own service.
6. **Pseudonyms and links.** A person uses a different pseudonym for each use: petitions and endorsements, rosters, bookings, travel, the Practitioner Register. Links between them are held only under the person's key. *Escrowed links (Art. 7.4.6):* only for uses listed here, each added by seventy-five percent (75%) of the Global Commons Assembly and removed by sixty percent (60%). First and only entry: use of a machine class listed as hazardous under Arts. 1.4.3 and 8.1.3. A link is opened only by a jury of three drawn from outside, on a specific act under inquiry under Art. 8.4; each opening is logged with date and ground; the person is told within [thirty (30) days], or within [ninety (90) days] where the jury finds that telling sooner would defeat the inquiry; the count of openings is published yearly.
7. **Fabrication files.** Before publication under Art. 3.3.3, personal data a file carries (body scans and measurements, names, likenesses) is stripped. Where a design cannot be separated from them, it is published as a parametric file with the personal values withheld. The maker's name is published only by choice. OL-2 point 3 (personal artworks) follows this point.
8. **Care.** The medical record is held under the person's key. The clinician present may open it in an emergency; the opening is logged and told to the person. A lost key is recovered through the person the patient named in advance, or through the custodians of OL-22 point 5. Monitoring, neuro-telemetry included (Art. 5.5.3), is never a condition of care; an alternative is offered; consent is given per session; the data stay on the clinic's device, are erased when the purpose ends, and have no second use. Consent given as a condition of care is not consent (Art. 1.2.2).
9. **Training of models** *(maintainer decision 2026-11-20, conflict 6)*. Personal data train a model used in common only: with the person's consent, given separately and never a condition of care or of anything else; after anonymisation; when no one can be singled out under the minimum cell of point 2; with rare cases pooled across the federation, and where a person could still be recognised, only with a second consent that states that risk. The person is told that consent cannot be withdrawn once a model is trained. The anonymised training data are open to checking; the original records stay with the person.
10. **See, correct, erase.** The holder answers within [thirty (30) days]. Correction is made by an added note. Not erased, and for how long: the civic register row (for life, OL-22); the record that a person served (until the hiatus ends); records of a care relation (for as long as it lasts and [one (1) year] after); findings of a tribunal (as Art. 8.4 sets, at most [ten (10) years]); escrowed links (for [five (5) years]); what a person published under their own name (the knowledge stays under Art. 1.5.2; the name may be withdrawn). A refusal goes to the Local Mediation Panel.
11. **Data about several persons.** Each person sees the part that concerns them; one person's erasure does not erase another's part. A person accused sees the complaint against them; the complainant's identity is withheld only where a panel of three finds a risk of harm.
12. **Profiling (Art. 3.4.4).** Profiling is following or recording one person over time, or joining records of different uses, to describe that person. Speech and writing about the public acts of bodies, or of members in their function, and recording what is done to oneself, are not profiling.
13. **What is not held.** A node keeps no personal data its stated purposes do not need. What is not held cannot be handed over to any state.

### **OL-[F2] — Time Balances and Travel** *(implements Arts. 5.1.3, 5.2, 10.4; `PROPOSED (needs 60%)`; source: SIM-QA-29 H5, H6, RED-11; no specialist review)*
1. Hours served above the roster go to a local balance. It cannot be transferred, earns nothing, and is spent only against the person's own future shifts.
2. A balance holds at most [forty (40) hours]; hours above it are not credited.
3. Each hour is certified by the roster and countersigned by a fellow worker on the same shift (OL-[F1] point 4).
4. Each node debits the absence of its own member when travelling. Scarce places cannot be transferred and return to the lot when unused.

### **OL-22 — Civic Register: changed and added points** *(SIM-QA-29 draft, section 5.2; values set by D-29.4)*
* **Point 5:** custodians [three (3)] from [three (3)] different nodes, threshold [two (2)], plus a share held by the deciding jury (unchanged).
* **Point 7:** "Created at age [fourteen (14)] by the young person alone in a civic booth." (was "[fourteen to sixteen]")
* **Point 12 (replaced):** "**Pseudonyms.** Under OL-[F1] point 6."
* **Point 15 (added sentence):** "Each Advocate pool places at most [one (1)] item per session."
* **Point 19 (new): Seat confirmation.** At the first session of a body of one hundred and one (101) or more, two residents of the member's node drawn by lot confirm in closed session that the person seated is the person they know. They see nothing else and record only "confirmed" or "not confirmed". Where no drawn resident knows the member, the drawn verifier who last saw the member in person under point 9 confirms.
* Points 1, 9, 10 and 11 keep their docket values (minimum cell [ten (10)]; sign of life [five (5) years]; sample [one percent (1%)]; review window [thirty (30) days], new key within [seven (7) days]).

### **OL-9 — Petition Intake Parameters: changed and added points** *(merged Annex; changes `PROPOSED (needs 60%)`)*
* **Point 2 (note):** the co-signer share stays max(3, ⌈2%⌉) under the canon ceiling of five percent (Art. 4.3.5).
* **Point 3 (added bullet):** a petition placed on the agenda is heard within an allotment of [one (1) hour] of each member's time; merged petitions are heard together; a body may extend a hearing by procedural vote, counted against the next session's slots.
* **Point 7 (first bullet replaced):** "complex" status is certified by one third of the jurors (Art. 4.4.2).
* **Point 8 (new): Excusal.** An excusal lasts as long as the ground the person certifies; the person may end it at any time; a lasting ground is re-certified by the person every [two (2) years].
* **Point 9 (new): A void act (Art. 4.1.3).** An outside panel of three rules whether a member accepted finance, nomination, instruction or reward from an association. If so, the member's seat passes to an alternate of the same stratum, and a decision is taken again where the member's vote changed its result.
* **Point 10 (new): Repeated decrees (Art. 4.5.3).** "The same matter" means the same named danger, or the same resources or area, whatever the wording. The twelve months run back from the new decree to the end of any earlier decree on the same matter. A disputed case is a check of form by an outside panel of three within [forty-eight (48) hours]; the decree waits meanwhile.
* **Point 11 (new): Counting (Art. 4.5.4).** Examples: 60% and 75% are 9 and 12 of 15, and 61 and 76 of 101; more than half is 8 of 15 and 51 of 101.
* **OL-9.9 (added):** a Second Reading petition that reaches the co-endorsement share takes the next agenda slot without the lottery.
* **OL-9.13 (adopted, SIM-QA-18 section 11.6, with D-1f):** as drafted, applying to the Continental Governance Chambers and the Global Commons Assembly; halls at most [fifteen (15)], each of at least [fifty-one (51)] members, or [thirty-one (31)] in a body of 301; postponement at most [seventy-two (72) hours]; a cut-off hall's signed tally counted within [seven (7) days].

### **OL-13 to OL-21** *(SIM-QA-22 section 8.9, entered as drafted there with the values below; only changed points are written out)*
* **OL-13, Amendment Procedure:** cooling period [eighteen (18) months] (point 1); a failed text returns no sooner than [two (2) years] (point 5). Unchanged otherwise.
* **OL-14, Inter-Basin Forum:** seated within [seven (7) days], rules within [twenty-one (21) days] (point 2). Unchanged otherwise.
* **OL-15, Vulnerability Disclosure, point 2 (replaced):** "The maintainers of the affected system fix it within [thirty (30) days] where it serves Tier 1, and within [ninety (90) days] otherwise; the flaw is then published in full."
* **OL-16, Synthetic Media, point 4 (new):** "Media offered as evidence to any assembly or jury carries a verifiable record of its origin, which need not name its author; it is audited under Art. 8.4.5."
* **OL-17, Assisted Dying Safeguards:** reflection period [ninety (90) days], shortened for an untreatable condition near death (point 1). Unchanged otherwise.
* **OL-18, Anti-Ostracism:** as drafted.
* **OL-19, Extraction Governance, point 6 (new): Transition.** "Point 4 binds the commons' own operations from its adoption. Material obtained through the External Trade Interface (Art. 9.3) is drawn first from recovered sources; imports that come from human deep extraction or toxic leaching are reported each year with a plan to end them."
* **OL-20, Rulings and Pilots:** pilot at most [twelve (12) months] (point 3). Unchanged otherwise.
* **OL-21, Knowledge Never Made Public:** as drafted.

### Roadmap entry for D-8 *(for `roadmap/roadmap.md`, new section after Phase 3)*
> **Accession of States and Regions (outlook, not a plan).** **Legacy arsenals at accession.** A state or region that accedes hands its nuclear, chemical and biological arsenals to joint custody teams of its own former technical staff and members drawn by lot from other regions; no single person or authority keeps launch capability. Warheads are separated from delivery systems first, under open monitoring. Fissile material is diluted into civil fuel or immobilised; chemical and biological agents are destroyed under verification. Infrastructure is delivered in step with verified transfers. Arts. 8.1.3 and 8.1.4 bound every step.

---

## Conflicts with other groups

1. **Amending body (SIM-QA-35 / SIM-QA-42 group).** A draft of Art. 4.5.5 seen in the shared scratch folder extends my D-1 text with a transitional clause (who amends before a Global Commons Assembly is seated; no change to Chapter I; terms for expansions), about 95 more words. With it Chapter IV reaches about 2,390, about 90 over the 2,300 target. My preference: keep Art. 4.5.5 as the D-1 text and put the transitional clause in Chapter IX (the transition chapter, 817 words), or in Organic Law under a one-line bound. The integrator decides.
2. **Group A (Chapter I).** (a) D-41.4: my preferred reading and wording are under D-41.4. (b) D-4, D-5 and the Art. 1.4.1 language phrase are drafted here (+54) but placed and counted by group A. (c) Art. 4.5.1 still lists "expansions (never diminutions, Article 1.7) of fundamental rights" at 75%, and D-1 reads them as amendments; if D-35.2 closes Chapter I absolutely after the lock, that phrase must change in the same merge. I kept the Part D wording and did not decide it.
3. **SIM-QA-33 (non-physical harms).** Profiling of a person (Art. 3.4.4 as widened), ledger fraud and shift fraud must be on its list. Art. 8.4.4 gives tribunals jurisdiction "exclusively over physical assault, somatic violation, enclosure, or ecological poisoning"; without a change there, the crime of Art. 3.4.4 has no forum.
4. **SIM-QA-37 (who restrains).** The D-3 sentence is theirs to reword; my fallback is the docket text. They also own the open time bound C-2 for "separation from immediate danger" (my suggestion: it ends within [six (6) hours] unless validation under Art. 8.5.3 is sought).
5. **SIM-QA-31 (AI and robots).** Chapter VII is at exactly 1,000 after this file. Their draft seen in scratch places working machines in Chapter VI (Art. 6.7), which avoids the clash; any text they add to Chapter VII needs words freed elsewhere.
6. **SIM-QA-36 and SIM-QA-43.** OL-[F1] point 8 relies on a person named in advance (SIM-QA-36 point 4); Art. 7.4.5 relies on a "legal representative" whose rules belong to SIM-QA-43 (adults who cannot decide).
7. **SIM-QA-38 / SIM-QA-30 (Chapter X).** My Art. 10.3.3 keeps the master's merged sentence "Decoupling never withholds what Tier 1 requires". Any other group editing Art. 10.3 should start from the text above.
8. **SIM-QA-25 (children).** The young person's secret at fourteen (OL-22 point 7) should be read against Art. 1.7.3 and the forum for a child's voice.
9. **SIM-QA-34 and SIM-QA-39.** Art. 3.4.4 is widened from "individual domestic profiling" to "profiling of a person, by anyone". Aggregate wastewater analysis (SIM-QA-39) and the device-kept energy limit (SIM-QA-34, conflict 5) stay lawful, since neither describes one person.
10. **Group C.** D-15 option, not decided here.
11. **SIM-QA-40 / SIM-QA-42 (transition, Foundation).** OL-[F1] point 13 (what is not held cannot be handed over) is the answer to state access during the transition; Swiss counsel should read it with SIM-QA-42.

## Readings advised before the notarial lock
* Data-protection lawyer and privacy specialist: Art. 7.4.6, OL-[F1], Art. 7.4.5, OL-22, the Register rules of Art. 4.4.6.
* Cryptographer: proof held by the person (OL-[F1] point 4), escrowed links (point 6), sealed draws (OL-22, OL-9.7 extended point 11).
* Deliberative-democracy practitioner: secret votes and unnamed members (Art. 4.3.1), linked halls (OL-9.13), the one-third certification of complex proposals.
* Language-education specialist: Art. 5.3.3.
* Security-disclosure practitioner: OL-15.
* Palliative-care clinician: OL-17.
* Child-rights practitioner: OL-22 point 7.
* Arms-control reader: the D-8 roadmap entry.
* Swiss counsel: OL-[F1] point 13 with SIM-QA-42.
* SIMONE (synthetic): petition capacity with one-hour dockets; field data from the first seed nodes.
