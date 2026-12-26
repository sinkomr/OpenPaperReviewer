# Review of "Microwave Response of the Superconducting Diode Effect in Proximitized Bilayer Graphene Interferometers"

| | |
|---|---|
| Paper | arXiv:2608.01313, v1 |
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

The paper measures how antenna-coupled microwaves change the supercurrent diode efficiency of bilayer-graphene SQUIDs. The measurements hold up in the main: a flux- and gate-tunable diode effect, monotonic enhancement at 1.2 GHz, and a clear sign reversal at 9.2, 9.4 and 10.8 GHz in one device. The weak part is the modelling. The simulations reproduce the adiabatic rise, a dip and a first reversal, but not the measured 9.2 GHz behaviour after that reversal. The fitted current-phase relation as printed does not reproduce the paper's own static data, was obtained with a high-frequency formula outside its range, and is called independently confirmed although the confirming fit was started from it.

**In plain language.** A superconducting diode carries more current without resistance one way than the other. The experiments show that microwaves can strengthen this preference or, at high frequency, flip it, and that part is convincing. The computer model meant to explain it matches only in part, and the model's fitted numbers have problems.

## 2. What the paper establishes

- A diode efficiency of about 20 %, odd and periodic in flux and tunable by gate, with stable rectification (A-01, A-03, A-04). Sweep directions agree (A-02).
- At 1.2 GHz the efficiency grows monotonically to about 80 %, as a quasistatic picture predicts (B-01, B-02, B-03, F-04).
- At 7.0 GHz the efficiency does not reach unity (C-01); half-integer steps show higher harmonics (C-03).
- At 9.2 GHz the sign reverses, confirmed by separate flux sweeps at 10-12 dBm, and the reversed magnitude oscillates at higher power (C-04, C-05). Reversal also appears at 9.4 and 10.8 GHz (C-06), giving a frequency-driven progression in SQUID-1 (C-07).
- The second harmonic is needed for the static diode effect in the model (D-07); two harmonics are a reasonable truncation (D-01).
- The simulated maps resemble the measured ones, and simulations show reversal moving to higher drive with frequency (E-03, E-04).
- Theory and earlier work are cited fairly for reversal and near-unity efficiency (F-02, F-03); the devices are a tunable platform (F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The simulations match the data only in part (E-02)

At 9.2 GHz the measured efficiency reverses near 9.5 dBm and stays reversed to 20 dBm, reaching about -39 % at 13 dBm (Phi+). The simulation at Omega = 0.8 reverses only to about -5 %, returns positive near 12 dBm and reaches +44 % near 14 dBm: the sign is opposite over roughly 12-18 dBm. At 7 GHz the simulated peak is 90-100 % against at most about 35 % measured. I re-ran the paper's RSJ equation and recovered the shapes of Fig. 4d and 4f with zero second-harmonic phases and a 1 µA current normalisation, so these are properties of the model as used. The paper says deviations are most pronounced near the node and names heating and nonequilibrium effects as untested; the mismatch here is wider than the node region.

![Measured and simulated efficiency at the highest simulated frequency](figures/fig3f_vs_fig4f.png)

*Compare the sign of the blue branch between 12 and 18 dBm. From Figs. 3f and 4f of Yan et al., arXiv:2608.01313; panels cropped, resized and placed side by side, with headings added.*

What would resolve it: an overlay of data and simulation on one axis after a refit, with I_c, R_n and f_J stated and varied.

#### I-2: The extracted current-phase relation is not validated (D-02, D-03, D-04)

- **The printed parameters do not reproduce the data (D-03).** With Table 1 as printed, eta runs from -9 % to +32 % over all flux and is +7 % at the zero-flux setting. The data give ±20 % and zero. No flux offset or sign convention changes the range. With the JJ1 second-harmonic phase near zero the range becomes ±20 %, so a typo or a unit (degrees) is a likely explanation; this is a hypothesis.
- **The formula is used outside its range (D-02).** The fit uses the fast-driving Bessel expression, valid for hf much larger than 2eI_cR, on data the paper places at Omega = f/f_J of about 0.8. In direct RSJ integration at that Omega it differs by about 6 to 12 points of eta at the upper edge of the fit window (the edge in model units depends on the unstated offset), and by 17 points, with opposite sign, just above it.
- **The cross-check is not independent (D-04).** The dc fit started from Table 1, and the SI says that fit is degenerate and sensitive to its start. The second-harmonic phases differ (0.509 against 0.017 for JJ1), and the text's -0.064 µA is -0.046 µA in Table 2.

What would resolve it: refit with time-dependent RSJ or show the fast-driving condition from measured I_cR_n; random-start fits to the dc pattern; corrected table with units and uncertainties.

## 4. Minor and cosmetic points

- The rise of reversal power with frequency is not shown (C-08). Generator power is not calibrated between frequencies; 9.2 and 9.4 GHz both reverse about 4 dB below the closure of the zeroth step, so the 5 dB difference is most likely antenna coupling (inference from Figs. 3 and S4). No conclusion in the abstract or Sec. 3 rests on this trend.
- The text attributes a smaller fitted eta(0) to electron heating, but the lowest-power microwave data read 20-22 %, no lower than the dc value (B-04).
- The two flux branches differ at 7.0 GHz (20 against 13-14 % at low power, and very different dips) and at 9.4 GHz; not discussed (C-02).
- SQUID-2 shows no sign reversal; "similar results" holds for the other behaviour (A-05).
- Ratio 0.42 is comparable to the about 0.4 in [16], not clearly larger (D-06).
- Fit robustness within 10 % is asserted without data (D-05); screening by about 300 pH is not quantified (D-08); f_J is assumed (E-01).
- "RSJ captures the dominant mechanism" holds for the adiabatic rise and first reversal (E-05).
- The introduction does not say that its reference [20] already reported power-switched polarity in InSb SQUIDs (F-01).
- Fig. S9a and S9b labels are swapped (D-09).
- Fig. 3 and Fig. S3 efficiencies are coarse where I_sw is small; the bias step and I_sw threshold are not given (C-05).
- Cosmetic, outside the claim list: captions of Figs. S5 and S11 list panels that are not shown; Fig. S6 caption prints "W1" for W2; "29 dBm attenuation" should be dB; reference [15] article number; reference [41] has since been retitled.

## 6. References

[23], [13], [17], [18] and [8] support their use. [41] supports the method but in a faster-drive regime than used here. [20] supports that the area is little explored but also reports the polarity switching the introduction leaves out. [16] does not support "relatively large". No ratio was found in [15]. [28] and [38] could not be read.

## 7. Methods

DC characterisation is sound, with symmetry nulls, both sweep directions and a second device. The microwave work lacks a stated bias step, threshold, uncertainties and a power calibration between frequencies. The CPR extraction and simulation have the gaps in I-1 and I-2. Heating and nonequilibrium are acknowledged as untested. Data are available on request; fitting and simulation code are not mentioned.

## 8. What would settle the open questions

1. (Smallest set for the Major issues) Publish the parameters actually used, with units, and overlay the static pattern and the simulated eta(P) on the data.
2. Refit the CPR with the time-dependent equation and random starts.
3. Scan f_J (with measured I_c and R_n) in the simulations.
4. Calibrate drive per frequency before comparing reversal points.
5. State the bias step and I_sw threshold; add uncertainties; repeat 7 and 9.4 GHz with flux sweeps.
6. Temperature or duty-cycle dependence to test heating; SQUID-2 at its first node.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: flux- and gate-tunable diode effect | established |
| B-02: monotonic enhancement toward unity | established |
| C-04: sign reversal at high frequency | established |
| C-05: oscillations at higher power | established |
| C-07: frequency-driven evolution | established |
| E-02: simulations capture the response | established in part |
| F-05: versatile platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flux- and gate-tunable diode effect | 1 | Supported | none | High |
| A-02 | No hysteresis | 1 | Supported | none | Medium |
| A-03 | Interference origin | 1 | Supported | none | High |
| A-04 | Stable rectification | 1 | Supported | none | High |
| A-05 | SQUID-2 gives similar results | 1 | Partially Supported | Minor | High |
| B-01 | Zero crossing before first node | 1 | Supported | none | Medium |
| B-02 | Adiabatic enhancement | 1 | Supported | none | High |
| B-03 | Quasistatic fit | 1 | Supported | none | Medium |
| B-04 | Low fitted eta(0) attributed to heating | 1 | Contradicted | Minor | High |
| C-01 | No unity efficiency at 7 GHz | 1 | Supported | none | High |
| C-02 | Non-monotonic response at 7 GHz | 2 | Partially Supported | Minor | High |
| C-03 | Half-integer steps and harmonics | 1 | Supported | none | Medium |
| C-04 | Sign reversal at 9.2 GHz | 2 | Supported | none | High |
| C-05 | Oscillations at high power | 2 | Supported | none | Medium |
| C-06 | Reversal at 9.4 and 10.8 GHz | 2 | Supported | none | High |
| C-07 | Frequency-driven evolution | 2 | Supported | none | Medium |
| C-08 | Reversal power rises with frequency | 2 | Unsupported | Minor | High |
| D-01 | Two-harmonic truncation | 1 | Supported | none | Medium |
| D-02 | Fast-driving formula used at Omega about 0.8 | 2 | Unsupported | Major | High |
| D-03 | Table 1 CPR does not reproduce the data | 2 | Contradicted | Major | High |
| D-04 | Independent agreement of two extractions | 2 | Contradicted | Major | High |
| D-05 | Robustness of the fit | 1 | Unsupported | Minor | High |
| D-06 | Large second-harmonic ratio | 2 | Partially Supported | Minor | Medium |
| D-07 | Role of the second harmonic | 2 | Supported | none | High |
| D-08 | Neglect of loop inductance | 2 | Partially Supported | Minor | Medium |
| D-09 | Labels of Fig. S9a,b | 1 | Contradicted | Cosmetic | High |
| E-01 | Assumed characteristic frequency | 2 | Unsupported | Minor | Medium |
| E-02 | RSJ simulations capture the response | 2 | Partially Supported | Major | High |
| E-03 | Simulated maps | 1 | Supported | none | Medium |
| E-04 | Simulated high-frequency trend | 1 | Supported | none | High |
| E-05 | RSJ captures the dominant mechanism | 2 | Partially Supported | Minor | Medium |
| F-01 | State of the field | 1 | Partially Supported | Minor | Medium |
| F-02 | Theory predictions | 1 | Supported | none | High |
| F-03 | Earlier near-unity efficiency | 1 | Supported | none | High |
| F-04 | Quasistatic result | 1 | Supported | none | High |
| F-05 | Platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Seoane Souto, Leijnse, Schrade, Josephson diode effect in supercurrent interferometers, Phys. Rev. Lett. 129, 267702 (2022) | full_text | confirmed |
| C-002 | Seoane Souto, Leijnse, Schrade, Valentini, Katsaros, Danon, Tuning the Josephson diode response with an ac current, Phys. Rev. Res. 6, L022002 (2024) | full_text | confirmed |
| C-004 | Cuozzo, Pan, Shabani, Rossi, Microwave-tunable diode effect in asymmetric SQUIDs with topological Josephson junctions, Phys. Rev. Res. 6, 023011 (2024) | full_text | confirmed |
| C-005 | Wu, Wang, Su, Yan, Pan, Zhao, Zhang, Xu, Tunable superconducting diode effect in higher-harmonic InSb nanosheet interferometers, New J. Phys. 27, 023031 (2025) | full_text | confirmed |
| C-006 | Tjøtta, Shah, Modi, Valentini, Seoane Souto, Katsaros, Danon, Full Shapiro spectroscopy of current-phase relationships, arXiv:2511.14313 (2025) | full_text | confirmed |
| C-007 | Zhang et al., Large second-order Josephson effect in planar superconductor-semiconductor junctions, SciPost Phys. 16, 030 (2024) | full_text | confirmed |
| C-008 | Valentini et al., Parity-conserving Cooper-pair transport and ideal superconducting diode in planar germanium, Nat. Commun. 15, 169 (2024) | full_text | confirmed |
| C-009 | Paolucci, De Simoni, Giazotto, A gate- and flux-controlled supercurrent diode effect, Appl. Phys. Lett. 122, 042601 (2023) | full_text | confirmed |
| C-010 | Su et al., Microwave-assisted unidirectional superconductivity in Al-InAs nanowire-Al junctions under magnetic fields, Phys. Rev. Lett. 133, 087001 (2024) | full_text | confirmed |
| C-011 | Matsuo et al., Shapiro response of superconducting diode effect derived from Andreev molecules, Phys. Rev. B 111, 094512 (2025) | metadata | unverified |
| C-012 | Raes et al., Fractional Shapiro steps in resistively shunted Josephson junctions as a fingerprint of a skewed current-phase relationship, Phys. Rev. B 102, 054507 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and the authors' code were not available. Values were read from figures; reading uncertainties are about 2 points of eta and 0.5-1 dB.
- My RSJ and CPR calculations are independent re-implementations. P0 and the I_c normalisation are not stated in the paper, so the simulation settings were inferred by matching Fig. 4.
- All sources were read as arXiv versions; published versions were not opened. [28] and [38] were not read, so citation verification is partial.
- Supplementary material was part of the PDF and was read. No person has checked this review.
