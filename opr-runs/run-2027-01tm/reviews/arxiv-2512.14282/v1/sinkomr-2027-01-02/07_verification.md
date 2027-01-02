# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source's result was error or could not open.

Valid: C-001 to C-010 (records matched by identifier lookup; quotations found in the PDF text, C-002 and the Fig. 2 inset also read from the rendered page), C-011 and C-012 (added in this phase; abstracts). 12 sources. The record lookup flags a year difference for C-006 and C-008: the references give the journal year and the arXiv records the preprint year; noted in `citations.json`.

Opened again for Major findings: C-001 (B-06), C-002 (D-05, D-04), C-003 (C-06), C-005 (B-07). C-002 was valid but the review had used only part of it (corrections 2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-2: curve velocities | 5.177, 4.654, 4.858 ×10^5 m/s | 5.174, 4.647, 4.857 | Independent route: curve pixels of a 600 dpi render of Fig. 2c fitted with Eq. (4); also the review's vector-path script | yes |
| B-01, I-2: offsets at quoted (Δ, v) | 4.5 meV (T0), 4 meV (T1) | +5.0, −2.9, +3.8 meV (T0, T1, T2), rms 4.6 | Vector points minus Eq. (4) at Δ = 27.3, v = 4.743; the stated values were residuals of a fit with v = 4.799 | no, corrected |
| B-02: 17.5 T check | 110.5 vs 104.3 meV | 110.5 vs 104.3 | 27.3 + sqrt(27.3² + 5182) | yes |
| D-02, I-3: T0/T1, T0/T2 integrated | 1.33, 1.45; 1.55, 1.76 | same | New Kubo code, exact 4×4 Landau blocks, integrated along B, 8 and 17.5 T | yes |
| D-03: T0 kept at E_F 5–15 meV below edge | 87–94% | 87.5–94.1% total; 50–71% within 20 meV of the transition edge | Same code | total yes; the peak-region value was missing |
| B-07, I-4: Δn = 0 weight and energy | ≈0.5 of T0; 154 meV | 0.44–0.51 (n = 1–3); 153.98 meV | Same code; 2·sqrt(27.3² + 5182) | yes |
| D-03: Fig. 5a(v) | T0 2.2 → 4.3; T1 1.5 → 2.1 | 2.17 → 4.19; 1.49 → 2.08 | Marker centres in a 600 dpi crop | yes |
| B-06: k_F, E, m* | 0.155 nm^-1, 55.7 meV, 0.044 m0 | same | sqrt(2eF/ħ); sqrt(Δ² + (ħvk)²); E/v² | yes |
| B-06: pocket size for T0 at 4 T (new) | ≤ about 4 T | 3.99 T | E(+1, 4 T) = 43.9 meV, k = 0.110 nm^-1, F = ħk²/2e | yes |
| D-05: conversions | 1500 cm^-1 = 186 meV | 186; 900 → 112; 1045 → 130 | divide by 8.0655 | yes |
| C-02, C-04, C-05 | m_D v² = 0.4805; v_x 4.778, v_y 4.709; I = 0.997 | same | Table 1 arithmetic | yes |

The per-series free-Δ values (B-04) and geometry differences (A-04, C-01) were reproduced by rerunning the review's fit scripts on copies.

## 3. Quotations

All 31 claim texts were matched against the paper text by `build_claims.py`: 28 exact; B-09 and C-07 match as words only (symbols γ and C4); A-02 not matched because of a hyphenated line break ("first-principles"). All three were checked by hand against the extracted text. Short quotations from the paper in the blocks of Major findings were compared by eye or search and found verbatim. Other quotations were not individually compared.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections; the appendix table of the synthesis was changed to match. No difference in verdict, severity or confidence remains known.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (was Unsupported, Critical) | The claim says "can be attributed"; broadening does raise T0 (Fig. 5a), a plasma edge does amplify (Fig. 5b), and ref. 13 reports an edge near 900 cm^-1 | no | verdict and severity lowered (Partially Supported, Major) | Fig. 5a(v), Fig. 5b and p. 8–9: a narrower form stands (both can contribute), so the headline is narrowed, not lost |
| D-03 (was Contradicted) | The claim is about the increase on unblocking, not about exceeding the filled value; p. 8 says the −0 band bottom is unoccupied, and the peak comes from there | no | verdict lowered (Partially Supported); Major kept | p. 8 and Fig. 5a(i)–(v): filling the emptied band bottom can up to double the peak |
| D-05 (was Contradicted) | Ref. 13 reports a plasma edge at about 900 cm^-1 for all five compounds, and its Fig. 2 inset gives about 1045 cm^-1 for LaAlSi | no | verdict lowered (Partially Supported); Major kept | p. 9 citation of ref. 13: "approximately 100 meV" is roughly, not exactly, what the source shows |
| B-02 (was Contradicted) | The sentence says the energies are well fitted by the plotted curves, and they are, each with Eq. (4) | partly | verdict lowered (Partially Supported); Major kept | p. 6 and Fig. 2c: the per-series fits follow the data; one velocity does not |
| B-06 (was Contradicted, Major) | T0 at 4 T implies a pocket of about 4 T or less; ref. 14's pockets are 7.96 and 47.8 T; the claim says "suggests" | no | verdict lowered (Partially Supported), severity lowered (Minor) | p. 5: the T0 onset near 4 T with Eq. (3) supports the separation; only "much higher" is overstated for one pocket, and no headline depends on it |
| C-06 (was Contradicted, Major) | "Other materials" are those compiled "To the best of our knowledge"; Akrap's cone is Kane, not Dirac, and its anisotropy is at experimental accuracy | partly | verdict lowered (Partially Supported), severity lowered (Minor) | p. 8 and Fig. 4: every plotted value is below 0.7 and LaAlSi remains highest even against 0.9 |
| B-01 | Convex, isotropic series with a common gap are what a massive Dirac band gives | yes | none | — |
| B-03 | The quoted v is a fair average; conclusions use its isotropy | partly | none: the quoted parameters carry a conclusion and an 11% spread | — |
| B-07 | Supplementary I treats the Voigt rules; light may be polarized | yes | none; remains open because the supplement was not read | — |
| C-03 | γ = 0 in all geometries shows the same topology | yes (C-007) | none | — |
| D-01, D-02 | The contrast ratio is far larger than any Kubo ratio | yes | none | — |
| D-07 | The parameters are in Supplementary IV | yes (Cannot Evaluate) | none | — |

Also re-rated outside the Major list: B-09 moved from Partially Supported (Minor) to Supported: with integer indices from the quantum fit, γ = 1/2 cannot be absorbed by relabelling (Fig. 3b,c).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Offsets "at the quoted v" were residuals of a fit with another v | +5.0, −2.9, +3.8 meV | group_B, synthesis | B-01, B-02 | no (B-02 changed for another reason) |
| 2 | Ref. 13 reported as giving only 1500 cm^-1; its 900 cm^-1 edge and 1045 cm^-1 figure value were missed | Added; finding softened | group_D, ref_13, citations, methods, synthesis | D-04, D-05 | yes |
| 3 | D-03 compared integrated 3D weights with a schematic without kz and said the latter could not be reached | Peak-region weights added; claim direction accepted; T1/T2 inconsistency of Fig. 5a(v) recorded | group_D, synthesis | D-03, D-04 | yes |
| 4 | B-06 called contradicted; T0 onset argument not weighed; speculation that the 7.96 T pocket is the Dirac band lacked its counter-argument | Rewritten | group_B, group_E, ref_14, synthesis | B-06, E-01 | yes |
| 5 | C-06 rated against a Kane cone without saying so | Rewritten | group_C, ref_uncited, checklist, synthesis | C-06 | yes |
| 6 | B-09 reasoning used a half-step relabelling, which integer indices do not allow | Rewritten | group_B, synthesis | B-09 | yes |
| 7 | Ref. 12 described from its title as RAlGe only; ref. 15's year had no citation entry | C-012 and C-011 added | group_A, citations, synthesis | A-02 | no |
| 8 | A-01 summary garbled | Reworded | group_A | A-01 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the withdrawn statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. Refs. 11–14 and others read as arXiv versions, not the published ones; refs. 12 and 15 as abstracts only. Not verified because not available: the paper's Supplementary Information (B-07, D-03, D-04, D-07, D-08 could change).
