# Methods deep-dive

## Topic 1: Samples and interface characterization

**What the paper does.** Two stacking orders with TiOx cap or underlayer; SQUID Ms; resistance (p. 4-6). No structural or chemical probe of the interfaces.

**What standard practice requires.** A direct probe (XPS, TEM, reflectivity) when an oxidized layer carries the explanation (unverified judgement).

**Assessment.** Gap. The Ms, AHE and resistance changes are consistent evidence for oxidation; its thickness, and intermixing, are not measured. Ms thickness and uncertainty are not stated.

**Claims affected.** A-02, A-05, D-01, D-03.

**What would close it.** XPS depth profile or cross-sectional TEM of both orders; Ms vs t.

## Topic 2: Harmonic Hall analysis

**What the paper does.** Angle and field dependence at t = 4 nm, one device per order; thermal term separated by the intercept of R vs 1/(Bext + Bk) (p. 6-8).

**What standard practice requires.** Separation of thermoelectric from torque terms by field dependence [C-014], and a current density from measured resistivities.

**Assessment.** Sound for the separation of the field-independent thermal term, and the IrO2-B points are very linear. Gaps: resistivities and current fraction unreported; uncertainties are fit errors; the 0.8 T IrO2-B trace is poorly fitted; no field-like data.

**Claims affected.** B-02, B-03, B-05, B-06.

**What would close it.** Residuals at all fields, resistivities of each layer, repeat devices.

## Topic 3: Controls

**What the paper does.** Compares two stacking orders. No sample without IrO2.

**What standard practice requires.** A source-free or sink-free reference to isolate interface torques and non-pumping damping [C-004]. The authors' earlier work reports a TiOx-cap control for torque [C-003].

**Assessment.** Gap. It is the main limit on both the IrO2-T torque and both Geff values.

**Claims affected.** B-08, B-09, C-07, C-08, C-10, D-01, D-04.

**What would close it.** TiOx/CoFeB/TiOx-type references grown in each order, including the Ar-O2 exposure; Cu spacer; IrO2 thickness series.

## Topic 4: FMR damping and Geff extraction

**What the paper does.** Linewidth vs frequency, α vs 1/t at seven thicknesses, linear fit to Eq. (5) with a single Ms per order (p. 9-10).

**What standard practice requires.** Check of the result against backflow limits and separation of two-magnon scattering and spin memory loss [C-004, C-005]; stated weighting.

**Assessment.** Linewidth fits and α values are sound and reproduce from Fig. 3c. Gap in Geff: drawn error bars are far smaller than the scatter about the lines, so ± 0.4 and ± 0.3 understate the uncertainty; α0 < 0 for IrO2-B; values exceed the backflow limit of the sink; linewidth definition, γ and weighting unstated. Eq. (5) includes γ and reproduces the quoted numbers.

**Claims affected.** C-06, C-07, C-08, C-10.

**What would close it.** See Topic 3, plus a constrained-α0 fit and two-magnon analysis.

Calculation behind the fits (points read from Fig. 4b, about ± 0.0003 in α; Geff = slope × Ms × 2e²/(γħ²), γ = 1.76×10¹¹ s⁻¹T⁻¹):

| Fit | IrO2-B (10¹⁴ Ω⁻¹m⁻²) | IrO2-T |
|---|---|---|
| Weighted by drawn error bars | 32-36 (scaled ± 5) | 2.4 (± 0.7) |
| Unweighted | 27 ± 4 | 1.6 ± 1.2 |
| α0 fixed 0.002 / 0.004 | 26 / 23 | 2.5 / 0.7 |
| Without t = 4 nm, unweighted | 34 | about −0.2 |
| Without t = 4 nm, weighted | 37 | 1.3 |

## Topic 5: Consistency, availability and presentation

**What the paper does.** Data on request (p. 13); no code.

**What standard practice requires.** Deposited data where possible.

**Assessment.** Gap, minor. Text, figures and equations agree where checked (ξDL, K, dead layer, α, Geff). The arXiv title reads "CoFe" where the PDF reads "CoFeB"; the PDF keeps "(< 250 words for APL)" and "(247 words)".

**Claims affected.** none.

**What would close it.** Deposit of the angle scans and FMR spectra; remove drafting notes; correct the listing title.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainty includes dominant terms | departs | B-03, B-05, C-07; Topics 2, 4 |
| P-3 | Reference samples | departs | Topic 3 |
| P-4 | Fits, weighting, linewidth stated | departs | B-02, C-01; Topic 4 |
| P-5 | Evidence in proportion | departs | B-08, C-10, D-01 |
| P-6 | Internal and citation consistency | departs | A-01, B-11, E-02, E-03; Topic 5 |
| P-7 | Sample numbers and scatter | departs | C-06, C-08 |
| P-8 | Thermal and interface terms separated | departs | B-08, B-09; Topic 2 (thermal done, interface not) |
| P-9 | Current density from resistivities | not enough detail to tell | B-03 |
| P-10 | Non-pumping damping separated | departs | C-07, C-09 |
| P-11 | Consistent with backflow limit | departs | C-07, C-08 |

## Effect on verdicts

No verdict changed in Phase 5 (Phase 7 changes are in the verification log).
