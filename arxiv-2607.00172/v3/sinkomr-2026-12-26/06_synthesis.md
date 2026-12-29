# Review of "Superconducting Spiral Inductors for RF Reflectometry: Operation at Elevated Temperatures and Magnetic Fields"

| | |
|---|---|
| Paper | arXiv:2607.00172v3 (listing gives journal reference Phys. Rev. Applied 26, 064013; published version not compared) |
| Notices on the paper | none found on the arXiv listing or the Crossref record; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures six NbTiN spiral inductors (50 to 176 nH) from 2 K and to 750 mT in two configurations: a glued, unbonded notch resonator (f0, Qi) and a bonded two-port (L). The temperature result holds well: a single capacitance set at 2 K turns the measured L(T) into the measured f0(T) to within 2 MHz up to 9.4 K. The field result is weaker: from 450 to 750 mT the reconstruction predicts a shift 1.6 to 1.9 times the measured one. The quasiparticle loss fit sits below the data at low temperature, so its residual-loss value cannot be right. The trend of lower field tolerance with wider tracks stands, but the stated 1/w scaling does not follow from the plotted values, and the misalignment angles are not determined by the fit as described.

**In plain language.** The authors made small flat superconducting coils and checked how they behave when warmed or put in a magnetic field. Warming changes their resonance in the way their separate measurement of the coil predicts. In a magnetic field the prediction and the measurement agree only roughly. Some of the explanations offered for energy loss and design rules go further than the data.

Digitised values in this review come from the vector drawings in the PDF, calibrated on the axis ticks.

## 2. What the paper establishes

- L(T) of D2 follows the BCS kinetic-inductance form (B-01, B-02), with a gap ratio and Tc in line with NbTiN literature and DC transport (B-03, B-04).
- A constant Cself reproduces f0(T) across two different devices (B-05), so the temperature shift is inductive, and kinetic inductance matters even at α below 0.1 (E-05, D-01, D-02).
- The notch resonators are loss-dominated (A-01), TLS loss is plausibly suppressed (A-02), and Qi stays above about 1.5×10^3 over the ranges measured (C-08), with a plateau then a fall in field in all six designs (C-05).
- BQ is lower for wider tracks in both measurement sessions, and this survives changing the 10 % threshold (C-06, D-03).
- Qi still rises at 2 K (C-02). Effective self-capacitances are 31 to 52 fF (E-04).
- Done well: two configurations that fail in different ways, a commercial-part check of the extraction, warm-up above Tc between field sweeps, and a plain statement that hysteresis and alignment were not controlled.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The field-dependent frequency shift is not reconstructed quantitatively (B-08, B-09, B-10, B-11)

With Cself = 44 fF and the digitised L(B) of Fig. 3b, the predicted and measured shifts from zero field are −6.3 and −2.4 MHz at 300 mT, −9.8 and −5.1 at 450 mT, −16.5 and −8.5 at 600 mT, and −30.2 and −18.8 MHz at 750 mT. The plot's absolute curves cross, which makes the agreement look closer. The difference is attributed to misalignment between runs, but no angle is measured and no estimate shows that an angle accounts for this size. Temperature closes; field agrees in sign and order of magnitude. To resolve: measure L(B) and f0(B) at a known common angle.

#### I-2: The loss mechanisms are not shown; the quasiparticle fit does not describe the data (C-01, C-04, C-10)

Eq. 6 requires Qi ≤ Qother. The fit gives Qother = 2.8×10^4, yet the five lowest-temperature points of Fig. 4b reach 3.5×10^4, and Table I gives 3.66×10^4 for D1. The plotted fit is off by −19 to +21 %, with 18 of 29 points off by more than 10 %. The thermal quasiparticle term, with the fitted gap, accounts for a quarter to a third of the rise in loss from 2.2 to 4 K. An effective activation near 14 K, against 25.5 K from the gap, fits all points to 6 %; that is a description, not an identification. Vortex loss in field is a reasonable inference from the onset and width trend, but the perpendicular component is never varied. To resolve: Qi(T) below 2 K and at several powers, and a field-angle sweep.

#### I-3: The field design metric is stated more precisely than the data allow (D-04, E-02)

In one session BQ is 391 mT at 3 µm and 300 mT at 6 µm, a ratio of 1.3 where 1/w gives 2; the paper's own fit curves are a/w + b with b above 200 mT. Eq. G1 has a free prefactor, ξeff, C and two angles, so only the ratio sin θB/sin θA (1.09) is determined; "≃5°" does not follow from the fit. The trends with α and w remain (D-01, D-03). To resolve: widths spanning a factor of four on one chip at a measured angle.

## 4. Minor and cosmetic points

- A-03: the 100 nH check supports about 5 %, not 2 nH.
- A-04: the affine correction's effect on L is missing from the error budget.
- A-05 (cosmetic): Eq. A1 is the current-sheet expression, not the modified Wheeler formula [C-001].
- A-06: Table I's Cself uses calculated L (D2: 45 fF; 43.9 fF with measured L).
- A-07: the data deposit could not be opened (Cannot Evaluate).
- B-06: the Fig. 3a agreement cannot show small device-to-device variation, since Cself absorbs it.
- B-07: the 200 mT kink is about 0.1 nH, without error bars.
- C-03: the fitted Qother = 2.8×10^4 lies below the measured low-temperature Qi (Contradicted); no conclusion quotes it.
- C-07: vortex attribution lacks an angle or hysteresis test.
- C-09: at 750 mT, Qi is comparable with reported loaded Q values [C-007].
- D-05: the ≃5° and 0.5° misalignment angles do not follow from the fit as described; a fixed ξeff, not stated, would be needed.
- D-06: the fit gives C > 0, so C raises BQ, contrary to App. G.
- D-07: BQ depends on mounting.
- E-01: fields reach 750 mT, described as "approaching 1 T".
- E-03: generality is shown on one film.
- Other: Table I gives 2.26 GHz for D2 while the figures show 2.2535 GHz; D2 zero-field f0 differs by 4 MHz between Figs. 3a and 3b; D4–D6 temperature curves are not shown.
- Reference list: ref. 38's linked DOI leads to a different paper (Prober et al.); ref. 7 is dated 2024, its record 2025.

## 6. References

Refs. 3, 8, 26, 37 (arXiv versions) support their use; 25 and 53 do so at abstract level. Ref. 41 was read as an abstract only and could not be judged on the specific sentence. Ref. 43 contains the formula used, under another name. Ref. 37 reports Qint near 10^5 in in-plane field to about 1 T for Nb spirals [C-008]; the paper cites it but gives no comparison.

## 7. Methods

The two measurement configurations are a sound design, and the notch fit is standard. Weak points are the uncontrolled field angle, the unshown effect of the two-port background correction, fits without uncertainties or identifiability checks, and mostly one device per design, with gap equal to width throughout.

## 8. What would settle the open questions

1. (Smallest set for I-1 to I-3) A field-angle sweep with L and f0 measured at the same known angle.
2. (I-2) Qi(T) below 2 K and versus power, with a fixed-gap fit and residuals.
3. (I-3) A wider range of widths on one chip, with gap varied independently.
4. Sensitivity of L to the affine correction; replicate devices; deposit and show D4–D6 data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: constant Cself reproduces f0(T) | established |
| B-08: field shifts mainly inductive | established in part |
| B-09: constant Cself reconstructs both shifts | established in part |
| B-11: inductive and capacitive parts separated | established in part |
| C-10: origin of Q reductions identified | established in part |
| D-01: larger α, larger temperature shift | established |
| D-03: field robustness set by track width | established |
| E-02: practical design metrics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Notch resonators are loss-dominated | 1 | Supported | none | High |
| A-02 | Two-level systems are saturated | 1 | Supported | none | Medium |
| A-03 | Inductance extraction validated | 1 | Partially Supported | Minor | High |
| A-04 | Inductance uncertainty of 2 to 3 nH | 1 | Partially Supported | Minor | Medium |
| A-05 | Formula used for geometric inductance | 1 | Contradicted | Cosmetic | High |
| A-06 | Effective self-capacitance in Table I | 1 | Partially Supported | Minor | High |
| A-07 | Data availability | 1 | Cannot Evaluate | Minor | Low |
| B-01 | L rises with temperature as a superconductor should | 1 | Supported | none | High |
| B-02 | Fitted geometric and sheet kinetic inductance | 2 | Supported | none | Medium |
| B-03 | Gap ratio agrees with NbTiN literature | 1 | Supported | none | Medium |
| B-04 | Tc agrees with DC transport | 1 | Supported | none | High |
| B-05 | Constant Cself reproduces f0(T) | 2 | Supported | none | High |
| B-06 | Device-to-device variation is small | 2 | Unsupported | Minor | High |
| B-07 | Kink near 200 mT | 2 | Unsupported | Minor | Low |
| B-08 | Field shifts are mainly inductive | 2 | Partially Supported | Major | High |
| B-09 | Constant Cself reconstructs both shifts | 2 | Partially Supported | Major | High |
| B-10 | Field mismatch caused by misalignment | 2 | Unsupported | Major | High |
| B-11 | Inductive and capacitive parts separated | 2 | Partially Supported | Major | High |
| C-01 | Qi falls with temperature as quasiparticles grow | 2 | Partially Supported | Major | Medium |
| C-02 | Low-temperature loss limit lies below 2 K | 2 | Supported | none | Medium |
| C-03 | Fitted residual loss Qother | 2 | Contradicted | Minor | High |
| C-04 | Model captures the high-temperature degradation | 2 | Partially Supported | Major | High |
| C-05 | Qi flat then falling in field | 1 | Supported | none | High |
| C-06 | BQ threshold not critical | 2 | Supported | none | Medium |
| C-07 | Field loss is from vortices | 2 | Partially Supported | Minor | Medium |
| C-08 | Q stays above 1000 | 1 | Supported | none | High |
| C-09 | Qi well above readout requirements | 2 | Partially Supported | Minor | Medium |
| C-10 | Origin of quality-factor reductions identified | 2 | Partially Supported | Major | High |
| D-01 | Larger alpha gives larger temperature shift | 2 | Supported | none | Medium |
| D-02 | Sheet kinetic inductance rise to 8 K | 1 | Supported | none | High |
| D-03 | Field robustness is set by track width | 2 | Supported | none | Medium |
| D-04 | BQ scales as inverse width | 2 | Contradicted | Major | High |
| D-05 | Misalignment angles from the fit | 2 | Unsupported | Minor | High |
| D-06 | Sign of the offset C | 1 | Contradicted | Minor | High |
| D-07 | BQ as a figure of merit | 2 | Partially Supported | Minor | Medium |
| E-01 | Range of the study | 1 | Partially Supported | Minor | High |
| E-02 | Design metrics established | 2 | Partially Supported | Major | High |
| E-03 | General benchmarking framework | 2 | Partially Supported | Minor | Medium |
| E-04 | Large inductance with low self-capacitance | 1 | Supported | none | Medium |
| E-05 | Kinetic inductance matters even when small | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mohan et al. 1999 | full_text | confirmed |
| C-002 | Annunziata et al. 2010 | full_text | confirmed |
| C-003 | Hong et al. 2013 | abstract | confirmed |
| C-004 | Lap et al. 2021 | full_text | confirmed |
| C-005 | Roitman et al. 2024 | abstract | confirmed |
| C-006 | Stan et al. 2004 | abstract | confirmed |
| C-007 | Vigneau et al. 2023 | full_text | confirmed |
| C-008 | Medahinne et al. 2025 | full_text | confirmed |
| C-009 | Probst et al. 2015 | full_text | confirmed |
| C-010 | Khalil et al. 2012 | full_text | confirmed |

## Appendix C: Limits of this review

- The data deposit (Pure repository) and the publisher's page were not reachable; the published version was not compared with v3.
- Refs. 3, 8, 26 and 37 were read as arXiv versions; refs. 25, 41, 53 as abstracts; the checklist benchmarks C-009 and C-010 as arXiv versions.
- References on the list not named above were checked by record at most.
- Values from figures are digitised; they carry about one marker size of reading uncertainty.
- The reconstruction and fit checks use the paper's plotted points, not its raw data.
