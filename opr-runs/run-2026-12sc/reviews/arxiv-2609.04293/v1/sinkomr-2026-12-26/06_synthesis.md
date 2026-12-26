# Review of "Design optimization, commissioning, and uncertainty analysis of the quadrupole resonator system at Jefferson Lab for SRF material characterization"

| | |
|---|---|
| Paper | arXiv:2609.04293, v1 |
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

The paper describes a redesigned quadrupole resonator (QPR), shows commissioning data on a bulk Nb and a Nb3Sn-on-copper sample, and gives an uncertainty and resolution analysis. The instrument evidently works at all four frequencies, 400–1640 MHz, and reaches 60 mT on Nb. What is not yet shown is how accurate it is. No surface of known resistance was measured, two plots of the same Nb3Sn sample differ by up to about 50%, some plotted uncertainties are far above the quoted 8.3% and 18%, and the paper's own definition of 95% resolution gives about 4–6 nΩ with its stated DC-power uncertainties, not below 1 nΩ, at 10 mT and 2 K. No finding is Critical; the headline claims about performance need narrowing.

**In plain language.** The authors built a device that measures how much radio-frequency power a superconducting sample turns into heat. It runs and gives sensible trends. The stated precision applies to a narrower set of conditions than the summary suggests, and the accuracy has not yet been checked against anything independent.

## 2. What the paper establishes

- **Design (A-01, A-02, A-03).** The optimized model meets its stated RF requirements and separates the first quadrupole mode from the nearest dipole mode by a simulated 10.6 MHz, against 0.64 MHz for the earlier CERN version-II design.
- **Operation (A-04, C-02, C-03, C-05, C-06).** All four modes were used to take data; 60 mT was reached on Nb at 400 MHz and 4 K, at the edge of the heater budget.
- **Method (B-01, B-04, B-05).** The calorimetric relations, the field limit and the decay-time calibration are laid out clearly. The algebra for Qk and its propagation checks out, and the coupler adjustment addresses the large mode-2 term.
- **Gap fits (D-01, D-02).** The Nb temperature dependence gives Δ/kB near 16–17.5 K; a refit with free residual resistance reproduces this.
- **Also (E-04, E-05).** Meter digit resolution is ample, and the P1 assembly has the finer computed power step.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quoted Rs resolution does not follow from the paper's definition (E-07)

FIG 20 and the abstract give below 1 nΩ at 10 mT and 2 K. The plotted 0.62 nΩ is Rs,min from Eq. 29, the signal equal to one computed readout step. Eqs. 30–31 define the 95% resolution as 1.96 u(Rs) at that signal. There the two heater powers differ by 14 µW out of about 9.8 mW, and with the paper's 0.5% per reading the uncertainty on the difference is about five times the difference, giving about 6 nΩ; Table IV as printed gives about 4 nΩ. The figure could fall below 1 nΩ if the two readings' errors are strongly correlated (but then Eq. 24 and FIG 18 would need to change), or if the current term in Table IV is meant as a fraction of range rather than amperes. At low field FIG 20's 400 MHz panel also rises well above the other three, unexplained. The 0.1 mK step is also a readout figure; at HZB, bath-temperature fluctuations of 1.4 mK set the limit [C-006]. **To resolve:** measured RF-off heater noise at 2 K and FIG 20 recomputed.

#### I-2: The 8.3% and 18% uncertainties cover less than the data shown (E-01, E-02)

The arithmetic is right for u(Qk) = 15%, u(Pk) = 7% and 0.5% per DC power. But the Nb 806 MHz data (FIG 11, 12) carry about ±21% in Bpk and ±42% in Rs, consistent with the pre-adjustment u(Qk) of 45% that the text mentions; the 400 MHz points (about ±11% and ±22%) also exceed the quoted values; the abstract and Table V do not carry that limitation. The budget has no terms for the simulation constants c1 and c2, the inferred sample gap, non-uniform Rs, repeatability or parasitic heating, the last of which is documented for quadrupole resonators [C-007]. In the other direction, P1 bars at low signal (about ±22% at 400 MHz, 4 K, 5 mT) are far smaller than Eq. 24 gives there (about 100%, with PDC1 read from FIG 9). **To resolve:** one stated rule for the plotted bars, a complete budget, and a statement of which coupler setting each dataset used.

#### I-3: Accuracy and reproducibility are not validated (C-01, F-02)

No reference surface, second system or repeat run is reported. For P1 at about 10 mT, FIG 13 and FIG 14 disagree (read from the plots, about ±5%):

| Mode, temperature | FIG 13 (nΩ) | FIG 14 (nΩ) |
|---|---|---|
| 806 MHz, 2.5 K | 52 | 35 |
| 806 MHz, 4 K | 83 | 55 |
| 1221 MHz, 2.5 K | 108 | 82 |
| 1221 MHz, 4 K | 165 | 108 |
| 400 MHz, 4 K | 43 | 35 |

The differences exceed the plotted bars, and no difference in conditions is given. **To resolve:** explain the two datasets, repeat one, and measure a known surface.

#### I-4: Energy gaps cannot validate the surface-resistance scale (D-08, D-09)

A gap is the slope of a logarithm, so a constant scale error in Rs or Bpk leaves it unchanged and a constant offset is absorbed by the residual resistance R0. R0 is not reported, and fixing it by hand moves the fitted Nb Δ/kB between about 9 and 19 K. The P1 data in FIG 15b include temperatures that FIG 14 does not show, and a free-R0 fit to FIG 14 leaves the gaps uncertain by 15–25%. The single-cell values used for comparison are not in the cited paper [C-002]. The gaps have the expected size for Nb and Nb3Sn; that is a check on thermometry and temperature dependence, not on calibration. **To resolve:** publish the fitted points, R0 and ranges, source the single-cell data, and compare absolute Rs.

#### I-5: The temperature range is shown to 9 K, not to near Tc (C-07)

Nb data stop at 4.75 K (Tc 9.25 K) and Nb3Sn data at 9 K (Tc about 18 K). **To resolve:** state 1.8–9 K, or show data near Tc.

#### I-6: The Bpk resolution cannot be recomputed (E-06)

The power-meter floor, Qk and combination rule behind 1.35 mT are not given. **To resolve:** state them.

## 4. Minor and cosmetic points

- B-02: the explanation of the lower heater power of the Cu sample is backwards. Copper's 10–25 times higher conductivity would raise the power needed for a given temperature rise, not lower it, so the data show that the P1 assembly conducts less well than the Nb one for a reason not identified (barrier, interfaces, joint, support cylinder). The measured field limits stand (p. 7 itself names assembly conductance); the explanation and the mention of substrate conductivity in Sec. VI need correcting.
- A-05: the middle-flange explanation of the low Q0 of modes 2 and 4 is not quantified.
- B-03: the millikelvin agreement of the two thermometers is asserted without data.
- C-04: FIG 12 shows about 11 nΩ, not 15 nΩ, at 1.8 K.
- D-03: [32] reports neither cavity ML-02 nor the two gap values; TE1NS001 has no source.
- D-04, D-07: the P1 gaps and Table III uncertainties are more precise than the data support.
- D-05: "reasonable" agreement names no test.
- D-06: fitting each frequency separately cannot test the f² law; P1 at 400 MHz sits about a factor 2 above the other modes.
- E-03: plotted low-field bars are mostly 13–22%, not above 30% (the JN1 806 MHz ones are about 42%).
- F-01: the first-in-North-America claim cannot be checked here.
- A-02 (note): the authors' SRF2023 paper gives 8.5 MHz and c1 = 1422 m⁻² for the same dimensions [C-001]; the change should be explained.
- FIG 9's legend shows 3.5 K where the text says 3 K.
- FIG 17b's labelled Qe values do not obviously match the curves at the marked angles (8e8 against about 5e8 at 15°).

## 6. References

[24] supports the design work and the CERN value but gives 8.5 MHz for the JLab separation. [32] supports the RDT-5 cavity and bipolar electropolishing only. [33] (preprint) supports the Nb gap values; [34] (abstract) the Nb3Sn gap ratio; [37] (preprint) the decay-time formula; [19] and [21] (preprints) their use as QPR background, though the bias reported in [21] is not discussed. [36], the source of the 7% power uncertainty, could not be read. [25], an unpublished talk, was not opened; its value agrees with [24].

## 7. Methods

The calorimetric method and the Qk calibration algebra are sound and well laid out. The gaps are a noise floor computed rather than measured, a partial uncertainty budget, no reference or repeat measurement, undocumented gap fits, no measured mode spectrum, and data available only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A repeat measurement of P1 and a reference surface (I-3).
2. RF-off heater and temperature noise records, and FIG 20 recomputed (I-1).
3. A full budget with the rule behind each plotted bar (I-2).
4. Fitted points, R0 and ranges, with sourced single-cell data (I-4).
5. Power-meter floor and Qk values (I-6); a restated temperature range (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: simulated 10.6 MHz mode separation | established (as a simulation) |
| A-04: four usable modes | established |
| C-01: commissioning validated the response | established in part |
| C-02: 60 mT on Nb at 400 MHz, 4 K | established |
| C-07: 1.8 K to near Tc | established in part |
| D-09: gaps consistent with literature and cavities | established in part |
| E-01: u(Bpk) 8.3% | established in part |
| E-02: u(Rs) below 18% for r < 0.9 | established in part |
| E-06: Bpk resolution 1.35 mT | not established |
| E-07: Rs resolution below 1 nΩ | established in part |
| F-02: calibrated platform with quantified uncertainty | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CERN version-II mode separation | 1 | Supported | none | High |
| A-02 | Simulated mode separation of 10.6 MHz | 1 | Supported | none | Medium |
| A-03 | Design requirements met | 1 | Supported | none | High |
| A-04 | Four usable quadrupole modes | 2 | Supported | none | High |
| A-05 | Low Q0 of modes 2 and 4 from the middle flange | 1 | Partially Supported | Minor | Medium |
| B-01 | Heater-budget limit on Bpk | 1 | Supported | none | High |
| B-02 | Why the Cu-based sample needs less heater power | 1 | Contradicted | Minor | High |
| B-03 | Agreement of Cernox A and B | 1 | Unsupported | Minor | High |
| B-04 | Coupler adjustment lowers u(Qk) | 1 | Supported | none | High |
| B-05 | Loaded Q0 does not enter Rs | 1 | Supported | none | High |
| C-01 | Commissioning validated the system response | 2 | Partially Supported | Major | High |
| C-02 | 60 mT reached | 1 | Supported | none | High |
| C-03 | Heater budget, not quench, limited Bpk | 1 | Supported | none | Medium |
| C-04 | Lowest Rs about 15 nΩ at 1.8 K | 1 | Contradicted | Minor | High |
| C-05 | Rs rises fast between 4.0 and 5.5 K | 1 | Supported | none | High |
| C-06 | Lower Bpk,max of P1 from a smaller heater budget | 1 | Supported | none | Medium |
| C-07 | Operation from 1.8 K to near Tc | 2 | Partially Supported | Major | Medium |
| D-01 | Arrhenius linearity | 1 | Supported | none | Medium |
| D-02 | JN1 gap values | 2 | Supported | none | Medium |
| D-03 | Single-cell gap values | 2 | Partially Supported | Minor | High |
| D-04 | P1 gap values and mean | 2 | Partially Supported | Minor | Medium |
| D-05 | Nb3Sn QPR–single-cell difference "reasonable" | 1 | Unsupported | Minor | Medium |
| D-06 | Consistency of gaps supports the f² law | 2 | Unsupported | Minor | High |
| D-07 | Gap uncertainties in Table III | 2 | Unsupported | Minor | High |
| D-08 | Gap fits validate the measured Rs | 2 | Partially Supported | Major | High |
| D-09 | Gaps consistent with literature and single-cell results | 2 | Partially Supported | Major | Medium |
| E-01 | u(Bpk) = 8.3% | 2 | Partially Supported | Major | High |
| E-02 | u(Rs) below 18% for r < 0.9 | 2 | Partially Supported | Major | High |
| E-03 | Low-field error bars above 30% | 1 | Contradicted | Minor | Medium |
| E-04 | Meter resolution does not limit detectability | 1 | Supported | none | Medium |
| E-05 | Cu-based sample gives better power resolution | 1 | Supported | none | High |
| E-06 | Bpk resolution of 1.35 mT | 2 | Cannot Evaluate | Major | High |
| E-07 | Rs resolution below 1 nΩ | 2 | Partially Supported | Major | Medium |
| F-01 | First North American quadrupole resonator | 2 | Cannot Evaluate | Minor | Low |
| F-02 | Calibrated platform with quantified uncertainty | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bira et al., SRF2023 [24] | full_text | confirmed |
| C-002 | Ge et al., LINAC2024 [32] | full_text | confirmed |
| C-003 | Zarea et al. [33], preprint | full_text | confirmed |
| C-004 | Moore et al. [34] | abstract | confirmed |
| C-005 | Holzbauer et al. [37], preprint | full_text | confirmed |
| C-006 | Keckert et al., IPAC2018 | full_text | confirmed |
| C-007 | Keckert et al. [21], preprint | full_text | confirmed |
| C-008 | Junginger et al. [19], preprint | full_text | confirmed |
| C-009 | Aune et al. [30], preprint | full_text | confirmed |
| C-010 | Powers [36] | none | unverified |

## Appendix C: Limits of this review

- Values from figures were read from the embedded raster images, typically to about 5%. The refits use those readings and are tests of sensitivity, not replacements for the authors' fits.
- FIG 17b was not re-checked in verification, and the F-01 literature search was not repeated.
- PDC1 was inferred from FIG 9 and the current step, not measured.
- Not opened: [36] (unpublished talk), [25] (unpublished), [28], [29], [31], [35], [38] and the background references. Some publisher and laboratory hosts are blocked by this session's network settings.
- Preprints were read for [19], [21], [30], [33], [37]; no finding rests on a number that might differ between versions except the context drawn from [21].
- No raw data, supplementary material or CST model was available.
