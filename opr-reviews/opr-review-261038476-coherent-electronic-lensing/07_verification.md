# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session (the brief allows the whole method in one agent in that case), so every phase, Phase 7 included, was run by a single agent in one context. The checks below were made against the phase files, the paper's text and page renders, and the opened sources, by script where possible; a checker that wrote the files is less independent than the method intends.
Web access: yes

This run was not resumed: the output folder did not exist when the run started.

## 1. Sources

No source returned error or could not open. All nine sources the review relies on were opened in this run (C-001 to C-007 and C-009 in full text as arXiv versions, C-008 as an abstract via OpenAlex because the APS page was blocked), their records were confirmed with `scripts/verify_citations.py` (9 matches against Crossref), and the statement attached to each was checked against the text reached. References of the paper mentioned only as "record checked, not opened" ([22], [49], [50], [56], [57], [58]) carry no statement in the review and are not in the citations table.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Phase 1 record checks of the paper's own reference list: 64 of 65 references (DOIs found by Crossref bibliographic search, arXiv ids as given) match; [54] (textbook) not checked; [37] carries a correction notice; [33] has a linked publisher's note (not opened); [53]'s cited title differs slightly from the arXiv record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | lever arm 6.0 × 10¹⁰ cm⁻² V⁻¹ | 5.99 × 10¹⁰ | 8.2 × 10¹¹ / 13.7 V | yes |
| A-02 | parallel-plate 6.5–6.8 × 10¹⁰ | 6.45–6.75 × 10¹⁰ | ε0 / (d_SiO2/3.9 + 30 nm/3.4) / e for d = 300, 285 nm | yes |
| A-02 | n ≈ 7.3 × 10¹¹ cm⁻² from α | 7.34 × 10¹¹ | µ = 27√13.7 = 99.9 meV; kF = µ/ħvF (vF = 10⁶ m/s); n = kF²/π | yes |
| B-03 | ΔIsw = 32 nA | 32 nA | 225 − 193 | yes |
| B-06 | Isw/G 2.04 vs 1.81, 11% drop | 2.042, 1.812, 11.2% | 225/110.2; 193/106.5; 1 − 1.812/2.042 | yes |
| B-06, M5 | Isw 15%, G 3.4% | 15.3%, 3.4% | 32/209; 3.7/108.35 | yes |
| C-02 | kF 160 and 112 µm⁻¹ at −20, −13 V | 160.5, 112.4 | √(π n), n = 6.0 × 10¹⁰ × (13.7, 6.7) cm⁻² | yes |
| C-02 | Lc ≈ 0.5 µm from ~8 periods | 0.52 µm | period 48/8 = 6 µm⁻¹; π/6 | yes |
| C-04 | slope 0.29–0.30 | 0.29–0.30 | 5.8–5.9 V / 20 V read from Fig. 2b | yes |
| C-04 | CNP at Vtip = 0 ≈ −7.8 V | −7.8 V | −4.9 V at Vtip = −10 V, minus 0.29 × 10 | yes |
| D-03 | Fourier resolution ≈ 57 nm | 57.1 nm | π / 55 µm⁻¹ | yes |
| D-04, M1 | δLc ≈ 12–14 nm | 11.8–13.7 nm | π/(2kF,eff) for kF,eff = 133, 115 µm⁻¹ | yes |
| D-04 | Lorentzian at interface ≈ 0.8 | 0.797 | 1/(1 + (220/436)²) | yes |
| D-04 | µ0,tip ≈ 68 meV; local ≈ 54 meV; average ≈ 28 meV | 68.3; 54.6; 28.3 | 21.6√10; 0.8 × 68.3; 0.46 × 0.9 × 68.3 (πR/W = 0.457) | yes |
| D-04 | contact-profile slope ≈ 2 meV/nm, shift ≈ 10 nm | 2.05 meV/nm; 12 nm | (64 + 100)/80; (54.6 − 28.3)/2.05 | yes (order of magnitude) |
| E-03, M2 | Lc = 530 nm about 3σ from measured | 2.8σ, 3.4σ | (530 − 460)/25; (530 − 427)/30 | yes |
| Topic 2 | V at lock-in point 0.65–0.7 mV | 0.645–0.688 mV | 2 µA × 1/(G e²/h), G = 80, 75 e²/h | yes |
| Topic 2 | 2Δ/e ≈ 2.7 mV for Nb | 2.74 mV | 2 × 1.764 kB × 9 K | yes |

## 3. Quotations

All 45 claim texts in `claims.json` (taken from `02_claims_registry.md`) were compared by script with the paper's extracted text, splitting at ellipses and normalizing whitespace, page-number lines and line-end hyphens: 45 verbatim. One apparent mismatch (C-01, "electron-doped" split at a line end) is an artefact of removing line-end hyphens and was checked by hand. All claim texts are within 60 words. Locations were recorded from the page renders during extraction. Quotations from sources in `citations.json` and in `04_references/` were compared by hand with the downloaded texts; all verbatim (C-003's quotation keeps the source's spacing "GN, (see Fig. 3b)").

## 4. Consistency

Verdict, severity, tier and confidence were compared by script between the scrutiny blocks (source of `claims.json`) and Appendix A of the synthesis: 45 rows, no mismatch. The headline set (18 claims) is the same in the registry, `claims.json` and Section 9 of the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 | The Lc test targets a change in the FP period; a tip 220 nm from the interfaces at a 29% average lever arm should hardly move them. | yes: an estimate from the paper's own Table S1 gives ~10 nm per interface at 10 V, comparable with the 12 nm needed | answered with evidence (estimate added to D-04 and M1) |
| D-05 | Interface displacement and non-uniform gating are themselves local tip actions on FP interference, which is what the sentence says. | yes: the broad statement is granted as the strongest reading; only the exclusivity of the lensing picture is not | none |
| E-02 | "Lensing" is used in the optical sense of a position-dependent phase [56]. | yes: the phase-plate sense is granted; "in all respects" is not | none (severity raised, see §6) |
| E-03 | The model aims at the mechanism, not absolute amplitudes; Lc in Eq. 2 is an effective length (SI p. 13). | yes: qualitative agreement is granted; "excellent agreement" with tuned parameters and no residuals is not | none |
| F-02 | Fig. 3a shows the fringes evolving continuously from the centre outward, and the simulations reproduce them. | partly: Fig. 3a is at ytip = 0 only and the simulations are qualitative (F-05); the electron-side control is still missing | none |
| F-05 | Simulations at experimental resolution over the full area are too costly; qualitative reproduction is what was claimed ("effectively"). | yes: the verdict grants the qualitative resemblance in feature spacing | none |
| G-01 | Co-located extrema plus the established FP–Ic link [40, 41] suffice to say the mechanism affects Isw (abstract wording). | yes: "affects" is the strongest reading granted; "determines" is not shown | none |
| G-02 | The abstract claims only consistency with ABS resonance shifts. | yes: Partially Supported reflects that; the p. 8 text asserts a mechanism | none |
| G-08, G-10 | One clean device demonstrates the principle. | yes: the strongest reading is stated for one device | none |
| B-07 | The paper uses the Isw–G equivalence only to study fringe positions in G, for which co-location suffices. | not fully before this pass | severity lowered from Major to Minor (see §6) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 is a headline claim (the title's "lensing" rests on it) judged Partially Supported but given Minor; the rubric rule makes a headline claim that stands only in narrower form Major. The validator flagged it; the change follows the rubric rule on the claim's merits. | Severity Minor → Major; added to M2 in the synthesis | 03_scrutiny/group_E.md, 06_synthesis.md, claims.json | E-02 | no (severity only) |
| 2 | D-03 (Lc = 460 ± 25 nm) was marked headline in Phase 2, but neither the title, the abstract nor the conclusions depend on the Lc value; the exclusion that does matter is D-04, not headline. The validator flagged its Minor severity as inconsistent with headline status. | Headline yes → no (severity Minor kept, since a failure of the value changes only a supporting detail); removed from Section 9 of the synthesis. 00_extraction H4 still lists "Lc does not change" as part of a headline; this is the Phase 0 record and is superseded here | 02_claims_registry.md, 06_synthesis.md, claims.json | D-03 | no |
| 3 | B-07 severity Major overstated the consequence: the claim's stated use (studying fringe origin in G) needs only positions, which hold | Severity Major → Minor; M5 heading adjusted | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-07 | no (severity only) |
| 4 | First draft of the D-04 estimate used the global average tip term and gave ~1 nm interface shift; recomputation with the local term at xtip gave ~10 nm | Text of D-04 and M1 rewritten with the recomputed estimate | 03_scrutiny/group_D.md, 06_synthesis.md | D-04, D-05 | no |
| 5 | Citation-verification status set to partial in the Phase 0 draft of run.json and the synthesis header; all nine sources the review relies on were opened and confirmed | Set to all | run.json, 06_synthesis.md | none | no |
| 6 | Blocked-by entries for B-10 and E-02 named claims they do not fail solely because of | Removed | 03_scrutiny/group_B.md, group_E.md | B-10, E-02 | no |
| 7 | Phase 1 ad hoc items referred to provisional citation ids C-015, C-016 | Renumbered to C-007, C-008 | 01_checklist_and_references.md | none | no |
| 8 | References to "Topic 4" for the sub-gap conductance point | Corrected to Topic 2 | 03_scrutiny/group_A.md, group_G.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining "C-015" or "C-016".

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was reached at abstract level only and supports only the general point that sub-gap I–V characteristics of SNS junctions carry Andreev-reflection structure (Topic 2, P-49). The reviewer's own argument that a scalar potential drops out of the electron–hole loop phase (G-02, G-04, M5) is not attributed to any source beyond the retroreflection statement of C-009 and is flagged in the synthesis for an expert to check.
