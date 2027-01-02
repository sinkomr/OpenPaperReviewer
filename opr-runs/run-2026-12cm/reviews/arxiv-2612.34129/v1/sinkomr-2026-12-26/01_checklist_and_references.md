# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: powder XRD, neutron powder diffraction with Rietveld refinement, magnetometry, four-probe resistivity and MR, Hall-effect analysis. Ad hoc items written for diffraction, resistivity and Hall analysis; none for magnetometry.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-2 | Do derived numbers recompute from the inputs? | C-CONSISTENCY 2 | Eqs. 1, 4; Figs. 3, 4 |
| P-3 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-6 |
| P-4 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2-4 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | as-prepared sample |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Secs. 2.3-2.4 |
| P-7 | Is evidence in proportion to the claim? | C-EVIDENCE 1 | mechanism |
| P-8 | Are there independent lines of evidence? | C-EVIDENCE 2 | mechanism, disorder |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. 3 |
| P-10 | Do values exceed established limits or literature ranges? | C-EVIDENCE 4 | rho, R0, EEI slope |
| P-11 | Are processing steps described? | C-PROCESSING 1 | EEI correction, Hall |
| P-12 | Do results survive other processing choices? | C-PROCESSING 3 | EEI correction, scaling |
| P-13 | Is the number of specimens stated? | C-STATISTICS 1 | all |
| P-14 | Is uncertainty stated and propagated? | C-UNCERTAINTY 1, 2 | all quantities |
| P-15 | Is calibration and geometry uncertainty described? | C-UNCERTAINTY 3 | resistivity |
| P-16 | Are data and analysis available? | C-AVAILABILITY 1, 2 | data statement |
| P-17 | Does the AHE scaling separate skew from intrinsic terms using the residual-resistivity dependence, with sigma_AH proportional to sigma_xx for skew dominance? | ad hoc; Nagaosa et al., RMP 82, 1539 (2010) | Sec. 2.4 |
| P-18 | Is any quantum correction to rho_xx treated consistently in the Hall tensor? | ad hoc; Muttalib and Woelfle, arXiv:0710.5416 | Figs. 3c, 4 |
| P-19 | Is the resistivity compared with published values for the same alloy? | ad hoc; Kudrnovsky et al., arXiv:1907.09731 | Sec. 2.3 |
| P-20 | Are diffraction occupancies and phase fractions identifiable from the data? | ad hoc; neutron scattering lengths (periodictable 2.1.0 tables) | Sec. 2.3 (neutron) |

No core item dropped. C-CONTROLS 2 (blinding) is not applicable to this kind of study and is not listed.

## Part B: Reference triage

Record check by `verify_citations.py` on the 55 references: 53 match, 2 mismatch ([12] year; [43] first author and year differ from the record behind the DOI given). No retraction or correction notice was reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] | comparison (other HEAs' AHC; CoCrFeNiGa resistivity) | pp. 3, 12, 14 | matches; record is a Heusler-alloy paper | high |
| [8] | basis of Eq. 4, scaling, comparison | pp. 6, 11-13 | matches | high |
| [10] | comparison (AHC) | p. 12 | matches | high |
| [16] | basis of Eq. 1 and EEI treatment | pp. 8, 12 | matches | high |
| [26] | TC trend, Fig. 5 point | pp. 3, 6, 13 | matches | high |
| [35] | EEI/diffuson behaviour | pp. 8-9 | matches | medium |
| [45] | regime of intrinsic AHE | p. 13 | matches | medium |
| [46] | analogous skew scattering (MnGe) | p. 13 | matches | medium |
| [49] | Fig. 5 regimes | p. 13 | matches | medium |
| [51], [52] | B2 ordering in FeCoNiCrAl | pp. 13, 15 | matches | high |

Other references: background, low priority; records match except [12] and [43] named above.

Placeholders: none found. [4] is cited for a resistivity similar to the present one; its alloys (FeCoNiPd, FeCoNiPt) contain no Al or Cr. Uncited relevant work: Kudrnovsky et al. (arXiv:1907.09731) compares calculated and measured resistivity and anomalous Hall resistivity of AlxCrFeCoNi, the same series, and a reader would expect the present resistivity to be set against it; theory of the interaction correction to the anomalous Hall conductivity (Muttalib and Woelfle).
