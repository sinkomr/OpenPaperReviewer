# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the source copies, not the reasoning that produced the review)
Web access: yes (some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Suda et al. 2015 | abstract | error | unsupported | The abstract states neither persistence between exposures nor switching off of superconductivity. Wording narrowed in E-01, ref_S1, Phase 1 and the synthesis; E-01 verdict and severity kept. |
| C-016 | Fujikawa et al. 1978 | metadata | could not open | none | Stays unverified; no verdict rests on it. |

Valid: C-001 to C-007, C-009 to C-015, C-017 (15 sources). Abstracts were re-read through OpenAlex; the arXiv copies of refs 24, 30, 31, 43, 51 and Chesser et al. were searched for the quoted statements. C-017 (ref. 28) was cited in C-07 as unopened; its abstract was opened and it was added to the table. Record lookup: 16 matches at first run and one year mismatch (C-007, preprint 2024 against journal 2025), resolved by giving the journal DOI. References that Phase 1 only record-checked, and ref. 32 (named as not opened), carry no statement and have no entry. Full text of Suda et al. was searched for again (web search; www2.riken.jp and www.ims.ac.jp did not resolve).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-12 | Θ = 16U0 = 22 meV | 22.1 meV; paper's 16πU0 = 69.4 meV | J = ħ²c²d/16πe²λ² [C-015] = Φ0²d/16π³λ²; U0 = 1.38 meV | yes |
| C-13 | 19 meV | 18.7 meV | 3√3·ħ·50 nm·70 A/m / 4e | yes |
| C-04 | R = 1.47 Ω; shift 6×10⁻⁵, 0.1 mK | 1.47 Ω; 6.1×10⁻⁵; 0.12 mK | 2.2×10⁻⁸/15 nm; 0.17·R/4120 (coefficient recalled) | yes |
| A-05 | 2.4×10⁹ and 1.0×10⁹ J/m³ | 2.43×10⁹; 1.0×10⁹ | 500 J/m²·0.073 (0.03)/15 nm | yes |
| A-05 | strain 1.33% from 300 K, 1.95% from 0 K | same | 20.5×10⁻⁶·650 K; ·950 K | yes |
| A-05 | SI Fig. 16 peak ≈ 1250 K | ≈ 1240 K | log-axis position | yes |
| D-07 | 1.4, 2.5, 4.5 nm | 1.42, 2.46, 4.5 nm | 0.045 nm·√N; 1/e depth read ≈ 0.045-0.05 nm | yes |
| D-07 | D(600 K)/D(900 K) = 3×10⁻⁴, length 50 times shorter | 3.4×10⁻⁴; 54 | exp(-1.24 eV/k·(1/600 - 1/900)) | yes |
| B-03 | 0.90, 0.97, 0.79 | 0.901, 0.971, 0.791 | ratios of plotted ρ_N | yes |
| C-08, C-09 | 52 nm; 10.5 nm | same | √(Φ0/2πH) at 0.12 T and 3 T | yes |
| D-01 | 2.7 nm in Fig. 2d | 2.71 nm | ten arrows against the 5 nm bar | yes |
| D-11 | 3, about 8, 4 lines | 3, 8, 4 | counted in Fig. 2g | yes |
| B-06, C-16 | zero resistance up to about 4 K | about 2 K | p. 4: residual 2×10⁻¹⁰ Ω m down to T_c(1); Fig. 3d inset | **no, corrected** |
| C-10 | 3d and 3e differ by ten | only the 3d inset differs; 3d main panel agrees with 3e | read at 4 K | **no, corrected** |

## 3. Quotations

All 56 claim texts were matched mechanically: 45 exact, 8 as words only (B-01, B-07, B-10, C-05, C-08, C-14, C-16, D-01) and 3 not found (B-05, C-11, D-03). The three were found by hand in the text; the failures come from superscripts, a split formula and a lost hyphen. The quotations from SI 3 and SI 5 used by D-04 and B-09 are verbatim.

## 4. Consistency

Claim table, synthesis and `claims.json` agree after the changes below; `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Cubic V-I just below 2 K and ohmic response above are BKT features; p. 7 itself calls the transition anomalous | yes; the exponent does not rise on cooling | none | — |
| C-07 (Critical) | A flat tail in field suggests quantum fluctuations | yes; p. 7 admits noise, and the abstract's "clear signatures" ignores it | none | — |
| D-04 (Critical) | Short-period grains appear only after exposure, and room temperature relaxes the state | yes | none | — |
| D-05 (Critical) | It is worded as an attribution, supported by simulations | yes; no observation links dislocations to T_c | none | — |
| A-05 (Major) | SI 6 states about 900 K | yes; SI Fig. 16 and Fig. 1f differ | none | — |
| A-06 (Major) | It is offered only as a note | yes; no data | none | — |
| B-06 (Major) | Tc is meant as onset | yes, after correcting the zero-resistance limit | answered with evidence (p. 4) | — |
| B-08, B-09, E-02 (Major) | Zero resistance is removed by erasing (SI 5) | yes; a resistive drop remains | none | — |
| C-03 (Major) | At 1.75-1.95 K the traces follow slope 3 above the noise | no | verdict lowered from Unsupported to Partially Supported (less adverse); severity kept | p. 7 and Fig. 3b: segments parallel to the guides over a short window |
| C-10 (Major) | The crossover is in Fig. 3e and matches the Fig. 3d main panel | no | verdict raised to Supported; severity removed | Fig. 3d main panel and Fig. 3e; the inset axis error does not enter the claim |
| C-14 (Major) | The S shape is explained separately by inhomogeneity | partly | severity lowered to Minor | p. 4 (inhomogeneity and effective-medium model): no conclusion needs the stiffness argument |
| C-15 (Major) | The claim says only "consistent with" 2D, and U ∝ ln B is the creep form | partly | none (headline claim, narrowed) | — |
| C-16 (Major) | p. 2 lists several transport tests | yes | answered with evidence | — |
| D-06, D-08, D-09 (Major) | Reversibility, EDS/EELS and falling R_N exclude alloying | yes | none | — |
| D-07 (Major) | The claim is for a single pulse only | yes; the exclusion needs the whole train | none | — |
| D-03, D-12, D-13, D-14 (Major) | Offered as model expectations | yes | none | — |
| E-01 (Major) | The 2015 work does not show zero resistance by structural change | partly; abstract only | kept, wording narrowed | — |
| E-03 (Major) | The state persists and is light-made | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Zero resistance was said to reach about 4 K | About 2 K; small residual above | 00, group_B, group_C, 06 | B-06, C-16 | no |
| 2 | Fig. 3d and 3e were said to disagree; only the 3d inset does | Rewritten; inset noted as apparent axis error | 00, group_C, 05, 06 | C-10 | yes: Partially Supported, Major to Supported |
| 3 | Fig. 3b slope-3 lines said to lie wholly in the noise | Short segments above the noise at 1.75-1.95 K | group_C, ref_24, 06 | C-03, C-04 | yes: C-03 to Partially Supported (Major, confidence Medium) |
| 4 | C-02 judged Contradicted, but ref. 24 is only silent on other interface systems | Unsupported | group_C, ref_24, 06 | C-02 | yes: Contradicted to Unsupported (Minor) |
| 5 | C-14 rated Major | Minor | group_C, 06 | C-14 | severity only |
| 6 | Suda et al. described as showing persistence and switching off | Narrowed to what the abstract states | group_E, ref_S1, 01, 06 | E-01 | no |
| 7 | Ref. 31 quotation recorded as "none" although the text was read | Quotation added | ref_31 | C-13 | no |
| 8 | Ref. 47 year (1998 in the paper, 1999 on record) not noted | Noted | ref_47, 01, 06 | none | no |
| 9 | C-12 basis lacked the paper's own ref. 30, which gives the definition | C-015 added; U0 expression stated as assumed | group_C | C-12 | no |
| 10 | Ref. 28 used without a table entry | C-017 added after opening the abstract | group_C, 06, citations.json | C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (ref. 40): its title only, used for the remark in E-04 that the citation for quasiparticle traps looks wrong. No Critical or Major finding rests on it.
