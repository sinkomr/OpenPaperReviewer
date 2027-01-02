# Phase 5: Methods deep-dive

## Topic 1: Reflectivity and Kramers-Kronig analysis

**What the paper does.** ab-plane reflectivity 80-18000 cm^-1, in situ gold overcoating below 600 cm^-1, microscope with gold mirror above; Hagen-Rubens low-frequency and x-ray scattering-function high-frequency extrapolations (p.2).

**What standard practice requires.** A stated reference method and physically based extrapolations [C-018].

**Assessment.** Sound. Gaps: how the two ranges were merged and the reflectivity uncertainty are not given.

**Claims affected.** None changed.

**What would close it.** Stated uncertainty and merge procedure; release of R(ω).

## Topic 2: Drude-Lorentz fits and consistency with transport

**What the paper does.** One Drude term plus Lorentzians (Fig. 1c,f); spectral weight and γ versus temperature (Fig. 6). Lorentzian parameters and uncertainties are not given.

**What standard practice requires.** Reporting parameters and checking the zero-frequency limit against dc transport (unverified judgement).

**Assessment.** Gap. The fits miss the dc resistivity of Fig. 5 by factors of about 1.6 to 4.7 and have a much weaker temperature dependence (B-05). The PtTe2 resistivity itself is about five times a published value at 300 K [C-005]. The paper does not say whether transport and optics used the same crystals.

**Claims affected.** B-05.

**What would close it.** Transport on the optical crystals; a dc-constrained fit; a parameter table.

## Topic 3: DFT optical conductivity and its comparison with experiment

**What the paper does.** WIEN2k, PBE with SOC, OPTIC on dense meshes (p.2); PtSe2 spectral axis scaled by 1.21.

**What standard practice requires.** Same correction criterion for compared compounds, stated structure, and the intraband plasma frequency if free-carrier weight is attributed to bands (unverified judgement).

**Assessment.** Mesh and code are stated. Gaps: no internal coordinate or relaxation; no intraband plasma frequency; no calculated PtTe2 peak at 1131 cm^-1 (D-01, D-04); the unscaled PtTe2 spectrum rises at lower energy than experiment above about 3500 cm^-1 (D-02); PBE overlaps not corrected by the 0.18 eV shift used in [8] [C-001]; [9] reports relatively poor DFT agreement with PtTe2 quantum oscillations [C-019].

**Claims affected.** D-01, D-02, D-04, E-04, E-07.

**What would close it.** Band-resolved Drude weights; a Fermi-level or structure sensitivity test for the PtTe2 peak.

## Topic 4: Band-pair decomposition

**What the paper does.** Splits σ1 into A→B, A→C, B→C, C→D (Fig. 2c,f).

**What standard practice requires.** Conclusions worded to the energy range examined.

**Assessment.** The decomposition is informative and sound. The wording about Dirac-band transitions goes beyond it (E-09, E-10); no k-resolved separation of the cone region.

**Claims affected.** E-09, E-10.

**What would close it.** k-resolved A→B spectrum.

## Topic 5: Samples, uncertainty, availability

**What the paper does.** CVT growth; no characterization, sample count, uncertainties or data statement.

**What standard practice requires.** Characterization, uncertainties on reported quantities, available data (C-UNCERTAINTY, C-AVAILABILITY cards).

**Assessment.** Gap. The large contrasts survive it; fine values (four-digit fit parameters) carry no stated precision.

**Claims affected.** A-01.

**What would close it.** XRD and composition; fit uncertainties; deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis detail | departs | Topics 2, 3 |
| P-3 | Uncertainties stated | departs | Topic 5 |
| P-4 | Uncertainty propagation | departs | Topic 5 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Values consistent everywhere | complies | claims B-01 to B-09 |
| P-7 | Numbers recompute | complies | claims B-01, B-04 |
| P-8 | Figures match text | departs | claims D-08, E-09 |
| P-9 | Panels show separate data | complies | Figs. 1, 2 inspected |
| P-10 | Alternatives tested | departs | claims D-04, E-07 |
| P-11 | Conclusions matched; published values | departs | claims E-09, B-05 |
| P-12 | Processing described | not enough detail to tell | Topics 1, 2 |
| P-13 | Sample number and scatter | departs | claim A-01 |
| P-14 | KK extrapolations | complies | Topic 1 |
| P-15 | Fit against dc | departs | Topic 2 |
| P-16 | Calculated plasma frequency | departs | Topic 3 |
| P-17 | Peak-by-peak agreement | departs | Topic 3 |
| P-18 | Structural inputs | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
