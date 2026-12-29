# Review of "Direct Comparison of Cryogenic Split C-V and Hall Effect Mobilities in Si-based Quantum Computing Platforms"

| | |
|---|---|
| Paper | arXiv:2612.13110, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper takes split C-V on 28 nm FD-SOI Hall bars and co-integrated MOSFETs, compares it with Hall effect from 300 K to 4 K, and proposes a wafer-level estimate of 2 K mobility. The layout comparison holds: Hall bars and MOSFETs give the same split C-V results at 300 K, so the room-temperature gap to Hall belongs to the method. At zero back bias the low-density slope of split C-V does approach the Hall slope on cooling to 50 K. The agreement in the size of the forward-back-bias gain is not shown: at VB = 2 V Hall (4 K) gains 65 % against about 25 % by split C-V at 20 K and 37 % at 10 K, and the 1.2x temperature factor used to close the gap is about 1.06 in the cited figure. Several conclusions cover temperatures, densities or biases at which one of the compared measurements was not made.

**In plain language.** The authors check whether a quick electrical method for measuring how easily electrons move in a transistor agrees with a slower, more trusted magnetic method. At room temperature it does not, and they show the chip layout is not the reason. When cold and with no extra voltage on the back of the chip, the two largely agree. With that extra voltage, or for the proposed factory-scale estimate, the agreement is less firmly shown than the text says.

## 2. What the paper establishes

- Hall bars with all contacts shorted give split C-V results that match co-integrated MOSFETs at 300 K across two wafers (B-01, B-02). The 0.50 pF capacitance follows from the stated EOT and size (A-06).
- Cryogenic transfer characteristics of the two layouts are close in current, transconductance and threshold (B-03 in part, B-04).
- The low-density slopes of the two methods disagree strongly at 100 K and above, on both layouts (C-02). Peak mobility agrees within about 10 % at zero bias (C-03, C-01, F-08).
- At 50 K, zero bias, MOSFET split C-V matches Hall in peak and linearised slopes within the Hall die spread (C-04 in part).
- Forward back bias raises peak mobility and moves it to negative effective field in both methods (B-05, D-02), with a transconductance dip consistent with intersubband scattering (B-06).
- For VB = 2 and 4 V, the extrapolated-C-V estimate comes much closer to Hall than the linear approximation or Y-function (E-01, E-02, E-03 in part).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Back-bias gains are not shown to match (D-01, D-03)

Read from Fig. 7 (about +/- 50 cm2/Vs), Hall at 4 K gives 850, 1400, 2400 cm2/Vs at VB = 0, 2, 4 V (gains 1.65, 2.8). MOSFET split C-V at 20 K gives 795, 990, 1900 (gains 1.25, 2.4). The text closes this with an "≈ 1.2×" increase from 20 to 4 K, citing Fig. 5. Fig. 6b gives Hall means of 858 at 4 K and 808 at 20 K, ratio 1.06, and the paper's own 3.4x and 3.1x give 1.10. Even with 1.2x, the 2 V value is 1190 against 1400 (at 4 V, 2280 against 2400 agrees within reading error). Fig. 9c, d add split C-V at 10 K (about 1090 and 2000; gains 1.37 and 2.5), still below Hall. Under forward bias the mobility is still changing below 20 K, so the unmatched temperatures may explain the rest; the data neither show nor exclude it. The methods agree on the direction and shape of the back-bias effect; agreement in size is open. Both methods at one temperature on one die would resolve it.

#### I-2: Low-density and full-curve convergence is narrower than stated (C-04, C-05)

The slope convergence at 50 K is real (Fig. 6c). The broader statement, convergence at 0.5 to 3e12 cm-2 for both device types, is limited in three ways. Hall-bar split C-V exists only from 50 K. Below 100 K that C-V was shifted in V_GS by up to 50 to 55 mV (p. 3), which is C_ox ΔV / e = 7.0 to 7.7e11 cm-2 with C_ox = 2.23 uF/cm2, more than the lower end of the claimed range; the shift is stated for the Hall bar, not the MOSFET. Hall data below about 1e12 are sparse or split between dies. For "the full µeff(Ninv)" at 50 K there is no overlay (the only one is at 20 K, Fig. 5d) and no definition of "experimental error". A same-die residual plot with uncertainties and unshifted curves would settle it.

#### I-3: Conclusions cover conditions where one side was not measured (F-01, F-03, F-04)

"Irrespective of temperature and back bias" for MOSFET against Hall bar rests on Hall-bar split C-V from 50 to 300 K only. "At all temperatures" for split C-V against Hall holds in Fig. 9a at zero bias from 20 to 300 K; at VB = 2 and 4 V (Figs. 9c, d) Hall was measured only at 4 K, and split C-V only down to 10 K. The abstract's statement that die-level split C-V reproduces the gate-stack information seen by Hall is supported for the zero-bias temperature trend on one gate stack, not for back-bias gains (I-1).

#### I-4: The 2 K wafer-level estimate and the monitor built on it are not yet shown (E-03, E-04, F-09)

The extrapolation of carrier density to 2 K is not described: no functional form, fitted temperature range, hold-out test or uncertainty. Its advantage over the linear approximation is large at 2 and 4 V (2.9 and 11.8 % against 14.5 and 42.7 %) and absent at 0 V (2.3 against 2.7 %). The reference is Hall at 4 K on a few dies, and the curves are offset by about 5e11 cm-2 (p. 7). One process of record was measured, so the sensitivity a process monitor needs has not been tested. Publishing the procedure, predicting a held-out temperature, and applying it to a gate-stack split would settle it.

## 4. Minor and cosmetic points

- The abstract's unrestricted "for the first time" (A-01) is contradicted: Chen et al., Jpn. J. Appl. Phys. 64, 03SP29 (2025) [C-001] compared split C-V with Hall effect on Hall-bar Si MOSFETs from 300 K to 4 K (thick SiO2, bulk, long channel). The paper's own p. 2 and conclusion state the 28 nm FD-SOI form, which nothing found contradicts (A-02), and no conclusion depends on priority.
- Chen et al. also report cryogenic frequency dispersion in conventional split C-V, which this paper checks only at 300 K (A-05).
- A four-terminal spread cannot show that probe contact resistances are alike (A-03).
- 2T/4T and frequency checks are at 300 K only (A-04, A-05).
- Swing variability at VB = 2 V is not similar between layouts; Fig. 4 is labelled both 4 K and 2 K; I_ON at V_TH is constant to under 1 %, so the V_TH criterion used there should be stated (B-03).
- "Nearly doubles" is 1.7x (D-04). Linear back-bias rise at 20 K is shown for the MOSFET only (D-05).
- The TCAD result cited is for 22FDX, not this process (D-06).
- The 22FDX offset is not shown to be a "direct result" of EOT; the cited preprint gives 1.25 nm where the paper says 1.35 nm (F-06).
- Temperature exponents come from guide-to-eye lines (F-07).
- V_TH axis unit (mV for V), mobility axes "10^3", Fig. 8 legend (2/1/0 V against 0/2/4 V), Fig. 9 caption "(d) VB = 0 V"; references [38] and [39] duplicate each other; [29] has no title.
- Magnetic field values, number of Hall dies, Hall scattering factor and the two-carrier treatment are not stated.

## 6. References

Of the sources checked, [32], [33] support their use (the latter from the abstract). [18], [45], [24] and [34] support it in part: [18] simulates a different process, [45] is a typical offset in Si/SiGe. [16] and [26] could not be judged from their abstracts for the claimed room-temperature deviation from Hall. [40] was not reached. Chen et al. is relevant and not cited.

## 7. Methods

Sound: wafer-level statistics at 300 K and 2 K, co-integrated control devices, the EOT consistency check, and disclosure of the V_GS shift. Gaps: cryogenic C-V integrity checks, Hall analysis details, the size and effect of the alignment shift, the undescribed extrapolation, die-level uncertainty, mismatched temperatures between methods, labelling, and no data statement.

## 8. What would settle the open questions

1. Split C-V and Hall at the same temperature (20 K and 4 K) on the same dies at VB = 0, 2, 4 V (I-1, I-3). Smallest set with item 2.
2. Unshifted overlays with a residual from 0.5 to 3e12 cm-2 and stated uncertainties (I-2).
3. The extrapolation formula, a hold-out temperature test, and a gate-stack split (I-4).
4. Frequency series and 2T/4T at 20 K and 4 K.
5. Restrict the priority sentence and cite earlier Hall-bar work (A-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: room-temperature differences are not from device design | established |
| C-04: full curve reproduced by 50 K | established in part |
| C-05: convergence at low density, both device types | established in part |
| E-03: temperature extrapolation is the closest estimate | established in part |
| E-04: close wafer-level estimate vs back bias | established in part |
| F-01: same results on MOSFET and Hall bar at all temperatures and biases | established in part |
| F-03: split C-V reproduces gate-stack information seen by Hall | established in part |
| F-09: scalable process monitor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Priority of the comparison | 2 | Contradicted | Minor | High |
| A-02 | First Hall-bar split C-V on 28 nm FD-SOI | 2 | Supported | none | Low |
| A-03 | Contact equivalence from 4T spread | 1 | Partially Supported | Minor | High |
| A-04 | Contact resistance negligible | 1 | Partially Supported | Minor | High |
| A-05 | No RC effect at 100 kHz | 1 | Partially Supported | Minor | Medium |
| A-06 | Capacitance matches EOT | 1 | Supported | none | High |
| B-01 | Hall bar and MOSFET match at 300 K | 1 | Supported | none | High |
| B-02 | RT differences are not from device design | 2 | Supported | none | High |
| B-03 | Matched transfer characteristics at cryogenic temperature | 1 | Partially Supported | Minor | High |
| B-04 | Three-fold current increase | 1 | Supported | none | Medium |
| B-05 | Back-bias gain from carriers leaving the front interface | 1 | Supported | none | Medium |
| B-06 | Intersubband scattering dip | 1 | Supported | none | Medium |
| C-01 | Peak mobility rise on cooling | 1 | Supported | none | High |
| C-02 | Low-density slopes diverge at 100 K and above | 2 | Supported | none | High |
| C-03 | Peak mobility, peak density and high slope agree | 2 | Supported | none | Medium |
| C-04 | Full curve reproduced by 50 K | 2 | Partially Supported | Major | Medium |
| C-05 | Convergence at low density for both device types | 2 | Partially Supported | Major | Medium |
| D-01 | Back-bias gains match between methods | 2 | Partially Supported | Major | Medium |
| D-02 | Peaks at the same effective field | 2 | Supported | none | Medium |
| D-03 | Factor 1.2 between 20 K and 4 K | 1 | Contradicted | Major | High |
| D-04 | Hall gains at 2 and 4 V | 1 | Partially Supported | Cosmetic | High |
| D-05 | Linear rise above 2 V for both device types | 1 | Partially Supported | Minor | High |
| D-06 | TCAD support for the temperature dependence of the gain | 2 | Partially Supported | Minor | High |
| E-01 | Linear approximation errors under back bias | 1 | Supported | none | Medium |
| E-02 | Y-function unsuitable under back bias | 1 | Supported | none | High |
| E-03 | Temperature extrapolation is closest | 2 | Partially Supported | Major | High |
| E-04 | Close estimate of wafer-level mobility | 2 | Partially Supported | Major | High |
| F-01 | Same results on MOSFET and Hall bar at all T and VB | 2 | Partially Supported | Major | High |
| F-02 | Room-temperature limitation at low density | 2 | Supported | none | Medium |
| F-03 | Reproduces gate-stack information seen by Hall | 2 | Partially Supported | Major | Medium |
| F-04 | Split C-V a reliable stand-in at all temperatures | 2 | Partially Supported | Major | High |
| F-05 | Agreement with other FD-SOI platforms | 1 | Supported | none | Low |
| F-06 | 22FDX offset due to oxide thickness | 2 | Unsupported | Minor | High |
| F-07 | Power-law exponent from 0.7 to 1.1 | 1 | Partially Supported | Minor | Medium |
| F-08 | Both methods reliable above 100 K | 1 | Supported | none | Medium |
| F-09 | Scalable process monitor | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Chen (doi:10.35848/1347-4065/adb4fa) | full_text | confirmed |
| C-002 | G. A. Elbaz et al. (doi:10.1109/SISPAD66650.2025.11186314) | full_text | confirmed |
| C-003 | S. Neyens et al. (doi:10.1038/s41586-024-07275-6) | full_text | confirmed |
| C-004 | H. Bohuslavskyi et al. (doi:10.1109/LED.2019.2903111) | full_text | confirmed |
| C-005 | W. Zhu (doi:10.1109/TED.2003.821384) | abstract | confirmed |
| C-006 | A. Toriumi (doi:10.1109/IEDM.2006.346874) | abstract | confirmed |
| C-007 | G. A. Elbaz et al. (doi:10.1109/ESSDERC59256.2023.10268523) | abstract | confirmed |
| C-008 | M. Casse et al. (doi:10.1063/5.0007100) | abstract | confirmed |
| C-009 | O. Nier et al. (doi:10.1109/ICMTS.2014.6841460) | abstract | confirmed |
| C-010 | B. Cardoso Paz et al. (doi:10.1016/j.sse.2021.108071) | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read by eye from rendered panels; no raw data are available.
- [16], [24], [26], [33], [34] were read as abstracts; [40] only as a record. [18], [32], [45] were read as preprints. HAL was blocked by the network.
- The novelty search was short (web searches); the absence of an earlier 28 nm FD-SOI Hall-bar split C-V study is weak evidence.
- References rated background or medium without a finding were checked for record only.
