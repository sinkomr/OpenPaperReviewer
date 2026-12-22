# Methods

## Topic 1: Samples

**What the paper does.** Bi-flux growth with 15-fold Bi; EDS 31.3:35:33.7; Laue orientation (Sec. II A, Fig. S1).

**What standard practice requires.** Composition with uncertainty and impurity limits, lattice parameter, and which crystal gave which data (P-8, P-11).

**Assessment.** Gap: no Bi limit, no lattice parameter, number of crystals not stated.

**Claims affected.** A-01, A-03, B-02.

**What would close it.** Powder diffraction, WDS, and a sample table.

## Topic 2: Magnetometry and specific heat

**What the paper does.** chi(T), M(B), C(T,B) (Fig. 1).

**What standard practice requires.** Fit results that reproduce the plotted line, with uncertainties (P-2, P-3).

**Assessment.** Sound for the ordering temperature (two probes agree, A-02; field suppression, A-08). Gap: the plotted Curie-Weiss line does not give the quoted moment (A-03).

**Claims affected.** A-03, A-04, A-05, A-06.

**What would close it.** Tabulated data and fit.

## Topic 3: Magnetotransport

**What the paper does.** Four-probe AC, MR symmetrized and Hall antisymmetrized (Sec. II A).

**What standard practice requires.** Contact geometry, dimensions, consistency between rho(T,B) and rho(B,T) (P-3, P-12).

**Assessment.** Sound: symmetrization is stated, and raw angular curves are shown. Gap: Figs. 2a and 2b disagree at 50-100 K; contact geometry for I || B not given.

**Claims affected.** B-02, B-04, B-05.

**What would close it.** Overlaid data from one crystal; sketch of contacts.

## Topic 4: Transport modelling (Hall, AMR, HLN)

**What the paper does.** sigma_xy-only multiband fits (Sec. S3), two-harmonic AMR fits (Sec. III C), HLN fits (Sec. S2).

**What standard practice requires.** Joint tensor fit, uncertainties, defined phases, model within its dimensionality (P-1, P-4, P-9, P-10) [C-002].

**Assessment.** Gap: fitted carriers miss rho(0) by about 7 times; Figs. S3d,e scales do not follow from Fig. 2; AMR phases not reported; HLN is two-dimensional.

**Claims affected.** C-02, C-03, C-04, D-02, D-03, B-08.

**What would close it.** Joint fit with parameter errors; table of C_n and phi_n.

## Topic 5: Infrared spectroscopy

**What the paper does.** Reflectivity 130-18000 cm^-1, in-situ Au reference, Kramers-Kronig, Drude-Lorentz (Sec. II A).

**What standard practice requires.** Stated extrapolations and fit uncertainties (P-13).

**Assessment.** Sound: in-situ gold reference, Eq. 3 reproduces Fig. 5a. Gap: extrapolations and Lorentzian parameters not given; S6 reads a feature outside the measured range.

**Claims affected.** E-01, E-02, E-07.

**What would close it.** Parameter table.

## Topic 6: Calculations

**What the paper does.** GGA, MBJGGA, GGA+U (Ueff = 8 eV), SOC (Sec. II B).

**What standard practice requires.** Reported lattice parameter, sensitivity checks, computed observables (P-14).

**Assessment.** Sound: two functionals and a strain test are shown, which exposes the sensitivity. Gap: no lattice parameter, no computed transport or optical response.

**Claims affected.** F-01, F-05, F-06, G-01.

**What would close it.** Boltzmann rho(theta) and sigma1(omega) from the bands.

## Topic 7: Availability

**What the paper does.** No data or code statement; supplement is bound into the preprint.

**What standard practice requires.** A statement of where the data are (P-12).

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit of numerical data for Figs. 1-5 and S3-S4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Fits reproduce all data | departs | C-02; Topic 4 |
| P-2 | Uncertainties stated | departs | Topics 2, 4 |
| P-3 | Internal consistency, recomputation | departs | A-03, B-02, D-02 |
| P-4 | Fit procedure and robustness | departs | C-04; Topic 4 |
| P-5 | Anomalous Hall tested | departs | C-01 |
| P-6 | Independent evidence | complies for order; departs for interpretation | A-02, G-02 |
| P-7 | Alternatives measured | departs | B-07, F-05, G-01 |
| P-8 | Sample characterization | departs | A-01; Topic 1 |
| P-9 | Localization model validity | departs | B-08 |
| P-10 | AMR phases and residuals | departs | D-02, D-03 |
| P-11 | Number of crystals | not enough detail to tell | Topic 1 |
| P-12 | Data and geometry available | departs | Topics 3, 7 |
| P-13 | Optics within range | departs in S5 only | E-07; Topic 5 |
| P-14 | DFT checks | complies in part | F-01, F-05; Topic 6 |

## Effect on verdicts

No verdict changed.
