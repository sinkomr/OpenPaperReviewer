# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Du, Lu, Xie (2021) | full_text | error | unsupported | cited in B-05, I-1, Methods Topic 1 and P-12 for Joule-heating thermoelectric pickup, which it does not discuss; attribution removed, argument stands on elementary thermoelectricity. Kept for symmetry, signatures and scaling |
| C-010 | He et al. (2022) | metadata | could not open | none | stays unverified; only C-05 (Cannot Evaluate) depends on it |

Valid: C-001, C-002 (abstract), C-004 to C-009, C-011 (9 sources). Records of all 11 entries match (`verify_citations.py`). Quotations were matched against the local arXiv texts (C-001, C-003 to C-009, C-011) and the OpenAlex abstract (C-002). C-007's quotation was restored to the source's spelling ("dipople"). The Isobe passage says that in an isotropic medium the second-order response to a linearly polarized field vanishes and that a nonzero value needs crystal anisotropy, which is the sense used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, B-07 | equal x', y' and longitudinal magnitude at 15° | yes | tensor with χ_xyz = cyclic, e1 = [0-11]/√2, e2 = n×e1: all of y'x'x', x'y'y', x'x'x', y'y'y' have magnitude 1/√3 χ_xyz at ψ = 15°; 0.583 and 0.571 at 14.8°. y'x'x' and x'y'y' have opposite or equal signs depending on the orientation; magnitudes unaffected | yes |
| B-04 | diagonal longitudinal term zero or maximal | yes | along (x'∓y')/√2: 0 or 0.816 χ_xyz depending on ψ = ±15° | yes |
| C-01 | a2 = 5.1×10⁻¹⁸; ρ = 11, 18, 24 µΩ·m; 0.64 A/V²; ×170 | yes | 1 mA/µm² = 10⁹ A/m²; 0.045/(9.4×10⁷)² = 5.1×10⁻¹⁸; σ = (3.7×10⁻³/a2)^(1/3) = 9.0×10⁴; (5×10⁵)³a2 = 0.64 | yes (250 K gives 25) |
| C-01 (added) | half-difference reading | yes | a2 = 0.003/8.84×10¹⁵ = 3.4×10⁻¹⁹; ρ = 4.5 µΩ·m; (4.5/2)³ = 11 | added |
| E-05 | weight 0.27 at 50 K, 0.48 at 70 K | yes | cosh⁻²(11 meV/2kT) = 0.27, 0.48 | yes |
| E-07 | 1.8×10⁻² τ/τ̃; τ/τ̃ ≈ 0.3; >30 | yes | n e v_F (eτ/ħk_F)² with k_F = 1.44×10⁹ m⁻¹ = 0.018; 0.64/0.018 = 36 | yes |
| B-05, I-1 | gradient 10³-10⁴ K/m, 10-100 mK | yes | 0.05/80 µV/K = 6×10² K/m; 0.25/10 µV/K = 2.5×10⁴ K/m; 6-250 mK over 10 µm | no, range corrected |
| D-05 | ~10² K/m gives 0.02 V/m at 6 T | yes | 190 µV/K × 6/14 = 81 µV/K; 0.02/81×10⁻⁶ = 250 K/m | yes |
| B-01 | ratio 2.3 against 2.25 | yes | 0.084/0.037; (0.047/0.0315)² | yes |
| D-02 | Δχ/B 0.0051 to 0.0043 | yes | 0.0051/1; 0.026/6 | yes |

Figure values: Fig. 2(d) end points were re-read from pixel colours on the 300 dpi page and agree with the values used. All curves are positive.

## 3. Quotations

All 32 claim texts were matched against the paper's text: 20 exact, 2 as words only, 10 not found by the program. The 12 not matched exactly (A-03, B-02, B-03, B-04, B-06, C-01, C-05, D-01, D-02, D-04, E-02, E-07) were compared by hand with the layout text. They differ only in garbled symbols, subscripts and line breaks (B-02 drops terminal subscripts; E-02 is a partial sentence). No mislocated quotation found. The p. 6 conversion formula was read from the page image.

## 4. Consistency

`build_claims.py` reports no problem after the changes: scrutiny blocks and `claims.json` agree. The synthesis table was updated for B-04, E-03 and E-04.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Quadratic, frequency-independent, lead-odd signals are the accepted NLHE signatures, and a sign change with anisotropy is unlike simple heating; earlier CoSi work says odd field dependence excludes thermopower | partly | answered with evidence; severity kept (heating shares the signatures; the field argument does not test zero field; the allowed tensor test is not made) | — |
| E-08, F-01 | Symmetry forbids the dipole, so skew scattering is what remains | yes (B-05, E-01) | none | — |
| D-05 | Field parity and mobility correlation point to an electronic origin | yes; Nernst is also odd and mobility-enhanced | none | — |
| E-05 | Methods prove the sign flips with chirality | partly | answered: W1 and W2 are not mirror images and nothing is computed; "charge 1 against 4" corrected to allow for symmetry copies | — |
| B-04 | The panel shows what is said | yes | verdict Unsupported → Partially Supported (the observation holds); severity kept | Fig. 2(b) |
| B-07 | The real orientation or current flow may differ from ideal | yes | none | — |
| C-01 | Devices may be resistive after FIB, or a different component is plotted | partly | answered: half-difference case added, gap still ≥ 11 | — |
| C-02 | Fig. 2(e) shows the reversal in two devices | yes | finding extended: component not named | — |
| C-04 | Panel 2(f) shows CoSi below MnBi2Te4 and says "among" | yes (scale and units) | none | — |
| D-03 | Ref. 46 documents the mobility rise | yes | none (abstract claim narrows to growth on cooling) | — |
| E-01 | An accidental disorder configuration is improbable | yes (two carrier types, several processes) | none | — |
| E-03 | Methods say "at least 2 Weyl points" | no | severity Major → Minor | Methods, "DFT bands and Chern number calculation": the two are not offered as the full list; the weighting problem is carried by E-05, so no further conclusion changes |
| E-04 | The skew term is linear in the rate that flips sign | no | severity Major → Minor | Methods, "Chirality mediated skew scattering description": reversing d(k) leaves energies unchanged, so the skew term flips; only a caveat (no dispersion, no computed value) remains, and the node competition is judged in E-05 |
| E-07 | τ/τ̃ = 0.1 gives order-of-magnitude agreement | no | answered: conceded in the block; severity kept because the experimental scale fails (C-01) | — |
| D-06 | Sign follows scattering chirality, not charge | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 cited for thermal artifacts it does not discuss; also for phonon skew scattering | attribution removed; status corrected | citations, group B, E, 01, 05, synthesis | B-05, E-08 | no |
| 2 | Gradient range too narrow | 6×10²-2.5×10⁴ K/m | group B, synthesis | B-05 | no |
| 3 | E-04 said the model omits anisotropy and only the rate sign is shown; the Methods give a general d(k) | rewritten; Minor | group E, 05, synthesis | E-04, E-05 (blocked-by removed) | severity |
| 4 | E-05 compared charge 1 with 4, ignoring the copies the review itself raises | rewritten | group E | E-05 | no |
| 5 | Missed: Fig. 2(e) names no component; the x'−y' difference in Fig. 2(d) changes sign | added as an open possibility, not established | group C, 05, synthesis | C-01, C-02 | no |
| 6 | "About 170 times" assumed a single component | "at least about 10 times" with 170 for single components | group C, 05, synthesis | C-01 | no |
| 7 | B-04 judged Unsupported although its observation holds | Partially Supported | group B, synthesis | B-04 | yes |
| 8 | E-03 severity | Minor | group E, synthesis | E-03 | severity |
| 9 | E-07 overstated the skew-ratio objection | order-of-magnitude agreement conceded | group E, synthesis | E-07 | no |
| 10 | C-007 quotation silently corrected a typo | verbatim | citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 45), the combined eight-orders figure in C-05. C-002 was read as abstract only.
