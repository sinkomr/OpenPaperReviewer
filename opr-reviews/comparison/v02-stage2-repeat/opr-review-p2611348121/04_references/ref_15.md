# Reference [15]: Ye, Ellaboudy, Albrecht, Vudatha, Jacobson, Nichol, Phys. Rev. B 110, 235305 (2024)

**Why it is on the reading list.** High priority in Phase 1: source of all six experimental inputs, the device description, and the basis of the lever arms.

## 1. Record

Record check: matches (doi:10.1103/physrevb.110.235305; preprint arXiv:2401.14541v2, 12 Dec 2024, which includes the supplementary pages).
Notices on the source: none found.

## 2. Access

Level reached: full text (preprint v2 with its supplementary pages). Read at: https://arxiv.org/abs/2401.14541 (PDF https://arxiv.org/pdf/2401.14541).

## 3. What the source reports

- System, material or population: a quadruple-dot Si/SiGe device ("Device 1") with two RF charge sensors, undoped heterostructure, 8 nm natural-Si well "approximately 50 nm beneath the surface", 15 nm ALD Al2O3; the supplement says "four (three) layers of overlapping aluminum gates" on Device 1 (Device 2), with a thermally formed oxide between layers.
- Method: time-domain sensor traces, Allan variance, factorial hidden Markov modelling; detailed-balance fits of ln(Γ10/Γ01) versus gate voltages with a TLF temperature model T_TLF^4 = T_MC^4 + κ V_DAQ (β = 3), 167 data points, 12 parameters, 95% bounds from the χ² change at df = 12 (supplement, "TLF bias energy").
- Conditions or regime: sensor on the flank of a Coulomb peak; sensor-dot conductance heats the TLF; the fitted heating lever arms κ differ between datasets by a factor of about 20 in Table I (0.0041, 0.011, 0.08 K⁴/V) and by more than four orders of magnitude in the rate fit (5 × 10⁻⁵ to 1.1 K⁴/V).
- Main results: Table I of the supplement gives λP −5.6 [−6.0, −5.0], λS −0.03 [−0.46, 0.72], λSS 0.005 [−0.047, 0.053], λT1 0.24 [−0.36, 1.09], λT2 1.33 [1.15, 1.60] µeV/mV and tc 1.30 [0.00, 2.90] µeV. The rate model of the main text instead fixes (λP, λS, λSS, λT1, λT2) = (−5.4, 1.2, 0, −0.8, 1.5) µeV/mV, said to be "consistent with" the separate fits (1.2 lies outside the S bounds and −0.8 outside the T1 bounds of Table I). The effective P gate-referred TLF "dipole" is "approximately 200 µV", and the apparent amplitude varies with sensor slope, temperature and sampling (aliasing).
- Limitations its authors state: "it is possible that other sources of heating present even for vanishing SET current, e.g. a higher-temperature nearby two-dimensional electron gas (2DEG), may contribute to an effective TLF temperature elevated above the mixing chamber temperature"; the goodness of fit of the full rate model is "relatively poor".

Supporting quotation: "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV." (Supplement, "TLF dipole")

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "simulated the exact device used in recent experimental characterization" (p.2) | the device geometry | B-01 |
| "1 electron under P3, 0 electrons under P4" (p.2) | the tuning | B-02 |
| detuning lever arms with 95% bounds (p.3) | the five values | B-04 |
| "αp was experimentally determined to be 0.053 eV/V" (p.3) | the sensor lever arm | B-05 |
| detailed balance, Teff, "a linear fit of ϵ versus gate voltage" (p.3) | how λ was obtained | C-01 |
| "experimentally measured value of 200 µV[15]" (p.7) | the sensor shift | C-02, F-01 |

## 5. Alignment

- Same system, material or population? Yes: same device, same TLF, same gates P, T1, T2, S, SS2.
- Same regime? Yes, with caveats: the lever arms are conditional on the TLF temperature model; the sensor shift is "approximately 200 µV" and its apparent value varies between sweeps.
- Same quantity? The five lever arms match Table I exactly. The value 0.053 eV/V is not printed in the text of [15] that I read (the lever-arm method is: a Coulomb-peak fit at 500 mK assuming Te = T_MC). The electron count 18 for the sensor dot is not in [15]. The dot occupations in [15] are "0 (1) electron in dot 3 (4)" against the paper's "1 electron under P3, 0 electrons under P4"; the numbering of dots and gates may differ.
- Experiment or theory, and does the paper treat it as the right one? Experiment; used as the data source. The paper describes the extraction as "a linear fit of ϵ versus gate voltage offset", whereas [15] fits all lever arms jointly with heating parameters.
- Does the source report the opposite, or a null result? No. [15] itself argues the TLF is a "bistable charge dipole in close proximity to the P gate electrode", which agrees with the localization near P.

## 6. Citation verdict

Supports in part: the values, device and TLF identity are as cited; the extraction is simplified in the paper and its model-dependence (Teff) is not carried over.

## 7. Consequence

B-04 Supported. B-01, B-02, B-05, C-01, C-02 rest on points above (Minor or Major as set in the Phase 3 files). No claim verdict was changed by this file alone.

Citation id in the citations table: C-001
