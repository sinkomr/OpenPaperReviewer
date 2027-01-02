# Phase 5: Methods deep-dive

## Topic 1: Polarization-resolved photocurrent and its decomposition

**What the paper does.** QWP scans fitted with Eq. (1) at 21 angles of incidence and two planes (Figs. 2-4); HWP scans with a two-term form (Figs. 6, 7).

**What standard practice requires.** The Fourier form of a second-order response behind a waveplate, the symmetry allowed terms for the geometry, and residuals [C-005, C-001, C-006].

**Assessment.** Sound: dense angular sampling, smooth traces, two planes of incidence, both signs of theta, and QWP fits that follow the data. Gaps: a cos2a term not allowed by the optics (B-06); L2 and D transverse to the plane of incidence (D-04); a HWP axis that is really the polarization azimuth and a formula without its constant (D-07); sign of theta reversed between figures (C-02); HWP coefficients exchanged (D-08).

**Claims affected.** B-06, C-02, D-04, D-07, D-08.

**What would close it.** Publish raw scans, define every angle and sign, report residuals and all fit parameters.

## Topic 2: Films

**What the paper does.** PLD growth conditions only (p. 2).

**What standard practice requires.** Unverified judgement: phase, orientation, thickness and resistivity of the measured films.

**Assessment.** Gap. No characterization at all, thickness "nominal", substrate named two ways, device geometry not given.

**Claims affected.** B-01, B-02, C-04, C-08, C-09, C-10, D-04.

**What would close it.** XRD, composition, profilometry or XRR, resistivity and a device micrograph.

## Topic 3: Thermal and other backgrounds

**What the paper does.** Places the beam at the device centre (p. 2).

**What standard practice requires.** Position scan and polarization-resolved absorption [C-005].

**Assessment.** Gap. The polarization-independent current at theta = 0 (about 1.2 nA cm^2/W) exceeds the largest C of the same angle series (0.57), the constant term changes sign between phi = 0 and 90 in the QWP data, and differs between QWP and HWP runs of the same geometry. The chopper and lock-in (227 Hz) do not reject a thermal signal.

**Claims affected.** B-03, B-04, D-04, D-08, E-01.

**What would close it.** Position maps, absorptivity against waveplate angle, repeat runs.

## Topic 4: Normalization, power and units

**What the paper does.** Quotes Jy in nA cm^2/W, called a photocurrent density normalized by intensity; power series 5-40 mW (Fig. 5).

**What standard practice requires.** A stated definition of intensity and of current density; current linear in power [C-005].

**Assessment.** Gap. A current density (A/m) divided by intensity (W/m^2) is not in nA cm^2/W; that unit is current over intensity. Current/intensity rising with power is inconsistent with a linear response unless the label is wrong, which the Fig. 5 caption suggests (B-09). All axes carry ticks in multiples of 0.143, which is unusual and unexplained.

**Claims affected.** B-09, D-06, and the scale of every quantity.

Size check (calculation, rough). If 0.57 nA cm^2/W multiplies the intensity of 40 mW in a 100 um spot, I = 0.040 W / (pi (0.005 cm)^2) = 5.1e2 W/cm^2, the current is about 2.9e2 nA. A simple momentum-transfer (Drude) estimate, I = e tau F / (m L) with F = P_abs sin(theta)/c, gives for P_abs = 20 mW, tau = 10 fs, m = the electron mass, L = 1 mm (all assumed): F = 0.020 x 0.77 / 3.0e8 = 5.1e-11 N and I = 0.09 nA. This is not a bound: interband injection and shift currents can exceed it, and I scales as tau/(m L). The 2.9e2 nA figure applies only if the axis really is a ratio; if it is current (the likelier reading, B-09), the signal is about 0.6 nA, within an order of magnitude of the estimate. The paper gives none of the inputs needed to tell.

**What would close it.** Raw current in nA against measured power, absorbed fraction, device dimensions.

## Topic 5: Angle-of-incidence analysis

**What the paper does.** Fits C to two sines, L1 to one, L2 to sin(theta)(A - B cos^2 theta), D to a constant (Fig. 3).

**What standard practice requires.** Optical fields inside the film and reported parameters [C-001, C-006].

**Assessment.** Gap. Parameters are not printed; optics is ignored; a one-parameter Fresnel-type curve fits C nearly as well as the two-mechanism form for a low assumed index (C-03). The printed D disagrees with its own panel (D-06). The trends themselves are smooth and odd in theta, which is sound evidence of oblique-incidence currents.

**Claims affected.** C-03, C-07, D-02, D-06.

**What would close it.** A transfer-matrix calculation with measured optical constants, then a fit with parameters and uncertainties.

## Topic 6: Thickness series, statistics and replication

**What the paper does.** Three thicknesses, one value each (Fig. 5c); no statement of the number of devices or repeats.

**What standard practice requires.** Independent devices and uncertainties.

**Assessment.** Gap.

**Claims affected.** C-08, C-09, C-10.

**What would close it.** Several devices per thickness, with thickness measured.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement.

**What standard practice requires.** Deposited data for the main results (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the raw scans and fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 7 |
| P-2 | Uncertainties and normalization | departs | Topic 4; B-09, D-06 |
| P-3 | Control with effect absent | departs | normal incidence only; E-01 |
| P-4 | Alternatives tested by measurement | departs | Topic 3; C-03, C-04, D-09 |
| P-5 | Processing steps described | departs | Topics 1, 4 |
| P-6 | Evidence matches tier-3 claims | departs | E-01, E-02, C-09 |
| P-7 | Consistency across figures | departs | C-02, B-02, B-08, D-06 |
| P-8 | Devices and replication | not enough detail to tell | Topic 6 |
| P-9 | Symmetry-allowed channels | departs | D-04, D-05 |
| P-10 | Photothermoelectric separation | departs | B-03 |
| P-11 | Allowed waveplate harmonics | departs | B-06, D-07 |
| P-12 | Power linearity | departs | B-09 |
| P-13 | Film characterization | departs | Topic 2; B-01 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed B-09 and D-07 (see 07_verification.md).
