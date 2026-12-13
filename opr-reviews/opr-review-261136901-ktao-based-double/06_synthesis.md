# Review of "KTaO3-based Double Quantum Dots in the single-electron limit"

| | |
|---|---|
| Paper | arXiv:2611.36901, v1 (27 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single and double charge islands written by conductive-AFM lithography at the CaZrO3/KTaO3(100) interface, and claims that a double dot is loaded one electron at a time from (0,0), reaching (1,1), (2,0) and (0,2). What holds: Coulomb blockade with EC ≈ 0.45–1.0 meV in device S1, no pairing-type diamond doubling up to 18 T, side gates whose coupling depends on distance, and two-family charge-stability maps in two double-island devices whose pattern changes with side-gate voltage. What does not hold as written: the single-electron limit. The (0,0) assignment rests only on the absence of further transport lines in a narrow window where line intensity is already falling, with no charge sensor or other independent count, so the title claim and the absolute occupancies are not established, and the significance statements built on them hold only in weaker form.

**In plain language.** The authors drew tiny conducting islands on an oxide crystal with a charged AFM tip and showed that electrons enter them one at a time, as in a transistor that counts electrons. They also made pairs of islands whose behaviour can be switched between "one island" and "two islands" with gate voltages. Their claim that the pair can be emptied completely and then filled electron by electron is not proven: the measurement they use stops seeing electrons when the islands become hard to tunnel into, so "no more signal" does not have to mean "no more electrons".

## 2. What the paper establishes

- Coulomb blockade in a sketched KTO device (B-01 in narrower form, B-02, B-03, B-04, B-08): diamond-shaped blockade with EC ≈ 0.45–1.0 meV and back-gate lever arm ≈ 5–8 × 10⁻⁴ (Table S1, internally consistent on recomputation), excited-state and cotunneling features read in the standard way [C-003].
- No diamond-doubling transition from 0 to 18 T (B-05, B-06), in contrast with the field-closing pairing gap of LAO/STO dots [C-006]; the paper's caution that pairing may be absent or below resolution is appropriately hedged.
- Gate couplings measured as slopes are reproducible from the figures: −1.4 and −4.2 in S2 (C-01, uncertainties given), −3.25 and −0.99 in D1 (D-01), −0.036 and −0.50 to −0.65 V/mV in D2 (E-01). A closer side gate couples more strongly (C-03).
- Two charge islands with clearly different gate-coupling ratios exist in D1 and D2 (D-02, E-02, narrower forms), and the D1 map changes from two crossing families to one family as two side gates are raised (D-03, D-04 narrower form).
- The background claims checked against their sources are accurately cited: non-local gating in sketched STO [C-001] (A-05), Ta 5d spin-orbit coupling [C-008] (A-06), Tc ≈ 0.25 K at CZO/KTO(001) [C-005] (A-07), and low bulk microwave loss of KTO [C-007] (F-05 in part).
- Fabrication is described with writing voltages, tip resistor and humidity (A-02), and the paper is candid about what remains to be done ("charge noise in written KTO devices remains to be measured", "Several steps remain").

## 3. Main problems

### 3.1 Critical

**The single-electron limit is not established (E-03; consequences for E-04, E-06, F-01, F-02, F-04, F-06).** The (0,0) assignment rests on "No transitions appear below the lowest horizontal line or to the left of the leftmost vertical line" (p. 7). In Fig. 4c the window beyond the last QDL line is about one to two QDL periods wide (VSG down to ≈ 3 mV, line spacing ≈ 3.6 mV), and beyond the last QDR line about 2.6–3 periods; the signal grows strongly toward the upper right and the lowest lines are the faintest, the pattern expected when tunnel rates fall with gate voltage. Transport cannot count electrons once tunnel rates drop below the current resolution, and charge sensing is the standard way to fix the absolute number [C-010]; in a double dot, full charge-transition lines are visible only through cotunneling, which is suppressed as barriers close [C-009]. The paper itself states (p. 2) that in sketched STO an island "cannot be emptied while transport through it is still measurable" and offers no measurement showing that this limit is absent here. The strongest reply available, that the other family's lines remain visible in each "empty" strip, shows the device still conducts, not that the island whose lines stopped has emptied. Resolution: a sketched charge sensor beside D2, or bias spectroscopy of the first transitions with the tunnel barriers opened.

### 3.2 Major

- **Locality of sketched side gates is shown only in part (C-02, A-04, F-02).** The S2 test compares gates at 1.2 and 1.6 µm (coupling ratio ≈ 1.4); in sketched STO the long-range coupling appeared between gates 8.5–11.5 times farther apart [C-001], so this pair cannot tell local from STO-like coupling. The better evidence, different coupling ratios to two islands a few hundred nanometres apart (D1, D2), depends on the island assignments. No distant-gate null was measured. "Much more uniform, local, and reproducible" (A-04) has no citation, and the cooldown reproducibility (C-04) has no data.
- **The islands are not shown to be a series double dot (D-02, E-02, E-05).** No bias triangles, no charging energies for D1 or D2, no D1 device image. Full-length lines of both families with no resolved triple-point splitting also fit parallel islands or an unintended island, which the paper itself invokes for S1 (B-07).
- **Single-dot to double-dot crossover (D-04).** The abstract attributes it to "side-gate and back-gate tuning", but Fig. 3 and the text use two side gates. The region-I line slope is not reported; the reviewer reads ≈ −0.85 to −0.9, close to the right-dot family (−0.99) rather than clearly between the two families as a merged dot would give, so the steep family simply fading out is not excluded.
- **"Well-resolved Coulomb diamonds" of a single dot (B-01).** The diamonds do not close over much of the range, EC varies by ×2.2 between neighbours, and the paper's own explanation is a second dot in series.
- **Novelty and causal attribution (F-02).** Double-dot control is said to be "enabled here by the properties of KTO" without a like-for-like comparison; a locally gated LAO/STO-membrane double dot with a resolved honeycomb was reported a week earlier [C-002] (not sketched, so not a contradiction of the sketched-device statement).

## 4. Minor and cosmetic points

- A-03: the permittivity value ~5000 could not be verified; only the abstract of [31] was reachable and it gives no value [C-004].
- B-07: the accidental-dot explanation of the S1 zero-bias gap is plausible (field-independent to 18 T; too large for superconducting leads) but untested.
- C-04: "this trend holds across different cooldowns" has no data.
- E-05: weak interdot coupling bounds the interdot capacitance only qualitatively.
- F-03: "Gate-defined quantum dots have not yet been demonstrated in KTO" does not mention the gate-tunable Coulomb blockade reported in side-gated KTO constrictions by ref. [45] [C-011].
- F-04: relevance to singlet-triplet qubits depends on E-04; D2 was measured at 12 T (Zeeman energy ≈ 1.4 meV for g = 2) without discussion.
- F-05: Table S1 capacitances imply an effective permittivity of roughly 57–167 near a 60–80 nm island (isolated-disk estimate), 1–3 % of the bulk value, which limits the charge-noise screening argument.
- Table S1, row D1: Cs + Cd + Cg = 161.82 aF vs CΣ = 160.70 aF; no uncertainties anywhere in the table.
- Fig. S3 is listed in the Supplementary information statement but absent from the PDF.
- Fig. 4d is called a "Constant-interaction fit" but consists of independent straight lines.
- Orientation written "(100)" in the abstract and results and "(001)" elsewhere (cosmetic).
- Reference entries [16], [48], [58] lack page or article numbers (cosmetic).
- Measurement chain, excitation, electron temperature and derivative procedure are not stated.

## 6. References

Deep-dives in `04_references/`: [27] supports its use (C-001); [52] supports (C-003); [37] supports (C-005); [24] supports (C-006); [33] supports, despite its title (C-008); [45] supports its own use and bears on F-03 (C-011); [58] supports in part, from the abstract (C-007); [59] supports in part as related work (C-002); [31] could not be accessed beyond an abstract that does not give the cited value (C-004). All 59 reference records matched their DOI or arXiv records; ref. [5] carries a Crossref correction relation (background).

## 7. Methods

Sound: writing parameters, the Table S1 parameter extraction (internally consistent), the field series for S1, slopes that can be reproduced from the figures. Gaps: electron counting without a charge sensor (Topic 1); identification of a series double dot (Topic 2); non-closing diamonds in S1 (Topic 3); measurement chain and electron temperature unstated (Topic 4); fit and selection procedures and raw data (Topic 5); one device per result, cooldown data missing (Topic 6); device capacitances imply a much smaller effective permittivity than the bulk value used in the outlook (Topic 7); data not yet available, Fig. S3 missing (Topic 8).

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** A charge sensor (sketched SET or QPC) beside D2 showing no charge transitions in the region labelled (0,0), or, failing that, finite-bias spectroscopy of the first QDL and QDR transitions with the outer barriers opened to show the lines do not merely fade.
2. Finite-bias maps at a crossing of the two families in D1 and D2 (bias triangles), giving absolute lever arms and showing a series double dot.
3. Region-I line slope and addition energy for D1 compared with the merged-dot expectation.
4. A distant-gate null and lever arms versus distance for S2, per cooldown.
5. A two-gate map of S1 locating the accidental dot; temperature dependence of S1 peaks.
6. Data deposit, the missing Fig. S3, and a measurement-setup paragraph.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: KTO cubic, no ferroelastic domains, "much more uniform, local, and reproducible" | established in part |
| B-01: single dot shows well-resolved Coulomb diamonds | established in part |
| B-05: no diamond-doubling transition (Fig. S2) | established |
| C-02: sketched side gates act locally | established in part |
| D-04: gate-tuned crossover from single-dot to double-dot behaviour | established in part |
| E-03: (0,0) assignment, loading one electron at a time from empty | not established |
| E-04: occupancies (1,1), (2,0), (0,2) | established in part (relative occupancies only) |
| F-01: single-electron devices at CZO/KTO(100) | established in part |
| F-06: results herald the transition to quantum information | established in part (a step toward few-electron oxide double dots) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CZO grown on KTO(100) by PLD | 1 | Supported | none | Medium |
| A-02 | 60–80 nm islands written by c-AFM | 1 | Supported | none | Medium |
| A-03 | KTO permittivity ~5000 [31] | 1 | Cannot Evaluate | Minor | Low |
| A-04 | KTO cubic, no ferroelastic domains, "much more uniform, local, and reproducible" | 2 | Partially Supported | Major | Medium |
| A-05 | Non-local gating in sketched STO [27] | 1 | Supported | none | High |
| A-06 | Strong spin-orbit coupling from the Ta 5d band [32, 33] | 1 | Supported | none | High |
| A-07 | Superconductivity at CZO/KTO(001), Tc ~0.25 K [37] | 1 | Supported | none | High |
| B-01 | "well-resolved Coulomb diamonds" in a single dot | 1 | Partially Supported | Major | Medium |
| B-02 | zero-bias gap that shrinks with back-gate voltage | 1 | Supported | none | High |
| B-03 | lines outside the diamonds are excited states | 1 | Supported | none | Medium |
| B-04 | lines inside the diamonds from cotunneling-populated excited states [52] | 2 | Supported | none | Medium |
| B-05 | no diamond-doubling transition up to 18 T | 1 | Supported | none | Medium |
| B-06 | pairing absent or below resolution; not generic | 2 | Supported | none | Medium |
| B-07 | zero-bias gap from an accidental series dot | 2 | Unsupported | Minor | Medium |
| B-08 | Coulomb-diamond parameters (Table S1) | 1 | Supported | none | Medium |
| C-01 | lever-arm ratios −1.4 and −4.2 | 1 | Supported | none | High |
| C-02 | sketched side gates act locally | 2 | Partially Supported | Major | Medium |
| C-03 | coupling decreases with distance (Fig. 2) | 1 | Supported | none | Medium |
| C-04 | the trend holds across cooldowns | 2 | Unsupported | Minor | Medium |
| D-01 | two line families with median slopes −3.25 and −0.99 | 1 | Supported | none | Medium |
| D-02 | assignment of the steep family to the left dot and the shallow family to the right dot | 2 | Partially Supported | Major | Medium |
| D-03 | one family in region I, two crossing families in region II | 1 | Supported | none | Medium |
| D-04 | gate-tuned crossover from single-dot to double-dot behaviour | 2 | Partially Supported | Major | Medium |
| E-01 | slopes of the two families | 1 | Supported | none | High |
| E-02 | side gate acts strongly on QDL; back gate couples more strongly to QDR | 2 | Partially Supported | Major | Medium |
| E-03 | (0,0) assignment and loading one electron at a time from empty | 2 | Unsupported | Critical | Medium |
| E-04 | occupancies (1,1), (2,0), (0,2) | 2 | Partially Supported | Major | Medium |
| E-05 | weak interdot coupling explains parallelograms instead of a honeycomb | 2 | Partially Supported | Minor | Medium |
| E-06 | gate voltages alone set occupation and configuration | 2 | Partially Supported | Major | Medium |
| F-01 | single-electron devices at CZO/KTO(100) | 2 | Partially Supported | Major | Medium |
| F-02 | such double-dot control not achieved in sketched LAO/STO; enabled by KTO | 2 | Unsupported | Major | Medium |
| F-03 | gate-defined quantum dots not yet demonstrated in KTO | 2 | Partially Supported | Minor | Medium |
| F-04 | (2,0) and (0,2) directly relevant to singlet-triplet qubits | 2 | Unsupported | Minor | Medium |
| F-05 | high permittivity screens charge noise; low microwave loss [58] | 2 | Partially Supported | Minor | Medium |
| F-06 | results herald the transition to quantum information | 2 | Partially Supported | Major | Medium |
| F-07 | extends the c-AFM toolbox; first step toward spin and hybrid devices | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nethwewala et al., Adv. Mater. Interfaces 11, 2400223 (2024); arXiv:2404.00575 | full_text | confirmed |
| C-002 | Meucci et al., arXiv:2611.27428 (2026) | full_text | confirmed |
| C-003 | Schleser et al., Phys. Rev. Lett. 94, 206805 (2005); arXiv:cond-mat/0503037 | full_text | confirmed |
| C-004 | Fujii & Sakudo, J. Phys. Soc. Jpn. 41, 888 (1976) | abstract | unverified |
| C-005 | Chen et al., ACS Nano 20, 11949 (2026); arXiv:2507.01392 | full_text | confirmed |
| C-006 | Prawiroatmodjo et al., Nat. Commun. 8, 395 (2017) | full_text | confirmed |
| C-007 | Geyer et al., J. Appl. Phys. 97 (2005), doi:10.1063/1.1905789 | abstract | confirmed |
| C-008 | Al-Tawhid et al., arXiv:2304.14426 (2023) | full_text | confirmed |
| C-009 | van der Wiel et al., Rev. Mod. Phys. 75, 1 (2002); arXiv:cond-mat/0205350 | full_text | confirmed |
| C-010 | Hanson et al., Rev. Mod. Phys. 79, 1217 (2007); arXiv:cond-mat/0610433 | full_text | confirmed |
| C-011 | McCourt et al., arXiv:2506.18894 (2025) | full_text | confirmed |
| C-012 | Noro et al., Phys. Rev. Applied 26 (2026), doi:10.1103/mnt5-s859 | metadata | unverified |

## Appendix C: Limits of this review

- Fig. S3 is listed in the paper but was not in the PDF and there are no ancillary files on arXiv; its content is unknown.
- The data are not available, so all numbers were read from figures; slope readings are by eye (about ±15 %).
- Ref. [31] (JPSJ host blocked) and ref. [58] (publisher page behind a browser challenge) were read only as abstracts; ref. [48] only as a record. Refs. [27], [37], [52] and the two Rev. Mod. Phys. reviews were read as arXiv versions, not publisher versions.
- References not on the reading list were checked as records only.
- Nothing about the authors was looked up, as the method requires; no person has checked this review.
