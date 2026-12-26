# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and identity

**What the paper does.** One solid-state batch of nominal KBiFe1.9Mn0.1O5; XRD on calcined powder, electrical tests on a sintered, silver-pasted pellet (Sec. 2).
**What standard practice requires.** Composition check, density, electrode geometry, phase check of the measured body, and an unsubstituted reference for any substitution effect (unverified judgement).
**Assessment.** Sound: stoichiometry and firing steps are stated. Gap: no x = 0 sample, no EDX result, no density or geometry.
**Claims affected.** A-01, A-03, C-04, C-05.
**What would close it.** An x series including 0; EDX/ICP; geometry and density.

## Topic 2: Diffraction and derived structure

**What the paper does.** Le Bail fit, N-TREOR09 indexing, a G(r) curve (Sec. 3.1).
**What standard practice requires.** Space group, one parameter set with uncertainties, explanation of extra peaks, comparison with the known cell of the host [C-001]; for G(r), a Q range matching the detail shown.
**Assessment.** Sound: the fit follows most strong reflections. Gap: c and V inconsistencies, extra peaks, G(r) beyond the data's resolution (Qmax 5.24 Å⁻¹).
**Claims affected.** A-02, A-03, A-04.
**What would close it.** Rietveld refinement; removal or documentation of G(r).

## Topic 3: Imaging and topography

**What the paper does.** SEM, ImageJ grain sizes, height analysis from the image.
**What standard practice requires.** Calibrated height data and λs < λc for S-L surfaces (unverified judgement).
**Assessment.** Gap: about 15 grains; λs 2.5 µm with λc 0.8 µm; heights uncalibrated.
**Claims affected.** B-01, B-02.
**What would close it.** AFM or profilometry; larger counts.

## Topic 4: XPS and reflectance

**What the paper does.** Peak fits; Tauc plots of Kubelka-Munk data.
**What standard practice requires.** Charge reference and constraints; stated linear fit ranges; host comparison [C-002], [C-003].
**Assessment.** Sound: survey shows the expected elements; the 1.95 eV edge has a visible linear part. Gap: no charge reference; 1.5 eV read from a curve; no control.
**Claims affected.** C-01 to C-05.
**What would close it.** Reference spectra and reflectance of x = 0.

## Topic 5: Impedance acquisition and data quality

**What the paper does.** 1 kHz–1 MHz, 25–500 °C (Sec. 2.3).
**What standard practice requires.** Open/short correction, stated amplitude and atmosphere, heating and cooling, repeat (unverified judgement).
**Assessment.** Sound: εr, tanδ, σ and M at high temperature agree with one another in scale. Gap: a step near 245 °C in Figs. 4c,d and 5d; Fig. 4a and 4c differ by a factor of about 2.5 at 25 °C; a low-temperature loss that disappears on heating. None is discussed.
**Claims affected.** D-01, D-03, D-05, F-01.
**What would close it.** A second run on heating and cooling, with raw files.

## Topic 6: Model fitting and derived transport quantities

**What the paper does.** Jonscher, Arrhenius, VRH, "band gap", ANC, equivalent circuit.
**What standard practice requires.** Parameters with uncertainties; consistent logarithm base; a model tested against alternatives [C-004].
**Assessment.** Sound: Ea (0.644 eV), TF, NF and Ea(T) reproduce from the stated formulas and points. Gap: factor ln 10 in Eg; H does not follow from Eq. 10; ANC is 1/Δf; no circuit values.
**Claims affected.** D-05 to D-11, E-01 to E-03.
**What would close it.** A table of all fit parameters and corrected calculations.

## Topic 7: Thermistor analysis

**What the paper does.** R(T) at five temperatures; β, α, TCR, Sf.
**What standard practice requires.** DC R(T) with fine steps, logarithmic derivative, cycling (unverified judgement).
**Assessment.** Gap: R is 1 kHz Z′; TCR from a secant differs from α by a factor of two; no stability data. Sound: β and Sf arithmetic is consistent.
**Claims affected.** F-01 to F-04.
**What would close it.** DC R(T), repeated cycles, several pellets.

## Topic 8: Data availability and reporting

**What the paper does.** Data "upon reasonable request"; no code; a cited Fig. 5.1 is absent; section number 3.6 and equation number 11 are each used twice; Fig. 6c axes labelled as normalized are not.
**Assessment.** Gap.
**Claims affected.** D-09.
**What would close it.** Deposit data; correct labels; include Fig. 5.1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data in a repository | departs | Topic 8 |
| P-2 | analysis reproducible | departs | Topic 6 |
| P-3 | uncertainties on headlines | departs | A-02, F-03 |
| P-4 | uncertainty propagation | departs | F-03 |
| P-5 | instrument calibration | not enough detail to tell | Topics 3–5 |
| P-6 | control for substitution | departs | C-04, C-05 |
| P-7 | ordinary alternatives tested | departs | D-05, E-01 |
| P-8 | processing steps described | departs | A-04, B-02 |
| P-9 | unprocessed data shown | complies | Figs. 2a, 4, 6 |
| P-10 | robust to processing choices | departs | C-03, F-02 |
| P-11 | evidence for tier-3 claim | departs | C-04 |
| P-12 | independent support | departs | F-01, D-05 |
| P-13 | conclusions match results | departs | D-08, C-04 |
| P-14 | values within limits | departs | A-04 |
| P-15 | consistent values | departs | A-02, D-01 |
| P-16 | numbers recomputable | departs | A-02, D-07, D-11, F-02 |
| P-17 | figures match text | departs | D-01, E-04 |
| P-18 | separate data distinct | not enough detail to tell | D-01 |
| P-19 | sample number stated | departs | B-01 |
| P-20 | effect sizes with uncertainty | departs | B-01, E-01 |
| P-21 | analysis choices disclosed | departs | D-06 |
| P-22 | scatter fits method | not enough detail to tell | D-06, F-01 |
| P-23 | comparison with host cell | departs | A-02 |
| P-24 | Q range for G(r) | departs | A-04 |
| P-25 | gaps against unsubstituted | departs | C-05 |
| P-26 | model predicts n(T) | departs | D-05 |
| P-27 | circuit values reported | departs | E-03 |
| P-28 | XPS referencing and quantification | departs | C-01, C-02 |

## Effect on verdicts

No verdict changed.
