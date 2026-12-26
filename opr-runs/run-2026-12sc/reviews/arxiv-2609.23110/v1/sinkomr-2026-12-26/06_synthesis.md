# Review of "Single-electron detection in a high-purity Ge device"

| | |
|---|---|
| Paper | arXiv:2609.23110v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a 30 mm x 10 mm germanium crystal below 20 mK with a NbSi transition-edge sensor (TES) as a point contact and an NTD-Ge thermistor. The central result holds: discrete single electron-hole (e-h) pair peaks with about 0.07 pair rms baseline noise at 50 V (A-01, B-01, B-02). The broader statements go further than the data. Rejection of non-ionizing background is shown only for events of roughly 3 keV phonon energy and above, not for the eV-scale low-energy excess the abstract evokes (D-01); discrimination below 100 eV is not yet shown (D-06), and electron/nuclear recoil separation is a proposed route (D-05); and scaling to large crystals is argued, not shown (A-03).

**In plain language.** The detector can count individual electric charges freed in a germanium crystal, and the data for that are convincing. It can also tell some false signals from real ones, but only for much larger energies than the single charges it can count. Claims about bigger crystals and future searches are plans that still need testing.

## 2. What the paper establishes

- Single-pair sensitivity by phonon readout, with quantised laser peaks, Poisson weights and raw pulses (A-01, B-01, A-06). An independent check by this review, integrating the Fig. 5(d) pulse, gives the expected energy.
- Baseline resolution below 0.1 pair (B-02), and as far as the searches made here show, the first resolved single-pair spectrum in HPGe (B-03).
- A simulated field that releases most phonon energy within about 1 mm of the sensor (A-02).
- K, L and M line widths (B-09, B-10), separation of heat-only from gamma events above about 120 eVee (D-02), and the charge-injection argument (D-04).
- A stated route to recoil discrimination, with the heat resolution it needs; no nuclear-recoil data are taken (D-05).
- Recoil energy is negligible in the NTL calibration (E-04); the NTL efficiency and threshold estimate are consistent (E-02).
- Space charge changes occupancy but not peak positions; the stated mean occupancies recompute from Fig. 7(b) (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Demonstrated rejection is of keV-scale heat-only events, not the eV-scale excess (D-01, D-06)

Fig. 4's horizontal axis is electron-equivalent energy. By Eq. (C3) at 70 V a heat-only event appears at its phonon energy divided by about 23, so the 120 eVee limit is about 2.8 keV of phonon energy (calculation). The excess that limits low-threshold detectors is reported below a few hundred eV [C-004]. Ge-NTD heat-only events are legitimately counted as part of it and reach keV energies [C-005], so the narrower statement stands: these heat-only events are separated. EDELWEISS had already identified heat-only events by missing ionization down to 15 eVee [C-005][C-001]. The authors can reply that the TES barely responds to phonon-only events in the bulk (Sec. II, App. D), so these cannot mimic pairs. That passive suppression is real, but it is not tested on data against the excess, and events near or within the TES remain (Sec. V). No leakage fraction is quoted. "Effective background discrimination" for sub-100-eV spectroscopy (D-06) is therefore not yet shown. Resolved by leakage against phonon energy, with data below 1 keV phonon energy.

#### I-2: Scaling to larger crystals is not demonstrated (A-03)

One 40 g device. No simulation or data at another size. Space charge builds up within hours (Fig. 7(a)); leakage, trapping and drift in a kilogram crystal are not estimated. Concentration of the field near a point contact is expected from electrostatics; preserved performance is a hypothesis. The paper's introduction and conclusion call kilogram scale a "pathway"; Sec. II states it without that hedge.

## 4. Minor and cosmetic points

- A-04: the factor of "more than two orders of magnitude" has no stated baseline. Fig. 6 implies about 100 relative to bulk-emitted phonons read by the same TES (this review's estimate), not relative to a conventional detector.
- B-04: bias-independent noise and 90 V data are not shown. Eq. (1) with eps_NTL = 0.08 gives 0.061 pair for the one-pair peak and 0.045 for the baseline, so say which the quoted 0.06 is.
- E-01: the step radii of Fig. 6 follow 0.88 mm x n^(1/3), so "eps_R of 0.2 within 1 mm" rests on the one or two largest-amplitude events (a handful at most), under an assumed amplitude-distance ordering.
- B-07: the bonding-pad explanation of the peak tail is untested and "see Appendix A" leads to no discussion of it.
- B-08, C-01: tail fraction and background rate against bias are stated but not shown.
- B-05, B-06: the width law has no data plot; the 20-pair limit is extrapolated.
- C-02, C-03, E-03: background and efficiency mechanisms are proposed without tests.
- D-03: trapping as cause of intermediate events is plausible, share undetermined.
- A-05: 10 kHz would give about 26% pile-up in a 30 µs window.
- D-07: recoil-energy and yield reconstruction holds above the heat-channel threshold.
- F-01: the 30-pair threshold applies to charge-amplifier readout; cryogenic HPGe had reached 0.53 pair [C-001].
- F-02, F-05: outlook statements without projections. F-04: the 250 eV floor was not found in the cited review's preprint.
- Mass 40.5 g against 37.6 g from the stated dimensions.
- TES pulses are called about three orders of magnitude faster than NTD; the rise ratio is about 200.
- Fig. 3(c): with the visible bin width (about 0.026 e-h) the laser counts sum to about 1.7e5, above the 72,000 pulses of 2 h at 10 Hz; please state bin width, live time and normalisation.
- Part of the 2 e-h background peak may be accidental pile-up; a time-structure analysis would test it.

## 6. References

[18], [28], [29] support their uses. [17], [41], [26], [30], [43] support narrower statements (silicon, sub-gram devices). [44]: the 250 eV floor was not found in the preprint. [12] could not be opened. SELENDIS [C-006] would be a relevant citation next to the priority claim.

## 7. Methods

Sound: quantised laser calibration with an ETF cross-check; neglect of recoil energy in the efficiency calibration; documentation of space-charge degradation. Gaps: analysis method, cuts, bin widths and run selection not stated; no data against bias; no leakage figure for heat-only rejection; position dependence not measured; attributions untested; data only on request.

## 8. What would settle the open questions

No Critical findings. For the Major ones, in order:

1. Heat-only leakage against phonon energy, extending below 1 keV (I-1).
2. A transport and field simulation, or a larger crystal (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-pair architecture | established |
| A-02: phonon energy near the TES | established |
| A-03: scaling to larger volumes | established in part |
| A-06: floor set by band gap | established |
| B-01: single pairs in 40 g | established |
| B-02: below 0.1 pair | established |
| B-03: first in HPGe | established |
| D-01: rejects the low-energy excess | established in part |
| D-05: pathway to ER/NR below 100 eV | established as a proposed route, not demonstrated |
| D-06: advance with effective discrimination | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-pair sensitivity by calorimetry near 20 mK | 2 | Supported |  | High |
| A-02 | Phonon energy concentrated near the TES | 1 | Supported |  | Medium |
| A-03 | Localisation enables scaling to larger absorbers | 2 | Partially Supported | Major | Medium |
| A-04 | Sensitivity raised by more than 100x | 2 | Partially Supported | Minor | Medium |
| A-05 | Fast pulses support about 10 kHz counting | 1 | Partially Supported | Minor | Medium |
| A-06 | Sensitivity set by the band gap | 2 | Supported |  | High |
| B-01 | Single-pair sensitivity in a 40 g crystal | 2 | Supported |  | High |
| B-02 | Baseline resolution below 0.1 pair | 2 | Supported |  | High |
| B-03 | First HPGe demonstration | 3 | Supported |  | Medium |
| B-04 | Noise bias-independent; 0.06 pair at 90 V | 1 | Partially Supported | Minor | Medium |
| B-05 | Linear resolution law | 1 | Partially Supported | Minor | Medium |
| B-06 | Peaks unresolved above about 20 pairs | 1 | Partially Supported | Minor | Medium |
| B-07 | Peak tail caused by bonding pads | 2 | Unsupported | Minor | High |
| B-08 | Tail fraction independent of bias | 1 | Unsupported | Minor | High |
| B-09 | 160 eV width matches Fano statistics | 1 | Supported |  | Medium |
| B-10 | L and K line widths exceed Fano limit | 1 | Supported |  | High |
| C-01 | 500 Hz single-pair background, bias independent | 1 | Partially Supported | Minor | Medium |
| C-02 | Background from far-infrared photons | 2 | Unsupported | Minor | Medium |
| C-03 | Extra backgrounds above 70 V | 1 | Unsupported | Minor | Medium |
| D-01 | Rejects the low-energy excess | 3 | Partially Supported | Major | Medium |
| D-02 | Separation down to about 120 eVee | 2 | Supported |  | Medium |
| D-03 | Intermediate events are charge trapping | 1 | Partially Supported | Minor | Medium |
| D-04 | Charge injection needs sub-eV heat resolution | 1 | Supported |  | High |
| D-05 | Pathway to recoil discrimination below 100 eV | 2 | Supported |  | Medium |
| D-06 | Effective discrimination for sub-100-eV spectroscopy | 3 | Partially Supported | Major | Medium |
| D-07 | Simultaneous recoil energy and ionization yield | 1 | Partially Supported | Minor | High |
| E-01 | Recoil-phonon efficiency 0.2 within 1 mm | 2 | Unsupported | Minor | Medium |
| E-02 | NTL efficiency and 5 sigma threshold | 1 | Supported |  | Medium |
| E-03 | Efficiency decrease from charge under SU-8 | 2 | Unsupported | Minor | High |
| E-04 | Recoil contribution negligible for ionizing events | 1 | Supported |  | High |
| E-05 | Space charge leaves peak positions fixed | 1 | Supported |  | High |
| F-01 | HPGe thresholds limited to about 30 pairs | 1 | Partially Supported | Minor | High |
| F-02 | Route to next-generation detectors | 2 | Unsupported | Minor | Medium |
| F-03 | Heat resolutions reported elsewhere | 1 | Supported |  | High |
| F-04 | No Ge recoil yield data below 250 eV | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Similar performance expected in silicon | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Arnaud et al. (EDELWEISS) et al. (doi:10.1103/PhysRevLett.125.141301) | full_text | confirmed |
| C-002 | R. Agnese et al. (SuperCDMS) et al. (doi:10.1103/PhysRevLett.121.051301) | full_text | confirmed |
| C-003 | R. K. Romani et al. et al. (doi:10.1063/1.5010699) | full_text | confirmed |
| C-004 | P. Adari et al. et al. (doi:10.21468/SciPostPhysProc.9.001) | full_text | confirmed |
| C-005 | D. Baxter et al. et al. (doi:10.1146/annurev-nucl-121423-100849) | full_text | confirmed |
| C-006 | H. Lattaud et al. et al. (arXiv:2112.11759) | full_text | confirmed |
| C-007 | H. Lattaud et al. et al. (arXiv:2311.01554) | full_text | confirmed |
| C-008 | R. Anthony-Petersen et al. et al. (doi:10.1063/5.0247343) | full_text | confirmed |
| C-009 | G. Angloher et al. (CRESST) et al. (doi:10.1103/PhysRevD.110.083038) | full_text | confirmed |
| C-010 | Y. Li et al. (doi:10.1007/JHEP11(2025)022) | full_text | confirmed |
| C-011 | M. F. Albakry et al. (SuperCDMS) et al. (doi:10.1103/PhysRevD.111.012006) | full_text | confirmed |
| C-012 | B. Lowe et al. (doi:10.1016/S0168-9002(97)00965-0) | metadata | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv versions; published versions were not opened. [12] was not read. [23], [25], [35], [45], [46] have no DOI or arXiv identifier and their records were not checked. Most other references had record checks only.
- Raw data and analysis code are not available; values read from figures carry the reading errors stated.
- The priority search (B-03) used web search and arXiv and cannot exclude unindexed work.
- Figure-based numbers (pulse integral, bin width, event counts, Fig. 6 volume average) are this review's estimates.
