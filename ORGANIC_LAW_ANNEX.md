# **O.N.E. ORGANIC LAW ANNEX**
## *Technical Implementation Standards Beneath the Living Constitution*

**Status:** `[STATUS: CANONICAL_MERGED]` (2026-10-30) — Anchored by Living Constitution Art. 10.6.4 and reviewable under Art. 4.6. Compiled under dockets `SIM-QA-10`, `SIM-QA-11`, `SIM-QA-15`, `SIM-QA-17`; see [`oasis/sim_resolutions_qa.md`](oasis/sim_resolutions_qa.md).
**Author Persona:** Kyberlex (`kyberlex@proton.me`)

---

### **Purpose and Legal Rank**

The Living Constitution states *what* must be guaranteed (functional requirements). This Annex states *how* it is currently achieved (technologies, parameters, intervals). Separating the two keeps the Constitution technology-neutral and stops engineering details from being frozen behind the 75% supermajority, or behind the absolute entrenchment of Chapter I (Art. 1.7).

1. **Enactment and amendment:** a sixty percent (60%) qualified majority of the competent assembly (Bioregional Assembly for bioregional standards; Global Commons Assembly for planetary and Sol standards).
2. **Ratchet rule:** an Organic Law may strengthen but never weaken the constitutional guarantee it implements.
3. **Review:** any Organic Law can be challenged before a Constitutional Review Jury (Art. 4.6).
4. **Evidence rule:** every quantitative parameter must cite a reproducible source or be explicitly labelled `PROVISIONAL — UNVERIFIED`.

---

### **OL-1 — Biosecurity Interlocks for Biological Synthesis Hardware** *(implements Art. 1.4.3)*
1. Every nucleic-acid synthesis device in the commons runs firmware that screens each requested sequence against the public hazard registry before transcription and refuses matches.
2. Firmware is open-source and bit-for-bit reproducible (Art. 7.3). Its signing keys are dispersed by threshold multi-party computation (Art. 7.4).
3. Devices are tamper-evident: any opening or bypass of the screening path leaves physical evidence and permanently disables synthesis until the device is re-certified.
4. The registry is public, versioned, and limited to sequences of verified mass-casualty potential. It is curated by a rotating sortition panel with rival expert testimony (Art. 4.4), never by a standing agency.
5. **Barred classes of research** *(moved from Art. 1.4.3 on 2026-11-20; `PROPOSED (needs 60%)` as to form, the content is the former constitutional text)*: synthetic self-replicating lethal pathogens; mass neurological agents; radiological weapons. A class is added only on certification by rival expert panels (Art. 4.4). No amendment of this Annex lifts the bar of Art. 1.4.3 on research that produces agents or devices able to cause mass death or irreversible harm to the biosphere.
6. **Access to the Heretic's Commons** *(moved from Art. 1.4.3 on 2026-11-20)*: where requests exceed capacity, time is allocated by transparent rotation among applicants, drawn by lot, without ideological screening.

### **OL-2 — Fabrication Slot Anti-Brokerage Parameters** *(implements Art. 3.3.3)*
1. Grace period before an unused high-demand slot is forfeited: **15 minutes** (`PROVISIONAL`, inherited from the SIM-QA-04 game simulation).
2. Repeated-booking dampening: the priority weight of the *n*-th booking by the same person within a rolling 30-day window is 1/n² (quadratic dampening).
3. Execution-Equals-Publication: toolpaths and machine programs executed on communal machinery are published to the open commons. *Open question:* add a personal-artwork exemption period, to reconcile this rule with Art. 2.2.1 (inviolable personal creative works)?

### **OL-3 — Stationary Energy Storage Qualification** *(implements Arts. 3.5.2, 6.2.2)*
Currently qualifying technologies (list reviewed every five years):
* Lithium iron phosphate (LFP) and sodium-ion electrochemical cells.
* Flow batteries free of monopolized scarce minerals.
* Mechanical storage: pumped hydro and gravity systems.
* Thermal storage: sand, rock, or molten-salt heat banks.

Excluded: cobalt-dependent chemistries in stationary use. Every qualifying system must carry hardware-level thermal-runaway and cold-charge interlocks; see docket `SIM-QA-14`.

### **OL-4 — Municipal Fabrication Workshop Baseline** *(implements Art. 6.3.2)*
Reference equipment set:
* Computer Numerical Control (CNC) milling.
* Precision lathes.
* Laser or plasma cutting.
* Induction forging.
* Additive manufacturing (polymer, and metal where exergy budgets allow).

### **OL-5 — Telecommunications Bands and Links** *(implements Art. 6.4.2)*
Reference physical layers:
* Wireless mesh in licence-exempt bands.
* Line-of-sight free-space optical links.
* Directional microwave relays.
* Sub-gigahertz long-range low-power telemetry (e.g. chirp-spread-spectrum radio).

Reserved emergency channel plan: to be defined, linked to open question 1 of `SIM-QA-09`.

### **OL-6 — Ambient Safety Telemetry Purge Interval** *(implements Art. 8.2.2)*
Non-trauma acoustic buffers are purged at intervals of **≤ 500 ms**. Edge devices must prove the purge cycle through open firmware and an independent audit (Art. 3.4.5 split-sample principle applied to code).

### **OL-7 — Transitional Interdiction Means** *(implements Art. 8.1.4)*
1. Permitted means in inhabited or mixed perimeters:
   * directional radio-frequency and optical jamming;
   * high-power microwave disruption of electronics;
   * passive tensioned mesh canopies;
   * entangling capture nets.
2. Prohibited in inhabited or mixed perimeters: explosive or fragmenting effectors, and ionizing effectors.
3. **Human exposure:** emitters must keep public-space field strengths within internationally recognized non-ionizing radiation protection limits. The claim made in the `SIM-QA-09` dossier, that high-power microwave pulses cause "< 0.1 °C transient" tissue heating and are therefore harmless, is `PROVISIONAL — UNVERIFIED` and may not be relied upon until supported by reproducible measurements.
4. **Targeting:** autonomous engagement is limited to uncrewed machines and projectiles. Classifiers that cannot exclude crewed vehicles or persons with high confidence must hand the decision over to human authorization.

### **OL-8 — Deep-Space Engineering Parameters** *(implements Arts. 10.5.3, 11.1.1, 11.3.1, 11.4.3, 11.6.2)*
1. **Solar flux regulation (reference design):**
   * Passive diffractive occulting arrays at the Earth–Sun L1 point.
   * Keep-alive authorization beacons; a lapse longer than **14 days** triggers passive radiation-pressure feathering.
   * Gradual dispersal over **36 months** (`PROVISIONAL`).
2. **Habitat atmosphere reference:** ≈ 21% O₂ / 78% N₂ at nominal sea-level total pressure, or equivalent physiologically safe partial pressures for reduced-pressure habitats.
3. **Reference refinement assets:**
   * vacuum induction furnaces;
   * centrifugal smelters;
   * solar concentrators;
   * silicon zone-refining arrays.
4. **Orbital immune system (reference design):**
   * Infrastructure: phased-array laser stations and autonomous interceptor tugs.
   * Peacetime use: solar-sail propulsion and debris removal.
   * Safety: analog geometric blinders that dump beam power when the pointing vector enters a **15°** exclusion cone around any registered inhabited body or habitat (`PROVISIONAL`).

### **OL-9 — Petition Intake Parameters** *(implements Arts. 4.2.1, 4.3.5; source: `SIM-QA-11`, synthetic model, `PROVISIONAL`; points 2, 3 and 7 changed and points 8 to 13 added 2026-12-15, source `SIM-QA-18`, `SIM-QA-19`, Chapter IV Part D, `PROPOSED (needs 60%)`, decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`; point 9 completed and points 14 to 17 added after assembly 2026-12-15 from the docket drafts OL-9.9, OL-9.7 extended, OL-9.10, OL-9.11 and OL-9.12 (`SIM-QA-18`, `SIM-QA-19`, `SIM-QA-20`), `PROPOSED (needs 60%)`)*
1. **Endorsement allowance:**
   * 9 civic attention tokens per adult per quarter;
   * *k* endorsements (authored or co-signed) cost *k*² tokens;
   * tokens are non-transferable and have no monetary form.
2. **Thresholds:**
   * co-signers required = max(3, ⌈2% of constituents⌉);
   * fast lane: petitions endorsed by 10% of constituents are heard first;
   * both are recalculated whenever the register changes.
   * the co-signer share stays max(3, ⌈2%⌉) under the canon ceiling of five percent (Art. 4.3.5).
3. **Agenda slots:**
   * fixed per session by a 50%+1 procedural motion, within a juror-hour budget of roughly ≤ 15 h per juror per week;
   * unused slots stay unused.
   * a petition placed on the agenda is heard within an allotment of [one (1) hour] of each member's time; merged petitions are heard together; a body may extend a hearing by procedural vote, counted against the next session's slots.
4. **Lottery:**
   * an endorser backing *k* petitions adds weight 1/*k* to each;
   * the draw uses the public verifiable random beacon of the sortition protocol;
   * unscheduled petitions leave the pool after 13 weeks and may be renewed.
5. **Triage Panel (3):**
   * drawn monthly, under the hiatus rules of Art. 4.3.3;
   * mandate limited to format checks and merging requests that ask for the same action;
   * authors may un-merge by petitioning the council;
   * all triage decisions are logged publicly;
   * any judgment on merit is an impeachable offense under Art. 4.3.4.
6. **Appeal:**
   * one appeal per party per ruling;
   * appeals are counted against the receiving panel's slot cap.
7. **Rival expert panels (Art. 4.4.2):**
   * "complex" status is certified by one third of the jurors (Art. 4.4.2);
   * the number of proposals per session that may require rival panels is capped.
8. **Excusal** *(added 2026-12-15)*: an excusal lasts as long as the ground the person certifies; the person may end it at any time; a lasting ground is re-certified by the person every [two (2) years].
9. **Second Reading (Art. 4.3.6)** *(first three bullets: `SIM-QA-19` section 9.1, K = 12 of 15 by maintainer decision 2026-11-12, entered after assembly 2026-12-15; last bullet added 2026-12-15)*:
   * the re-examination is held after the lot has replaced [twelve (12)] of the Council's fifteen (15) members, counted from the adoption of the decision;
   * the request window is [thirty (30) days] from the adoption of the decision;
   * the reading is held at the Council's first session after the twelfth replacement; the date is set by this rule, never by the requester;
   * a Second Reading petition that reaches the co-endorsement share takes the next agenda slot without the lottery.
10. **A void act (Art. 4.1.3)** *(added 2026-12-15)*: an outside panel of three rules whether a member accepted finance, nomination, instruction or reward from an association. If so, the member's seat passes to an alternate of the same stratum, and a decision is taken again where the member's vote changed its result.
11. **Repeated decrees (Art. 4.5.3)** *(added 2026-12-15)*: "the same matter" means the same named danger, or the same resources or area, whatever the wording. The twelve months run back from the new decree to the end of any earlier decree on the same matter. A disputed case is a check of form by an outside panel of three within [forty-eight (48) hours]; the decree waits meanwhile.
12. **Counting (Art. 4.5.4)** *(added 2026-12-15)*: examples: 60% and 75% are 9 and 12 of 15, and 61 and 76 of 101; more than half is 8 of 15 and 51 of 101.
13. **Sessions in person in linked halls (Art. 4.3.2)** *(SIM-QA-18 section 11.6 with D-1f, adopted 2026-12-15)*: applies to the Continental Governance Chambers and the Global Commons Assembly.
   * A session in person is held in regional halls linked together, not in one place. Every member sits in a hall; no member takes part from elsewhere.
   * Halls number at most [fifteen (15)] and each seats at least [fifty-one (51)] members, or [thirty-one (31)] in a body of 301; a member sits in the hall nearest their residence that meets this size, assigned by rule, never chosen.
   * Every hall sees and hears every other hall in real time; any member may speak to the whole body from their hall; small-group deliberation is in groups drawn by lot across halls, over the link.
   * Final votes are cast in the hall, in a protected civic booth, and tallied across halls on a public signed count.
   * If a hall loses the link, the vote is postponed for at most [seventy-two (72) hours]; after that the members of the cut-off hall vote in their hall, and their signed tally is counted when it arrives within [seven (7) days]. A vote is never taken without a hall that is reachable.
14. **Practitioner Register and Evidence Panels (Arts. 4.4.2, 4.4.6)** *(docket label OL-9.7 extended; `SIM-QA-20` section 11.4 points 1 to 12 with section 11.8 (K-2, K-1, K-3, K-4, Z-2, Z-4: point 8 changed, points 13 to 16 added); points 17 to 27 from section 6 and the clauses moved out of Arts. 4.4.2 and 4.4.6 by the Y-13 split accepted 2026-11-13; entered after assembly 2026-12-15)*:
   1. **Pseudonym.** Every entry is created under a pseudonym generated by the Register. The holder may attach a name at any time and remove it later from future records; no record infers or links a name the holder has not attached.
   2. **Withdrawal.** Withdrawal takes effect at once: the entry enters no further draw, and its sealed evidence is deleted after [the end of any pending audit or challenge, and at most ninety days]. A trace that reveals nothing about the entry stays public so that past draws can still be verified. Briefs already signed stay public under the case pseudonym.
   3. **Sealing.** All filed evidence, model outputs, challenges and rulings are sealed. Drawn juries see what their task requires, and no more. Published as aggregates, with a minimum cell of [ten (10)]: filings, admissions, verifications, re-checks and challenges per category, kind of evidence, bioregion and language; refusals of confirmation per school; the share of each category's pool by source.
   4. **Attestations.** An attestation states dates, kind of work and quantities, never content, condition or diagnosis. A signer is proven to be a real person without being named, and is notified under seal when a filing cites their signature. Clients and recipients called as factual witnesses are heard in closed session; their identity is never published.
   5. **Diplomas.** On request, the issuing school or its successor archive confirms to the Register that the holder of a pseudonym holds a stated diploma, without publishing the name. The school keeps no record of the request beyond the confirmation itself.
   6. **Place.** Residence is proven at the draw for the bioregion concerned and never stored. The draw result states only that the local and outside shares are met.
   7. **Case pseudonyms.** A drawn member receives a pseudonym for that case. Release from rosters is recorded as civic service, without stating which body or case. A drawn jury may link a member's cases to check hiatus, repeat service and challenges.
   8. **Machine pre-check.** An open model meeting Art. 7.2 compares the filed evidence with the written criteria and returns only "meets" or "to be verified", citing for each criterion the document and passage it relied on. Signatures, dates and counts are checked by ordinary auditable code. A "meets" whose cited passage does not show the fact is void. Where no model meets Art. 7.2, every filing goes to the jury. Share of "meets" admissions re-checked by a drawn jury: [one in five]. The model and its settings are tested in public on synthetic filings, injected text included, before first use and after every change; results are published. For the sealed Register, Art. 7.5.3 is met by open code and model, comprehension by the drawn jury, and these public tests.
   9. **Waiting period.** An entry becomes eligible for draws [six months] after filing, whatever the route, and never for a proposal published before it was filed.
   10. **Replicas.** The Register is replicated across watersheds so that no single site or key controls it; signing keys are dispersed under Art. 7.4. A replica cut off from the others can still run a verifiable draw; after a partition, replicas are reconciled by the union of entries, and entries admitted during the partition are open to re-check.
   11. **Verifiable draw on sealed entries.** Each sealed entry is published as a commitment that reveals nothing about it. The draw uses the public random beacon over the committed pool. A drawn jury verifies, on a sample, that the filters were applied to the sealed content.
   12. **Re-check requests.** Anyone may ask a drawn jury to re-check an entry on a stated ground; one request per ground per requester; a dismissed request bars the same requester on the same ground.
   13. **Cycle exclusion.** At each draw, code inside the seal excludes from being drawn together any entries joined by a closed cycle of attestations of up to four (4) entries. The code returns no output except the exclusion, keeps no record of the cycles, and its result is used for nothing else. The exclusion is part of the diversity-of-source filter and is relaxed with it.
   14. **Blind conflict check.** Before a panel sits, each party may file once a list of at most [twenty (20)] names. The jury compares the list with the sealed identities of the drawn members, replaces any member named, and answers only "one or more excluded" or "none".
   15. **Audit of juries.** A second drawn jury re-examines [one in twenty] rulings on admission, re-check and challenge, under seal. Outcomes per jury and per category are published as aggregates.
   16. **Public record and the Register.** An answer given on the public record under Art. 4.4.4 refers to Register evidence only as "criteria met" or "not met".
   17. **Admission criteria.** Criteria per category are enacted by the Global Commons Assembly (Arts. 10.6.1, 10.6.4) on the brief of its own Evidence Panel, dissent annexed. They are documentary thresholds only, with the thresholds for the three kinds of evidence set together and the same structure for every category. A change takes effect after twelve (12) months and never removes an entry already admitted (Art. 4.4.6).
   18. **Categories.** Subject categories are listed in this Annex; a new one is proposed by petition (Art. 4.3.5). A new category inherits the pool of its parent category until it reaches the minimum pool of point 24.
   19. **Kinds of evidence.** Evidence is a signed, tamper-evident record (Arts. 7.3, 7.4), with no named ledger technology. The three kinds are: a verifiable work, such as an open design with its history or an installation that exists; an attestation signed by the party that received the work, never by peers; a diploma recorded by the school that issued it. Attestations exchanged between two applicants in the same category do not count.
   20. **One entry per person.** Each living person holds at most one entry, proven by Zero-Knowledge Proof-of-Personhood (Art. 7.4.4).
   21. **Filters at the draw (Art. 4.4.2).** *Subject matter:* drawing from the categories the jurors name. *Place:* [one third] of seats from the bioregion concerned, rounded up, the rest from outside it, with at least one (1) seat each way. *Hiatus:* excluding anyone in hiatus for that subject matter under Art. 4.3.3, counted on the length of the panel's service. *Conflict of interest:* excluding residents of the proposing node and of any node that filed a formal objection before the draw was announced, anyone who signed a contribution to the proposal, and anyone whose admission rests on evidence issued by either side. *Diversity of source:* no two members admitted on evidence from the same school or the same attesting party. Residence is checked by a proof that reveals only that the person does not reside in the excluded nodes.
   22. **Panel size.** An odd number, at least [three (3)] per discipline involved, and at least [five (5)] on matters under formal objection.
   23. **Writing and languages.** The panel works in writing. Each member's text in their own language is the authentic version; translations are made by interpreters drawn by lot from the Register under the same rules and annexed beside the originals.
   24. **Relaxation.** Where the filtered pool is below [nine (9)] practitioners, filters are relaxed in this order only, each step logged: place shares, then diversity of source, then hiatus. The conflict-of-interest filter is never relaxed.
   25. **Continuity.** A panel on a matter already briefed states what it confirms and what it revises in the earlier brief, and why.
   26. **Challenge juries.** A challenge jury has [fifteen (15)] citizens drawn from outside the field; anyone may challenge an entry once on each ground, and the entry stays eligible while the challenge is pending.
   27. **Disparity review.** A disparity in the published share of filings sent to verification, by kind of evidence, category, bioregion or language, above [a threshold not yet set], triggers review of the criteria or of the model.
15. **Raised hours for a named complex matter (Art. 4.3.2)** *(docket label OL-9.10; `SIM-QA-18` section 9.2, point 2 as changed in section 10.2 and confirmed 2026-11-13 (Y-4); entered after assembly 2026-12-15)*:
   1. **What may be raised.** The weekly service share of the members of one body, for one named matter certified complex under point 7. Nothing else: no raise for a session, a backlog or a theme.
   2. **Decision.** Sixty percent (60%) of seated members; the vote may be taken remotely (point 16 (b)). The vote names the matter, the raised share, the start date and the end date.
   3. **Ceiling.** The raised share never exceeds twice the tier's share, nor three quarters (75%) of a full working week. With the shares of 15 seats 10%, 101 seats 20%, 301 and 1,001 seats 50%: at most 20% (8 h), 40% (16 h), 75% (30 h) and 75% (30 h). No raise makes service full-time.
   4. **Duration.** One raise lasts at most [eight weeks] and may be renewed once for the same matter by a new 60% vote. No member serves more than [one third] of their drawn mandate under raised hours, all matters together. A raise never changes the sealed mandate length (Art. 4.2).
   5. **One at a time.** At most [one] raised matter per body at a time. Decisions that serve one project count as one matter (the one-project rule of OL-10 point 4); the Triage Panel (point 5) applies it as a check of form.
   6. **Release and care.** Release from routine labor rises in proportion from the start date. Domestic and care replacement for the added hours is arranged before the start, and the start is at least [fourteen (14) days] after the vote.
   7. **Members who cannot take the added hours.** A member who cannot, on the excusal grounds of Organic Law (illness, bereavement, non-replaceable care), self-certifies, keeps the seat and the vote, and serves the ordinary share. The added hours are for inquiry and reading. The final deliberation and the vote on the matter are held at a session in person on the ordinary schedule, open to every member.
   8. **Known before acceptance.** Every summons states the tier's share and this ceiling, so the worst case is known before a citizen accepts.
   9. **Published.** For each body: raises voted, hours, number of self-certifications. Never by person.
   10. **Not for emergencies.** Emergency decrees (Art. 4.5.3) do not use this procedure.
   11. **Above the ceiling.** A matter that needs more is carried across mandates by continuous renewal (Art. 4.2) or split into named parts. It is never handed to staff (Art. 4.3.4).
16. **Votes that may be taken remotely (Art. 4.3.2)** *(docket label OL-9.11; `SIM-QA-18` section 10.2, decisions X-5 and X-10 of 2026-11-13; entered after assembly 2026-12-15)*: a closed list.
   * (a) certification of a matter as complex (point 7; Art. 4.4.2);
   * (b) a raise of hours for a named complex matter (point 15);
   * (c) a vote of a council to raise a classification challenge (OL-10 point 8);
   * (d) routine scheduling and procedural motions at more than half (Art. 4.5.3);
   * (e) ratification of an emergency decree (Art. 4.5.3).
   Every other vote that needs 60% or 75% is a decision of substance and is taken only at a session in person. A vote is on the list only by its kind, never by a body's own description; a disputed case is a check of form for the Triage Panel (point 5) and, failing that, goes in person. Remote final votes are cast in a protected civic booth (Art. 4.3.2).
17. **Service by lot outside a tier share (Art. 4.3.2)** *(docket label OL-9.12; `SIM-QA-18` section 11.4, decisions Y-6 and Y-7 of 2026-11-13; point 5 as decided 2026-11-16 (Z-1, `SIM-QA-20` section 11.8 K-8); entered after assembly 2026-12-15)*:
   1. **Who.** Members of panels of three drawn per dispute or request (mediation, classification, certification, evacuation re-authorization), interpreters drawn by lot (Art. 4.4.2), members of the Triage Panel (Art. 4.3.5, point 5), and members of challenge and verification juries (Art. 4.4.6) serve under Art. 4.3.2. Evidence Panel members are covered by Art. 4.4.2.
   2. **Hours counted.** Hours actually served are counted: sittings, travel to a session in person, site checks, and reading of the file. Reading is counted by a fixed allowance per file set in advance for each kind of panel, never by tracking what a member reads.
   3. **Release and care.** Release from routine labor and replacement of domestic and care support follow the hours counted, as for every drawn member. They hold no tier share.
   4. **Triage Panel.** Its monthly term carries a ceiling of [six (6) hours a week]; petitions above what that allows wait for the next session's lottery, never for a longer Triage term. The hiatus of Art. 4.3.3 applies to the monthly term.
   5. **Ledger.** Hours served on a panel called by another node or bioregion are transferred to the release ledger of the calling bioregion in aggregate per period, without naming persons or cases.

---

### **OL-10 — Internal Matters of Nodes Below the Council Threshold** *(implements Arts. 4.2.1, 4.2.2; source: `SIM-QA-21` section 8.2, H2 and the 150 / 120 threshold accepted in principle 2026-11-12, point 8 aligned with the one rule for outside panels 2026-11-13 (X-1, X-3); points 9 and 10 from section 6 and the Y-13 split accepted 2026-11-13; `PROPOSED (needs 60%)`; entered after assembly 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. **Rank and enactment.** OL-10 is a planetary standard, enacted and amended by the Global Commons Assembly under the Annex rules (60%, ratchet rule). A Bioregional Assembly cannot narrow it; it sets only the envelopes of point 3.
2. **The list (closed).** A matter is internal only if it falls under one of:
   * (a) **work rosters** for tasks performed inside the node by its residents;
   * (b) **water** drawn, stored, treated and distributed inside the node, within the node's envelope;
   * (c) **food growing** on land held in usufruct by the node or its residents;
   * (d) the **local energy grid**: generation, storage and distribution on the node's side of its connection point;
   * (e) **allocation of free dwellings** in the node's housing stock, under the usufruct rules of Chapter II and the Civic Housing Pool;
   * (f) **settling of newcomers**: the order and manner of settling people the basin's carrying-capacity status already admits (Art. 10.4.2): which dwelling, which rosters, which introductions. Never whether a person may reside.
3. **Envelopes.** For each of the four conserved flows (energy, water, food, compute) the Bioregional Assembly fixes each node's envelope: the net import from, and net export to, the rest of the bioregion over a rolling twelve months. Envelopes follow one published formula for every node of the bioregion; a change that applies to one node only is a decision concerning that node alone and open to the appeal of Art. 4.2.1. An envelope never falls below what the Tier 1 provision and the 2,200 kcal/day floor require for the node's residents.
4. **The flow test.** A listed matter stays internal only if the decision:
   * (a) is met from the node's own stocks and its envelope;
   * (b) changes the node's projected twelve-month net import or export of any conserved flow by no more than [5%] of the node's consumption of that flow;
   * (c) together with every other internal decision of the previous twelve months, changes it by no more than [10%], and never past the envelope.
   Decisions that serve one project are counted as one decision, whoever proposes them.
5. **Exclusions (never internal, whatever the list says).**
   * the three reserved grounds of Art. 10.1.4: pollution leaving the node, abstraction from or discharge into a shared aquifer or watercourse beyond the envelope, invariant rights;
   * any decision on the closed list of irreversible decisions (OL-11);
   * refusal, delay or conditioning of residence, and any rule binding people who do not reside in the node;
   * node boundaries, which follow the watershed register and change only by the Bioregional Assembly.
6. **Presumption.** A listed matter is presumed internal. Whoever claims it is shared bears the burden, on the node's open flow ledger or, where the node has no meters, on estimates made by a published method. A matter not on the list is presumed shared.
7. **General rules of the centre.** A rule of the centre council on a listed matter does not bind the node. Only the Constitution, Organic Law and the envelopes of point 3 bind it on listed matters.
8. **Classification dispute.**
   * *Who may raise it:* any adult resident of the node; the centre council by a 60% vote; a Guardian of the Biosphere (Art. 10.2.2). One challenge per party per matter, counted against the endorsement allowance of OL-9.
   * *Window:* from the proposal until [thirty (30) days] after the decision.
   * *Who rules:* a **Classification Panel** of three (3) citizens drawn for this dispute and dissolved when it rules, under the rule for outside panels (Art. 4.2): from nodes that are neither a party nor in the draw pool of a party, so neither the node nor the centre nor the centre's draw pool. For a founding node with no centre, drawn from the nearest other nodes.
   * *Mandate:* the panel rules only on whether the matter is internal under points 2 to 5, on the ledger, within [fourteen (14) days]. A ruling on the merits is void and an impeachable offense (Art. 4.3.4), as for the Triage Panel (OL-9 point 5).
   * *Appeal:* one appeal per party to the cross-watershed blind panel of fifteen (15); appeals on the same ruling are joined; that ruling is final for the matter.
   * *Meanwhile:* the body favoured by the presumption may carry out reversible measures; anything that cannot be undone waits. A measure later ruled outside its competence is undone at the cost of the node or the centre that took it, counted against its envelope.
   * *Register:* rulings are published. A later panel follows an earlier ruling on the same kind of matter unless the measured flows differ. A ruling stops binding after [twenty-four (24) months] unless a new challenge confirms it.
9. **Quorum of the assembly (Art. 4.2.1).** Thresholds are counted on votes cast. The quorum is [one third] of adult residents for matters at more than half and at 60%, and [one half] for matters at 75%.
10. **Council threshold (Art. 4.2.2).** A Neighborhood Sortition Council is constituted when a node sustains [one hundred and fifty (150)] adult residents for twelve months, and dissolved into the assembly of Art. 4.2.1 only after twelve months below [one hundred and twenty (120)].

---

### **OL-11 — Closed List of Irreversible Decisions** *(implements Art. 4.3.6 and OL-10 point 5; source: `SIM-QA-19` section 9.2, guards accepted 2026-11-12; point 5a by maintainer decision 2026-11-13 (I-3), at every tier (Y-5); point 6 aligned with the one rule for outside panels 2026-11-13 (X-1, X-3); `PROPOSED (needs 60%)`; entered after assembly 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. **Rank and enactment.** OL-11 is a planetary standard, enacted and amended by the Global Commons Assembly at 60%. No Bioregional Assembly, council or node may add or remove an item or change a threshold. A change takes effect twelve months after enactment and never applies to a decision adopted before it.
2. **What the list does, and nothing else.** The list has two procedural effects only:
   * (a) a listed act in a decision of a Neighborhood Sortition Council under a second-reading request does not begin until the second reading (Art. 4.3.6);
   * (b) a listed decision is never an internal matter of a node below the council threshold (OL-10 point 5).
   The list does not define irreversible harm for the precaution rule of Art. 4.4.5 or the reserved grounds of Art. 10.1.4. Those apply in full whether or not a decision is listed.
3. **The list (closed).** A decision is listed only if it falls under one of these items and reaches its threshold:
   * (a) **Demolition:** demolition or permanent removal of a habitable dwelling, or of any building of more than [50 m²] floor area. *Not:* repair or refurbishment that keeps the structure; removal of a structure built as temporary less than [two years] earlier.
   * (b) **Felling of mature trees:** felling of any tree with a trunk diameter of at least [40 cm] at 1.3 m above ground; felling of at least [10] trees of [20 cm] or more; clearing of more than [0.1 ha] of woodland. *Not:* coppicing, pollarding, and woodlot or orchard rotation under a management plan adopted earlier by the competent body (the plan itself is listed when it is adopted, if it reaches a threshold).
   * (c) **Extraction:** opening or extending a quarry, mine or pit; any withdrawal from a non-renewable stock, fossil groundwater included. *Not:* withdrawal from a renewable aquifer within the node's envelope; reuse or recycling of material already extracted.
   * (d) **Irreversible habitat or aquifer change:** draining, filling or cutting off a wetland, pond or spring; permanent damming, diversion or culverting of a watercourse; sealing more than [200 m²] of unsealed soil; injection of any substance into an aquifer; release into the wild of an organism not already established there; destruction of a breeding or resting site listed in the bioregional habitat register.
   * (e) **Disposal of a commons asset:** transfer of a commons asset out of the commons; destruction or dismantling of a commons asset that the node could not rebuild from its own means within [one year]. *Not:* recycling at end of service life under certified routine maintenance; transfer to another node of the commons.
   * (f) **Heritable change:** any heritable change to a human genome (Art. 1.2.7, OL-32), whatever its scale.
4. **Aggregation.** Decisions that serve one project within twelve months are counted together against the thresholds, whoever proposes them (the one-project rule of OL-10 point 4).
5. **Never delayed by the list.** Certified routine maintenance (point 5a); repair or replacement of critical life support; emergency decrees (Art. 4.5.3). An emergency decree may carry out a listed act only where it names an immediate danger to life that the act removes; the act and the named danger are logged and open to review under Art. 4.6.
5a. **Certification of routine maintenance.** Routine maintenance is certified by the same kind of panel as point 6: three (3) citizens drawn under the rule for outside panels, for one request, dissolved when they rule. The body responsible for an asset files a maintenance plan naming the acts, places and intervals; the panel rules within fourteen (14) days only on whether each act keeps the asset in its existing function and form without reaching an item of point 3, never on the merits. A certified plan holds for [twelve months] and is published; acts within it are "certified routine maintenance" for Art. 4.3.6, for Art. 4.4.5 and for this Organic Law, at every tier. An act outside a certified plan is not routine maintenance, whatever its label. Repair of critical life support needs no prior certification; it is logged and open to the same panel afterwards. One certification request per plan; a plan refused may be filed again after correction.
6. **Certification.**
   * *Request:* by anyone entitled to request the second reading, within the same thirty-day window; one certification request per decision.
   * *While pending:* the listed act does not begin until the panel rules or the fourteen (14) days pass. The other parts of the decision take effect.
   * *Panel:* a panel of three (3) citizens drawn for this request and dissolved when it rules, from nodes that are neither a party to the matter nor in the draw pool of a party (the same rule as the Classification Panel of OL-10 point 8). For a founding node with no centre, drawn from the nearest other nodes.
   * *Mandate:* the panel rules only on whether the decision falls under an item of point 3 and reaches its threshold, on the records and, where needed, on a site check by citizens of the place drawn by lot (Art. 3.4.5). A ruling on the merits is void and an impeachable offense (Art. 4.3.4), as for the Triage Panel (OL-9 point 5).
   * *One question, one ruling:* where the same decision is before a Classification Panel under OL-10 and a certification panel under this Organic Law, the first ruling on whether it is listed binds the other.
   * *Register:* rulings are published and bind like matters for twenty-four (24) months, as in OL-10 point 8.
7. **Maximum delay.** The renewal wait of OL-9 point 9 (mean 3.5 months, 95th percentile 4.4 months; `SIM-QA-19` section 8, synthetic) plus at most fourteen (14) days.

---

### **OL-12 — Equal Protection** *(implements Arts. 1.8, 4.6; source: `SIM-QA-23` section 8.2, with the topics of section 5; maintainer decisions 2026-11-13; the longest duration of point 2 superseded by OL-25 (decision R-4, 2026-11-20); `PROPOSED (needs 60%)`; entered after assembly 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. **Standing and form of a complaint.** Any person concerned may file an equal-protection complaint; any citizen may file one against a rule that names a group. Aggregate evidence of unequal effect is gathered by a published method that identifies no one. Review rulings under Art. 1.8 are published by ground and tier.
2. **Form of the evidence (Art. 1.8.6).** Counts or shares by ground, by tier and by place, from sources that record no person's ground (Art. 1.8.5), with the method published and open to challenge. The longest duration of a restorative measure is fixed in OL-25.
3. **Interpretive rule for Art. 4.6 juries (veil of ignorance).** In applying Art. 1.8.3 and 1.8.4, the jury asks whether the rule could be endorsed by someone who did not know their own sex, gender, age, descent, language, religion or belief, origin, state of health, sexual orientation or opinion. The question guides the test of Art. 1.8.3; it is not a separate ground of nullity.
4. **Swapped-ground audit.** Each year a drawn panel of [fifteen (15)] takes a sample of [twenty (20)] Art. 1.8 rulings, rewrites each case with the ground swapped (a woman for a man, one religion for another) and all else equal, and publishes whether the reasoning of the ruling would still hold. The audit annuls nothing; it is published with the rulings register.

---

### **OL-13 — Amendment Procedure** *(implements Art. 4.5.5; source: `SIM-QA-22` D-1; points 6 to 9 from group E (D-42.7), point 10 from INTEGRATION 2.5, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. The cooling period is [eighteen (18) months] from the first vote.
2. Before the first vote the text is published with a plain-language summary (Art. 7.5) and heard with rival testimony (Art. 4.4).
3. The second vote is on the same text. Any change starts the procedure again.
4. During the cooling period, a part of the amendment that can be tested without breaching Chapter I may run as a pilot under OL-20 point 3; its results go to the second assembly.
5. If the second vote fails, the same text returns no sooner than [two (2) years].
6. **Roll of the transitional body.** The roll holds every adult resident of every federated node, from the civic registers. A federated node is one whose residents have adopted this Constitution and whose land is held under the asset lock of the Foundation or of a land trust bound to it. The draw is stratified as in Art. 4.3.1 and publicly verifiable.
7. **Minimum roll.** [One thousand (1,000)] adults on the roll, resident in at least [three (3)] nodes. Below it the body may adopt only a change that mandatory law requires; that need is shown by a published written opinion of counsel and confirmed by a panel of three drawn from nodes not concerned or, where none exists, from allied communities of the Seed-Node Compact. Where fewer than 101 adults are on the roll, every adult on it may sit.
8. **Term and service.** Members of the transitional body serve until the second vote on each change before them, or [two years], whichever is shorter; the second vote is held by newly drawn members as in Art. 4.5.5.
9. **End.** The transitional body ends when the first assembly drawn from every federated bioregion is seated. A change that has passed its first vote goes to that assembly for the second vote, after the cooling period.
10. **Organic Law in the transition** *(INTEGRATION 2.5)*. Until the first competent assembly is seated, the transitional body of Art. 4.5.5 adopts and amends Organic Law by sixty percent (60%) under the rules of this Annex. It never changes Chapter I, and changes no other chapter of the Constitution by less than the 75% Supermajority in the two votes of Art. 4.5.5.

### **OL-14 — Inter-Basin Forum** *(implements Art. 10.3.3; source: `SIM-QA-22` D-2, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. The forum holds fifteen (15) members drawn from basins that are not adjacent to either party, do not share its catchment and hold no compact with either party.
2. Either party, any affected basin, or a Guardian of the Biosphere may file. The forum is seated within [seven (7) days] and rules within [twenty-one (21) days].
3. The ruling states flows in measured quantities and is checked against the telemetry of Art. 3.4.
4. Each party first presents the other party's case; the forum disregards a presentation it finds unfaithful.
5. The forum may order compensation in physical flows, energy or infrastructure from either party or from third basins that consent, instead of a cut in flows.
6. Rulings are public and reviewable under Art. 4.6.

### **OL-15 — Vulnerability Disclosure** *(implements Art. 7.6.1; source: `SIM-QA-22` D-6, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. A finder records a sealed, time-stamped commitment to the flaw within [24 hours] in the public red-team registry.
2. The maintainers of the affected system fix it within [thirty (30) days] where it serves Tier 1, and within [ninety (90) days] otherwise; the flaw is then published in full.
3. A flaw under active exploitation is published with mitigations at once.
4. A flaw in an open standard used both by the commons and by hostile systems is reported as a flaw of the commons.
5. No one is penalised for finding or reporting a flaw in good faith; the finder is credited if they wish.

### **OL-16 — Synthetic Media** *(implements Art. 7.5.4; source: `SIM-QA-22` D-7; point 4 moved from the canon draft by group F, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. Systems of the commons that generate or alter media mark their output as synthetic in an open, technology-neutral format.
2. A record of origin states the capturing or generating system, time and any later alteration, signed under Art. 7.4.
3. No record of origin requires the identity of a person, and device identifiers are removed on request of the author except for evidence before a jury, where the jury may see them in closed session.
4. Media offered as evidence to any assembly or jury carries a verifiable record of its origin, which need not name its author; it is audited under Art. 8.4.5.

### **OL-17 — Assisted Dying Safeguards** *(implements Art. 1.2.3 and Art. 1.2.5 (f); source: `SIM-QA-22` D-9, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. A request is followed by a reflection period of [ninety (90) days], shortened for an untreatable condition near death.
2. A panel of three drawn from outside the node checks that every part of the baseline of Art. 1.3, palliative care included, is provided to the person in full, and that no economic or care pressure is present.
3. The person may cancel, pause or extend at any time.
4. *Bound (ratchet rule):* these safeguards secure that the exit is uncoerced; they never refuse a settled choice. A panel finding of pressure suspends the request only until the pressure is removed.

### **OL-18 — Anti-Ostracism** *(implements Arts. 1.4, 4.3.4; source: `SIM-QA-22` D-10, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. A person who is shut out of rosters, project collectives or allocations by an informal group may complain to a panel of three drawn from outside (SIM-QA-19 X-3); no new body is created.
2. The panel inquires into facts under Art. 8.4 and orders only restorative measures.
3. Where an allocation is made on merit, the assessors see proposals without names when the panel so orders.
4. *Bound:* no one is compelled to associate privately with anyone (Art. 1.4.1); the panel reaches allocations, rosters and public bodies only.

### **OL-19 — Extraction Governance** *(implements Arts. 1.6.2, 3.1.4; source: `SIM-QA-22` D-11; point 6 added by group F, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. Recovery from waste, decommissioned infrastructure and landfill comes before virgin extraction.
2. Virgin extraction is approved only if recovery and substitution cannot meet a need of the baseline, as found by a panel with rival expert testimony (Art. 4.4), half drawn from the host bioregion and half from outside.
3. Methods listed by Organic Law as destroying land or water beyond recovery (for example open evaporation ponds and wet tailings dams) are barred.
4. No person works underground in deep extraction or in toxic leaching. Where no machine can do the work, the need is met by recovery or substitution, or waits.
5. The host bioregion is compensated in infrastructure, never in money.
6. **Transition.** Point 4 binds the commons' own operations from its adoption. Material obtained through the External Trade Interface (Art. 9.3) is drawn first from recovered sources; imports that come from human deep extraction or toxic leaching are reported each year with a plan to end them.

### **OL-20 — Rulings and Pilots** *(implements Arts. 4.6, 8.4; source: `SIM-QA-22` D-12, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. A ruling binds the parties only. Later juries may cite it as reasoning; it never binds them.
2. Rulings are published with their reasons.
3. A pilot runs in one node or sector, with the consent of its assembly, for at most [twelve (12) months], with its success measure fixed in advance; it ends by itself unless adopted at the ordinary threshold.
4. *Bound:* no pilot suspends a right of Chapter I.

### **OL-21 — Knowledge Never Made Public** *(implements Arts. 1.1.1, 1.5; source: `SIM-QA-22` D-14, section 8.9; `PROPOSED (needs 60%)`; values set decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. Knowledge that its holders have never made public is not recorded, published or used to train a model without the consent of the persons who hold it.
2. Once made public by its holders, knowledge is a commons under Art. 1.5.
3. *Bound:* consent is given by the persons who hold the knowledge, never by a body speaking for a group; no one may withdraw knowledge another person has made public.

### **OL-22 — Civic Register** *(implements Arts. 4.3.1, 7.4.4, 7.4.5; source: `SIM-QA-29` section 5.2, values set by D-29.4 and points 12, 15 and 19 changed or added by group F; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`)*
1. **Index.** One row per person: fingerprint, age band of [five years], gender, node, status (active, suspended, closed), public key. Replicated per bioregion. Readable only by the draw code running under seal. Published: draw results, and aggregates with a minimum cell of [ten (10)]; a node whose cells would fall below it is reported only inside its bioregion's total. The same minimum governs the per-stratum rates of Art. 4.3.1.
2. **Fingerprint.** Computed from the date and place of birth and a birth sequence number assigned at certification, with a key dispersed under Art. 7.4.2. Each computation is logged with its ground. Collisions go to a jury.
3. **Entry at birth.** Certified by the person who attended the birth and one witness from outside the household. The row is created without a key.
4. **Entry by jury.** A panel of [three (3)] drawn from outside the node; the person is present in person; documents are seen in closed session and not kept; only the decision and the fingerprint input are recorded. Admissions are counted per node and published under point 1. Open to everyone (version B, D-29.5).
5. **Sealed record.** Holds the name as known locally, the date and place of birth, the row, any legal representative, and the reserve copy used to re-link accounts. Encrypted; shares held by [three (3)] custodians drawn from [three (3)] different nodes, threshold [two (2)], plus a share held by the deciding jury. Every opening is logged in public with its date and ground, never its content.
6. **Grounds to open (closed list).** Death; lost or stolen secret; a challenge of a row (duplicate or invented person); the sample audit of point 10; a jury drawn under OL-24 point 4, which learns only "over" or "not over" three years *(added 2026-12-22 on explicit maintainer yes; source: SIM-QA-49)*. Never for policing, allocation or research.
7. **The young person's secret.** Created at age [fourteen (14)] by the young person alone in a civic booth. Those who raised the child confirm identity before a drawn verifier and never see or hold the secret. The person may re-key at any time on their own request.
8. **Death.** Certified by a doctor and a witness; a panel of three drawn by lot closes the row.
9. **Sign of life.** Any civic act in person counts (a vote in a booth, a session, an orientation, a check at a civic point). After [five (5) years] without one, the row is suspended for draws and petitions only, never for anything under Arts. 1.3 or 10.4.3, and restored at the next appearance. A person who cannot travel asks for a home visit by a drawn verifier. A suspended row is closed only under point 8.
10. **Sample audit.** Each year a panel drawn from outside the bioregion checks in person a random sample of [one percent (1%)] of each node's rows; results are published as counts.
11. **Lost or stolen secret.** A report suspends the old key at once; acts signed after the report are void; acts in the [thirty (30) days] before it are reviewable on challenge. A jury binds a new key to the same row within [seven (7) days].
12. **Pseudonyms.** Under OL-48 point 6.
13. **Assisted acts.** A person who needs help to endorse or vote is helped by a helper drawn by lot from outside their household and care, never by their carer. Counts of assisted acts per petition are published under point 1.
14. **Exemption.** Decided by a panel of three drawn from another node; rates published per stratum under point 1. An exempted person is offered, every [year], a visit by a drawn outside visitor who asks only whether they want the exemption lifted.
15. **Advocates.** A mixed pool drawn by lot; anyone who cares for or lives with a person of the represented group is excluded, checked blind as in OL-9 point 14.14; rotation under Art. 4.3.3. Advocates receive counts in bands, never names, with a minimum of [ten (10)]. Their agenda items enter the slot lottery of Art. 4.3.5. Each Advocate pool places at most [one (1)] item per session.
16. **Contact point.** Each row has one official contact point for summonses, held in the sealed record and used only to deliver them.
17. **Partition.** A cut-off replica registers births locally; on reconnection replicas are joined by union and colliding fingerprints go to a jury.
18. **Reciprocity status follows the row** *(added 2026-11-16 with D-29.5)*. The only Art. 5.2.2 status a row carries is "Tier 3 access suspended for refused shifts". It follows the person to any node, so a change of node does not reset it, and it ends automatically at the first reciprocity shift or agreed equivalent contribution in any node (Art. 5.2.3). No history, reason or count of refusals is carried; only the current status, readable by the roster of the node where the person lives. It never touches Tier 1, shelter, sanctuary or political rights.
19. **Seat confirmation.** At the first session of a body of one hundred and one (101) or more, two residents of the member's node drawn by lot confirm in closed session that the person seated is the person they know. They see nothing else and record only "confirmed" or "not confirmed". Where no drawn resident knows the member, the drawn verifier who last saw the member in person under point 9 confirms.

---

### **OL-23 — Admission to Transition Nodes** *(implements Arts. 1.3.5, 9.1.4, 10.4.3; source: `SIM-QA-30` section 5.3, points 10 to 14 from section 6.2 (D-30.7); values accepted as provisional by D-30.4 (seven nights, eight weeks, three-month review, seventy-two hours, two weeks); point 5 by D-30.10, point 9 by D-30.5; `PROPOSED (needs 60%)`; entered after assembly 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED` until SIMONE challenge 1 and field data from the first nodes)*
1. **Capacity.** The number of persons whose Tier 1 the node can supply from installed capacity while its reserve stays above [thirty (30)] days of the current population (Art. 6.1.2) and above the roadmap cache. Computed by a published formula from the Art. 3.1.6 accounts, reviewed every [three months], after each harvest and after any change of installed capacity; checked by a panel of three drawn from outside the node.
2. **Entry period.** [Eight (8)] weeks of hospitality with shifts on the node's ordinary rosters before a dwelling is allocated in usufruct; shifts are counted as for any member (Art. 5.1).
3. **Lot.** Per person; a household may apply together and is drawn as one. One application at a time per person, checked through the civic register (OL-22) where a row exists.
4. **Core hospitality.** Water, food, emergency care and shelter for [seven (7)] nights, the floor of Art. 9.1.4; a person in medical need stays until fit to travel, and a person awaiting a confirmed transfer stays until departure.
5. **Transfer.** Seed nodes and allied communities keep a common list of declared capacity. An *allied community* (Art. 9.1.4) is a community outside the commons that has signed the seed-node compact and keeps the ledger of point 6; it may keep its own admission rules. A transfer is offered with transport and the receiving community's confirmation; it is never imposed.
6. **Network ledger.** Transfers are recorded in persons and rations; a node that has received transfers takes them in turn when it has room; settlement follows the reciprocity of Art. 10.3.
7. **Referral.** Only to a named public service of the legacy jurisdiction that has confirmed in writing it can receive the person; the person is accompanied and given the information in their language; a person who returns is received again under point 4.
8. **Publication.** Capacity, occupancy, transfers and referrals are published monthly as counts, never names.
9. **End of the derogation.** For a node, when a neighbour basin can receive under Art. 10.4.4, as certified by a panel of three drawn from outside the node; for all, at the phase gate that ends the transition (Art. 9.6.2).

*Shared shortage (points 10 to 14): these apply to every node, not only transition nodes, and serve the third step of Art. 1.3.5.*

10. **Emergency ladder, before any shortage is shared.** In order: (a) Tier 3 output, energy and labour turned to Tier 1; (b) purchases through the External Trade Interface (Art. 9.3) in the transition, or mutual aid under Art. 10.4.4 after it; (c) transfer offers through the network (point 5); (d) referral under Art. 9.1.4 while it applies; (e) the bounded temporary draw of Art. 1.3.5 (OL-44). A shortage may be certified only when the record shows each step taken or impossible.
11. **Certification.** A panel of three drawn from outside the node, under the rule for outside panels, certifies within [seventy-two (72) hours], on the published accounts and a site check, that the shortage is real and the ladder exhausted; the ladder of point 10 does not wait for it. Review every thirty days by a fresh panel; the shortage ends when supply returns or the panel does not confirm it.
12. **Sharing.** Rations follow need: by age, pregnancy, illness and labour load, on one published table that applies to every person present. Common reserves, kitchens and stores are pooled; no one's ration depends on membership, origin, register status or past contribution. Personal possessions (Art. 2.2) are untouched; food stores beyond [two weeks] of a household's need are common reserves for the duration.
13. **Survival trigger.** If the shared ration falls below [the survival ration of the published table: figure to be set on specialist review in nutrition and humanitarian practice], the node declares a general alarm: transport is offered to anyone who wishes to leave for a place with food, and appeals go to every node of the network, every legacy public service and every humanitarian body that can reach it. No one is turned away, and no one is fed less than another in proportion to need.
14. **Publication.** The certificate, the ladder record, the ration table and daily totals are public, as counts.

---

### **OL-24 — Age of Consent** *(implements Art. 8.4.4; `PROPOSED (needs 60%)`; replaced 2026-12-22 on explicit maintainer yes, with the sentence of Art. 8.4.4; source: SIM-QA-49, docket sections 9 to 14; **not read by anyone who works with children**; no lawyer has read it)*
1. The rule is never a ground to question, record or sanction the protected person.
2. Maturity "shown earlier" (OL-29 point 4) never applies to this age.
3. Under sixteen, between two persons, there is only care and protection, for both.
4. Where the gap in age must be measured, a jury drawn by lot opens the sealed record (OL-22 point 6) and answers only "over" or "not over" three years.
5. These cases begin at the tribunal, never with a face-to-face meeting with the older person.
6. Care is never refused or conditioned; the young person is told beforehand what stays confidential.

*To be defined:*
* what counts as a sexual act, above the minimum of Art. 8.4.4; the direction could be: making a minor act with others included, and whether making, keeping or sending images counts;
* what counts as force or coercion, with a young person; the direction could be: threat, pressure, and taking advantage of one who cannot resist, included;
* a mistake about the age; the direction could be: it is no excuse;
* a relationship that began lawfully before a role; the direction could be: the person does not take that role over that young person;
* the closed list of roles beyond the five of Art. 8.4.4; the direction could be: whoever has the young person in their charge without raising or treating them (staff of a residence, a childminder, a nurse) included;
* what is reported in care, and to whom (after the reading).

*Costs declared:* at sixteen and seventeen, with a much older person and no role, each case is still judged on its facts; three years and one day is a violation, three years is not; "leads their group" has a less sharp edge.
---

### **OL-25 — Longest Duration of a Restorative Measure** *(implements Art. 1.8.6, not yet merged; `PROPOSED (needs 60%)`; maintainer decision 2026-11-20; no specialist review)*
1. A restorative measure under Art. 1.8.6 ends no later than five (5) years after its adoption.
2. This limit may be changed by amendment of this Annex. Art. 1.8.6 bars any limit above ten (10) years.
3. A renewal is a new measure for this purpose and starts a new period.

---

### **OL-26 — Finding That an Adult Cannot Decide** *(implements Arts. 1.2.5 (e), 1.2.6; SIM-QA-43; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. Every adult is presumed able to decide. Inability is found for one decision or one kind of decision, never for the whole person.
2. A finding for one urgent decision is made by two clinicians who have not conferred, after hearing the person. Any finding meant to last beyond thirty (30) days (`PROVISIONAL`), and any continuing restriction, is made by a jury drawn by lot from outside the node, which hears the person, an Advocate and both clinicians. The clinicians advise and do not decide.
3. A lasting finding lapses after six (6) months (`PROVISIONAL`) unless a new jury renews it. Art. 1.2.5 bars any period longer than one year for a continuing restriction.
4. A person who would gain a dwelling, a possession or relief from care by a decision does not take it; the next in the order of Art. 1.2.6 does.
5. A continuing restriction may be only: accompaniment; a signal when the person leaves; a door of the dwelling or care home secured at night with an open garden. Straps, sedation and isolation are never a restriction under this point. Anything else is holding outside Art. 1.2.5.
6. An advance statement governs whom to call, where the person is cared for and which treatments they accept. A present refusal prevails for anything done to the body.
7. The person keeps their dwelling (Art. 2.3). Where the civic register (OL-22) speaks of a "legal representative", it means the person who decides under Art. 1.2.6.
8. *Bound (ratchet rule):* this Law may shorten periods and add guards, and never extends a finding to the whole person.

---

### **OL-27 — Protective Hold** *(implements Art. 1.2.5 (f); SIM-QA-39; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. Anyone may interrupt the act for the moment. Beyond thirty (30) minutes (`PROVISIONAL`), only persons trained in crisis response continue.
2. Within twenty-four (24) hours (`PROVISIONAL`), two persons who did not start the hold, at least one with clinical crisis training, review it with the person's named person or an Advocate present. The hold ends as soon as the danger is no longer immediate.
3. The validating jury (Art. 1.2.5) asks whether there was an act and whether the danger is still immediate, never whether the person is ill. It sits remotely only if the person chooses or nobody can arrive in time, and then with the Advocate physically present.
4. Restraint by hands lasts minutes only, never face down, never by straps or devices. After that the person is kept in a room they cannot leave, with someone present throughout, never alone, on conditions at least those of Art. 8.5.2. Medication, food, sleep and contact are offered and never imposed. The guardian of Art. 8.5.3 attends.
5. Excluded as triggers: a diagnosis, a belief, old age, homelessness, a refusal of food, care or treatment, fasting, drug use, a chosen dangerous activity.
6. After release, nothing is compulsory. Offered: contact within seventy-two (72) hours and in the following weeks, a voluntary stay, a safety plan, and an invitation to write an advance statement and name a person. The record belongs to the person and is never used against them.
7. Every hold is logged without names and reviewed as a restraint (SIM-QA-37 point 5). The person keeps their dwelling.
8. The procedure of exit referred to in Art. 1.2.5 (f) is OL-17. It checks only for pressure and is used by the person alone, never by another deciding for them under Art. 1.2.6 or Art. 1.7.3.
9. An act in progress that endangers the person's own life may be interrupted even when it is done as a protest. The protest is never a ground to continue the hold or to hold the person afterwards; the person stays free to protest in every other way. *(Added 2026-12-22 on explicit maintainer yes; source: SIM-QA-50; not read by anyone who works in crisis care.)*

---

### **OL-28 — Epidemic Measures Without Force** *(implements Arts. 1.2.3, 1.4.1, 3.4.4, 3.5.1, 4.5.3; SIM-QA-39 D-39.2, D-39.4 to D-39.6; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. A person with a certified disease may be ordered to keep apart, at home first, with full Tier 1 and care delivered and shifts counted as done. The order is never enforced by force. A person who contests it is heard by a panel of three drawn from outside the node within seventy-two (72) hours. The order lasts while the person is infectious and is reviewed every seven (7) days (`PROVISIONAL`).
2. A person infectious for a long time is offered a place on conditions at least those of Art. 8.5.2, with contact kept by every safe means. Treatment is never imposed.
3. Diseases are certified in advance by rival expert panels (Art. 4.4). For a new pathogen, a drawn panel of practitioners certifies provisionally for at most twenty-one (21) days (`PROVISIONAL`). The certification lapses unless confirmed, and lapses on deadlock.
4. An emergency decree (Art. 4.5.3) may close common facilities, stop scheduled transit and receive arrivals in isolation space. It never sets a cordon or turns anyone back, and it applies one rule to residents and newcomers.
5. No test, treatment or vaccine is imposed. No consequence follows from a person's status, only from being infectious in fact.
6. Counts are published only above the minimum cell. Wastewater is sampled only where a pipe serves more people than that cell, for named pathogens; human genetic material is never analysed, and samples are destroyed after analysis. Sampling a building is domestic profiling (Art. 3.4.4). Contact tracing is by choice.

---

### **OL-29 — Children** *(implements Arts. 1.3.2, 1.7.3, 5.3, 5.4.4, 8.4.7; SIM-QA-25 D-25.3, D-25.5 to D-25.8, D-25.10; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. Violence against a child in any home is answered first by support and the parenting formation of Art. 5.4.1. Injury or repetition opens the measure of Art. 5.4.4. Shaming, ridicule and emotional withdrawal are addressed by guidance.
2. A decision under Art. 5.4.4 against the carers' wish rests only on harm to the child's body or grave neglect of the child's Tier 1 needs. Beliefs, way of life and a lawful choice of education are never grounds. An Advocate drawn by lot stands for the child, the aim is return, and the panel reviews every thirty (30) days (`PROVISIONAL`).
3. The panel may authorise a treatment needed to save a child's life or prevent grave irreversible harm when carers refuse it. Vaccination is never such a case. A young person able to understand the decision who refuses it is treated as an adult under Art. 1.2.6.
4. Ages of autonomy, as presumptions that a young person who shows understanding may pass earlier: confidential sexual-health care and contraception from fourteen (14); own medical decisions, choice of teacher and leaving a fellowship from sixteen (16). Age of responsibility under Art. 8.4.7: fourteen (14). All `PROVISIONAL`.
5. **Children and school** *(replaced 2026-12-22 on explicit maintainer yes; source: SIM-QA-47, docket section 19; not read by a specialist)*
   1. No child is assigned to a teacher. No enrolment is compelled, save under Art. 5.3.5.
   2. Where a child and their carers disagree about the common school, the child prevails; mediation is offered to the family. No one blocks a child's own access to the commons' education. *(To be confirmed after the child-protection reading.)*
   3. **Limits:** nothing under this point takes place inside the dwelling; a child is never asked about beliefs or family; disability and illness are never a ground; no force and no removal from home (Art. 5.3.5).
   4. What a child discloses is heard and never questioned, and goes only to the panel of Art. 5.4.4.

   *To be defined:*
   * the meeting; the direction could be at seven, ten and thirteen, on the day of the yearly course, with the same two persons, within sight of a person the child trusts *(one yearly contact and one pair of persons: to be confirmed after the child-protection reading)*;
   * who the two persons are; the direction (decided 2026-12-22): drawn by lot among those who work with children by trade (teachers and paediatricians, as examples) and have completed a preparation course; from another node, outside the child's family and association; changed every year;
   * teaching offered where the child lives before any obligation; the direction could be one year;
   * what follows a disclosure; the direction could be: the practice is taught in the preparation course, not written in law, and the panel of Art. 5.4.4 decides when the carers are told;
   * whether refusing school can ever count as neglect; the direction could be: on its own, never (proposed, not discussed; point 2 already allows a measure only for harm to the body or grave neglect of Tier 1 needs).
6. No measure against a carer lowers a child's conditions. Apprenticeship under Art. 5.3.2: at most fifteen (15) hours a week under sixteen and twenty-five (25) from sixteen to seventeen, no hazardous task under eighteen (`PROVISIONAL`), never counted as a shift.
7. "Medical need" in Art. 1.7.3 is certified by two clinicians not involved in the care and confirmed by a panel drawn from outside the node. Appearance, social conformity and the carers' tradition are never medical need. This applies to the surgery of infants born with intersex traits.

*To be defined:* keeping from roles with children a person found responsible by a tribunal for harm to a child. The direction could be: children are protected from such a person in every role with children. Open: for ever, or until a panel from outside lifts it.

---

### **OL-30 — Leaving an Association** *(implements Arts. 1.4.1, 1.8.2, 2.3.1, 8.4.4; SIM-QA-24; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. No text, tradition or association holds standing before any body of the commons. A ruling of an association binds no one under public rule.
2. No association allocates commons resources, holds a dwelling or plot, levies hours on members under public rule, or runs a public forum. Worship and meetings use common halls under ordinary reservation.
3. Leaving or refusing any association costs no dwelling, Tier 1, tools, roster place or civic standing. A complaint goes to a panel of three drawn from outside the node, which orders restorative measures only.
4. *Bound:* no one is compelled to associate privately with anyone (Art. 1.4.1).

---

### **OL-31 — Sentient Animals** *(implements Art. 1.6.4; SIM-QA-26; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. Sentience is set by rival expert panels (Art. 4.4); at least vertebrates and cephalopods (`PROVISIONAL`).
2. Keeping animals in conditions that prevent their natural behaviour ends on a schedule in the roadmap, set after a SIMONE check of the calorie floor, and never at the cost of the 2,200 kcal floor.
3. An experiment on a live sentient animal is allowed only where rival panels certify that no alternative exists and the purpose protects life, with the fewest animals and the least suffering, on a public register.
4. Companion animals are held in guardianship and never sold. Breeding for painful traits is barred.
5. Culling for ecosystem health or disease control is decided with the guardians of Art. 1.6.3, by the method that causes least suffering.

---

### **OL-32 — Heritable Change and Genetic Variation** *(implements Arts. 1.2.1, 1.2.7, 1.3.4, 1.8.2; SIM-QA-27; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. The serious diseases of Art. 1.2.7 are listed by rival expert panels. *Bound:* a variation (deafness, a neurodivergent trait) is never a disease by itself.
2. An adult decides their own non-heritable edits (Art. 1.2.1). Access follows Art. 1.3.4; scarce therapy follows the criteria adopted in advance under SIM-QA-34.
3. Each heritable change is certified case by case and is on the list of irreversible decisions (OL-11).

---

### **OL-33 — Contraception and Reproduction** *(implements Arts. 1.2.7, 1.3.2; SIM-QA-28; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. Reversible and long-acting contraception for every sex is part of preventative care (Art. 1.3.2).
2. A young person obtains it, and sexual-health care, in confidence from the age in OL-29 point 4. No carer, guild or association gates access.
3. Allocation by need counts each child as a person with their own Tier 1; that is not a reward under Art. 1.2.7.

---

### **OL-34 — Means of Mass Death** *(implements Art. 1.2.5 (b); SIM-QA-33 D-33.4; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every figure is `PROVISIONAL — UNVERIFIED`)*
1. A means of mass death is defined in OL-38 point 2. A thing is never one because it could be misused.
2. The means taken away is held under the watch of persons drawn by lot, then made harmless or destroyed under public audit. Only what makes the thing a means of mass death is taken; the rest is returned.
3. A person who starts again may be stopped again; no custody follows (D-33.4).

---

### **OL-35 — Acts Within the Jurisdiction of Tribunals** *(implements Art. 8.4.4; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no legal review)*
1. Each act of Art. 8.4.4 is committed only by the conduct stated here. This list may be narrowed by amendment; Art. 8.4.4 bars widening it.
2. **Rewarding or instructing a drawn member:** giving or promising a material advantage to a drawn member or their household in connection with the mandate; or an instruction to a member backed by a sanction, such as expulsion from an association. Public speech addressed to members is never the act.
3. **Surveillance or profiling:** operating a device or routine that records identifiable persons without their consent, or combining records to profile a person. Recording what is done to oneself is not the act; following a person to record them over time is. Observing and recording the public acts of bodies is never the act.
4. **Disabling a biosecurity interlock:** opening, bypassing or altering the screening path of a device under OL-1.
5. **Covert influence on jurors:** by assembly staff or by a panel limited to form, influencing jurors through a channel not disclosed to the assembly, filtering their questions, or judging merit (Arts. 4.3.4, 4.3.5). The content of what is said is never an element.
6. **False entries:** knowingly entering false data in a ledger, a civic register or a sensor record, or lending one's credentials so that another does. A discrepancy found by audit is corrected and the excess returned in physical units without any finding; a finding against a person needs proof of knowledge.
7. **Unauthorized alteration of common code or records:** changing code, keys or records on common infrastructure without the authority required by Arts. 7.3 and 7.4. Declared testing under the bounties of Art. 7.6.1 and disclosure under the rule of SIM-QA-22 D-6 are never the act.
8. **Weaponry:** keeping, carrying or making an object barred by Art. 8.1.3, as defined in OL-38.
9. **Theft:** taking a personal possession of another without consent and keeping it after being asked to return it.
10. **Following or contacting after a request to stop:** following, watching or contacting a person after that person, or a panel for them, has recorded a request to stop. Contact required by a ruling or by shared care of a child under a panel's arrangement is not the act.
11. **Threat:** a stated intent to commit physical violence against a person, addressed to that person or to others about them.
12. **False attribution of authorship:** knowingly presenting as one's own, or as a third person's, what another made or found, and refusing to correct it when asked. An idea, a style, a subject or a method in common is never the act. *(Added 2026-12-22 on explicit maintainer yes; source: SIM-QA-44; no lawyer has read it.)*

---

### **OL-36 — Filing, Forums and Consequences for the Listed Acts** *(implements Arts. 8.3.1, 8.4.4; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no legal review)*
1. **Filing:** any person may file. A panel of three (3) drawn by lot from outside the node checks form and a minimum of evidence, and gathers records from bodies and guilds. It never obtains the contents of a person's own devices; a person gives such material freely (Art. 8.4.3).
2. **Acts between persons** (OL-35 points 9 to 11): the ladder of Art. 8.4. A harmed person who declines stages 1 and 2 goes to stage 3 (Art. 8.3.1).
3. **Theft:** a Local Mediation Panel (Art. 4.2.1) may order return; a party who refuses the order goes to a tribunal.
4. **Acts against the commons** (OL-35 points 2 to 8): a tribunal whose jurors are drawn from another watershed.
5. **The ladder for following, contacting or threatening** (D-33.3): (a) the exclusion of Art. 5.2.2 until the breach ends; (b) if the acts continue after a ruling, relocation of the author to another node, away from the harmed person; (c) if the author returns and continues, custody under Art. 8.5.2 with every guarantee of Art. 8.5.3. Each step needs records of repeated acts against the same person and an ignored ruling.
6. **Collective authors:** an association or node answers by nullity and by return of any excess; the persons who signed or acted answer by removal from function. No ban on associating (Art. 1.4.1). No member answers for a vote.
7. **Interim measures:** short and neutral. The person asking for protection is offered another dwelling at once; no one is moved out before a finding.
8. **Weapons:** a ruling orders the weapon given up and dismantled (Art. 9.4.4); refusal leads to the exclusion of Art. 5.2.2 until it is given up. Holding the person is allowed only under Art. 1.2.5.
9. **Coercive control:** not an act. Protection is offered without a finding of fault, under the rules for protection where there is no offence (SIM-QA-39) and for the dwelling (SIM-QA-36).
10. **Exclusion from the lot** is never a consequence (Art. 5.2.3).
11. **False attribution:** the ladder of Art. 8.4. The only remedy is correction: of the name and the notice of change on the copies the person controls, with a public note. No exclusion, removal or distance follows. *(Added 2026-12-22 on explicit maintainer yes; source: SIM-QA-44; no lawyer has read it.)*

---

### **OL-37 — Restraint and the Guardian** *(implements Arts. 8.5.3, 8.5.4; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no specialist review)*
1. **Trained members:** Peace Guild members trained in restraint serve on call under a mandate with a term, under the guild rules of SIM-QA-32 (rotating coordinators, outside peer audit).
2. **Drawn citizens:** drawn for an on-call term of one (1) month (`PROVISIONAL — UNVERIFIED`), trained before serving, with the hiatus of Art. 4.3.3. Any drawn citizen may decline to lay hands on a person. When a ruling is carried out at a planned time, drawn citizens are always present.
3. **Means:** open-hand holds taught in training, shields, barriers and doors. Barred: drugs, irritants, electric devices, and any hold that restricts breathing, including weight on a person lying face down (`PROVISIONAL`, list for the readers).
4. **First hold:** a person held under Art. 1.2.5 (a) or (b) is released as soon as the case ends, or reported within six (6) hours (`PROVISIONAL`) to the jury that validates under Art. 8.5.3.
5. **Review:** a panel of three (3) drawn by lot per case reviews each restraint and every injury, and hears the drawn citizens present.
6. **Log:** in a node under fifty (50) adults the public log shows only the month and the bioregion (residual C-1 of SIM-QA-22 D-3).
7. **Guardian:** drawn by lot from the civic register of another node, for one case; trained briefly before serving.
8. No person serves as guardian more than three (3) times in five (5) years (`PROVISIONAL`), so that no profession forms.
9. **Person of trust:** anyone the person names, unpaid; excluded only if a party or a witness in the same case.

---

### **OL-38 — Weaponry and Means of Mass Death** *(implements Arts. 8.1.3, 8.4.4, and case (b) of Art. 1.2.5; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no specialist review)*
1. **Weaponry intended to kill or injure persons:** firearms and their munitions, explosive devices, blades made for fighting, and devices made to incapacitate persons by electricity or chemicals.
2. **A means of mass death:** an agent, device or quantity of material made or gathered to kill or injure many persons, or to destroy the water, air or food supply of many; it includes the classes of OL-1 point 5. Household, farm, workshop and medical materials held for their use are not a means of mass death.
3. Tools made to hunt or slaughter animals are not weaponry under Art. 8.1.3. Their storage and carrying follow rules set by the Bioregional Assembly for the guild that manages wildlife.
4. Explosives for civil works are held by a guild under its public log, never by a person.

---

### **OL-39 — Working Machines** *(implements Art. 6.7; Arts. 5.1.4, 6.2.4, 7.1.2, 7.1.4, 7.2, 7.3, 8.2.1; source: SIM-QA-31; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no specialist review)*
1. **Classes.** (a) Fixed-program machines. (b) Machines with a learned component that acts on the physical world through a supervisor. (c) Learned models that produce plans, schedules or forecasts and act on nothing. Class (c) output takes effect only as point 3 allows.
2. **Supervisor.** The supervisor is fixed, open and reproducible under Art. 7.3. It bounds force, speed, range of motion and range of settings, and stops the machine on any breach. Limits per class and setting are adopted by the Bioregional Assembly on rival expert evidence (Art. 4.4). `PROVISIONAL — UNVERIFIED`: industrial limits for machines sharing a workspace with people are the starting point. A model imported without a training record works only behind a supervisor and never in a role without one.
3. **Allocation.** The drawn body publishes the objective, the priority order and the tie-break. Inside a tier in a shortage, Art. 1.3.5 governs. Inputs are published. A node drawn by lot re-runs a sample of allocations each quarter (`PROVISIONAL`) and publishes any difference.
4. **Models in common.** Code, weights and training record are public; personal training data appears in the record only in anonymised form. Personal data trains a model only with the person's consent, after anonymisation, used only where nobody can be singled out; rare cases are pooled across the federation or used with a second consent that states the risk of being recognised. Consent is never a condition of care. Consent cannot be withdrawn from a trained model, and the person is told so before consenting. The anonymised training data is open to checking. A new release is a software release under Art. 7.6.3; every node may keep running the previous version.
5. **Scope.** Art. 7.2 applies to every machine in common use, in any domain, including fields, homes and care settings.
6. **Near people and consent.** Certification is per class and per setting, by a panel of fifteen (15) drawn from watersheds other than those of the maker and the steward, hearing rival expert panels (Art. 4.4); it lasts three (3) years (`PROVISIONAL`) and is withdrawn by a panel of the same kind on facts of harm. A class moved to another setting is certified again. Consent to be attended by a machine is revocable at any time, by word or sign. A person who cannot express consent is attended by a machine only while a human carer is present. Every person attended by a machine has a named human carer who sees them in person every day (`PROVISIONAL`).
7. **Practice floor.** For each Tier 1 task done by machines, a roster of trained people able to do it by hand is kept, sized to carry Tier 1 for thirty (30) days (Art. 6.1.2), with a drill at least once a year. `PROVISIONAL`, pending the SIMONE run on RED-8 and RED-9.
8. **Steward.** The steward of every machine in common use is named in a public register. The drawn body reviews the facts of any harm; certification or mandate is withdrawn on facts. Reparation follows Art. 8.3.3 at once, whoever is at fault. No single person is named steward.
9. **Contraction of shifts.** A roster is cut only after the machine has delivered the task, as measured in the public ledgers (Art. 3.6.1), for one full annual cycle (`PROVISIONAL`).
10. **Inference load.** Inference that runs a machine doing Tier 1 work is counted as Tier 1 load, not as an interruptible buffer under Art. 6.2.4.

---

### **OL-40 — Guilds** *(implements Art. 2.7; Arts. 2.2.1, 2.2.3, 5.1, 5.6.1, 8.1.2; source: SIM-QA-32, SIM-QA-22 D-15; `PROPOSED (needs 60%)`; decided on maintainer delegation 2026-12-15; no specialist review)*
1. **Mandate.** The mandate names the facility or service, the measures of the work, the term (at most five (5) years, renewable; `PROVISIONAL`), the access rules adopted by the drawn body, the duty to train successors, and, where the node's size allows, that no task has a single holder. Every mandate allows action outside it only for immediate life-safety, logged, for at most twenty-four (24) hours, then ratified or ended by the drawn body.
2. **Competent drawn body.** The body at the scale of the facility: the Neighborhood Sortition Council for local facilities; the Bioregional Citizen Assembly for bioregional and Tier 2-A facilities.
3. **Access and findings.** A guild applies the access rules the drawn body adopts, never its own. A disputed finding against a person, including negligent damage under Art. 2.2.1, goes to the Local Mediation Panel.
4. **Membership.** Prerequisites for training are published by the drawn body. Where applicants who meet them exceed training places, places are drawn by public lot. For a unique facility, apprentices are drawn from several basins.
5. **Demonstration.** The drawn body lists the dangerous tasks and adopts the criteria of a practical demonstration on rival evidence (Art. 4.4), never on the guild's text alone. The demonstration is tied to the task, not to a title, and is the same for everyone. At least one examiner is drawn from outside the guild. A failed demonstration may be retried after thirty (30) days (`PROVISIONAL`).
6. **Coordinators.** Drawn by lot among members who volunteer, for one (1) year (`PROVISIONAL`). The hiatus equals the term in a guild of fewer than twelve (12) members and is twice the term otherwise. The drawn body removes a coordinator only on stated facts (harm, breach of the mandate, a falsified log), after a hearing, with appeal to a cross-watershed panel of fifteen (15). Removal from coordination is not exclusion from the practice.
7. **Oversight.** The guild keeps a public work log against the measures of its mandate. Three practitioners of the trade, drawn by lot from other watersheds, audit it every year for a guild with dangerous tasks and every three (3) years otherwise (`PROVISIONAL`), and report to the drawn body in plain language. For a unique facility, auditors come from other continents or from adjacent trades. No standing panel sits with a guild.
8. **Recusal.** A drawn member takes no part in a decision on the mandate of their own guild. Where too few members remain, a panel of three drawn from outside the node decides.
9. **Interim stop.** Grounds: facts of harm, or demonstrated danger, including a failed demonstration or a near miss in the log. The person is heard, with a person of trust if they wish, before the stop; where danger is immediate, the facility's safety rule suspends the task at once and the panel hears the person within seventy-two (72) hours. The stop lasts at most thirty (30) days, renewable once by a fresh panel after a new hearing, then lapses unless the competent forum rules. It reaches only that task in commons facilities, is logged, leaves no mark in the Register, and never touches Tier 1 or political rights.
10. **Guild work and shifts.** Guild work counts hour for hour against rotational shifts. Every able adult keeps at least one quarter (`PROVISIONAL`) of the general rotational obligation. Care under Art. 5.6.1 keeps its full exemption. The multipliers of Art. 5.1.3 apply to hazardous guild work as to all work.
11. **Standards.** A standard of a network of guilds binds only when the competent assembly adopts it.
12. **Plans and continuity.** A plan adopted at sixty percent (60%) stands until amended at the same threshold. The guild logs every deviation; a dispute over what the plan means goes to the drawn body. A plan is a complex proposal under Art. 4.4.2, and the plain-language duty of Art. 7.5.2 applies to it. Trained people count as capacity in the audit of Art. 3.1.6.
13. **Public-safety guilds.** The Peace and Rescue & Fire Guilds of Art. 8.1.2 keep the further bounds of that article; nothing here widens it.

*To be defined:* how a new facility or service begins. The direction could be: anyone, alone or in a group, may propose one; the assembly at the scale of the facility decides on the mandate and the resources; whoever proposes may join the guild but gains no right over the facility. *(Added 2026-12-22 on explicit maintainer yes.)*

---

### **OL-41 — Dwellings: Allocation, Succession and Separation** *(implements Arts. 2.2.2, 2.3.1, 2.3.3, 2.3.4, 5.2.2; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; source `SIM-QA-34`, `SIM-QA-36`; no specialist review)*
1. **Public state.** The state of every dwelling in a node (occupied, free, under repair, with the date the repair began) is public, as counts and addresses without names. A dwelling under repair for more than [six (6) months] returns to the free list unless a panel of three drawn from outside the node certifies the repair.
2. **Criteria and lot.** The competent body (OL-10 in nodes below the council threshold) adopts the criteria of need in advance (household size, accessibility, health, children's schooling). Those criteria are tested under Art. 1.8. Among applicants who meet them equally, the dwelling goes by public lot. Whoever keeps the list applies the rule and never chooses.
3. **Swaps.** Two households may swap dwellings by mutual consent through the list, with nothing given in return. If either household leaves its new dwelling within [twelve (12) months] of the swap, both dwellings go to the lot.
4. **No order to move for size.** No one is required to leave a dwelling because it is large for the household. A household may ask to move at any time, and the request enters the list. The foundational energy allotment of Art. 1.3.2 is counted per person and enforced by the meter of the dwelling, which reports only the total of its branch (Art. 3.4.4). The number of persons reaches the device from the sealed household record of point 9.
5. **Succession.** The period of Art. 2.2.2 is [twelve (12) months] of residence. A child of a co-inhabitant, and the recorded carer (OL-43) of such a child, succeed without the period. All who qualify stay.
6. **No one made homeless.** A resident who does not qualify to succeed stays until offered a dwelling under Art. 2.3.4.
7. **Separation.** When co-inhabitants separate, whoever leaves receives an equivalent dwelling, in the same node where capacity allows, and an interim room at once (the hospitality space of Art. 10.4.3). Where they disagree on who stays, the Local Mediation Panel of Art. 2.3.3 decides. Either party may ask for the panel to be drawn from outside the node. The panel decides on criteria fixed in advance, in this order: where the children live, need, length of residence. The panel gets priority on the list for whoever leaves.
8. **Sham separation.** If two households formed by a separation join again within [twelve (12) months], one dwelling returns to the list.
9. **Household record.** The record of who lives in a dwelling holds residence only, never the nature of a relationship. It is kept in the sealed records of Art. 7.4.5 (OL-22) and used only for the purposes of this Organic Law, Art. 4.2.1 and the meter of point 4.

---

### **OL-42 — Claims on the Commons, Scarce Treatment and the Demand Signal** *(implements Arts. 1.3.4, 1.3.5, 2.2.1, 3.3.3, 3.6.2, 5.1.2; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; source `SIM-QA-34`; no specialist review)*
1. **Claims.** The claims on the commons of Art. 3.3.3 are: machine slots, tool-library tokens, rotational shifts, rations, dwellings, queue places for care, and signal credits. Each is personal and expires on the date its roster or list states.
2. **Shifts.** A shift is swapped only one for one through the roster. A civic obligation is never done by another person in return for anything.
3. **Between persons.** What a person owns passes freely by gift or swap. No body enforces an agreement between persons beyond the return of a thing taken (Art. 8.4.4).
4. **Tool libraries.** Tokens are personal. A voluntary deposit grants no priority (Art. 2.2.1).
5. **Scarce treatment.** For a treatment the commons cannot give to all who need it, a body drawn by lot adopts criteria of clinical need and expected benefit in advance, on rival evidence (Art. 4.4), and tests them under Art. 1.8. Two clinicians score each case independently, one from outside the node, on a file without a name. Ties go by lot. Status, contribution and origin never count (Art. 1.3.4). The pool sits at the level where the resource is shared, and residents and arrivals count alike. Decisions are reviewed afterwards, on their pattern. Travel for care is never inside a measure of Art. 5.2.2.
6. **Signal.** Each person holds an equal signal budget per [calendar month], with no carry-over, proven by a proof of personhood per period without identity (Art. 7.4.4). The assembly sets the shares of Tier 3 at 60% (Art. 3.6.2). Inside a share, the signal orders what is produced and never decides who receives. A scarce item goes by lot among those who asked, with the dampening of OL-2. Stockouts and unfilled requests are published as counts above the minimum cell of OL-22 point 1. The budget and the expiry are reviewed after a mechanism-design reading.
7. **Pseudonym per use.** Rationing in a shortage certified under Art. 1.3.5, and the dampening of OL-2, use a pseudonym valid for one use. It cannot be linked to the person's other uses and is deleted when the shortage or the dampening window ends.

---

### **OL-43 — Named Persons, Care of a Child and Possessions at Death** *(implements Arts. 2.2.1, 4.2.1, 5.4.4, 10.4.2; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; source `SIM-QA-36`; no specialist review)*
1. **Naming.** Every adult may name, and change at any time, in the sealed records of Art. 7.4.5: the person who decides for them when they cannot (as already decided, 2026-11-20); the person who receives their possessions; and up to [three (3)] persons they ask to join them.
2. **Joining at Amber Status.** The priority of Art. 10.4.2 goes to persons named under point 1. A person from a past shared household, or with a recorded relation of care, counts without limit.
3. **Possessions at death.** In this order: the person's written wish; the person named; the co-inhabitants; the commons, with tools going to the tool library. No wish disposes of a dwelling or any usufruct. A wish is void in favour of anyone seated on a body that decided a matter of the deceased in the [twelve (12) months] before the wish. Redundant tools go to the tool library (Art. 2.2.1). A panel of three drawn by lot certifies the death and opens the wish.
4. **Record of care.** A relation of care is recorded from birth: the birth mother and whoever is declared with her. More than two carers may be recorded. No genetic or other test is ever ordered (Arts. 1.2.2, 7.4.4). Care given decides, not descent. A change, an adoption or a dispute goes to the panel of Art. 5.4.4, which hears the child and can be asked again as the child grows.
5. **A child's home.** A child's residence moves between nodes only with the consent of every recorded carer or by decision of the panel of Art. 5.4.4. Nodes share the record of care, so a carer can act where the child now is. There are no checkpoints (Art. 10.4.1).
6. **Art. 4.2.1.** The bar applies to persons of one household in the record of OL-41 point 9, and to first-degree kin, who declare themselves when drawn. Anyone may challenge a seating on that ground.
7. **No status of union.** No register records a union. A union under a fellowship or a state has no effect in the commons. During the transition, a claim that state law gives a spouse or parent prevails where that law binds (SIM-QA-40).

---

### **OL-44 — Tier 1 Floor, Solidarity and the Bounded Draw** *(implements Arts. 1.3.5, 3.1.6, 3.6.2, 10.3.4, 10.4.3; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; source `SIM-QA-38`; quantities `NOT_RUN`; no specialist review)*
1. **The floor as results.** The outcome floor of Art. 3.6.2 is stated as results, never as inputs: water fit to drink, [50 L per person per day] for all domestic uses; food sufficient in energy and nutrients for the person's age, body and activity, with an adult reference of [2,200 kcal per day]; a dwelling kept within [18 to 26 °C] indoors; emergency care reached within [one (1) hour].
2. **Planetary balance.** The Global Commons Assembly adopts or raises the floor only on a balance certified by rival expert panels (Art. 4.4) showing that the floor can be met for every person within the ceilings of Art. 3.1.4. A floor that fails the balance has no effect.
3. **Accounts.** Need and surplus are accounted per flow (energy, food, water, equipment) and certified by panels drawn from non-bordering watersheds, with the split-sample audit of Art. 3.4.5. Tier 2 is measured against one common definition.
4. **Formula.** The formula of Art. 10.3.4 is adopted at 60% (Art. 10.6.2) and published. No body votes on a single transfer. A continent with no basin in surplus is served through the Global Commons Assembly.
5. **Cap.** [No figure until SIMONE Task 8.0b reports.] Until then the cap is what leaves the donor's own Tier 1, Tier 2 and the reserves of Art. 3.5.2 whole.
6. **No conditions on Tier 1.** What covers Tier 1 is never conditioned (Art. 1.3.3). A plan to build the recipient's own capacity concerns only the capacity delivered and is certified by a panel from outside, never by the donors. A donor that refuses goes before the inter-basin forum (OL-14).
7. **Relocation.** Relocation is only offered (Art. 10.4.3), with an equivalent dwelling (Art. 2.3.4). A group may move together, and anyone who moves keeps a right to return. Transfers are never reduced to make people leave.
8. **The bounded draw of Art. 1.3.5.** The margin is certified on rival evidence (Art. 4.4) by a panel from a non-bordering watershed. Indicators are measured under Art. 3.4.5, and the draw stops by itself when one is crossed. It lasts at most [one (1) year]. No second draw on the same resource is made before full recovery is certified. Basins that share the resource are heard (Art. 10.1.4).
9. **Transition.** Until Continental Chambers and the Global Commons Assembly are seated, the seed-node compact (SIM-QA-30 D-30.6) and the Foundation's equalisation (SIM-QA-42) stand in for them.

---

### **OL-45 — The Law of the Place** *(implements Art. 9.1.5; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; no lawyer has read it)*
1. **Statuses.** Each Article has one status per node: **N**, binds the node's own bodies now; **M**, applies among members by agreement where the law allows; **L**, may be limited or barred by the law of the place even among members who agree; **S**, suspended until a gate under Art. 9.1.5; **E**, describes the end state and has no present effect.
2. **The annex.** Each node keeps a legal annex built from the common template in the roadmap, reviewed in writing by counsel in its country, adopted by its council by 60% and published. It is reviewed every [year] and whenever the law changes. Placing an Article under L or S is a finding of law, never a choice of policy; an Article leaves S only through the gate of Art. 9.1.5.
3. **Derogations.** Every act the law compels against Chapter I is entered in a public register of derogations with its legal ground, the remedies used and the support given to the person affected.
4. **Offences.** Offences go to the state's police and courts. No body of the node may discourage, delay or set conditions on anyone's recourse to them. Mediation under Art. 8.4 never replaces recourse, is never a condition before it, and no agreement reached in it waives it. An adult who was harmed decides for themselves; harm to a child is always reported to the competent authority. The node never investigates an offence and never holds, restrains or isolates a person; members use force only as the law allows any person.
5. **Obligations.** The node pays, for every member, the taxes, compulsory insurance and contributions the law requires, from the income of the External Trade Interface, before any other use of it. Acts the law reserves to licensed persons are done by licensed persons. The node neither obstructs nor compels military or civil service; the member uses any lawful alternative. Education under Art. 5.3 runs in a form the law allows, otherwise beside the state school.
6. **Data the state requires.** What the law requires the node to record about persons is kept by the legal vehicle, apart from the civic register, and used for nothing else.
7. **The gate panel.** The panel of Art. 9.1.5 holds fifteen (15) members drawn from bioregions other than the place concerned; it hears counsel and publishes its finding with reasons.

---

### **OL-46 — Leaving During the Transition** *(implements Arts. 8.6.3 and 9.1.5; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; no cost estimate made)*
1. A member who leaves a transition node receives means to resettle: [one month] of the local minimum cost of living for each year of residence, no fewer than [three] and no more than [twelve] months, besides their personal possessions.
2. The sum is paid from a resettlement reserve kept apart from operating funds, funded from the net income of the External Trade Interface after the obligations of OL-45 point 5.
3. No claim of repayment, no deduction for contributions received, and no condition on the reason for leaving.
4. The contributions of OL-45 point 5 for old age and health are paid for every member throughout residence, so that a member who leaves keeps their rights under state schemes.
5. Where the reserve cannot pay in full, payment is spread over no more than [twelve] months, in order of departure.

---

### **OL-47 — A Node That Has Failed** *(implements Arts. 1.3 and 10.1.4; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; durations not sized)*
1. A node has failed when Tier 1 is in fact not delivered and the shortage order of Art. 1.3.5 brings no recovery within [ninety days] of a certified shortage. A failed audit under Art. 3.1.6 is not failure; the absence of a seated body, alone, triggers nothing.
2. Failure is certified by a panel of fifteen (15) drawn from watersheds that do not border the node, on the accounts and a site visit.
3. Aid comes first, under Art. 10.4.4 or the Seed-Node Compact.
4. If aid does not restore Tier 1, a panel drawn from outside administers the Tier 1 functions only, for [six months], renewable once on a new certification; it ends as soon as a local body is seated.
5. Relocation is offered, with an equivalent dwelling, and never imposed except under Art. 2.3.3.
6. Assets of a node whose residents have all left pass to the bioregional commons, which is the commons of Art. 2.1.3 when the local commons no longer exists.

---

### **OL-48 — Personal Data** *(implements Arts. 3.3.3, 3.4.4, 3.6.1, 4.3.1, 5.5.3, 7.4.6; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`; source: SIM-QA-41; no specialist review)*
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

---

### **OL-49 — Time Balances and Travel** *(implements Arts. 5.1.3, 5.2, 10.4; `PROPOSED (needs 60%)`; decided by Claude on maintainer delegation 2026-12-15; every bracketed figure is `PROVISIONAL — UNVERIFIED`; source: SIM-QA-29 H5, H6, RED-11; no specialist review)*
1. Hours served above the roster go to a local balance. It cannot be transferred, earns nothing, and is spent only against the person's own future shifts.
2. A balance holds at most [forty (40) hours]; hours above it are not credited.
3. Each hour is certified by the roster and countersigned by a fellow worker on the same shift (OL-48 point 4).
4. Each node debits the absence of its own member when travelling. Scarce places cannot be transferred and return to the lot when unused.

*To be defined:* a person who serves alone cannot take back hours, because no one replaces them; the direction could be: the community sends a substitute. *(Added 2026-12-22 on explicit maintainer yes; source: SIM-QA-46.)*

---

### **OL-50 — Works** *(implements Art. 1.5.2; `PROPOSED (needs 60%)`; entered 2026-12-22 on explicit maintainer yes; source: SIM-QA-44, docket sections 27 and 28; no lawyer has read it)*
1. A work is published when its author, or another with the author's consent, makes it available to all. Showing it to chosen persons is not publication; nor is a leak.
2. The author's name is the one the author chose: a name, a pseudonym or no name.
3. No technical lock prevents copying a published work.
4. The "no" of a person named in a work covers only their personal data, image and voice; never public acts, nor an account of what was done to the author.
5. What comes out after the author's death is marked "not released by its author".
6. For a minor or an adult who could not decide, whoever already decides for them (Arts. 1.2.6, 1.7.3) decides as the person would have wished, and never against a child's own wish.
7. Consent given at a booking of common means counts as release only with notice in plain words at each booking, recorded, and only for means booked for that project, never for Tier 1, Tier 2 or a dwelling.
8. Each renewal of the time for which a dangerous method is withheld needs new public reasons.

*To be defined:*
* who decides for minors and adults who could not decide; the direction could be: whoever already decides for them (point 6 holds the limits);
* consent given at a booking of common means as publication; the direction could be: it counts as release (point 7 holds the limits);
* how long the data of a dead person remain personal data;
* credits for many authors, and what counts as a changed version;
* the dangerous method: the length of the term (point 8 holds renewal);
* the transition (archive, licences, disputed works): together with the feasibility check on patents (SIM-QA-42).

The mark "private" may be shown beside a work; it blocks nothing.

---

### **OL-51 — Schools and Universities** *(implements Arts. 5.3.4 and 5.3.5; `PROPOSED (needs 60%)`; entered 2026-12-22 on explicit maintainer yes; source: SIM-QA-47, docket section 19; bracketed figures `PROVISIONAL — UNVERIFIED`; not read by a specialist)*
1. A school is run by its node or a group of nodes; a university by any group of nodes. Every bioregion guarantees that at least one university exists, its own or shared with a neighbour.
2. Schools and universities are free of charge at every age. Where applicants exceed places, places go by public lot; never by a ranking test.
3. The core subjects take at most [half] of school time. Beyond them, no body sets what a teacher teaches or what a researcher studies, within Arts. 5.3.1 and 1.4.3.
4. A diploma is never required for any function (Art. 4.4.6).
5. No child is examined in the yearly course of Art. 5.3.5.

*To be defined:*
* the core subjects; the direction could be the thirteen titles of SIM-QA-47, docket section 16, sub-point 2;
* the rotational shifts of a full-time student; the direction could be half the obligation, for up to five years;
* the yearly course of Art. 5.3.5; the direction could be from seven to seventeen, six hours a year, given by the two persons of OL-29 point 5. *(Figures to be confirmed after the child-protection reading.)*

---

### **OL-52 — Prizes** *(implements Art. 3.3.3; `PROPOSED (needs 60%)`; entered 2026-12-22 on explicit maintainer yes; source: SIM-QA-46, docket sections 18 and 19; bracketed figures `PROVISIONAL — UNVERIFIED`; not read by a mechanism designer)*
1. Hours served are repaid in time on later shifts (OL-49) and never count for any prize.
2. The criteria for service prizes are the same everywhere.
3. Where no measure exists, a jury drawn by lot from outside the place of the prize decides, new each time; never a standing body.
4. For service prizes, candidates are put forward by the persons served or by those who worked beside them, never by the candidate.
5. No level is obliged to give a prize every time.
6. A civic mandate is never a category (Art. 4.1.3).
7. The fund is small and fixed: [a figure].
8. A winner's name is published only with their consent.
9. A prize won at one level is never a weight in the judgment at the level above.

*To be defined:*
* the categories of each level; the direction could be service, invention and culture, as examples;
* the criteria for service prizes; the direction could be: how the person served, in what conditions, what the persons served say; in words, never a score;
* where the jury for a small node is drawn; the direction could be: from neighbouring nodes;
* the winner considered at the level above; the direction could be: a right to be considered, with direct candidacy always open;
* names and records beyond point 8.

---

### **OL-53 — Patents and Licences in the Transition** *(implements Art. 1.5.2; `PROPOSED (needs 60%)`; entered 2026-12-22 on explicit maintainer yes, with the sentence of Art. 1.5.2; source: SIM-QA-42, docket sections 13 to 16; no lawyer has read it)*
1. Inside O.N.E. use is free; a patent is never enforced against a node, a member or anyone using the work inside O.N.E.
2. No person and no node receives a private share.
3. Patents and copyrights are only licensed; the trust stays their owner and never sells them.
4. Only work whose author assigned that right to the trust is patented or licensed.
5. Essential medicines, energy and basic tools are never patented, licensed or sold under this entry; in doubt a good counts as essential.
6. Products made by nodes may be sold outside through the External Trade Interface (Art. 9.3). Land, buildings and installations are never sold (Art. 9.2.1).
7. No paid support or consultancy is sold under this entry.
8. The end of the derogation is certified by a panel drawn from outside, never by those who receive the income; anyone may ask for it under Art. 4.6.

*To be defined (feasibility still to be validated; no direction decided):* filing first and publishing after; the costs of filing and of defence; the Foundation's tax exemption with licences as income; works already under an open licence. A lawyer reads before any text in the Statutes.

---

### **OL-54 — Entering the Draw Before Eighteen** *(implements Art. 4.3.2; `PROPOSED (needs 60%)`; entered 2026-12-22 on explicit maintainer yes; source: SIM-QA-48, docket sections 12 to 19; **not read by anyone who works with children**; no lawyer has read it)*
*Protection of the minor among adults:*
1. Never alone with an adult of the Council or of the staff: not in a room, not travelling, not in private messages.
2. The young person may bring a person of their own choice to sessions and on journeys.
3. The young person has a person of reference outside the Council, who counts as a role holder under Art. 8.4.4 up to eighteen.
4. No sessions at night, no overnight stays.
5. The adults who sit or work with the young person count as role holders under Art. 8.4.4, up to eighteen.

*Guarantees:*
6. Whoever asked for the course and does not receive it in a usable form within the term enters the local draw anyway, unless they withdraw.
7. The young person is not counted as an adult resident and owes no shifts.
8. It is only a right: refusal and exit without a reason and without consequence.
9. Only Councils of fifteen.
10. The young person alone decides. Whoever raises them is told of the seat, its hours and places, never of a refusal nor of the reason for an exit, and can neither impose nor forbid.
11. The course is finished by presence: no examination, mark or ranking; nothing is asked or noted, except that it was finished.
12. A complaint of pressure or obstruction goes first to a drawn jury, which speaks with both and judges facts only, never the young person's readiness; the tribunal only for repetition or violence.
13. If a person who raises the young person and the young person are drawn for the same Council, whoever is drawn second does not sit; they wait and keep the place, which opens when the other's mandate ends.

*To be defined:*
* the outline of the course; the direction could be: one outline in Organic Law, one text per bioregion approved at 75%, which expires, with a dissenting text beside it; a short module of its own, offered on request;
* the term to offer it; the direction could be: counted from the request; the failure counts against the node;
* nodes without a Council; the direction could be: the Council of the nearest larger node; in a founding node, none;
* pressure from whoever raises the young person, beyond point 12;
* the hiatus after service; the direction could be: counted on the time really served; a person who turns eighteen in a mandate keeps the seat and counts as an adult from that day;
* who the person of reference is; the direction could be: chosen by the young person among those who work with children by trade and have completed the preparation course (as in OL-29 point 5).

*Costs declared:* a Council with a minor works under more constraints; a 60% majority could remove the guarantee on the missing course.

---

### **OL-55 — Debts and the Home in the Transition** *(implements Arts. 2.2.2, 3.2 and 9.1.5; `PROPOSED (needs 60%)`; entered 2026-12-29 on explicit maintainer yes; source: SIM-QA-51, docket section 11; no lawyer has read it)*
1. **Scope and debts of today.** This rule holds during the transition, while a node lives under the law of a state. Joining a node cancels no debt. A debt that the law of the place protects stays owed under that law. The node neither pays it nor collects it, and asks no one to stop paying.
2. **Inside the node.** A member's debt gives no one a claim on the commons, and no body of the node takes it into account: it changes nothing for a dwelling, a list, a draw or a seat.
3. **A home that carries a claim.** During the transition a member's home stays theirs under the law of the place until it is handed to the Foundation or to a land trust bound to it. While it carries a mortgage or another creditor's claim, that claim stands under the law of the place, and the node cannot stop its enforcement. The protection of Art. 2.2.2 applies from the day the trust holds the home free of the claim.
4. **Buying out.** The trust may buy the land and the home, or pay off the claim, from the income of the External Trade Interface. Order and conditions: to be defined. The direction could be need first, then public lot, as for free dwellings.
5. **No one left without a home.** A member who loses a home to a creditor during the transition keeps the right of Art. 2.3.1: the node gives them a dwelling as it does for any resident who has none.
6. **Debts between banks and states** belong to the legacy world. The node takes no part in them. After the transition neither exists.

*Costs declared:* point 4 names no order and no limit, that is, who is bought out first and what happens when the income is not enough; point 5 spells out for this case a duty that Art. 2.3.1 implies; whether Arts. 3.2.1 and 3.2.3 are suspended where the law of the place protects a debt is for the legal annex of each node (OL-45), not for this rule.
