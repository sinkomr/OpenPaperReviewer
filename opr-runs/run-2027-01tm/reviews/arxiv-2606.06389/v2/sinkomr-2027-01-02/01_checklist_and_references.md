# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanning near-infrared photocurrent microscopy with helicity control; photovoltage/transport; Berry-curvature-dipole (BCD) modelling. Ad hoc items were written for the first and third.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary material available in usable form? | C-AVAILABILITY | end of text |
| P-2 | Is analysis and model code available or fully described? | C-AVAILABILITY | SM S1.d, S4 |
| P-3 | Do plotted and derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 1–3 |
| P-4 | Are optics (polarization, power, angle) calibrated and described? | C-UNCERTAINTY | S1.b–c |
| P-5 | Is there a condition where the effect should be absent and is? | C-CONTROLS | Fig. 3 |
| P-6 | Are ordinary alternatives to CPGE tested by measurement? | C-CONTROLS | Sec. III |
| P-7 | Is every processing step (subtraction, overlay, simulation) described? | C-PROCESSING | Figs. 1, 3 |
| P-8 | Do independent measurements support each headline interpretation? | C-EVIDENCE | whole |
| P-9 | Are abstract conclusions matched by results? | C-EVIDENCE | abstract |
| P-10 | Do values, statements and figures agree throughout? | C-CONSISTENCY | whole |
| P-11 | Are separately presented panels separate data? | C-CONSISTENCY | Figs. 1a, 3h |
| P-12 | Is the number of devices and sweeps stated and adequate? | C-STATISTICS | methods |
| P-13 | Is the claimed CPGE shown to follow the wave-plate-angle dependence that separates it from linear-polarization response? | ad hoc; Ganichev and Prettl (C-008) | S1.c |
| P-14 | Is the photocurrent's linearity in intensity shown? | ad hoc; Ganichev and Prettl (C-008) | Figs. 1, 3 |
| P-15 | Does the symmetry analysis cover every point group allowing the measured tensor component? | ad hoc; Ganichev and Prettl (C-008) | Sec. IV |
| P-16 | Does the BCD mechanism give a dc current at the experimental ωτ, with a magnitude estimate in current units? | ad hoc; Sodemann and Fu (C-009) | Sec. IV, S3 |
| P-17 | Is theory-experiment agreement judged at fixed parameters, not a chosen angle? | ad hoc, unverified judgement | Fig. 1b |

Core items dropped: protection against expectation (randomization/blinding; not applicable to a gate sweep); calibration of transport instruments (not central).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] He et al. | SBCI states; device; AHE temperature | Sec. II–IV | preprint arXiv:2408.01599 found | none seen | high |
| [4] Persky et al. | same device; D-field independence; photodoping; AHE temperature | Sec. II–III, S3 | preprint arXiv:2503.21750 found | none seen | high |
| [8] Pantaleón et al. | theory basis of BCD | Sec. II, S4 | matches | none seen | high |
| [9] Duan et al. | nonlinear Hall experiment | Sec. II | matches | none seen | medium |
| [14] Merino et al. | thermopower comparison | Sec. III | preprint arXiv:2402.11749 (different title) found | none seen | medium |
| [29] Nuckolls et al. | STM symmetry breaking | Sec. IV | matches | none seen | medium |
| [5] Polski et al. | cited for "the device" | Sec. II | arXiv:2205.05225 | none seen | low |
| [13], [15] | thermopower; Shockley–Ramo | Sec. III, S1 | match | none seen | low |

Other references, background, low priority: [1], [2], [31] match by DOI; [7], [10]–[12], [16]–[28], [30], [32]–[34] not checked (no identifier given in the paper).

Incomplete citations: [6] is the paper's own supplement with "url to be determined by publisher".

Reference [5] is attached to the phrase naming the measured device, but its title concerns a different study; [1,2] follow a sentence about what CPGE can reveal and are, by title, transport studies. Neither was opened; no verdict is drawn from them.

Relevant work not cited that a reader would expect: Sodemann and Fu on the BCD photogalvanic response and its frequency dependence (arXiv:1508.00571; C-009).
