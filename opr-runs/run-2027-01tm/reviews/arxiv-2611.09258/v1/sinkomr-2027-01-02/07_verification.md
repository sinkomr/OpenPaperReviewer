# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources).

- Records: `verify_citations.py` on `citations.json` gave 11 matches. Its notes that a title was not found in the reference text concern records whose titles carry markup or formulae; authors and years agree.
- Quotations: C-001, C-002, C-003, C-005, C-007, C-009 were matched against the Phase 4 copies. C-008 matches apart from the symbol ∇T in the extracted text.
- C-004 was reopened at Crossref (abstract, first author Xiang Ma). C-010, C-011 and C-012 were reopened at OpenAlex (abstract).
- Passages read again for the statements the review attaches to them: C-005 (two-band fit of σxx and σxy), C-007 (spin-resolved ARPES of surface states on Nb3GeTe6), C-008 (Joule-heating gradients in the second harmonic; a magnetic bilayer, as the citations note says), C-009 (linearity in I and H; out-of-plane misalignment below 1°).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 ratio | 2.82; 2.50 from figure | 2.82; 2.50 | 1.27/0.45; 1.285/0.515 | yes |
| C-03 MR from Fig. 2c at 3 T | 4.9 %, 6.2 % | 4.85 %, 6.23 % | 0.025/0.515; 0.080/1.285 | yes |
| C-06 net hole density | 3.7×10¹⁹ cm⁻³, 240× | 3.75×10¹⁹, 240 | 9/(1.602e-19 × 1.5e-6) = 3.75e25 m⁻³; 9e21/3.75e19 | yes |
| C-07 two-band at 9 T, 2 K | MR 190 %, ρxy 7×10⁻⁴ mΩ cm | 192 %, 7.0×10⁻⁴ | tensor inversion with n, µ of Fig. S6d,e | yes |
| C-07 σ(2 K)/σ(80 K); µ from 3 % MR | 55; 200 | 56; 192 | Σnµ ratio; √0.03 / 9 T | yes |
| D-06 expected DC modulation | 0.4 % at 1 mA, 1.2 % at 3 mA | 0.39 %, 1.17 % | 2 × 1 µΩ / 515 µΩ, × 3 (an rms convention gives a factor √2 instead of 2; conclusion unchanged) | yes |
| A-02 XRD | 2θ 13.0, 24.1, 36.9, 53.1°; b 14.8, 14.6, 13.8 Å | 13.15, 24.1, 36.9, 53.0° from pixel positions; same b | Bragg, Cu Kα | yes |
| B-02 Fig. 1g minima | −0.15, −0.20 eV | −0.15, −0.20 eV | read from a 600 dpi crop | yes |
| D-07 Fig. 3d minima | −5.5 … −5.4 % | same within ±0.3 | read from a 600 dpi crop | yes |
| G-02 γ | 0.4 A⁻¹ T⁻¹ | 0.43 | 2 µΩ/(515 µΩ × 9 T × 1e-3 A) | yes |

## 3. Quotations

All 41 claim texts were compared with the paper's text by `build_claims.py`: 32 exact, 7 as words only (B-02, B-05, C-02, C-05, D-04, D-06, D-07; symbols lost in extraction), 2 not found (C-08, F-03). C-08 (p. 9, split by a page number and formula) and F-03 (abstract) were found by hand and are verbatim. B-02 was read on the page image. The p. 10 phrase "perpendicular to the c-axis" and the Fig. 2 labels were checked. The B-06 statement that the Fig. S4 caption does not say what was measured was too strong and was corrected.

## 4. Consistency

After repair, `claims.json` (rebuilt from the registry and blocks) and Appendix A agree on tier, verdict, severity and confidence for all 41 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Fig. 4c and prior theory give the hourglass; Fig. 1e shows an X-shaped crossing | yes, in the block | none | — |
| B-02 | "Rashba-type" is a loose label for the DFT surface bands | yes: different minima at Γ | none | — |
| E-03 | Field was in plane (p. 10, p. 15), so Eq. (3) allows the term seen in Fig. 3e | partly | verdict lowered to Partially Supported, severity Critical to Major, confidence Medium | p. 10, p. 15, Figs. 3a, 3e: a qualitative, symmetry-level form of the claim stands; no quantitative agreement, and the Fig. 2e labels conflict |
| F-05 | Bulk is centrosymmetric, so the signal must come from a surface | no | answered with evidence (thermal voltage needs no band inversion breaking) | — |
| A-02 | Composition identifies the crystals without the XRD indexing | no | severity lowered to Minor | Fig. S1d (p. 24): no headline claim or conclusion rests on the indexing |
| B-03 | DFT shows polarized surface states | yes | none; blocked-by removed, as the claim fails on its own | — |
| B-05, B-08 | Ref. 28 reports these nodal lines | yes: narrower form | none | — |
| B-06 | Fig. S4 panels are a processed summary, or the energy labels are reversed | yes: panel a shows no dispersion either way | none | — |
| B-07 | Intensity variation shows kz dispersion | yes: that is not topology | none | — |
| C-02 | R(T) is still metallic | no | severity lowered to Minor | Fig. 2c (C-01): the conclusion drawn survives a correction of values and units |
| C-03 | The claim is about sign and shape, which Figs. 2d and S6a show | no | severity lowered to Minor | Figs. 2d, S6a: positive, unsaturated MR stands; magnitude needs correction |
| C-04 | Ref. 29 material is topological and has non-saturating MR | yes: its explanation is semiclassical | none | — |
| C-06 | Two bands can give a small net Hall density | yes: quoted values do not reproduce the curve | none | — |
| C-07 | Axis powers of ten are misprinted | yes: temperature mismatch remains | none | — |
| D-01 | Fig. 3e is field-odd with the right angle dependence | yes: narrower form | none | — |
| D-02 | Traces were built from first and second harmonics | yes: not described | none | — |
| D-03 | The power of ten in Fig. S6f is a typo | yes: size undetermined | none | — |
| D-06 | Field-odd DC signal persists to 50 K | yes: size and current dependence | none | — |
| D-07 | The positive maximum grows monotonically | yes: negative lobe does not | none | — |
| D-09 | Angular form matches a polar nonreciprocity | yes: thermal signal has the same form | none | — |
| E-05 | Raman shows the lattice anisotropy | yes: no resistance measurement | summary trimmed | — |
| F-02 | Theory predicts surface states for the family | yes: no invariant or identification | none | — |
| F-04 | p. 15 points to the Rashba-like band in Fig. 1g | yes: no overlay, and B-02 | none | — |
| G-01 | p. 4 narrows the gap to transport in the next sentence | no | severity lowered to Minor | p. 4, "Consequently, the correlation between its topological surface states…": that narrower gap is untouched |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 rated as having no surviving form | Narrower form stated; Partially Supported, Major, Medium | group_E, synthesis, claims.json | E-03 | yes |
| 2 | Severity above the rubric test | Lowered to Minor | groups A, C, G, synthesis, claims.json | A-02, C-02, C-03, G-01 | no |
| 3 | Blocked-by listed for claims that fail on their own | Removed | groups B, G, claims.json | B-03, G-02 | no |
| 4 | Fig. S4 caption described as silent | Caption content stated | group_B | B-06 | no |
| 5 | Remark inside a summary line | Removed | group_E, claims.json | E-05 | no |
| 6 | F-05 did not answer the centrosymmetry argument | Reply added | group_F | F-05 | no |
| 7 | Synthesis issues out of step with the new ratings | Reordered and renumbered I-1 to I-11; old I-10 and I-13 moved to the minor list; next steps and headline table updated | synthesis | — | no |

Final sweep: no source was marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-010, C-011 and C-012 were read as abstracts only.
