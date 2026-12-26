# Review of "Quantum Oscillations of Sr2RuO4 under c-Axis Uniaxial Stress"

| | |
|---|---|
| Paper | arXiv:2607.00679v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports de Haas-van Alphen oscillations in Sr2RuO4 under compression along c to -1.83 GPa, with magnetostriction oscillations at zero stress and DFT. The central observation holds: the alpha and gamma frequencies rise and beta falls, so about 0.02 electrons move onto the gamma sheet. The quantitative conclusions built on it are weaker than stated. The most important problem is the statement that interactions do not strengthen: no ratios are given, and at matched strain the plotted numbers allow, and centre on, about a 10% rise for gamma. The beta mass change is not resolved, the magnetostriction test is of ratios, and the -3.7 GPa critical stress depends on the extrapolation chosen. Agreement with DFT is qualitative, as the body says and the abstract does not.

**In plain language.** Squeezing this crystal changes the shape of its electrons' Fermi surface, and the measurement of that change is convincing. Claims about how strongly the electrons interact, how well computer calculations match, and where a predicted transition happens are less firm than written.

## 2. What the paper establishes

- Signs and low-stress slopes of the frequency shifts (B-02, B-05), with zero-stress values close to earlier work (B-03).
- Charge transfer to the gamma sheet, unlike in-plane stress (E-02), and increasing beta warping (E-03).
- Harmonics behave as required in the magnetostriction comparison (C-03).
- The Sommerfeld arithmetic (D-06), the double superconducting transition from unstrained ends (A-02), and usable oscillations in a correlated metal under large stress (F-02).

Raw traces are shown, the thermometry offset is disclosed, and the stress procedure is written out.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Constant interaction strength is not shown (D-04, D-05)

Table III gives band masses at 0 and -1% strain; -1 GPa is -0.46%. Linear interpolation gives band-mass rises of 2.2, 1.7 and 4.8% (alpha, beta, gamma) against measured 6.7, 3.3 and 15.4%. The gamma ratio goes from 3.95 to 4.35, about 10±8% using the quoted errors, and about 14% with both fits cut at 0.24 K. A constant value is not excluded, but neither is it shown, and band structure is not shown to be the main cause. Tabulated ratios at matched strain would settle it.

#### I-2: Beta mass enhancement is not resolved (D-01)

The reported 6.0 to 6.2 is about one combined error, and refits of the plotted points change sign with the window (6.39 to 6.16 above 0.2 K). The gamma increase, about 15-25%, survives every matched window that can be formed; alpha rises about 5%.

#### I-3: High-stress peak assignments are weak (B-01)

alpha and beta2 are clear throughout. beta1 is a very small bump at several stresses, gamma peaks above about -1.3 GPa have rivals of similar height, and some gamma2 markers sit on no clear peak. No selection rule, noise floor or frequency error is given.

#### I-4: Magnetostriction tests only ratios (C-02)

Both sets are normalized to alpha, as the paper says, so the other ratios agree within errors (gamma loosely: 2.1±0.5 against 3.2±0.7) but no absolute slope is checked.

#### I-5: Critical stress depends on the extrapolation (E-04)

A quadratic fit to the gamma data reaches 2.7% at -3.6 GPa; a linear fit at about -4.5 GPa. No uncertainty is given. Ref. [16], read as arXiv v2, estimates that -3.2 GPa is about half way; the paper calls 3.2 GPa already close and does not discuss this.

## 4. Minor and cosmetic points

- Stress axis carries no calibration uncertainty; Ref. [16] quotes 6% (A-01).
- Amplitude loss is assigned to inhomogeneity without a damping analysis (A-03).
- The 2alpha+beta peak does not follow 2alpha1+beta2 closely at high stress (B-04).
- The quoted beta Luttinger count matches the pair mean, not the listed beta2 (B-06).
- Eq. 5 lacks the squared-frequency ratio required by Eq. 4 (C-01).
- The abstract's "good agreement" with DFT should read qualitative, as the body does: alpha slopes are -62 and -70 against -40 T/GPa and beta2 22 against 86; beta1 and gamma are within about 30% (E-01).
- The high-temperature fit does not recover the literature alpha and beta masses (D-02); equal heating at both stresses is assumed (D-03).
- The Hc2 comparison: in Ref. [16] (arXiv v2) Hc2 is flat to +3% at -1 GPa; Hc2/Tc^2 rises about 10%, against 23% implied (D-07).
- The screening mechanism for Tc is a suggestion without an estimate (E-05).
- Ref. [37] is the PBE GGA paper, not Perdew-Wang LDA (E-06).
- The films comparison is loose (E-07).
- dHvA under uniaxial tension was reported in 1967, so the novelty sentence needs the qualifier "piezoelectrically applied" (F-01).
- "Several GPa" goes beyond the 1.83 GPa shown (F-03).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. [11] supports its use. Ref. [16] supports the stress scale and warping, not the Hc2 rise as worded, and contains an estimate of the transition that the paper does not discuss. Ref. [25] supports its use in part. Ref. [37] does not support its use. Refs. [22-24] were read only as abstracts. The uncited 1967 work by Shoenberg and Watts contradicts the novelty sentence as worded.

## 7. Methods

Stress calibration lacks an uncertainty. Spectra are convincing at low stress. Mass fits are sensitive to the temperature window. Magnetostriction is a ratio test. The DFT set-up is well described; its mass comparison is not at matched strain. No data statement; one crystal.

## 8. What would settle the open questions

1. Band masses at -0.46% strain and a table of m*/m_band with errors (I-1).
2. Mass measurements at both stresses with a sample thermometer and matched points (I-1, I-2).
3. Spectra for several windows with noise floor and selection rule (I-3).
4. An absolute magnetostriction slope (I-4).
5. A critical-stress range including fit form, discussed against Ref. [16] (I-5).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: all sheets followed to -1.8 GPa | established in part |
| B-02: alpha and gamma grow, beta shrinks | established |
| C-02: magnetostriction agrees with dHvA | established in part |
| D-01: masses on all sheets enhanced | established in part |
| D-04: interaction strength unchanged | established in part |
| E-02: charge transfer mechanism | established |
| E-04: critical stress -3.7 GPa | established in part |
| F-02: promising new route | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stress scale | 1 | Partially Supported | Minor | High |
| A-02 | Double transition | 1 | Supported |  | High |
| A-03 | Amplitude loss | 2 | Partially Supported | Minor | Medium |
| B-01 | All sheets followed | 2 | Partially Supported | Major | Medium |
| B-02 | Signs of area change | 2 | Supported |  | High |
| B-03 | Zero-stress frequencies | 1 | Supported |  | Medium |
| B-04 | 2a+b combination | 1 | Partially Supported | Minor | Medium |
| B-05 | Low-stress slopes | 2 | Supported |  | High |
| B-06 | Luttinger count | 1 | Partially Supported | Minor | High |
| C-01 | Ratio formula | 1 | Contradicted | Minor | High |
| C-02 | Magnetostriction agreement | 2 | Partially Supported | Major | Medium |
| C-03 | Harmonic check | 1 | Supported |  | High |
| D-01 | Mass enhancement on all sheets | 2 | Partially Supported | Major | High |
| D-02 | High-T consistency check | 1 | Contradicted | Minor | Medium |
| D-03 | Heating cancels | 2 | Partially Supported | Minor | Medium |
| D-04 | Interaction strength unchanged | 2 | Partially Supported | Major | High |
| D-05 | Cause of the mass increase | 2 | Unsupported | Major | High |
| D-06 | Sommerfeld coefficient | 1 | Supported |  | High |
| D-07 | Hc2 comparison | 2 | Contradicted | Minor | Medium |
| E-01 | Agreement with band structure | 2 | Partially Supported | Minor | High |
| E-02 | Charge transfer mechanism | 2 | Supported |  | High |
| E-03 | Beta warping | 1 | Supported |  | Medium |
| E-04 | Critical stress | 2 | Partially Supported | Major | High |
| E-05 | Screening and Tc | 2 | Unsupported | Minor | High |
| E-06 | Functional citation | 1 | Contradicted | Minor | High |
| E-07 | Films comparison | 1 | Partially Supported | Minor | Medium |
| F-01 | No prior dHvA under stress | 2 | Contradicted | Minor | Medium |
| F-02 | New route | 1 | Supported |  | High |
| F-03 | Several GPa | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jerzembeck et al. 2022 (Ref. 16) | full_text | confirmed |
| C-002 | Sunko et al. 2019 (Ref. 11) | full_text | confirmed |
| C-003 | Burganov et al. 2016 (Ref. 25) | full_text | confirmed |
| C-004 | Shoenberg and Watts 1967 | abstract | confirmed |
| C-005 | Fang et al. 2021 | full_text | confirmed |
| C-006 | Perdew, Burke, Ernzerhof 1996 (Ref. 37) | abstract | confirmed |
| C-007 | Perdew and Wang 1992 | abstract | confirmed |
| C-008 | Mackenzie et al. 1996 (Ref. 22) | abstract | confirmed |
| C-009 | Bergemann et al. 2003 (Ref. 23) | abstract | confirmed |
| C-010 | Forsythe et al. 2002 (Ref. 24) | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [16] was read as arXiv:2111.06228v2; the published version did not load. D-07 and part of E-04 rest on it.
- Refs. [11] and [25] were read as preprints; [22-24] and the 1967 paper as abstracts only; Refs. [17], [33], [35] and the method references were not read for content.
- No raw data: refits use coordinates from the vector figures, not the measurements.
- The interpolation of DFT masses is linear between two strains.
- The search for earlier dHvA work under stress was not exhaustive.
