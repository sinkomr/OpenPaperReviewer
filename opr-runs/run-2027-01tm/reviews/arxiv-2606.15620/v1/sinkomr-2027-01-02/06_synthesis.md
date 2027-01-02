# Review of "Dimensional Crossover of Mass Anisotropy in Ta-doped WTe2"

| | |
|---|---|
| Paper | arXiv:2606.15620v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on WTe2 crystals with nominal 0, 5 and 10 % Ta and concludes that Ta raises the mass anisotropy, improves crystal quality, weakens compensation and raises mobility, with anisotropy scaling breaking down at 10 %. The magnetoresistance values themselves are consistently reported. The main conclusions are not established. The single most important reason: at 5 K the measured angle-dependent curves (Figs. 5a, 7a, 9a) cannot collapse under the paper's Eq. (4) for any value of gamma, in any of the three compositions, although Figs. 6a and 8a show a collapse. At 30 K the pristine and x = 0.05 curves at 0 to 60 degrees can collapse, with smaller anisotropies than part of what is printed. Separately, Table I's residual resistivities disagree with Fig. 2 by factors of 10 to 48, and the quoted mobilities are about ten times what the measured magnetoresistance implies.

**In plain language.** The authors measured how the electrical resistance of a layered metal changes in a magnetic field as some tungsten is replaced by tantalum. The large resistance changes they report are plainly shown. The explanations built on them do not follow from the data as printed, because some figures and numbers contradict each other. These need to be checked against the original measurements.

## 2. What the paper establishes

- The three crystals measured show MR of about 22,000, 16,000 and 58,000 % at 5 K and 5 T, without saturation (C-01, C-02).
- The field exponent of the MR falls slightly from x = 0 to 0.1; refitting the plotted curves gives the same order (C-03).
- In-plane MR is too large to come from a strictly two-dimensional system with small misalignment (D-01).
- At 30 K the pristine and x = 0.05 raw curves at 0, 30 and 60 degrees are consistent with single-gamma scaling (gamma about 2.5 to 2.7), and the x = 0.1 curves are not (narrower forms of D-05, D-08, D-11).
- The x = 0.1 crystal has a larger angular MR anisotropy than the pristine one, and, within a two-band description, a higher mobility (narrower forms of D-07, C-07).
- Pristine WTe2 shows a negative, curved Hall resistivity at 5 K (E-01), and multiband behaviour in that crystal (part of E-04).
- The (006) reflection moves to higher angle with nominal Ta content (part of A-03).
- The two-band expressions, Eqs. (3) and (5), agree with their standard forms.

## 3. Main problems

### 3.1 Critical

#### I-1: The scaling collapse is inconsistent with the raw angle data, and so is much of what is drawn from it (D-05, D-06, D-07, D-08, D-09, D-13, A-05, F-03)

Eq. (4) gives eps(theta) >= cos(theta) whatever gamma is, so a collapse needs MR(theta, 5 T) to be at least MR(0, 5 cos(theta) T). At 5 K the 0 degree curves reach about 0.77 of their 5 T value at 4.33 T. The 30 degree curves at 5 T reach only 0.46 (x = 0), 0.58 (x = 0.05) and 0.33 (x = 0.1). Fig. 6a's 5 K inset instead shows a ratio of about 0.82 and Fig. 8a about 0.74, so the collapse plots do not show the data of Figs. 5a and 7a.

![Traced 5 K curves rescaled with the scaling law](figures/scaling_test.png)

*What to look at: under the paper's scaling all colours should lie on one curve. Redrawn from Figs. 5a, 7a and 9a of P. Das et al., arXiv:2606.15620v1; curves traced from the embedded images and field axis multiplied by eps(theta).*

Further, gamma(30 K) falls from 4.901 to 4.592 between x = 0 and 0.05, against the claimed monotonic rise; no gamma is printed for x = 0.1; and Fig. 8b's points imply gamma near 2.25 at 50 K for x = 0.05, not 4.081. At 30 K a fit to the plotted 30 and 60 degree curves gives about 2.5 for x = 0, not 4.901. The monotonic-rise, thermal-stabilisation, structural-origin and independent-tuning conclusions (D-07, D-09, A-05, F-03; Critical) do not stand. The collapse claims and gamma values (D-05, D-06, D-08; Major) and the multi-pocket reading (D-13; Major) survive only in narrower form, mainly at 30 K. The scaling method itself is established for WTe2 [C-001]. Resolution: release R(H, theta), state the angle calibration, and refit.

#### I-2: The crystal-quality argument conflicts with the paper's own resistivity numbers (B-02, B-03, B-04)

rho(300 K) read from Fig. 2 is 0.52, 2.24 and 4.27 mOhm cm. Divided by RRR = 145, 176, 362 this gives residual resistivities of 3.6, 12.7 and 11.8 uOhm cm, not the 0.358, 0.619 and 0.244 of Table I. On these figures the RRR rise comes from an eight-fold rise in room-temperature resistivity, and the pristine crystal has the lowest residual resistivity. Prior polycrystal work found Ta to lower RRR [C-002]. Resolution: raw R(T) and dimensions, on several crystals per composition.

### 3.2 Major

#### I-3: Compensation and mobility are not measured (C-04, C-07)

The exponent n does not measure compensation alone: in the paper's own Eq. (3) it depends on the imbalance times mu B, and with the paper's numbers the implied imbalance is non-monotonic (0.007, 0.013, 0.009 for x = 0, 0.05, 0.1; an equal-mobility estimate). What survives is that both doped crystals may be less compensated than the pristine one, and that in a two-band reading the x = 0.1 crystal's larger MR implies a mobility about 1.6 times higher. The quoted mobility has no stated method and no Hall data exist for doped crystals. Resolution: joint two-band fits of rho_xx and rho_xy for each composition.

#### I-4: Quoted mobilities are about ten times too large and the quadratic-gain arithmetic does not match the data (C-05, C-08, C-09)

The compensated two-band relation gives (MR)^0.5/B = 3.0, 2.5 and 4.8 x 10^4 cm^2/Vs, against quoted 31, 29 and 65 x 10^4; the best flux-grown crystal in the cited literature has 1.67 x 10^5 [C-006]. The MR ratio between x = 0.1 and 0 is 2.6, not 4. The explanation of the x = 0.05 drop uses the same inputs.

#### I-5: Table II and the text about it disagree with the figures (D-02, D-03, D-10)

Figs. 7b and 9c give 90 degree MR of about 4 % at both places where Table II prints 34 % (x = 0.05, 30 K) and 1.6 % (x = 0.1, 50 K). The monotonic order then fails at 30 K and is unresolved at 50 K, and the x = 0.05 anisotropy ratio is not constant on either version.

#### I-6: The x = 0.1 contrast holds only above 5 K, and its size relies on an unreported gamma (D-11, D-12)

x = 0.1 does not collapse at any temperature. At 5 K neither do x = 0 and 0.05 (I-1); at 30 K they can, so the contrast holds there and not at 5 K. The 3.15-fold excess over an ellipsoid relies on a gamma of about 9.9 that is never reported.

#### I-7: Composition, refinement and Hall evidence are incomplete (A-01, A-04, E-04, F-04)

Ta content is nominal. No refinement or doped lattice parameters are shown, and the quoted pristine c = 14.054 A would put (006) at 38.40 degrees, where x = 0.1 sits in Fig. 1b, not x = 0 (38.17). Hall data exist only for x = 0, so they cannot speak to the doped crystals. The scaling probe has not been benchmarked here.

## 4. Minor and cosmetic points

- A-02: phase purity rests on overlaid patterns without indices or residuals.
- A-03, A-06: no zero-shift standard; the radius argument is not shown.
- B-01: metallicity does not identify the crystal structure.
- B-05: no fits for the temperature laws.
- C-06, C-10: the cited work gives no mobility; the MR is not a record [C-006].
- D-04: Table II shows x = 0.1, not 0.05, is suppressed fastest.
- D-14: the 5 K gamma of 6.687 exceeds the published 1.9 to 5 [C-001] and 2 to 3 anisotropy [C-004].
- D-16: current is along b in Fig. 3 and along a in Sec. III.D.
- E-02: 30 and 50 K Hall curves are visibly curved.
- E-03: a high-field slope does not give n_e in a nearly compensated system.
- E-05: both cited works report compensation, not electron domination [C-004, C-005].
- F-01: the prior study went to 3 % Ta, not 1 % [C-002].
- F-02: Ref. [27] does not contain the scaling relation [C-008].
- The Fig. 4 legend reads "At 5 K" although it plots three temperatures.

## 6. References

Supporting their use: [31], [28], [43], [45], [8]. Supporting in part: [33] (not the mobility comparison), [32] (doping range wrong), [42] (bismuth; abstract only). Not supporting: [27]. Contradicting one use: [16] and [26] for an "electron-dominated" band structure. References [46]-[49] and most background references were not opened.

## 7. Methods

Sound: standard four-probe transport, clean-looking MR sweeps, exponents that reproduce. Gaps: no measured composition, no refinement report, inconsistent resistivity numbers, no fit procedure for gamma or mobility, geometry stated two ways, Hall on one composition, no uncertainties, replicates or data statement.

## 8. What would settle the open questions

1. Release R(H, theta) and replot Figs. 6, 8, 10 from it, with residuals and angle calibration. (smallest set, with 2 and 3)
2. Release R(T) with crystal dimensions and reconcile Fig. 2, Table I and Table II. (smallest set)
3. Hall and two-band fits for x = 0.05 and 0.1. (smallest set)
4. EDS/WDS on the measured crystals and several crystals per x.
5. Refinement tables with an internal standard.
6. Quantum oscillations or DFT to test anisotropy independently.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Rietveld confirmation | established in part |
| A-05: Structural origin of anisotropy | not established |
| B-03: Improved crystal quality | not established |
| C-01: MR values | established |
| C-04: Compensation degrades | established in part |
| C-07: MR rise from mobility | established in part |
| D-05: Pristine scaling collapse | established in part |
| D-07: Monotonic gamma | contradicted |
| D-08: Scaling holds for x = 0 and 0.05 | established in part |
| D-09: Thermal stabilisation of gamma | contradicted |
| D-11: Breakdown at x = 0.1 | established in part |
| D-13: Multi-pocket interpretation | established in part |
| E-04: Hall evidence for multiband transport | established in part |
| F-03: Independent tuning | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition of the crystals | 1 | Partially Supported | Major | High |
| A-02 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-03 | Peak shift | 1 | Partially Supported | Minor | Medium |
| A-04 | Rietveld confirmation | 2 | Partially Supported | Major | High |
| A-05 | Structural origin of anisotropy | 2 | Unsupported | Critical | High |
| A-06 | Ionic-radius mechanism | 2 | Unsupported | Minor | Medium |
| B-01 | Metallicity and structure | 1 | Partially Supported | Minor | High |
| B-02 | Residual resistivities | 2 | Contradicted | Major | High |
| B-03 | Improved crystal quality | 2 | Unsupported | Critical | High |
| B-04 | Least scattering at x = 0.1 | 2 | Contradicted | Major | High |
| B-05 | Temperature laws | 1 | Unsupported | Minor | Medium |
| C-01 | MR values | 1 | Supported | none | Medium |
| C-02 | Non-saturation | 1 | Supported | none | High |
| C-03 | Power-law exponents | 2 | Supported | none | Medium |
| C-04 | Compensation degrades | 2 | Partially Supported | Major | Medium |
| C-05 | Effective mobilities | 2 | Contradicted | Major | High |
| C-06 | Comparison with literature mobility | 2 | Unsupported | Minor | High |
| C-07 | MR rise from mobility | 2 | Partially Supported | Major | Medium |
| C-08 | Quadratic gain | 2 | Contradicted | Major | High |
| C-09 | Explanation of the x = 0.05 drop | 2 | Unsupported | Major | High |
| C-10 | Record MR | 2 | Contradicted | Minor | High |
| D-01 | Not purely 2D | 1 | Supported | none | Medium |
| D-02 | In-plane MR order | 2 | Contradicted | Major | High |
| D-03 | In-plane MR reflects gamma | 2 | Unsupported | Major | High |
| D-04 | Thermal suppression | 2 | Contradicted | Minor | High |
| D-05 | Pristine scaling collapse | 2 | Partially Supported | Major | Medium |
| D-06 | Pristine gamma values | 2 | Contradicted | Major | High |
| D-07 | Monotonic gamma | 2 | Contradicted | Critical | High |
| D-08 | Scaling holds for x = 0 and 0.05 | 2 | Partially Supported | Major | Medium |
| D-09 | Thermal stabilisation of gamma | 2 | Contradicted | Critical | High |
| D-10 | Anisotropy ratio constancy | 2 | Contradicted | Major | High |
| D-11 | Breakdown at x = 0.1 | 2 | Partially Supported | Major | High |
| D-12 | Excess anisotropy over ellipsoid | 2 | Unsupported | Major | High |
| D-13 | Multi-pocket interpretation | 2 | Partially Supported | Major | Medium |
| D-14 | Agreement with quantum oscillations | 1 | Partially Supported | Minor | Medium |
| D-15 | Comparison with graphite and YBCO | 1 | Supported | none | Medium |
| D-16 | Measurement geometry | 1 | Contradicted | Minor | High |
| E-01 | Negative Hall sign | 1 | Supported | none | Medium |
| E-02 | Linearity at 30 and 50 K | 1 | Partially Supported | Minor | Medium |
| E-03 | Electron density | 2 | Unsupported | Minor | High |
| E-04 | Hall evidence for multiband transport | 1 | Partially Supported | Major | High |
| E-05 | Electron-dominated band structure | 1 | Contradicted | Minor | High |
| F-01 | Range of prior doping | 1 | Partially Supported | Minor | High |
| F-02 | Source of the scaling relation | 1 | Partially Supported | Minor | Medium |
| F-03 | Independent tuning | 3 | Unsupported | Critical | High |
| F-04 | Reliability of the probe | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. R. Thoutam et al., Temperature-dependent three-dimensional anisotropy of the magnetoresistance in WTe2, Phys. Rev. Lett. 115, 046602 (2015) | full_text | confirmed |
| C-002 | S. Flynn, M. Ali and R. J. Cava, The effect of dopants on the magnetoresistance of WTe2, arXiv (2015) | full_text | confirmed |
| C-003 | S. Barua et al., Quantum oscillation study of the large magnetoresistance in Mo substituted WTe2 single crystals, Phys. Rev. B 110, 155113 (2024) | full_text | confirmed |
| C-004 | Z. Zhu et al., Quantum oscillations, thermoelectric coefficients, and the Fermi surface of semimetallic WTe2, Phys. Rev. Lett. 114, 176601 (2015) | full_text | confirmed |
| C-005 | I. Pletikosic et al., Electronic structure basis for the extraordinary magnetoresistance in WTe2, Phys. Rev. Lett. 113, 216601 (2014) | full_text | confirmed |
| C-006 | M. N. Ali et al., Correlation of crystal quality and extreme magnetoresistance of WTe2, EPL 110, 67002 (2015) | full_text | confirmed |
| C-007 | Y. Luo et al., Hall effect in the extremely large magnetoresistance semimetal WTe2, Appl. Phys. Lett. 107, 182411 (2015) | full_text | confirmed |
| C-008 | J. Zhou et al., Large-area and high-quality 2D transition metal telluride, Adv. Mater. 29, 1603471 (2017) | full_text | confirmed |
| C-009 | H. D. Drew and U. Strom, Electron relaxation rates in bismuth at microwave and far-infrared frequencies, Phys. Rev. Lett. 25, 1755 (1970) | abstract | confirmed |
| C-010 | K. Noto and T. Tsuzuku, A simple two-band theory of galvanomagnetic effects in graphite in relation to the magnetic field azimuth, Jpn. J. Appl. Phys. 14, 46 (1975) | abstract | confirmed |
| C-011 | M. N. Ali et al., Large, non-saturating magnetoresistance in WTe2, Nature 514, 205 (2014) | full_text | confirmed |
| C-012 | L. B. McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | metadata | unverified |
| C-013 | G. Blatter, V. B. Geshkenbein and A. I. Larkin, From isotropic to anisotropic superconductors: a scaling approach, Phys. Rev. Lett. 68, 875 (1992) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material or data are available; curve values were traced from images embedded at 220 dpi (ratios good to about 0.01, coarser for the smallest 90 degree curves). The gamma values fitted in Phase 7 use four fields per curve and are indicative only.
- Most sources were read as arXiv versions, not the published ones.
- C-012 and C-013 (method benchmarks) were not opened; [46]-[49] and [38] were not opened.
- The imbalance estimate in I-3 assumes equal mobilities and treats a fitted exponent as local.
