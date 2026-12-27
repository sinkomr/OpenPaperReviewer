# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, but not the reasoning that produced them)
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org and www.nature.com reachable; Optica, OhioLINK, AIP/Silverchair and APS refused by the session's network policy)

## 1. Sources

`verify_citations.py` was run on `citations.json`: 15 records match (first author, year, title; C-001 and C-015 differ only by markup in the title), 2 have no identifier (C-008, C-009), no correction or retraction reported. The citations table now has 17 entries: C-001 to C-014 from Appendix B of the synthesis, and C-015 to C-017 added here for sources the scrutiny blocks discuss but the table left out (Ref. [10] in F-02; Refs. [35] and [36] in D-08).

Every quotation recorded for a source opened in full was found in the downloaded text (C-002, C-003, C-004, C-005, C-006, C-007, C-012; three matches needed the ﬁ/ﬂ ligatures normalized). The exponents Wang et al. are cited for in C-02 (2.9–3.7 for GaN photocurrent; 1.4 for a sub-quadratic channel) are in the full text. The Oliveira abstract (C-001) was re-read through Crossref and contains the quoted 2.23 eV value.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [3] Siebenaller et al., CLEO 2024 JTh2A.1 | none | could not open | — | stays unverified; A-04 is Cannot Evaluate (Major), which may rest on it |
| C-009 | [4] Siebenaller, dissertation (2025) | none | could not open | — | as C-008 |
| C-011 | [11] Sipe & Shkrebtii, PRB 61, 5337 (2000) | metadata | could not open | — | stays unverified; E-04 (Minor) already says the [11] quotation is unchecked |
| C-013 | [30] Rumi & Perry, Adv. Opt. Photon. 2, 451 (2010) | metadata | could not open | — | stays unverified; A-05 (Minor) rests on stated reasoning |
| C-016 | [35] Koch et al., Solid State Commun. 17, 847 (1975) | metadata | could not open (not tried: Minor claim) | — | added; D-08 (Minor, Low) already marks it unverified |
| C-017 | [36] Young & Rappe, PRL 109, 116601 (2012) | metadata | could not open (not tried: Minor claim) | — | as C-016 |

Two sources that Phases 4–6 left at the record level were reached at the abstract in this phase, and one source the table had left out was added and reached:
- C-010 ([40] Zhang et al., APL 2022), through Crossref. It supports the paper's citation: the shift-current origin "was confirmed by an analysis of the excitation power dependence". The review's D-13 sentence "reached only at the record level" was replaced, and the deep dive `04_references/ref_40.md` updated. The abstract also reports ferroelectric switching of the current, a symmetry control this paper lacks. That reinforces, not weakens, D-06/E-01.
- C-014 ([9] Sotome et al., PNAS 2019), through Crossref: "subpicosecond charge swing". It supports the F-02 statement that shift currents are fast in other materials.
- C-015 ([10] He et al., PRR 2024), through the arXiv preprint abstract (arXiv:2207.03772): shift current generated within 10–20 fs, a theory result. Added to the table.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-012, C-014, C-015 (11 sources). No source was found to be misattributed, misdescribed or nonexistent.

## 2. Numbers

Figure values behind the Critical findings were re-read from my own 300 dpi renders of pp. 5, 6, 11 and 3 (work folder, not the repository), by pixel tracing calibrated on the frame lines. Fig. A5 log panel: frame at x = 1433/1911.5 px (650/1100 nm), y = 261/680 px (10⁻¹/10⁻⁴ W).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: laser power minima | 1.156 eV (0.45 mW), 1.227 eV (0.86 mW), 1.322 eV (2.2 mW) | 1.156 eV (0.44 mW, 1072 nm), 1.228 eV (0.87 mW, 1009 nm), 1.322 eV (2.18 mW, 938 nm) | trace of Fig. A5 log panel; E = 1239.84/λ | yes |
| C-04 table: power at peak and neighbour energies | 0.45, 5.0, 0.96, 7.3, 2.7, 20.5, 30.3 mW | 0.46, 5.02, 1.01, 7.39, 2.79, 20.4, 30.3 mW | same trace at 1.154, 1.190, 1.224, 1.265, 1.313, 1.404, 1.49 eV | yes |
| C-04 table: PR at peaks | 2.0–3.0, 0.7–1.2, 0.5–0.9 nA/W; baseline 0.34, 0.32 | peak maxima ≈2.97, 1.14, 0.85 nA/W; baseline 0.26–0.42 (curve width) | trace of Fig. 2a, frame x = 553.5/943.5 px (1.00/2.00 eV), y = 691.5/398.5 px (0/3 nA/W) | yes |
| C-04 table, peak 3 implied current | 1.5–1.9 pA | 1.4–2.4 pA | 0.5 × 2.7 = 1.35; 0.9 × 2.7 = 2.43 | **no**: corrected |
| C-04, I-1: "≈1 pA at each strong peak" | ≈1 pA | 0.7–1.3 pA (peaks 1, 2); 1.4–2.4 pA (peak 3), against 1.7–2.3 pA at the neighbouring maxima | from the table rows | **no** for peak 3: corrected. Peak 3's current equals, and does not exceed, the neighbouring maximum, so "no peak in current" stands |
| C-02, I-1: local exponents across the dips | 0.53 and 0.45 ± 0.2 (current falls 2.4× and 1.6×) | 0.39 (0.24–0.56) and 0.22 (−0.04 to 0.55) (current falls 1.9× and 1.2×) | ln(1.7/0.9)/ln(5.0/0.96) = 0.636/1.651; ln(2.34/1.89)/ln(7.3/2.7) = 0.214/0.994; ranges from the ends of each PR range | **no**: corrected. The exponents are lower than stated, so the argument against P² is stronger |
| C-02: 2PA expectation | 27× and 7× | 27.1× and 7.3× | 5.21², 2.70² | yes |
| C-02: whole range | power 69×, current 14×, exponent ≈0.6 | 0.62 | ln 14 / ln 69 = 2.64/4.23 | yes |
| C-02: order of magnitude | ≈3 GW/cm²; 0.6–6 pA | 2.8 GW/cm²; 0.6–6 pA | 1 mW/80 MHz = 12.5 pJ; /140 fs = 89 W; /π(1 µm)² = 2.8 GW/cm²; βId = (1–10)(2.8)(2×10⁻⁵) = 0.6–6×10⁻⁴; × 1 mW × 10 µA/W | yes |
| C-05, C-07: spacing in total energy | 0.16–0.18 eV; 2 × 85.4 = 171 meV = 1378 cm⁻¹ | 0.16, 0.16, 0.18, 0.18 eV; 170.8 meV = 1377.6 cm⁻¹ | Table II differences; × 8.0655 cm⁻¹/meV | yes |
| C-07: 85.4 meV in wavenumber | 689 cm⁻¹ | 688.8 cm⁻¹ | 85.4 × 8.0655 | yes |
| C-07: highest Raman modes | 550–620 cm⁻¹ = 68–77 meV | 68.2–76.9 meV; Fig. A1 axis ends near 750 cm⁻¹, no mode above the ν-PS3 group | /8.0655; Fig. A1 re-viewed | yes |
| C-11: implied current above 1.5 eV | 16 → 24 pA while power 30 → 12 mW | 15 pA (1.50 eV) → 24 pA (1.75 eV); power 30.0 → 11.9 mW | PR 0.5 × 30.0; 2.0 × 11.9 | yes |
| D-12: local exponents, θ = 0° | 0.76, 0.80, 0.69, 0.59 | 0.76, 0.81, 0.70, 0.58 | ln(I₂/I₁)/ln(P₂/P₁) from the traced 1.0, 2.0, 3.5, 5.7, 7.5 pA, checked against my render of Fig. 3d | yes |
| D-12: crossover-model reply (defence pass) | — | I ∝ P/(1+P/P₀)^½ with P₀ = 35 W/cm² gives 0.84, 0.75, 0.67, 0.61 | n = 1 − x/(2(1+x)) at the geometric-mean power of each range | added to D-12 |
| C-04 (defence pass): β enhancement needed for a real 2PA resonance at each dip | — | 82× (peak 1), 15–24× (peak 2), 6× (peak 3) | PR/P ∝ β for 2PA: (2.5/0.45)/(0.34/5.0); (1.0/0.96)/(0.32/7.3 or 0.34/5.0); (0.7/2.7)/(0.32/7.3) | added to the defence pass below |
| Random: C-06 slope | 85.0 ± 1.5 meV | 85.0 meV, s = 4.8 meV, SE 1.53 meV | Σ(x−x̄)y = 0.85 eV, Σ(x−x̄)² = 10; residual SS = 70×10⁻⁶ eV², 3 dof | yes |
| Random: D-01 | 9000:1 | 8997 | 5.83×10⁻⁴/6.48×10⁻⁸ | yes |
| Random: C-08 | Eb 30–80 meV | 30–80 meV | 2.33–2.38 − 2.30 | yes |
| Random: B-05 fringe period | 1.0–1.6 eV for 200 nm | 1.0–1.55 eV | hc/(2nd) = 1239.84/(2 × n × 200) eV for n = 2–3 | yes |
| Random: D-02 vertical I–V | "≈0.4–0.55 nA near +5 V against ≈ −0.15 nA" | ≈400–550 nA and ≈ −150 nA | Fig. 1c right, axis in nA, re-viewed | **no**: unit slip, corrected in D-02 and in `00_extraction.md`; verdict unaffected |
| Random: C-01 dark-current oscillation | ≈100 pA at 3 V | ≈0–100 pA oscillation between −1 and 5 V | Fig. 1b right, re-viewed | yes |

Also corrected: "Peak 1 is the first data point of the scan" (C-04, C-08, synthesis). Peak 1 at 1.154 eV (1074 nm) lies about three 2 nm steps from the 1080 nm (1.148 eV) end of the scan. Fig. 2a has data from ≈1.145 eV.

## 3. Quotations

All 57 claim texts were matched mechanically by `build_claims.py` against `paper_raw.txt`: 39 exact, 14 as words only, 4 not found. The 14 word-only matches differ only by the space the text layer inserts in "CuScP2 S6" and by symbols; their numbers were compared by hand and agree. The four not found were checked by hand and are verbatim and correctly located:
- B-07: split by Table I between "Two strong" (line 224) and "broad sub-Eg PL emission peaks…" (line 290).
- C-02: "two-photon" is broken across a line in the abstract ("twophoton").
- D-07: spans a line break.
- D-10: the ∇kφ^a_vc symbol is garbled, as the registry notes.

The paper quotations that Critical and Major findings use were also matched, all verbatim: "cannot conclusively determine the exact origins of peaks 1-5", "could in fact be due to 1PA photocurrent…", "may be a more likely explanation", "sub-optimal back-to-back Schottky contacts", "though further theoretical studies are required…", "Figure 1d- right", "Ref.[[1]]", "DE1 - DE4" and "DB5". Two source quotations given in the review only in part were matched in context: the C2/c sentence in Ref. [2] and the gauge sentence in Ref. [5].

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, before and after the corrections: 0 problems. After the rebuild, Appendix A was compared programmatically with `claims.json` (tier, verdict, severity, confidence): 0 mismatches. The only change was C-08's severity, which was updated in the block, Appendix A and `claims.json` together. Before Phase 7, no claim differed between its block and Appendix A.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Real excitonic resonances could happen to lie at the power dips; the PR, not the raw current, is the physical quantity. | yes, in C-04 (Alternatives) | answered with evidence: under the paper's own 2PA picture PR ∝ βP, so a real resonance would need β to rise 82×, 15–24× and 6× exactly within 0.01 eV of each of three power minima; for any n ≥ 1, PR cannot peak where P dips unless β does | — |
| C-05 (Critical) | "Higher order phonon side bands" could involve phonon pairs. | partly (C-07) | answered with evidence: two ν-PS3 phonons (≤620 cm⁻¹ each) give ≤154 meV, against 170.8 ± 4.4 meV in total energy (slope ± its stated error, doubled), ≈4σ away; no combination in Fig. A1 matches | — |
| C-09, C-10 (Critical, headline) | The body hedges: "cannot conclusively determine the exact origins of peaks 1-5" (p. 5). | yes, in C-04, C-09, I-1 | none: the abstract and conclusions (Sec. IV, p. 7) state the excitonic, phonon-mediated origin without the hedge, so the rubric's exception for stated limitations does not apply | — |
| C-07 (Major) | The slope is meant in photon energy, as the paper's Fig. 2c plots it. | yes, in C-07 | none: 85 meV (689 cm⁻¹) is no reported mode either | — |
| C-08 (Major) | The value is offered only as what "may be a more likely explanation", and the paper says it cannot determine the origin of the peaks; the conclusions do not use Eb. | no | severity lowered to Minor | Sec. III.C, p. 5 ("may be a more likely explanation"; "cannot conclusively determine the exact origins of peaks 1-5"); Sec. IV, p. 7 does not mention the binding energy. Every conclusion the paper draws survives without it, and the excitonic claims are judged in C-04, C-09 and C-10 |
| C-02 (Major, headline) | The magnitude fits 2PA, and the 1PA spectrum cuts off at 2.2 eV. | yes, in C-02, C-03 | none; the recomputed exponents (≈0.2–0.4 across the dips) are lower than first stated, so the objection is weaker | — |
| A-04 (Major) | Cc is established in the cited SHG and XRD work [3, 4]. | yes, in A-04 | none: [3] and [4] could not be opened; [2], opened, gives C2/c; Cannot Evaluate stands | — |
| F-01 (Major, headline) | "Establishing" refers to optoelectronic activity of a material already known to be non-centrosymmetric. | yes, in F-01 | none: the symmetry rests on unread sources and a contrary cited one, and the BPVE headline needs it | — |
| D-06 (Major) | A sign flip at fixed photon energy by rotating polarization (405 nm) is hard to get from two Schottky junctions. | yes, in I-3, D-11, D-15 (dichroism acting on the junction balance) | none: dichroism is not measured, and the paper gives no α(E) or axis data to exclude it | — |
| D-12 (Major, headline) | A crossover function reaches ½ only asymptotically, so 0.6 at the top of the range is what "a transition from linear to square-root" looks like. | no | answered with evidence (added to D-12 and I-5): such a function with P₀ ≈ 35 W/cm² gives 0.84–0.61, close to the trace, but one decade on linear axes does not single it out, and the fit is not given; verdict and severity stand (a headline claim narrowed is Major by the rubric) | — |
| E-01 (Major, headline) | The abstract says only "consistent with". | no | answered with evidence (added to E-01): the sentence presupposes "this bulk photovoltaic effect" and calls the power law "characteristic", while Ref. [5] gives a shift current linear in intensity [C-003], and the title drops the hedge (E-03); Ref. [40] [C-010] adds electrical switching, a control absent here | — |
| E-02 (Major) | The sentence itself concedes that "further theoretical studies are required to clarify the precise origin". | yes, in E-02 | none: the concession is about mechanism, not about a bulk versus contact origin | — |
| E-03, E-05 (Major, headline) | As E-01. | yes | none | — |
| F-02 (Major) | "Candidate" is hedged; a 2PA detector used as an intensity correlator is ultrafast whatever its electrical speed. | no | answered (added to F-02): the speed objection is weakened, but the 2PA order is unshown (blocked by C-02), so the verdict stands; severity kept at Major as for C-02 | — |
| F-04 (Major, headline) | "Non-linear" covers the sublinear power law. | yes, in F-04 | none | — |

Severity changed: C-08, Major to Minor. No verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Peak 3 implied current given as 1.5–1.9 pA; "≈1 pA at each strong peak" | 1.4–2.4 pA; 0.7–1.3 pA at peaks 1 and 2 | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-04 (I-1) | no |
| 2 | Local exponents across the dips given as 0.53 and 0.45 ± 0.2; "near P^0.5" | 0.39 (0.24–0.56) and 0.22 (−0.04 to 0.55); "P^0.6 or less" | `group_C.md`, `05_methods.md`, `06_synthesis.md` | C-02, C-04 (I-1, I-2) | no |
| 3 | "Peak 1 is the first data point of the scan" | about three 2 nm steps from the 1080 nm end | `group_C.md`, `06_synthesis.md` | C-04, C-08 | no |
| 4 | Vertical I–V read in the wrong unit (0.4–0.55 nA) | ≈400–550 nA, ≈ −150 nA | `group_D.md`, `00_extraction.md` | D-02 | no |
| 5 | C-08 rated Major although the paper hedges the value and its conclusions do not use it | severity Minor, with the passages named | `group_C.md`, `06_synthesis.md` (I-1, §4, Appendix A), `claims.json` | C-08 | no (severity only) |
| 6 | Ref. [40] described as record-only | abstract read; supports the paper's citation; D-13 text and deep dive updated | `group_D.md`, `04_references/ref_40.md`, `06_synthesis.md` (I-5, §6, Appendix B/C) | D-13 | no |
| 7 | Refs. [9], [10] record-only / not opened | abstracts read; F-02 updated with the correlator reply | `group_F.md`, `06_synthesis.md` (I-2, §6, Appendix B/C) | F-02 | no |
| 8 | D-12 and E-01 did not answer the strongest replies | crossover-model and "consistent with" replies answered | `group_D.md`, `group_E.md`, `06_synthesis.md` (I-5) | D-12, E-01 | no |
| 9 | Citations table lacked Refs. [10], [35], [36] that blocks discuss; statuses unset | C-015–C-017 added; statuses set; header row set | `06_synthesis.md`, `citations.json` | D-08, F-02 | no |

Final sweep: no source was marked as an error, so none needed removal. A search of every phase file found no remaining "to be set in Phase 7", "record only" for C-010 or C-014, "first data point", or the superseded exponent values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 [3] and C-009 [4]: the Cc space group and SHG two-fold symmetry (A-04 Cannot Evaluate, Major; A-06, D-09, F-01). The review treats them as unread throughout.
- C-011 [11]: the shift-vector quotation in E-04 (Minor), stated there as unchecked.
- C-013 [30]: 2PA as a third-order process in A-05 (Minor), marked as the reviewer's reasoning.
- C-016 [35] and C-017 [36]: two of the three sources for D-08 (Minor, Low confidence).

No Critical severity or Contradicted verdict rests on an unverified source. All rest on locations in the paper, and the Contradicted verdicts based on C-003 (D-07, D-10, E-04) rest on a source opened in full.
