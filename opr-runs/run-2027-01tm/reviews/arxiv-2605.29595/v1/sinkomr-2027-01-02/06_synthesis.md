# Review of "Revealing quantum metric multipoles in magnetic topological insulator MnBi2Te4"

| | |
|---|---|
| Paper | arXiv:2605.29595v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not supplied with the preprint and was not available to this review.

## 1. Summary

The paper reports harmonic voltages up to 7ω in MnBi2Te4 devices and attributes them to nonlinear Drude conductivity and quantum metric multipoles. The odd-over-even pattern at zero field and sharp features at the spin-flop field are shown. The identification of a microscopic origin is not. The main reason: in the paper's own Fig. 1c the "3ω, 5ω and 7ω" voltages grow roughly as the current to the power 1.9, 2.2 and 2.3, not 3, 5 and 7, and the scaling fit used to separate the two mechanisms rests on a 3 % range of conductivity and gives two large terms that nearly cancel.

**In plain language.** When an alternating current goes through this crystal, the voltage also contains faster "overtones", and the paper shows this convincingly up to the seventh. It says these overtones reveal subtle quantum geometry of the electrons. The overtones do not grow with current the way that explanation requires, and the fit offered to support it cannot decide the question.

## 2. What the paper establishes

- Current-dependent voltages at 3ω, 5ω and 7ω in Device 1, well above the noise (B-01).
- At zero field the odd harmonics exceed the even ones by one to three orders of magnitude (B-02); the even ones stay at noise level from 2 to 40 K (D-04). Recording the even channels as internal nulls is a sound design.
- A resistive kink at T_N = 23.8 K (D-01) and harmonic features at the spin-flop field near ±3 T (E-02), with measurements out to 15 T.
- The Drude-term parity argument (F-01), and standard device fabrication (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: No microscopic origin is identified (D-06, G-01, D-07, G-02, E-06)

- **The fit.** From the vector coordinates of Fig. 2c: slope 1.66 ± 0.07, intercept -979 ± 42 (ordinate in 1e3 V^-2, σ² in 1e3 S²/cm²). At σ² = 613 the two terms are +1.02e6 and -0.98e6 V^-2, so "contribute almost equally" means they are opposite in sign and cancel to 4 %. The data span 3 % in σ², the ordinate changes by a factor 2.1 within it, the intercept is extrapolated over about 32 times that span, and the residuals are curved. Any line this steep yields two nearly equal, opposite terms. A negative intercept is physically possible, but reading it as the quantum-metric part assumes that both coefficients stay constant with temperature, which is not tested.
- **The theory.** The k.p maps show only parity, which any inversion-symmetric odd nonlinearity has. No magnitude is compared with experiment, and the paper states that no quantum-metric formula exists beyond third order. Borrowing the third-order argument of Li et al. [C-001] for the field-induced shifts does not test it here.
- **The premise.** The signals do not follow I^n (I-2).
- **Unshown support.** Results on other devices are in a supplement that was not available.

The title's "revealing quantum metric multipoles" goes beyond the evidence. Resolution: I-2 first; then vary σ over a wide range and compare measured and calculated magnitudes.

### 3.2 Major

#### I-2: The harmonics are not shown to be third-, fifth- and seventh-order responses (B-03)

A perturbative n-th order response gives V_nω ∝ I^n at low drive. Power-law fits to the Fig. 1c markers give exponents 1.85 ± 0.05, 2.17 ± 0.11 and 2.30 ± 0.19 (statistical only), and the authors' own guide curves have slopes 1.84, 2.16 and 2.74. For example I^7, anchored at the last point, predicts 0.016 µV for 7ω at 1.00 µA against 0.10 µV plotted. At 2 µA (Fig. 2) the 3ω value is 3.4 µV, where I^3 from Fig. 1c would give 13.5 µV. The sister-compound study reports I^3, I^5, I^7 [C-006]. Possible causes include a non-perturbative regime or a contact nonlinearity; the data shown do not decide. Resolution: log-log sweeps with both lock-in quadratures.

#### I-3: Exclusion of artefacts cannot be checked (C-05, C-07)

Contacts, frequency, phase, mixing and heating are dealt with by assertion, with data in Supplementary Note 1. No contact data are shown. In Device 2 the symmetry-forbidden 2ω signal has field structure comparable with 5ω and 7ω, so non-ideal contributions exist at that level.

#### I-4: Even-odd behaviour in field is overstated (E-01, E-05, E-08)

Fig. 3d shows the 2ω AFM-FM difference (about 2.2e-6 V) above the 5ω (6.7e-7 V) and 7ω (1.3e-7 V) ones, contrary to the statement that odd differences are "orders of magnitude larger". The conclusion that all odd orders dominate all even ones holds at zero field only.

#### I-5: Link to the magnetic phases is only partly shown (D-03, E-03, E-07)

The ±6.3 T features are assigned to the canted-to-ferromagnetic transition, but the paper's Fig. 3c (another device) puts it near 7.5 T, and bulk crystals saturate near 7.8 T [C-004]. In temperature, 3ω has no visible feature at T_N and grows mainly below 15 K; no magnetisation is measured.

## 4. Minor and cosmetic points

- B-04 (claim holds as hedged): an earlier report of third- to seventh-order Hall responses in Mn(Bi1-xSbx)2Te4, online before this preprint, should be cited [C-006].
- C-01: the thermoelectric argument does not address resistance modulation by heating; ref. 40 is a monolayer calculation at 300-700 K [C-005]. Channel heating looks small by rough estimate.
- C-02, C-03, C-04, C-06: data are only in the supplement.
- D-02: "increases sharply below T_N" applies only well below T_N.
- D-05: longitudinal Berry-curvature current vanishes because it is perpendicular to the field, not because of C3.
- E-04: V_xy similarity is clear only at ±3 T.
- F-02, F-03: calculated values are missing; maps above third order are not derived conductivities.
- Figures do not say whether X, Y or magnitude is plotted; thickness per device is not given; Device 4 has no main-text data.

## 6. References

Ref. 18 supports the third-order scaling law and the Drude insensitivity at third order; ref. 4 covers third order; ref. 39 supports the thermopower statement. Ref. 40 (abstract only) does not support the use made of it. No frequency test was found in the preprint of ref. 31. Most background references were not opened.

## 7. Methods

Measuring all harmonics up to seventh, with even ones as nulls, and field sweeps well beyond the transitions are strengths. Gaps: no current-exponent analysis; artefact tests not shown; a scaling fit without lever arm or errors; phase boundaries from a different device; offset traces; parity-only theory; data on request and no supplement with the preprint.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical issue.

1. V_nω against I on log-log axes, n = 3, 5, 7, X and Y, several frequencies and probe pairs, plus a dummy-resistor run.
2. Scaling over a wide range of σ in the cubic regime, with intercept uncertainty.
3. Calculated σ^(3) (and, once derived, higher orders) compared in size with the data.
4. Phase boundaries from Device 2 itself; unshifted, field-symmetrised traces.
5. The supplementary notes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: odd dominate, even suppressed (zero field) | established |
| B-03: higher-order transport to seventh order | established in part |
| D-06: Drude and quantum metric contribute almost equally | not established |
| E-07: strong correlation with magnetic phases | established in part |
| E-08: all odd orders dominate all even | established in part |
| G-01: quantum metric multipoles and Drude terms identified | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | fabrication | 1 | Supported | none | Medium |
| B-01 | 3ω, 5ω, 7ω voltages | 2 | Supported | none | High |
| B-02 | even-odd at zero field | 2 | Supported | none | High |
| B-03 | transport to seventh order | 3 | Partially Supported | Major | High |
| B-04 | earlier work limited to 2nd, 3rd | 2 | Supported | none | High |
| C-01 | not thermoelectric | 1 | Partially Supported | Minor | Medium |
| C-02 | minor heating | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | current trend | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | not capacitive | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | no contact or geometry effect | 2 | Cannot Evaluate | Major | Medium |
| C-06 | mixing and phase | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | spurious effects ruled out | 2 | Cannot Evaluate | Major | Medium |
| D-01 | kink at T_N | 1 | Supported | none | High |
| D-02 | rise below T_N | 1 | Partially Supported | Minor | High |
| D-03 | correlation with magnetisation | 2 | Unsupported | Major | Medium |
| D-04 | even vanish at all T | 1 | Supported | none | High |
| D-05 | C3 forbids Berry terms | 1 | Partially Supported | Minor | High |
| D-06 | equal contributions | 3 | Unsupported | Critical | High |
| D-07 | other devices agree | 2 | Cannot Evaluate | Major | Medium |
| E-01 | even suppressed in field | 2 | Partially Supported | Major | High |
| E-02 | ±3 T features | 1 | Supported | none | High |
| E-03 | ±6 T is cAFM-FM | 1 | Unsupported | Major | Medium |
| E-04 | V_xy similar | 1 | Partially Supported | Minor | Medium |
| E-05 | odd differences much larger | 2 | Contradicted | Major | High |
| E-06 | shifts from quantum metric | 3 | Unsupported | Major | Medium |
| E-07 | correlation with phases | 2 | Partially Supported | Major | High |
| E-08 | all odd dominate even | 2 | Partially Supported | Major | High |
| F-01 | Drude parity | 1 | Supported | none | High |
| F-02 | calculated fall-off | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | quantum-metric parity | 2 | Partially Supported | Minor | Medium |
| G-01 | origin identified | 3 | Unsupported | Critical | High |
| G-02 | tool for multipoles | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Nat. Commun. 15, 7779 | full_text | confirmed |
| C-002 | Liu et al., PRB 105, 045118 | full_text | confirmed |
| C-004 | Yan et al., PRM 3, 064202 | full_text | confirmed |
| C-005 | Chai et al., JACerS 107, 7331 | abstract | confirmed |
| C-006 | Li et al., Nat. Commun. 17, 6652 | full_text | confirmed |
| C-007 | Kang et al., Nat. Mater. 18, 324 | full_text | confirmed |
| C-008 | Bac et al., npj Quantum Mater. 7, 46 (dropped in verification) | abstract | removed |

The core checklist benchmarks were not opened in this run and no finding rests on them. C-005 was read as an abstract only; C-002, C-004 and C-007 as preprints.

## Appendix C: Limits of this review

The Supplementary Figures and Notes 1-4 that the paper refers to were not supplied (not in the 14-page PDF, no ancillary files on arXiv), and the supplement of ref. 18 was not obtained. Numbers read from figures come from the PDF vector data (Figs. 1c, 2c) or by eye from 350 dpi renders (Figs. 2a,b, 3). The current exponents assume the plotted points are the raw harmonic voltages. Refs. 4, 31 and 39 were read as preprints. No raw data were available.
