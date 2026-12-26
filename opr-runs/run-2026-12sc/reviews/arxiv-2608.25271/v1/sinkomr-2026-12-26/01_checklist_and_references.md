# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) junction-resistance-dependent STS and gap extraction; (2) vortex-core STS in field; (3) MBE film growth and thickness series. Ad hoc items were written for (1) and (2); none for growth, which no headline claim turns on beyond thickness (covered by core cards).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | data statement |
| P-2 | Are reported quantities given with uncertainties and their basis? | C-UNCERTAINTY | Δ, Tc, Bc2, lattice constant |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | 31 %, 2Δ/kTc, Bc2 |
| P-4 | Are instrument calibrations described (bias, scanner, thickness, T)? | C-UNCERTAINTY | methods |
| P-5 | Is there a control where the R_N effect should be absent, covering the same range? | C-CONTROLS | Fig. S1, Fig. S6 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | bulk attribution, core dip |
| P-7 | Are processing steps (normalization, fits, derivative, Gaussian fits) described? | C-PROCESSING | Figs. 1-4, S8 |
| P-8 | Do features survive processing choices? | C-PROCESSING | Δ extraction, Bc2 fit |
| P-9 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE | channel attribution, vortex states |
| P-10 | Is there a second independent kind of measurement per headline claim? | C-EVIDENCE | all |
| P-11 | Are abstract and summary no stronger than the results? | C-EVIDENCE | abstract, p. 8 |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | Figs. 2, S4; text |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | 31 %, Bc2, ratios |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2d, 3, 4, S3, S8 |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | all figures |
| P-16 | Are numbers of films, vortices and repeats stated? | C-STATISTICS | all |
| P-17 | Are selection rules for representative spectra stated? | C-STATISTICS | Figs. 1-4 |
| P-18 | Does scatter fit the measurement? | C-STATISTICS | Figs. 2, S8 |
| P-19 | Is the junction shown to be in the tunneling regime (G well below 2e^2/h, exponential I(z), reversibility of the tip after low-R_N excursions)? | ad hoc (benchmark: Agraït et al., Phys. Rep. 377, 81 (2003)) | Figs. 2, 3c, S4 |
| P-20 | Are normal-state spectra against R_N shown, to measure any junction-induced zero-bias anomaly (such as dynamical Coulomb blockade)? | ad hoc (benchmark: arXiv:2607.25510) | R_N series |
| P-21 | Are two-channel claims tested by a two-component fit and by the temperature or field dependence of each component? | ad hoc (benchmark: Yang et al., PRB 111, 184517; unverified judgement as a general standard) | Fig. 2 |
| P-22 | Are vortex-core spectra reported with field, position relative to the core, and a comparison with coherence length and mean free path? | ad hoc (benchmark: Fischer et al., Rev. Mod. Phys. 79, 353 (2007)) | Fig. 4, S7, S8 |

No core card was dropped.

## Part B: Reference triage

Records were checked with verify_citations.py (identifiers added by the reviewer from knowledge of the venues where the paper gives none) and by Crossref lookups.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 (Wilson & Ortiz, AV3Sb5 review) | cited as source of SrSn3 Tc, Berry phase, DFT statements | pp. 3, 4 | matches | none found | high |
| 29 (Liang et al., CsV3Sb5) | cited as source of SrSn3 surface/bulk transport and Tc | pp. 3, 4 | matches | none found | high |
| 33 (Yang et al., SrSn3) | literature bulk gap | p. 4 | matches | none found | high |
| 34 (Song et al., SrSn3) | literature bulk gap; surface superconductivity | p. 4 | mismatch: cited as article 094502; record is 094508 (doi:10.1103/wttr-2ym9) | none found | high |
| 8 (Guan et al.) | surface gap larger than bulk elsewhere | p. 2 | matches | none found | medium |
| 24 (Zhang et al.) | surface gap and enhanced Bc2 elsewhere | p. 2 | matches | none found | medium |
| 27 (Ogawa et al., K2Cr3As3) | cited with AV3Sb5 vortex ZBCPs | p. 2 | matches | none found | medium |
| 41, 42 (dissipation theory) | alternative for core spectra | p. 7 | matches | none found | medium |
| 31 (Fischer et al.) | STS background | p. 2 | not checked (no identifier given); read as cond-mat/0610672 | not checked | medium |

Background, low priority: refs 1-7, 9-23, 25, 26, 30, 32, 35-40, 43-45. No mismatch, retraction or correction reported by the script for those with identifiers; those without identifiers are not checked.

Incomplete or placeholder citations: none. Refs. [28,29] are used for SrSn3 statements although they concern AV3Sb5 compounds (see claim A-01).

Relevant work not cited: arXiv:2607.25510 (28 Jul 2026), which reports tip-height-dependent STS on SrSn3 films on Si(111) at 400 mK, including a normal-state (1 T) zero-bias anomaly that grows as the tip is lowered, and a dissipative-tunneling reading of the vortex-core peak-to-dip change. A reader would expect it because it addresses the same material and the same control variable.
