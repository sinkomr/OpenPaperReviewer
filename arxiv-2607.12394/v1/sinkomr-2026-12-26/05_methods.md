# Phase 5: Methods deep-dive

## Topic 1: Structural characterization

**What the paper does.** XRD, XRR, SEM, STM, TEM/EDS, AFM (Fig. 1; SI pp. 50-51).

**What standard practice requires.** Indexed reflections consistent with one set of lattice parameters; fit parameters for XRR; scale-consistent images.

**Assessment.** Gap. XRR (Fig. 1d) and AFM are plausible; XRD labels, the SEM scale and the EDS maps conflict with the described stack. No X-ray wavelength.

**Claims affected.** A-02 to A-09, C-08.

**What would close it.** Raw scans, a cross-sectional HAADF-STEM image with full-stack EDS of the measured device.

## Topic 2: Junction transport

**What the paper does.** Four-probe ρ(T), I-V, Ic(B), R(I,B) (Figs. 4a-c; SI pp. 52-54).

**What standard practice requires.** Electrodes that are superconducting, one I-V data set with stated criterion, Ic(B) with the field in the barrier plane [C-001].

**Assessment.** Gap. Fig. 4a does not show zero resistance; Fig. 4b and SI V(I) differ by about 350 in slope; field orientation and period are wrong; the map is periodic in current.

**Claims affected.** C-01 to C-07.

**What would close it.** Raw files for one named junction: R(T), V(I) at each T and field.

## Topic 3: THz coupling

**What the paper does.** Femtosecond-laser THz source with band-pass filters (pp. 44-45); dc Ic and I-V "under THz".

**What standard practice requires.** Repetition rate, field at the sample, measurement timing, power dependence, heating control.

**Assessment.** Gap. None of these is given; the setup figure shows free-space THz detection, not a dc transport readout. With an assumed ~1 kHz rate and ~1 ps pulses the duty cycle is ~10⁻⁹, which would leave dc Ic essentially blind to the instantaneous field (slow heating or relaxation aside). The 1.3 mJ pump pulses (p. 44) point to an amplified, kHz-range laser.

**Claims affected.** B-05, D-01 to D-06.

**What would close it.** A timing diagram, source repetition rate and power series.

## Topic 4: Ferroelectric and dielectric measurements

**What the paper does.** ε(T), ε(f), P-E loops, P under THz (Figs. 2, 3).

**What standard practice requires.** Electrode geometry, frequency, loss, field units; a reference sample that reproduces known values [C-003].

**Assessment.** Gap. No method section; field units V/mm; STO reference disagrees with its known behaviour.

**Claims affected.** B-01 to B-05.

**What would close it.** Capacitor description, frequencies, leakage currents, THz-on protocol.

## Topic 5: Tunnelling and optical spectroscopy

**What the paper does.** dI/dV with Dynes fits (Fig. 7, SI p. 55); σ(ω) (Fig. 6); Table 2.

**What standard practice requires.** Thermal broadening in the fit and visible in the data; fit parameters; reference spectra.

**Assessment.** Gap. Features are narrower than 3.5 kBT; methods give ≈4 K for data labelled 30-90 K; σ2 has the reverse temperature order; gap extraction from σ is undefined.

**Claims affected.** F-01 to F-05, G-01 to G-04.

**What would close it.** Raw spectra, temperatures, fit tables.

## Topic 6: Statistics, data availability and consistency

**What the paper does.** Ten junctions asserted (p. 47); no uncertainties except Tc; no data statement.

**What standard practice requires.** Uncertainties, device counts, data access.

**Assessment.** Gap. Values disagree between text, figures, SI and Table S1 (Ic, P, ε, Δ, resonance frequency, thickness).

**Claims affected.** A-10 and the headline claims.

**What would close it.** A per-device table and a public data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 3-5; F-02, E-01 |
| P-3 | Uncertainties | departs | Topic 6 |
| P-4 | Calibration | departs | Topics 3-5; B-02 |
| P-5 | Null control | departs | D-04; Topic 3 |
| P-6 | Alternatives measured | departs | C-08, D-01 |
| P-7 | Same values everywhere | departs | C-02, C-03, B-04 |
| P-8 | Recomputable numbers | departs | C-05, F-02, D-05 |
| P-9 | Figures match text | departs | C-06, D-03, G-04 |
| P-10 | Independent panels | not enough detail to tell | Fig. 5 panels not tested quantitatively at the image resolution |
| P-11 | Evidence for tier-3 | departs | C-07, D-04, G-01 |
| P-12 | Replication | departs | A-10 |
| P-13 | Scatter | not enough detail to tell | ideal sinc form noted in C-04 |
| P-14 | Josephson branch and Ic(B) | departs | C-02, C-04, C-05 |
| P-15 | Barrier thickness and shorts | departs | C-07, C-08 |
| P-16 | Shapiro response | departs | D-06 |
| P-17 | Thermal broadening | departs | G-01 |
| P-18 | XRD indexing | departs | A-02, A-03 |

## Effect on verdicts

No verdict changed.
