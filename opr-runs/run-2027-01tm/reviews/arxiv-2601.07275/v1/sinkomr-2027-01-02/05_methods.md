# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport processing

**What the paper does.** Six-terminal ρxx and ρyx; Fig. 2c shows symmetric MR, Fig. 2d "original data"; no processing is described.

**What standard practice requires.** Symmetrizing ρxx and antisymmetrizing ρyx over both field polarities, pairing hysteretic branches (Onsager reciprocity; unverified judgement).

**Assessment.** Gap. The raw ρxx carries a term linear in B (about 0.10 µΩ·cm/T), 17 % of ρyx, which the text reads as domain-wall asymmetry. The 30 K MR of Fig. 2c (5.9 % at 14 T) equals the mean of the two polarities of Fig. 2d, so Fig. 2c appears symmetrized, which is sound, but this is not stated.

**Claims affected.** D-03; D-04.

**What would close it.** State the procedure; show ρxx symmetrized.

## Topic 2: Consistency of absolute values

**What the paper does.** Reports ρ in Figs. 2a, 4d, 5 and M, χ in Figs. 3a, 3c, 5.

**What standard practice requires.** The same quantity at the same T and B agrees between panels, or the difference is explained.

**Assessment.** Gap in three places. (1) ρxx at −5 T is 41.4-41.75 µΩ·cm at 24 K and 45.2-46 at 28 K in Fig. 5, while Figs. 2a, 2d and 4d give about 39.5-40 at 24 K and 41.6-42.1 at 28 K, an offset of roughly 2 and 3.5 µΩ·cm. Step heights and loop widths agree. (2) χ of Fig. 3a exceeds M/H of the Fig. 3c inset by 0.010 emu/(mol·Oe) at 100-300 K. (3) Fig. 3c tick labels are misrounded. M(B) of Figs. 3c and 5c agree once this is allowed for.

**Claims affected.** B-04, D-06. The Fig. 5 offset changes no claim verdict.

**What would close it.** Say which crystal and run each panel comes from; replot Fig. 3c.

## Topic 3: Heat capacity and transition temperatures

**What the paper does.** Cp in arbitrary units at 11 fields; TN read from Cp, ρ and χ; no criterion.

**What standard practice requires.** A stated criterion and curves on a scale where the claimed features can be seen (unverified judgement).

**Assessment.** Sound for the high-field boundaries, where three probes agree within about 0.5 K. Gap at zero field: Cp peaks at 31.2 K, the shoulder is near 29 K, and Fig. 6 gives the lower point as 30.3 K (Cp) or 31.0 K (ρ).

**Claims affected.** B-01, B-03.

**What would close it.** Cp/T with absolute units and an expanded zero-field panel.

## Topic 4: Magnetometry

**What the paper does.** 0.1 T ZFC/FC χ, M(T) to 14 T, M(B) to ±14 T, dM/dB.

**What standard practice requires.** A Curie-Weiss model stated with χ0 and θ, as in Laha et al. [C-001].

**Assessment.** The high-field data and the weak M kinks at B1/B2 are shown well. Gap: fit parameters are missing and the quoted moment does not follow from Eq. (1). The sharp dM/dB peak at B = 0 has the same appearance at 32 K as below TN, so it is not shown to belong to the ordered state; a small ferromagnetic impurity component is an untested alternative.

**Claims affected.** B-04, D-06, D-07, D-08.

**What would close it.** Fit parameters; dM/dB at 40 K or higher.

## Topic 5: Field-sweep hysteresis and phase diagram

**What the paper does.** Builds Fig. 6 from MR steps, dM/dB peaks and temperature sweeps.

**What standard practice requires.** Transition criteria, sweep rate, field history and repeat loops (Honda et al. show relaxation checks [C-005]).

**Assessment.** The up and down sweeps and two field polarities are shown, and B∥ab serves as a comparison; that is sound. Gap: none of the other items is given, and B3, B4 are single points.

**Claims affected.** C-04, E-01, E-02, E-04.

**What would close it.** A temperature series of loops around 30 K at two sweep rates.

## Topic 6: Samples and availability

**What the paper does.** XRD, EDS, photo; no crystal count, sizes or masses; no data or code statement.

**What standard practice requires.** Identification of which crystal gave which data, and accessible data.

**Assessment.** Identity and composition are adequately shown for the purpose. Gap: Topic 2 cannot be resolved without knowing the crystals, and no data are deposited.

**Claims affected.** A-01, A-02.

**What would close it.** A sample list and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 4 |
| P-3 | Comparison with effect absent | complies | claim D-12 (B∥ab) |
| P-4 | Ordinary alternatives tested | departs | D-14, E-04 |
| P-5 | Processing and criteria described | departs | Topics 1, 5 |
| P-6 | Independent probes for headlines | not enough detail to tell | B-01, C-02, C-04 |
| P-7 | Values agree between panels | departs | Topic 2 |
| P-8 | Axis labels correct | departs | D-06 |
| P-9 | Number of crystals and repeats | departs | Topic 6 |
| P-10 | Symmetrization of ρxx, ρyx | not enough detail to tell | Topic 1 |
| P-11 | Sweep rate and stability | departs | Topic 5 |
| P-12 | Curie-Weiss model stated | departs | B-04 |
| P-13 | M(T) agrees with M(B) | departs | Topic 2 |
| P-14 | Transitions visible in Cp | departs | B-03 |
| P-15 | Space group discrimination | not enough detail to tell | A-02 |

## Effect on verdicts

No verdict changed.
