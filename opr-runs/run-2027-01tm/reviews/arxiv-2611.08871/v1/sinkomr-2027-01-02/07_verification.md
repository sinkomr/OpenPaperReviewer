# Verification log

Done in a fresh context: yes
Web access: yes

The sources were checked against the copies downloaded for the review (arXiv versions, as listed in `citations.json`); the passages that Critical and Major findings rest on were read again. Records were looked up with `verify_citations.py` (10 of 10 match). Figure values were re-read from the images embedded in the PDF.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Kimura et al., J. Alloys Compd. 408-412, 169 (2006) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-009 | Xiang et al., arXiv:1501.03240 | full_text | error | unsupported | statement corrected (F-06, I-4): it gives the index rule for ρxx < ρxy, not for ρxx ≫ ρxy |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-010 (8 sources). Quotations of all nine opened sources were matched mechanically against the downloaded PDFs.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-3: Δρxx/ρxx at 25, 30, 40, 50 K | 4.6, 5.0, 5.0, 3.9 % | 5.1, 5.4, 5.0, 4.3 % | ΔMR/(100+MR), linear fits of 5 to 8 T on each side, Fig. 3b | yes, within 0.5 % |
| E-05: Δρxy step, same temperatures | 0.30-0.48, 0.38-0.48, 0.41, 0.27 µΩcm | 0.37-0.45, 0.32-0.50, 0.30-0.48, 0.27-0.39 µΩcm | linear fits of 5 to 12 T on each side, Fig. 3d | yes |
| I-3 (old): ρxx step "accounts for 60-100 %" of ρ^A | 2ρxy·Δρxx/ρxx | arithmetic reproduces; reading is wrong | assumes σxy fixed, which does not hold for an ordinary Hall term when scattering changes | no: removed |
| I-3: Δσxy/σxy | not given | −3 to +6 % | Δρxy/ρxy − 2Δρxx/ρxx; ρxy below the step 3.33, 3.59, 4.04, 5.24 µΩcm | new |
| F-04: refit of Fig. 6c | 840±9, 0.6±0.2; 805±3, 0.70±0.07 | 839±10, 0.63±0.25; 805±3, 0.70±0.06 | least squares on 9 + 9 marker centres | yes |
| F-01: Fig. 6b peaks | 809, 773 T | 808, 774 T | pixel position against the axis ticks | yes |
| F-02: areas | 7.98, 7.65 × 10^18 m^-2 | same | 2πeF/ħ | yes |
| F-07: ratio | 51 to 55 | same | k = √(S/π), n = k³/3π², 7×10^27/n | yes |
| B-14: Fig. 7c vs 1b | about a factor of 2 | 8.8 vs 18 µB/f.u. at 60 T | axis reading | yes |
| D-03, D-04: MR at 60 T | +2 % at 140 K, −10 % at 240 K | same | Fig. 3b inset | yes |
| D-01: MR | about 850 % | 830 to 865 % | Fig. 3b | yes |
| B-07: data over T^-3.5 law | 0.4-0.45 at 75-85 K | 0.40-0.45 | law normalised at 50 K, Fig. 1f | yes |
| E-02: hole density | 7×10^27 m^-3 | 7.3×10^27 | 1/(e × 8.5×10^-10) | yes |
| C-03: Demkó end point | 165.4 K, 37.5 kG | same | source text, p. 2 | yes |
| C-01: J1, J2 | swapped | J1 = −4.4, J2 = −19.2 meV in ref. 26 Table I | source text | yes |

## 3. Quotations

All 48 claim texts were matched against the paper's text: 42 exact, 6 as words only, none missing. The six (A-03, C-02, D-01, E-02, F-02, F-07) differ only in symbols and line breaks of the extraction; none was found altered on reading the passages. The listing abstract was compared with `abs.html`: the differences stated in the review are there.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py` (0 problems). The synthesis table was edited for E-07, F-04 and F-06 to match. Blocked-by lines were removed from D-08, E-06 and E-09, which fail on their own grounds; their Depends on lines remain.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | "About 90 K" is approximate and the peak visibly fades | yes | none | — |
| B-07 (Major) | Only "approximately", above 40 K | yes, I-6 | none | — |
| C-03 (Critical) | Temperature and field are meant jointly, and the sentence is hedged | added to C-03 | none: the wording says both exceed | — |
| C-04 (Major) | No higher-field end point is known | yes: none was searched for systematically | none; confidence stays Low | — |
| D-06 (Critical) | ξ < 2 below 45 T is visible in Fig. 3c | yes, I-2 | none | — |
| D-08 (Major) | Only "may suggest" | yes | none | — |
| E-05 (Major) | No ρxy step at 0.6 K despite the jump in M, so the ordinary term does not change | added to E-05 | reasoning rewritten; severity kept | — |
| E-06 (Critical) | Only "suggesting" | yes | none: the hedge does not supply evidence | — |
| E-07 (Major) | σxy indeed shows no step | no | verdict Unsupported to Partially Supported | Appendix, Fig. 8; the implied Δσxy from Figs. 3b and 5b agrees, so the absence of a Berry-curvature signature stands at a few percent, but not the anomalous origin |
| E-09 (Critical) | Two branches with different temperature dependence | yes | none | — |
| F-04 (Major) | The β above 45 T is right and "no phase change" survives a larger error | no | severity Major to Minor | p. 8 and Discussion: "Neither phase of the oscillations nor the effective mass ... change significantly" stays true; Table II's β = 0.65 is confirmed by the refit |
| F-06 (Critical) | Stated as tentative, band calculations requested, g discussed, and the index choice is the usual one for ρxx ≫ ρxy | partly | verdict Unsupported to Partially Supported; severity Critical to Major | Abstract ("a firmer attribution must await detailed bandstructure calculations"), p. 8 ("must be considered at best tentative"), Discussion ("We tentatively attribute"): the hedged compatibility survives; the unqualified sentence in the Introduction does not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Hall argument treated the ρxx step as carried into ρxy by tensor inversion; that holds only if σxy is unaffected by scattering, which is not so for the ordinary Hall term | Rewritten: the step is real, its anomalous origin is assumed; σxy is continuous to a few percent | group_E, 05_methods, synthesis | E-05, E-06, E-07, E-09 | E-07 |
| 2 | Fig. 8 "cannot resolve a 10 % change of a few hundred S/cm" | σxy near 45 T is about 1000 S/cm; a few percent cannot be seen | group_E | E-07 | with 1 |
| 3 | Refit values and severity of F-04 | 839±10, 0.63±0.25; Minor | group_F, synthesis | F-04 | no |
| 4 | Xiang et al. cited for the opposite resistivity regime | Statement changed; Fominykh et al. cited for ρxx ≫ ρxy | group_F, synthesis, citations.json | F-06 | F-06 |
| 5 | Ref. 26's "55 T" statement about the 2006 study concerns GdMn6Sn6 | Said so | group_B | B-09 | no |
| 6 | Demkó transition called metamagnetic without saying it is paramagnetic to ferromagnetic; joint reading of the claim not considered | Both added | group_C | C-03 | no |
| 7 | Checklist P-12 answered "departs" although σxy is plotted | "partly" | 05_methods | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Xiang et al. [C-009] remains cited only for the corrected statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Kimura et al.): that an earlier study observed the transition and reached 55 T, which rests on ref. 26's account of it (B-02, B-09). Refs. 21 and 33-36 were not opened. The multiband phase-shift argument in F-06 is reasoning without an opened source. The novelty and end-point searches (C-02 to C-04) were not repeated. Published versions of sources read on arXiv were not opened.
