# Methods deep-dive

## Topic 1: Open-aperture fitting and Table 2

**What the paper does.** Eq. (11), a first-order expansion, fitted by Levenberg-Marquardt (Secs. 3.6.1-3.6.2).

**What standard practice requires.** An expression valid for the observed depth of the dips, with the radial Gaussian average; for a CW two-photon-like absorber T = ln(1+q0)/q0 (derivation), with q0 = βI0Leff/(1+z²/z0²) [C-001 gives the pulsed counterpart].

**Assessment.** Gap. Table 2 put into Eq. (11) gives peaks or negative transmittance where the figure shows dips. Eq. (11) omits the radial average, uses L rather than Leff and counts linear absorption inconsistently between Eqs. (4) and (9). Is varies over four orders of magnitude across the series and within samples B and D.

**Claims affected.** D-04, D-06, D-08, D-10, D-11

**What would close it.** Raw z-T files, the fitting function as coded, and a refit.

## Topic 2: CW excitation and mechanism controls

**What the paper does.** CW 650 nm, open aperture only, four intensities, dispersions at about 70 % transmittance. Fig. 12a gives a ZnO null.

**What standard practice requires.** Separation of thermal lensing and scattering from absorption, for example time-resolved (chopped) and collection-aperture measurements [C-002][C-003].

**Assessment.** Sound in part: matched linear transmittance and a flat ZnO scan are real strengths. Gap: no scattering, thermal or carbon-only control; detector collection not described; dip depth and width behave unlike a fixed absorber, and Fig. 16 does not agree with Fig. 13 at equal intensity.

**Claims affected.** D-05, E-02, E-03

**What would close it.** Chopped-beam time traces, closed-aperture scans, scattered-light detector, rGO-only and Nd-salt controls, pulsed scans.

## Topic 3: Replication and uncertainty

**What the paper does.** One preparation per composition; uncertainties on β and Is from fits.

**What standard practice requires.** Repeated scans and preparations.

**Assessment.** Gap. Fit errors (for example Ith = 4.44 ± 0.02) are far smaller than the disagreement with the plotted curve.

**Claims affected.** D-10, F-01, F-02, F-05

**What would close it.** Independent batches of A, B and ZnO-rGO.

## Topic 4: Structural and compositional characterization

**What the paper does.** XRD, TEM/SEM/EDX, XPS, FTIR, Raman.

**What standard practice requires.** Measured composition, indexed reflections, uncertainties.

**Assessment.** Sound: the techniques are complementary and SEM and XRD show clear sample differences. Gap: Nd content never measured; unexplained reflections; (100)/(002) mix-up; Raman assignments inconsistent; SEM databars disagree with stated settings.

**Claims affected.** A-01, B-01, B-02, B-08, B-09, B-13, B-14, B-15

**What would close it.** ICP-OES, Rietveld refinement, corrected tables.

## Topic 5: Linear optics

**What the paper does.** UV-Vis of dispersions; Tauc plots in an unsupplied supplement.

**What standard practice requires.** Shown extrapolations; scattering handled.

**Assessment.** Gap: plots absent; B-D spectra featureless.

**Claims affected.** C-01, E-05

**What would close it.** Supply plots; diffuse reflectance.

## Topic 6: DFT

**What the paper does.** PBE, DFT-D2; U = 8 eV appears only in the results.

**What standard practice requires.** Stated supercell, concentration, spin, 4f and U treatment [C-004].

**Assessment.** Gap: panels of Fig. 14 conflict; no Nd 4f states; no optical or excited-state calculation.

**Claims affected.** E-04, E-05, E-07

**What would close it.** One consistent set of spin-polarized GGA+U results.

## Topic 7: Availability

**What the paper does.** Data on request; supplement referred to but absent.

**What standard practice requires.** Supplementary files posted with the preprint.

**Assessment.** Gap.

**Claims affected.** C-01, D-04

**What would close it.** Post raw data and supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7; C-01 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 4 |
| P-3 | Controls and nulls | departs | Topic 2; D-01 |
| P-4 | Fits reproduce the data | departs | Topic 1; D-04 |
| P-5 | Evidence proportional to claims | departs | E-02, E-07, F-04 |
| P-6 | Internal agreement | departs | B-04, D-06, D-07 |
| P-7 | Replicates reported | departs | Topic 3 |
| P-8 | Open-aperture model valid | departs | Topic 1 |
| P-9 | Thermal effects separated | departs | Topic 2; E-02 |
| P-10 | All reflections explained | departs | B-01, B-02 |
| P-11 | DFT treatment stated, consistent | departs | Topic 6; E-04 |

## Effect on verdicts

No verdict changed.
