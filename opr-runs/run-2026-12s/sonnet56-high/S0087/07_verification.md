# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper materials, not the reasoning behind them)
Web access: yes

Sources were checked against the texts and database records saved in this run, by a new record lookup on the citations table, and, for C-017 and C-018, by opening them on the web during this phase.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Mydosh, Rep. Prog. Phys. 78, 052501 (2015) | abstract | error | unsupported | The abstract does not give the frequency-shift range, a list of the tests or the competing-interaction condition. E-08 and 05 reworded; the range now rests on C-013 and C-018, the condition (E-09, I-5) on C-013 |
| C-013 | Tahriri et al., arXiv:2512.19818 | full_text | error | unsupported | The source puts the broad specific-heat peak near Tf, not above it. D-05 and I-1 reworded; the argument survives because the 8–15 K window is 1.1 to 2.1 Tf |

Valid: C-001 to C-011, C-014 to C-017 (15 sources), and C-018, added in this phase. The record lookup matched all 18 records; titles it could not match because of markup (C-002, C-003, C-008, C-016) and quotations with markup or symbols (C-002, C-004, C-010) were compared by hand. C-015's quotation only points to its Fig. 2; the value used (U near 4 eV for Rh) was read there and agrees. C-017 was upgraded from abstract to full text: it reports transitions at 5 and 6 K and at 5.5 K, which G-09 rests on.

Collection: every outside source cited in phases 1 to 6 has an entry. Paper refs. 29, 34, 35 and 64 are mentioned as not opened; no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, C/T from SI S14g (read from the image) | 150 ± 30 at 2 K, 250 at 5 K, 310 at 8 K | 145, 240, 310 | C ≈ 0.29, 1.2, 2.5 J mol⁻¹K⁻¹ divided by T | yes |
| D-05, fit at 2 K | 0.63 J mol⁻¹K⁻¹ | 0.63 | 312.5 × 2 + 0.84 × 8 ≈ 632 mJ (δ term small) | yes |
| D-06, m* from C/T ≈ 150 | 22 to 24 m0 | 22 m0 (17 to 26) | 45 × 150/312 = 21.6 | no; corrected |
| D-03, per atom and entropy | 12; 0.87; 1.6 to 3.6; 320 | 11.8; 0.87; 1.56 to 3.61; 322 | 200/17; 87 × 10 K; 0.27 R ln 2 to ln 5; 87/0.27 | yes |
| D-08, per atom | 214 and 18 | 214, 18.4 | 428/2; 312/17 | yes |
| E-01, moment and Fe equivalent | 10⁻⁵ µB per Rh; 1.6 ppm | 8 × 10⁻⁶; 1.6 ppm | 3.5 × 10⁻⁴ × 2230/5585 = 1.4 × 10⁻⁴ µB per f.u., /17; 3.5 × 10⁻⁴/218 | yes |
| E-04, 300 K saturating moments (read from SI) | 4 × 10⁻⁴, 3 × 10⁻², 1 × 10⁻², 1.3 × 10⁻³, 3 × 10⁻³ emu/g | 3.5 × 10⁻⁴, 2.5 × 10⁻², 8 × 10⁻³, 1 × 10⁻³, 3 × 10⁻³ | high-field line extrapolated to zero field | yes, within the stated ±30 % |
| F-08, orbital and Pauli estimates | 7.7 ± 1 T; 8.3 T; about 10 T | 7.5; 8.2; 10.0 | slope 6 T/2.45 K; 0.69 × 4.45 × 2.45; 1.84 × 4.45; × √1.5 | yes |
| A-03 (random) | 35 ± 9 | 35.4 | 2.357 × 15 states/eV per f.u. | yes |
| A-04 (random) | 3.2; 2.0 | 3.21; 2.04 | 113/35.2; /1.57 | yes |
| D-04 (random) | 31 m0 | 31.3 | free-electron formula with γ_V = 386 J m⁻³K⁻², n = 4.5 × 10²⁶ m⁻³ | yes |
| D-09 (random) | 472 to 420 K | 472, 478, 484, 481, 444, 420 | (12π⁴·32R/5β)^(1/3) | yes |
| D-10 (random) | 0.57, 0.47 | 0.574, 0.466 | McMillan, μ* = 0.13 | yes |

## 3. Quotations

All 63 claim texts were matched against the paper's text: 62 exactly; F-04 by hand (verbatim, broken only by the line-end hyphen in "high-pressure"). The claim quotations in the scrutiny blocks match the registry.

Locations: the paper prints no page numbers and the review uses PDF pages. 24 claim locations named the wrong page and were corrected: A-02, A-03, A-04, C-07, C-08, C-09, C-12, D-02 to D-08, D-11, E-02 to E-05, F-05 to F-08, G-08.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No verdict, severity or confidence differed between blocks, synthesis and `claims.json` before the changes below.

## 5. Defence pass

Severities were re-rated on the rubric's tests; none changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | 312 is the γ of the state above the glass, fitted above Tf on purpose (SI) | partly | answered with evidence: magnetic C is non-negative, so electronic C/T at 2 K cannot exceed about 150 | — |
| D-07 (Critical) | For x = 0.27–0.48 the fits run through the data down to 2 K (SI S7h, S10g, S12g), and were made above Tf | yes: the linear term can be magnetic | none. Stays Critical: what survives concerns total specific heat, not an electronic γ or mass | — |
| D-08 (Critical) | Per formula unit is the usual convention | yes (D-03, D-08) | wording: "several d-electron materials" narrowed to the one source opened | — |
| E-01 (Critical) | Fe doping and MOKE argue against impurities; ref. 19 saw it on four batches and excludes impurities by their moment | partly: the four batches were not addressed | answered with evidence: a common source is not excluded, and 99.99 % purity (SI 1.2) allows far more than 1.6 ppm | — |
| G-04 (Critical) | The sentence is hedged ("suggest", "likely", "may") | yes: no probe of fluctuations or gap, and no result favours this over the alternative | none | — |
| A-06 (Major) | ν0 = 1 may survive even if the weak indices are wrong | yes (strongest reading) | none | — |
| C-11 (Major) | The curve resembles known Kondo lattices (SI S3) and the parent has T* = 60 K | yes | none | — |
| D-03 (Major) | Molar γ is how heavy fermions are quoted | yes | none | — |
| D-06 (Major) | m* follows from the authors' formula and γ | yes (blocked by D-05) | number corrected | — |
| E-04 (Major) | Fig. 3f shows the hysteretic fraction falling | yes | none | — |
| E-05 (Major) | Larger signals in Fe-doped crystals do not make the parent's signal extrinsic | no | verdict lowered from Contradicted to Unsupported; severity unchanged | SI Figs. S4h and S5d; Results p. 9: the parent loop is measured and nothing in the paper identifies it as an impurity. The data contradict the premise (the trend), not intrinsic origin, so the claim is unproven, not refuted |
| E-06 (Major) | Fe visibly changes the magnetism across the series | yes | none | — |
| E-09 (Major) | The parent shows hysteresis and a negative θ (ref. 19), so both signs of interaction are present | no | answered with evidence: these concern Rh17S15, not the Fe–Fe couplings that freeze | — |
| F-01 (Major) | Suppression is shown for the parent in ref. 19 (p. 10 says the behaviour is akin) | partly | answered in the block; headline claim survives only in narrower form, so Major | — |
| F-02 (Major) | The parent result is cited as the authors' earlier work (p. 3), and x = 0.67 is said to have no ambient superconductivity (p. 10) | partly | answered in the block: the abstract carries neither qualification | — |
| F-08 (Major) | The excess is called only "marginally higher" | yes | none; it is the one specific evidence offered for unusual superconductivity under pressure | — |
| G-01 (Major) | Flat bands are calculated and correlations are reported independently | yes | none | — |
| G-02 (Major) | Only "possible" features are claimed | yes (parent's enhancement survives) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-012 cited for statements its abstract does not contain | Reworded or re-cited; C-018 added | group_E, 05, 06, citations | E-08, E-09 | no |
| 2 | "Above Tf" attributed to C-013 | "Near Tf" | group_D, 06, citations | D-05 | no |
| 3 | E-08 said a shift of about 0.03 per decade was in the spin-glass range without a usable source | Stated as several times the canonical metallic value, in the cluster-glass range | group_E | E-08 | no |
| 4 | "22 to 24 m0" did not follow from the calculation | 22 m0 (17 to 26) | group_D | D-06 | no |
| 5 | "Several d-electron materials" with one source opened | "The layered ruthenate" | group_D | D-08 | no |
| 6 | G-09 source read only as abstract | Full text read; temperatures given | group_G, 06, citations | G-09 | no |
| 7 | E-05 rated Contradicted although the data do not contradict intrinsic origin | Unsupported | group_E (and summary count), 06 Appendix A, claims | E-05 | yes |
| 8 | Unanswered replies on D-05, E-01, E-09, F-01, F-02 | Answers added | group_D, group_E, group_F, 06 (I-2, Sec. 7) | as listed | no |
| 9 | Wrong page numbers | Corrected | 02, scrutiny blocks, 01, ref_19, ref_45 | 24 claims (Sec. 3) | no |
| 10 | Iron saturation value used in E-01 not listed as recollection | Added to the limits | 06 Appendix C | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error (C-012 and C-013 remain, for what they do support).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Six sources were read at abstract level only (C-002, C-004, C-008, C-011, C-012, C-016), and preprints stand in for several journal versions.

Not rechecked in this phase: Minor findings other than the Contradicted ones (A-01, C-13, G-09 were checked); the record lookup of the paper's own reference list.
