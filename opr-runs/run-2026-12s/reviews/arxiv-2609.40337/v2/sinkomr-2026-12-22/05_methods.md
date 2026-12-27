# Phase 5: Methods

## Topic 1: THz polarimetry and conductivity extraction

**What the paper does.** TDTP on sample and bare substrate; thin-film formula, Eqs. (4), (5) (p. 6); instrument described in [34].

**What standard practice requires.** A stated sign convention, substrate parameters and a calibration check.

**Assessment.** Sound in outline: phase-resolved complex data, two temperatures, narrow resonances resolved, and a second technique (DC) on the same samples. Gaps: Eq. (5) has the opposite sign to Eq. (4); Fig. 1 and Figs. 2–3 use opposite signs; no substrate index or absolute-scale check is reported.

**Claims affected.** A-05.

**What would close it.** A corrected equation and stated convention; an uncertainty on the absolute scale of σxy.

## Topic 2: the Kramers-Kronig analysis

**What the paper does.** Eq. (1) evaluated over 0.3–2.5 THz (Fig. 3 caption); spectra are displayed to 2.3 THz.

**What standard practice requires.** Stated low- and high-frequency extrapolations and their weight.

**Assessment.** Gap. Two calculations made for this review:

1. Drude-cyclotron model, σxy(ω) = σ0 ωcτ / [(1 − iωτ)² + (ωcτ)²], m* = 0.067 m_e, n = 1.65 × 10¹¹ cm⁻², half-width 1/2πτ = 0.2 THz (lower-mobility sample). DC value against the 0.3–2.5 THz window integral, in e²/h: 2 T: 3.23 and 2.85; 3 T: 2.22 and 2.08; 5 T: 1.35 and 1.21. For the higher-mobility sample (n = 1.4 × 10¹¹, half-width 0.05 THz) the deficits are 0.09 or less. The full integral returns the DC value.
2. Digitized Im σxy of Fig. 1c, f (3 T; colour-selected pixels of both temperatures together; repeated independently in Phase 7 from the embedded figure image), integrated from 0.31 to 2.29 THz: 2.1 (lower mobility; green point 2.2) and 1.8 to 2.1 (higher mobility; green 2.03). A linear continuation to zero below 0.31 THz adds (2/π)|Im σxy(0.31 THz)|: about 0.32 and 0.09.

So in the lower-mobility sample the omitted low range can carry appreciable weight. A smooth continuation, however, moves the 3 T value from about 2.2 to 2.5, away from the DC value of 2.05: truncation is not what keeps a plateau from appearing, and reaching DC needs structure below 0.3 THz that the smooth continuation does not have.

**Claims affected.** C-01, C-02, C-03, E-05, E-06.

**What would close it.** Green points recomputed with stated extrapolations; a fit of the resonance integrated over all frequencies; measurements below 0.3 THz.

## Topic 3: DC transport

**What the paper does.** van der Pauw, lock-in at 13 Hz, symmetrized and antisymmetrized, σxy from Eq. (3); two temperatures (Fig. S1).

**What standard practice requires.** The same.

**Assessment.** Sound: ν = 2 plateaus at the fields expected from the stated densities. The temperature of the Fig. 3 curve is not stated.

**Claims affected.** A-04.

**What would close it.** State the temperature.

## Topic 4: model fitting and derived parameters

**What the paper does.** States that a Drude model describes the data, quotes two half-widths, refers to oscillations of Drude parameters.

**What standard practice requires.** Fits, parameters against field, uncertainties.

**Assessment.** Gap: no fit or parameter is plotted.

**Claims affected.** B-01, B-09, B-08.

**What would close it.** Plot fitted density, mass and width against B.

## Topic 5: numerics

**What the paper does.** Exact diagonalization, 625 flux quanta, 2000 + 2000 impurities, ξ = 0.5 ℓB, V0 = 0.1 ℏωc, 1000 realizations, Kubo formula.

**What standard practice requires.** Also the number of Landau levels, broadening, temperature and convergence; [C-003] states its basis and check.

**Assessment.** Sound in design: the plateau in the full integral is an internal check, and insets agree with Fig. 4b. Gaps: convergence not stated; one disorder; spinless ν = 1 against spin-degenerate ν = 2 in experiment.

**Claims affected.** D-01, D-02, E-03.

**What would close it.** Disorder and size sweeps at parameters estimated for the two samples.

## Topic 6: availability and uncertainties

**What the paper does.** No data or code statement. Error bars in Figs. 2 and 3 without a definition.

**What standard practice requires.** Data for headline figures and a definition of error bars.

**Assessment.** Gap.

**Claims affected.** B-05, B-07.

**What would close it.** Deposit spectra and KK code; define the error bars.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Values agree across paper | departs | A-04, A-05, D-02; 1.5 K and 1.6 K both used |
| P-3 | Equations recompute | departs | A-05; Topic 2 |
| P-4 | Figures show what text says | departs | B-09 |
| P-5 | Null for low-frequency term | departs | E-03, E-05 |
| P-6 | Ordinary alternatives tested | departs | Topic 2, E-02 |
| P-7 | Evidence for exceptional claims | departs | E-01, E-04 |
| P-8 | Independent lines of support | departs | E-05: numerics only |
| P-9 | Conclusions match results | departs | E-01, E-05, E-06 |
| P-10 | Processing described | departs | Topic 2 |
| P-11 | Robust to integration range | not enough detail to tell | C-02 |
| P-12 | Samples and repeats stated | complies | A-03; two samples, no repeats |
| P-13 | Uncertainties defined and carried | departs | Topic 6, B-07 |
| P-14 | Polarimetry calibration described | not enough detail to tell | Topic 1; [34] not read |
| P-15 | Fits shown | departs | B-01, B-09 |
| P-16 | KK extrapolations stated | departs | C-01, C-02 |
| P-17 | Numerical convergence stated | departs | D-01 |
| P-18 | Simulation matches experiment | departs | E-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later re-rated C-02 and E-02 (see 07_verification.md).
