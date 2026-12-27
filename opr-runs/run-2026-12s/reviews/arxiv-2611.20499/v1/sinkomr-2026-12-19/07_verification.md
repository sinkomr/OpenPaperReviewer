# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the output folder but not the reasoning behind the review)
Web access: yes (OpenAlex record and abstract of each DOI; no publisher full text was opened)

## 1. Sources

Collected by searching phases 1-6 for `C-0nn` and for reference numbers. Every `C-001` to `C-009` was already in the table. Phase 1 also reported record matches for refs. [1], [3], [4], [9], [10], [13], [17], [21], [33] and discusses [12], none of which had an entry; they were added as C-010 to C-019. `verify_citations.py`: 18 matches, 1 without identifier ([12], a book chapter). The title of C-008 contains MathML in the record and matches by hand.

No Critical finding and no Contradicted verdict exists, so no verdict rests on an unverified source. The Major findings rest on the paper's own data; the outside sources they cite (C-001 to C-004) were opened at abstract level in this phase and the quotations match the abstracts verbatim.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Cardona and Kremer 2014 (ref. [11]) | metadata (OpenAlex has no abstract) | could not open | - | B-06 stays Supported, Medium; the claim is hedged ("typically") and C-003/C-004 are consistent |
| C-007 | Makuła et al. 2018 | metadata (no abstract) | could not open | - | used only as an ad hoc benchmark for P-27 |
| C-008 | Yin et al. 2011 (ref. [31]) | metadata (abstract describes a DFT electronic-structure study of TiNCl but says nothing on gap or band shape) | could not open | - | E-02 stays Supported, Low |
| C-009 | Tanaka et al. 2022 (ref. [16]) | metadata (no abstract) | could not open | - | A-01 stays Supported, Medium |
| C-010, C-012, C-013, C-014, C-017, C-018 | refs. [13], [1], [3], [4], [17], [33] | metadata | could not open (record matches; the review attaches no content statement) | - | added to the table as unverified |
| C-019 | ref. [12] (book chapter) | none | could not open | - | added as unverified; F-05 rests on C-005 |

Valid: C-001, C-002, C-003, C-004, C-005 (abstract read; quotation verbatim in the abstract and supports the statement attached to it), C-011 (PBE), C-015 and C-016 (refs. [9], [10]: a photoemission and an STM/STS study of TiNCl, as G-01 describes). 8 sources.

Notes on content: C-004's abstract has the two opposite-weight oscillators in the order "increase at low temperatures and a decrease at higher temperatures", the reverse of TiNCl, which the review says; C-001's abstract states the S-shaped shift and "when Ep redshifts, the spectral width is observed to narrow", as quoted in B-05.

## 2. Numbers

Scripts: `/root/opr-work/verify/nums.py`, `profile.py`, `misc.py`. kB = 0.08617333 meV/K; Table I: E0 = 1256.0, A1 = 35.6, A2 = −2.98, E1 = 8.93, E2 = 1.24 meV; Eg(T) = E0 + Σ Ai [1/(exp(Ei/kBT) − 1) + 1/2].

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, B-05: Eg(6 K), Eg(300 K) | 1272.0, 1297.9 meV | 1272.01, 1297.94 | direct evaluation; difference 25.9 meV | yes |
| D-01: Eg(100, 150, 200, 250 K) | 1272.6, 1278.5, 1284.8, 1291.3 | 1272.63, 1278.48, 1284.80, 1291.32 | direct evaluation | yes |
| B-05, D-01: minimum | ≈ 41 K, 1268.3 meV, 3.7 meV below Eg(6 K) | 40.6 K, 1268.31 meV, 3.70 meV | grid search 6-100 K | yes |
| D-02: terms at 300 K | +104 and −62 meV | +104.08 and −62.14 (net +41.9) | A1(1/(e^{8.93/25.85} − 1) + 1/2); same for i = 2 | yes |
| D-01: high-T slope | 0.344 − 0.207 = 0.136 meV/K; measured ≈ 0.13 | 0.3435 − 0.2071 = 0.1364; measured (1298.3 − 1279.4)/150 = 0.126 | Σ Ai kB/Ei | yes |
| B-05: peak − Eg offset in the Gaussian-broadened Boltzmann model | 0.52 meV at 6 K, 2.0-2.3 meV at 30 K, b = 5-9 meV | 0.50-0.52 meV (6 K); 2.00, 2.18, 2.30 meV (30 K) for b = 5, 7, 9 meV | numerical convolution of exp(−E/kBT) (E ≥ 0) with exp(−E²/b²), peak position | yes |
| B-05: half of the dip is offset | offset change 1.5-1.8 meV; peak shift 1.3 meV gives Eg fall 2.8-3.1 meV | 1.5-1.8 (offset 6→30 K) + 1.3 = 2.8-3.1 meV | arithmetic | yes |
| D-02: profile of E1 (E2 free), σ = 1 meV | 2.5-11.6 meV | 4.4-11.6 meV (σ = 0.5: 5.1-10.3) | 19 noise-free points (14 from 6 to 50 K, then 100-300 K every 50 K); E0, A1 ≥ 0, A2 ≤ 0 solved linearly on a grid of (E1, E2); Δχ² < 1 | **no: lower bound corrected** |
| D-02: E1 with E2 fixed at 1.24 meV | 7.0-11.3 | 6.95-11.25 | same | yes |
| D-02: E2 range | 0.2-6 meV | from the grid edge (0.1) to 6.3 meV (σ = 0.5: to 5.4) | same | roughly; stated as "from near 0 to ≈ 6 meV" |
| D-02: A2 at equal fit quality | −1 (0.5 meV), −9 (3 meV), −40 (6 meV) | −1.5 to −0.8 (0.5 meV); −24 to −8 (3 meV); −2600 to −210 (6 meV, A1 and A2 cancel) | same, A2 range over Δχ² < 1 | **no: the 6 meV value corrected** |
| A-04, C-01: expansion 5.7 → 300 K (Table S1) | c 0.64 %, a 0.08 %, b 0.12 %, V 0.84 % | 0.638, 0.081, 0.117, 0.835 % (areal ab 0.198 %) | (x300 − x5.7)/x5.7 | yes |
| C-02: Eq. (A.1) at 300 and 100 K | 0.871 %, 0.11 % | 0.871 %, 0.110 % | 1.024 % × (1/(e^{20.1/kBT} − 1) + 1/2) − 0.512 % | yes |
| C-03, C-04: sensitivity | −0.17 eV per ln V; ≈ 0.7 eV per areal strain; 26/1.4 ≈ 19 | −0.167 eV; 0.707 eV; 18.6 | 1.4 meV / 0.0084; 1.4 meV / 0.00198 | yes |
| A-02: laser power | ≈ 3.0 mW | 3.02 mW | π (0.02 cm)² × 2.4 W/cm²; the 400 µm excitation spot is stated in SM S1 (taken as a diameter, uniform) | yes |
| F-02: order-of-magnitude coupling ratio | slope ratio 0.60; g2²/g1² ≈ 0.7 | 0.207/0.344 = 0.60; 0.60 × 60 × (1.24/8.93)² = 0.69 (N1/N2 = 50-70: 0.58-0.81) | slope of term i ∝ N g²/E²; N from the DOS | yes |
| F-02, E-05: DOS heights | spike ≈ 0.0058, continuum 0.0042-0.0045 states/meV; ≈ 0.03 states in 0-6 meV; Cl band ≈ 1.6 states/meV at 10.6 meV | re-read on the 300 dpi crops of Figs. 7(b) and 6(c): spike ≈ 0.0058, continuum ≈ 0.0043-0.0045; 0.0045 × 6 = 0.027; Cl peak 1.4-1.6 states/meV | read off the figures (± 50 %, as stated) | yes |
| E-01 | ratio 0.49 | 0.623/1.2722 = 0.490 | division | yes |
| D-05 | E2/kB = 14 K; slope −0.21 meV/K | 14.4 K; −0.207 meV/K | arithmetic | yes |
| Values read from Fig. 3 | Eg(6 K) ≈ 1.272, lowest point near 50 K ≈ 1.268, 300 K ≈ 1.298 eV; dip 3-4 meV | consistent on the 300 dpi page 4 | image check | yes |
| Fig. 1(b), (c) | peak 1.273 → ≈ 1.32 eV; two guide lines ≈ 1.3 meV apart | consistent on page 2 | image check | yes |

The profile calculation is a synthetic-data estimate under stated assumptions (grid, σ, signs held); the correction changes the numbers quoted in D-02, F-02, F-03, F-04, E-04, E-05, 05_methods and the synthesis, not any verdict.

## 3. Quotations

`build_claims.py` matched all 34 claim texts against `paper_all.txt`: 31 exact, 1 as words only (C-02), 2 not found (B-02, F-03). All three checked by hand against the PDF layout text (`pdftotext -layout`): B-02 breaks as "lowest-/temperature region" (line-end hyphen, p. 3); F-03 breaks as "Cl-/dominated" (p. 6); C-02 ("Eeff = 20.1 meV and C1 = 1.024%", p. 8, Appendix A1) differs only in the symbols ∆V/V0 and the subscripts. All are verbatim and correctly located. Quotations from the cited sources (C-001 to C-005) were compared with the OpenAlex abstracts: verbatim. Quotations of the paper inside scrutiny blocks other than the claim texts were not matched mechanically beyond a search for the ones quoted in the Major findings (the "S-shaped" and "future work" passages).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdicts, severities and confidence in the blocks, the synthesis table (Appendix A) and `claims.json` agree for all 34 claims. Counts: 23 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate; severities 6 Major, 5 Minor. Headline rule: the 9 headline claims are 5 Supported (B-06, C-04, E-04, E-05, F-01) and 4 Partially Supported with Major (B-04, B-05, D-02, F-02); no headline claim is Unsupported or Contradicted. Every summary is within 40 words and equals the block's Summary line.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The claim is hedged ("can be understood in terms of"), and the PL-fit Eg matches the F(R) edge at both temperatures measured (Fig. 2, 1.272 and 1.298 eV, ± 5 meV) | yes, B-04 gives exactly that as the established part | none (Major kept: the PL-derived Eg is the quantity of the headline claims; the edge cannot test a 3-4 meV change, the paper measured F(R) at 6 and 300 K only, Sec. II A) | none: the hedge in the sentence does not supply an edge measurement between 6 and 300 K |
| B-05 | The dip is seen in the raw peak (Fig. 1c, ≈ 1.3 meV) and as a systematic 3-4 meV trend over ≈ 12 consecutive points in Fig. 3, larger than their ≈ 1 meV scatter; XRD shows no lattice change at those temperatures | partly: the block grants the raw peak shift and the 26 meV rise, but said "not shown to exceed the fit uncertainty" and called "around 50 K" wrong | answered with evidence: wording corrected in B-05 (trend exceeds the point scatter; the lowest plotted point is at 50 K, so "around 50 K" is consistent with the data). Verdict and severity kept (Partially Supported, Major): the trend is not shown to be the gap rather than the emission, rests on one pellet, and about half of it is the model's thermal offset (recomputed above) | none lowers it: Fig. 1(c) and Fig. 3 support the trend, not its interpretation as a gap |
| D-02 | The paper calls E1, E2 "effective" and says E2 "should be regarded as an effective low-energy scale rather than a precisely determined phonon energy" (Sec. III B, p. 5), and the fitted values do reproduce Fig. 3 | partly: D-05 is credited, but the abstract ("characteristic phonon energies"), Table I and Sec. III D use 1.2 meV as a DOS-matching energy, and nothing of the kind is said for E1 | none (Major kept: the paper's caveat on E2 is ignored by its conclusions, so the stated-limitation cap in the rubric does not apply; E1 carries no caveat). Numbers corrected (E1 4-12 meV) | Sec. III B, p. 5 (the E2 caution) answers the objection for E2 only in the sentence itself, not in the abstract or Sec. III D |
| F-02 | The sign assignment is read from the fit; the abstract says "suggest"; the conclusion says "support the interpretation"; a Cl band and a 1.2 meV DOS feature lie close to E1, E2; the paper states that a quantitative evaluation is future work (p. 7) | yes, in F-02 (order-of-magnitude coupling ratio, isotope test not made) | none (Major kept: "suggest" hedges the role of electron-phonon coupling (F-01), not the clause "with low- and higher-energy phonons contributing…", and the future-work sentence refers to the Fan/Debye-Waller evaluation, which the assignment needs) | p. 7 "A quantitative evaluation … remains a subject for future work": cited in the block, does not lower the finding because the assignment is stated without it |
| F-03 | "we interpret" and "suggests" are hedged; Cl modes dominate the DOS at E1 and, by DOS/ω weighting, contribute most | yes, F-03 gives this as the strongest reading | none (Major kept: the paper's conclusion (Sec. IV) states the assignment; the allowed range of E1 takes in other bands; slope ∝ N g²/E² still leaves a 23-24 meV Ti/Cl peak at ≈ 0.2 of the same N g² weight) | Sec. III D, p. 6 and Sec. IV: hedged wording, but not a stated limitation (no limitation is named) |
| F-04 | "an effective representation" (Sec. III D, p. 7) and D-05 say that E2 is not a phonon energy | partly: F-04 and D-05 note it | none (Major kept: Sec. IV states "the lower one reflects low-energy acoustic phonons in the crossover region" without the qualifier, and no data pin E2 to the crossover) | Sec. III D p. 7 "effective representation": concedes the energy is effective but not that the DOS crossover is the origin |

Severity re-rated on the rubric's tests alone: all six stay Major (each would narrow a headline claim or a Sec. IV conclusion without removing it; none leaves every conclusion standing as written; none removes a headline claim). No verdict was lowered. No Contradicted verdict and no Critical severity exists.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Profile ranges for D-02: E1 given as 2.5-11.6 (σ = 1) and 4.1-10.3 (σ = 0.5); E2 as 0.2-6 meV with A2 down to −40 meV at E2 = 6 meV | E1 4.4-11.6 (5.1-10.3), "≈ 4-12 meV"; E2 from near 0 to ≈ 6 meV; A2 from −1 to below −200 meV | 03_scrutiny/group_D.md, group_E.md, group_F.md, 05_methods.md, 06_synthesis.md | D-02, D-05, E-04, E-05, F-02, F-03, F-04 | no |
| 2 | B-05: "not 'around 50 K'" and "not shown to exceed the fit uncertainty" overstated: the lowest plotted point is at 50 K and the trend exceeds the point scatter | wording corrected (the data do not fix the minimum between 50 and 100 K; no fit uncertainty is given); synthesis minor point amended | 03_scrutiny/group_B.md, 06_synthesis.md | B-05 | no |
| 3 | `citations.json` lacked the sources named in Phase 1 (refs. [1], [3], [4], [9], [10], [13], [17], [21], [33]) and the discussed ref. [12] | entries C-010 to C-019 added (C-011, C-015, C-016 confirmed at abstract level; the others unverified) | citations.json, 06_synthesis.md (Sec. 6, Appendices B and C) | G-01 (C-015, C-016); none else | no |
| 4 | Synthesis said all 15 records matched and that four records were unverified | updated to 18 records and the 11 unverified sources | 06_synthesis.md | - | no |
| 5 | `claims.json` rebuilt from the registry and blocks after the edits; `run.json` finished date and verification fields set | - | claims.json, run.json | all | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded ranges (`3-11`, `0.2-6`, `2.5-11`, `−40`) and no source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (B-06, Medium confidence); C-007 (benchmark for checklist item P-27 only); C-008 (E-02, Low); C-009 (A-01, Medium); C-010 (the paper's GaAs thermal-expansion precedent, used only as context in C-04); C-012, C-013, C-014, C-017, C-018 (background references, no statement of the review rests on them); C-019 (ref. [12]; the Fan/Debye-Waller statement in F-05 rests on C-005). No Critical finding or Contradicted verdict rests on an unverified source.
