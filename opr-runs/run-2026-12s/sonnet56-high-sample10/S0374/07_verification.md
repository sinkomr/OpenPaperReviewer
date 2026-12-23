# Verification log

Done in a fresh context: yes
Web access: yes

The check was made by a separate agent that had the phase files but not the reasoning behind them.

## 1. Sources

All 24 records matched on first author, year and identifier in the record lookup (`verify_citations.py`). Titles, which the lookup mostly could not compare because of markup in the records, were compared by hand with the Crossref records; one missing subtitle (C-010) was added. No publisher page was requested again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Watson et al. (2023) | full text | error | other | patch: the synthesis called a calculated Ni-character result "published ARPES" |
| C-002 | Yao et al. (2024) | abstract | error | other | patch quotation; A-06 re-judged |
| C-004 | Fleming et al. (1990) | abstract | error | other | drop the statement that the 200 K result appears to belong to another study |
| C-005 | Spijkerman et al. (1995) | abstract | error | unsupported | F-06 now rests the value of q on C-001 |
| C-015 | Song et al. (2026) | abstract | error | other | patch F-08 and the reference note; verdict unchanged |
| C-016 | Hinuma et al. (2017) | full text | error | other | replace the quotation (it was for another lattice); patch the path wording; C-02 unchanged |
| C-019 | Loudon (1964) | abstract | error | unsupported | patch: the statement on shared frequency and width is the reviewer's textbook physics, not this source's |
| C-022 | Lüdecke et al. (2000) | metadata | could not open | - | unverified |
| C-023 | Inglesfield (1980) | metadata | could not open | - | unverified |
| C-024 | Sunshine and Ibers (1986) | metadata | could not open | - | unverified |

Valid: C-003, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-017, C-018, C-020, C-021 (14 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, I-1 | λ(b)/λ(c): N3 4.2 ± 0.6, N6 2.9 ± 0.7 | 4.21 ± 0.60, 2.85 ± 0.69 | 10.44/2.48; 5.25/1.84; relative errors added in quadrature | yes |
| F-05, I-1 | δ(c)/δ(b): N3 3.0 ± 1.4, N6 0.64 ± 0.10 | 2.96 ± 1.42, 0.64 ± 0.10 | 0.29/0.098; 0.54/0.839 | yes |
| F-05, I-1 | N14, N16, N19: 1.32, 1.21, 1.31; each within 1.6 standard errors of 1 | 1.32 ± 0.20, 1.21 ± 0.30, 1.31 ± 0.26; deviations 1.6, 0.7, 1.2 SE | 1.83/1.388; 1.74/1.44; 6.72/5.137 | yes |
| F-04, I-1 | N3 at 3.5 K: 48 cm⁻¹ (b), 58 cm⁻¹ (c) | 47.9–48.0, 58.1–58.4 | ω0 − δ·(occupation) − λ tanh(ħω0/4kBT), both occupation forms | yes |
| A-07 | 2Δ/kBTc ≈ 16; Δ/kBθD ≈ 2.2; halved if 41 meV is 2Δ | 15.6; 2.27; 7.8, 1.13 | 82 meV/(kB·61 K); 41 meV/(kB·210 K) | yes |
| F-01, F-02 | N3 (b) frequency curve levels off near 56.5 cm⁻¹ and falls by 0.1 by 300 K | maximum 56.46 at 216 K, 56.35 at 300 K | form with 1 + 2n and the Table S2 parameters | yes |
| D-01 | 20 atoms, 57 optical modes; printed sum 59 | 3 × 20 − 3 = 57; 20 Ag + 9 Au + 10 Bg + 18 Bu = 57 | count for the primitive cell | yes |
| E-07 | minus sign gives negative widths | N14 at 300 K: −0.63 (minus), 3.81 (plus) | γ0 ∓ A·n(ω0/2) | yes |
| Synthesis section 4 | volume differs by 0.3% | 849.4 against 852.29 Å³ | a·b·c·sin β | yes |

## 3. Quotations

All 52 claim texts were matched against the text of the paper: 40 exactly, 2 (A-02, D-02) as words only, 10 not found (A-03, A-04, A-05, A-07, B-03, C-02, C-03, E-06, F-06, G-06). The numbers of A-02 and D-02 and the wording of the other ten were checked by hand against the extracted text. The differences are extraction artefacts (symbols with combining marks, line and page breaks, superscript references, hyphenation, an inserted reference list); no claim was mislocated. One claim was trimmed in a way that dropped its hedge: B-07 omitted "providing a plausible origin for the pronounced anisotropic e-ph coupling". The words were restored.

Figures re-read: Fig. 3a–d (C-02, C-04), Fig. 5 (E-02, E-03), Fig. 7 (F-01, F-11 and marker positions), Figs S3a, S4d and S5 (E-02, F-01, F-10, F-14). Readings behind Critical and Major findings agree; E-02 is treated in section 5.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks with `build_claims.py`, which reported no problems. Verdict and severity agree between blocks, synthesis table and `claims.json` after the changes below. Group summary counts were updated for groups A and E. "Blocked by" was removed from F-06, G-02, G-03 and G-05, each of which fails on its own evidence and not only because another claim fails.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | ARPES finds no nesting at q, and ref. 27 says "dominant", not "sole" | partly | verdict lowered (Contradicted to Partially Supported); severity stays Major | Introduction, p. 2: the sentence draws on "these assessments", including the ARPES result of ref. 20 (A-04, Supported), so the narrower statement that no nesting is found at q stands. |
| A-07 | Even as 2Δ both ratios exceed weak coupling | partly | answered with evidence (added to A-07 and I-7); Major stays: one borrowed gap, fluctuations in a quasi-1D system | — |
| B-07 | The paper says only "plausible origin" | no | hedge added to the claim; Major stays, because the Conclusion states the channels and direction without it | — |
| C-02 | With Y2 = (0, ½, 0) the instability sits near q | yes, in the block and I-2 | none; not a standard label for this cell and the paper gives no coordinates. Critical stays: it is the only calculated evidence behind "lattice instabilities" | — |
| C-03 | The sentence says "within the harmonic approximation" and nothing rests on the Γ mode | no | severity lowered (Major to Minor) | Sec. 2.3, p. 6: the caveat is in the sentence; neither abstract nor Conclusion uses the Γ mode (the CDW link is C-02), so every conclusion is unchanged. |
| C-04 | The text speaks of the unstable region, where Ta(2) has the largest weight | yes, in the block | none | — |
| E-02 | Table S1 and Fig. 5 show many more new features for E ∥ b | partly | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Table S1 note (p. 18: normal modes at about 300 K, new features at 3.5 K) and Fig. S3a (p. 20: normal modes harden by several cm⁻¹ on cooling): most frequency coincidences offered against the counts do not show a relabelled mode. "More along b" stands; only Z′2 is shown to be a normal mode. |
| E-06 | The anomalies are visible whatever their origin | yes | none | — |
| E-10 | Three independent signatures coincide at the transition | yes | none | — |
| F-02 | The tabulated parameters reproduce the data | yes | wording corrected (no model is fitted to the width peak) | — |
| F-03 | λ in cm⁻¹ is used this way in some Raman papers | yes: the cited comparison is dimensionless | none | — |
| F-04 | Both polarizations are fitted with the same form | yes | answered with evidence (the text's "nearly five-fold", 4.2, is noted); Critical stays | — |
| F-05 | N3 is the mode tied to the CDW, so only it matters | yes | answered with evidence (other ratios within 1.6 standard errors of 1); Critical stays | — |
| F-12 | An asymmetric line shape is visible | yes | none | — |
| F-14 | A broad maximum covers the transition | yes: it is at about 100 K | none | — |
| G-01 | Orbital bands and phonon projections are both given | yes | none | — |
| G-02 | Gap ratio and Fano shape also point to strong coupling | no | answered with evidence (added to G-02) | — |
| G-03 | The paper says "suggests" | no | answered with evidence: abstract says "indicating", Conclusion "establish" | — |
| G-04 | The two ingredients are each observed | yes | none | — |
| G-05 | More new features are seen along b | yes | E-02 wording updated; Major stays: intensity selection alone can explain visibility | — |
| F-01 (was Major) | The coupling fits use only the hardening below the transition | no | severity lowered (Major to Minor) | Fig. 7a and Sec. 2.6, p. 10: the fitted curve follows the data without a turnover and N6 and the c-axis modes do turn over, so correcting the sentence about N3 changes no conclusion. |
| F-10 (was Major) | Nothing rests on the instability remark | no | severity lowered (Major to Minor) | Abstract and Conclusion, p. 11: neither uses an N3 instability; the coupling claims rest on the frequency fits of Tables S2 and S3 (judged in F-02 and F-04). |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 200 K persistence was said to be credited to another study; ref. 21 cites ref. 19 for it jointly with later work | statement removed; citation called plausible | group E, ref_19, synthesis, checklist | E-04 | no |
| 2 | Methods described a "100× long-working-distance objective" and a SI section title that are not in the paper | replaced with what the SI states | 05_methods | none | no |
| 3 | Heat-capacity range given as 2–150 K | about 3.5–150 K | 05_methods | B-03 | no |
| 4 | Path quotation was for a primitive monoclinic lattice | replaced with the C-centred path; wording on a* and b* made exact | citation_table, synthesis | C-02 | no |
| 5 | Reference 27 quotation did not carry the point; reference verdict "Contradicts" | quotation replaced; "Does not support"; A-06 re-judged | citation_table, ref_27, group A, synthesis | A-06 | yes: Contradicted to Partially Supported |
| 6 | PdX2 abstract said to give no directional anisotropy | reported as softened modes and lower conductivity along the corrugated axis | group F, ref_50, citation_table | F-08 | no |
| 7 | F-06 cited an abstract for a value of q it does not give | cites C-001 | group F | F-06 | no |
| 8 | A calculation was called "published ARPES" | "a published calculation" | group B, synthesis | B-05 | no |
| 9 | E-02 compared 3.5 K folded-mode frequencies with 300 K normal modes and took shifts of 1–6 cm⁻¹ as coincidences | rewritten; only Z′2 is shown to be a normal mode | group E, group G, synthesis | E-02, G-05 | yes: Unsupported/Major to Partially Supported/Minor |
| 10 | F-01, F-10, C-03 rated Major although every conclusion stands | Minor; moved to synthesis section 4 | groups C and F, synthesis | F-01, F-10, C-03 | severity only |
| 11 | B-07 claim text lost its hedge | restored | registry, group B | B-07 | no |
| 12 | A sentence said the frequency model cannot produce a width maximum; the paper fits no model to that width | rephrased | group F, 05_methods | F-02 | no |
| 13 | A textbook statement and a path-convention source were given more than they support (Loudon in P-24; Hinuma for convergence tests) | marked as the reviewer's judgement | checklist, 05_methods, synthesis | none | no |
| 14 | "Blocked by" used on claims that fail on their own | removed | groups F and G | F-06, G-02, G-03, G-05 | no |
| 15 | Strongest replies on A-07, F-04, F-05, G-02, G-03 not addressed | one sentence each added | groups A, F, G, synthesis | as listed | no |
| 16 | Limits section omitted two abstract-only sources; unopened sources not marked where used | added | synthesis | A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-022 (Lüdecke et al. 2000): that it is the better credit for the 2q Ta modulation, and for the 200 K persistence, both as attributed by other papers (A-03, E-04, checklist). No verdict of Contradicted and no Critical finding rests on it.
- C-023 (Inglesfield 1980): not reached; G-03 records this and rests nothing on it.
- C-024 (Sunshine and Ibers 1986): the publication year against the printed 2002 (synthesis section 4, checklist), from the bibliographic record only.
