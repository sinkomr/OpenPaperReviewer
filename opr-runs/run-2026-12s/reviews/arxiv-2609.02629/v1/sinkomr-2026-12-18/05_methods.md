# Phase 5: Methods deep-dive

## Topic 1: Film growth, substrates and thickness

**What the paper does.** Epitaxial Bi₂WO₆ and Bi₂MoO₆ films by pulsed laser deposition on (001) SrTiO₃ or (110) NdGaO₃, with stated temperature, oxygen pressure, fluence, repetition rate and a cool-down in 2000 Pa O₂ (p. 17). XRD and RSM show c-oriented epitaxial films (Fig. 1e, 1f). Thickness is 150 nm (Fig. 1), 500 nm (Figs. 2-4) and 100 nm (BMO); a 100-1000 nm series is asserted (p. 4).

**What standard practice requires.** A statement of which substrate each measurement used, and thickness for every figure.

**Assessment.** Gap in detail, sound in kind. The growth recipe is complete enough to repeat. It is not stated whether SrTiO₃ or NdGaO₃ was used for the transport, STEM or Raman data, and the STEM thickness is not given.

**Claims affected.** A-06, A-02, A-03, C-10.

**What would close it.** A table of sample, substrate, thickness and the figures it supplies.

## Topic 2: Plasma treatment and controls

**What the paper does.** A "standard laboratory plasma cleaner" for N₂ (30 W, 300 Pa) and O₂ (100 W, 200 Pa), 3 min each, room temperature (p. 17); a different system for H₂ and NH₃ with no parameters.

**What standard practice requires.** Sample temperature, ion or UV exposure, and a control: bare substrate, a film exposed to an inert plasma, and treatment-time series, to separate the effect of the species from that of the plasma. Oxygen loss from SrTiO₃ and its removal by oxygen plasma are documented [C-011]; hydrogen can make tungsten oxide black and metallic [C-012].

**Assessment.** Gap. The treatment is simple and described by its main parameters, which is sound and reproducible, but no control or time series is shown, the sample temperature is not measured and hydrogen and nitrogen contents are not measured.

**Claims affected.** A-07, C-06, C-10, G-07, G-08, H-04.

**What would close it.** A treated bare substrate, an Ar-plasma control, a plasma-time series with transport and composition, and elemental analysis for H, N and O.

## Topic 3: Two-terminal I-V and the nine-order ratio

**What the paper does.** Probe-station I-V on a 150 nm film from -5 to +5 V (Fig. 1c); a bar chart of ten cycles (Fig. 1g).

**What standard practice requires.** Electrode material and geometry, compliance and integration settings, the instrument floor, and the raw data of repeated cycles.

**Assessment.** Sound for the headline number, gap for the cycling. The pristine current in Fig. 1c is shown at pA resolution and is at the instrument floor, so the ratio is correctly a lower bound of at least 1.4×10⁹ (A-03). The cycling figure shows ten identical bars, no scatter and no read-out voltage (B-02).

**Claims affected.** A-03 (sound), B-02, G-01, G-02.

**What would close it.** The raw current values per cycle and the contact geometry.

## Topic 4: iDPC-STEM identification of oxygen vacancies

**What the paper does.** iDPC-STEM at 300 kV on cross-sectional lamellae prepared by polishing and ion milling; images of the pristine and treated film along three zone axes (Fig. 2), three depth windows (S2) and one boundary (S3).

**What standard practice requires.** Matched imaging conditions, quantified column intensities against image simulation, several regions and lamellae, damage tests; a bulk-averaging probe for long-range order; an independent measurement of oxygen content (the benchmarks P-26 and P-27 were not opened, so this is my judgement of standard practice).

**Assessment.** Gap. The images show a real, regular change in contrast and iDPC is a suitable technique for light atoms. The treated images look smoother and lower in detail, no quantification, simulation, dose, thickness or counts are given, the in-plane periodicity looks unchanged so that a "superstructure" is not shown, and the "long-range order" rests on three few-nanometre windows.

**Claims affected.** C-04, C-05, C-06, C-07, C-08, C-09, E-02, H-03.

**What would close it.** Dose- and thickness-matched quantified iDPC with simulations, plus electron diffraction and EELS on the same lamella.

## Topic 5: Optical and symmetry probes (PL, Raman, SHG, PFM)

**What the paper does.** PL, polarised Raman, SHG at 1064 nm excitation, and PFM, each before and after treatment.

**What standard practice requires.** Defined polarisation axes tied to the crystal axes, laser lines and powers, a correction for absorption in a black film, and symmetry derived by selection rules [C-013 for PFM artefacts; C-008 for pristine mode symmetries].

**Assessment.** Mixed. The observations are clearly shown (D-01, D-04, A-05, G-04) and the polarised Raman is a good choice of probe, notably because the same XX spectrum keeps all pristine lines, which argues that the film does not simply lose signal through absorption. The inference to a "substantial increase in lattice symmetry" outruns them: no selection-rule analysis, no axes, no absorption correction.

**Claims affected.** D-02, D-03, D-05, D-06.

**What would close it.** Rotational polarised Raman at several spots, absorption-corrected SHG, and a calculation of the selection rules.

## Topic 6: XPS

**What the paper does.** Al Kα XPS, binding energies referenced to adventitious C 1s = 284.8 eV; W 4f and Bi 4f spectra shown as filled fitted components (Fig. 4d-g).

**What standard practice requires.** Raw data with fit and residual, the background model, charge-neutraliser settings, a reference other than C 1s on a conducting film, valence-band spectra [C-016 at abstract level], depth sensitivity stated against film thickness.

**Assessment.** Gap. The W⁶⁺/W⁵⁺ and Bi³⁺/Bi⁰ components and the 0.6 eV shift (re-read at 0.58 eV for W 4f₇/₂) are clearly displayed; the paper's own Fig. 4f labels the new Bi doublet Bi⁰, which the text does not discuss. The technique is surface-sensitive (top few nm) while the claims concern a 500 nm film.

**Claims affected.** F-09 to F-14; C-06, C-10.

**What would close it.** Raw spectra with fits, depth profiling, and a test for metallic Bi.

## Topic 7: Hall and temperature-dependent transport

**What the paper does.** Six-probe Hall bar in a PPMS, Hall slope −1.01 Ω/T, R(T) from 300 to 1.8 K, power-law and ln R versus T^-1/3 fits (Fig. 4).

**What standard practice requires.** Geometry, antisymmetrised Hall data, uncertainties, and discrimination of hopping laws over a wide range with T₀/T ≫ 1 (P-33 benchmark not opened); the Ioffe-Regel limit for interpreting Hall data [C-014].

**Assessment.** Mixed. The values are internally consistent (F-03; n recomputed), a good sign. The mobility recomputes 20 % higher (F-01). The VRH assignment is not established: T₀/T ≤ 2.3, and a re-fit of the digitised points favours the power law (F-05). k_F l ≈ 0.14 means the Hall density is not a simple carrier count (F-02, F-07).

**Claims affected.** F-01, F-02, F-04, F-05, F-06, F-07, F-08.

**What would close it.** Data below 1.8 K, logarithmic-derivative analysis, Hall data at both field signs, and a stated geometry.

## Topic 8: DFT

**What the paper does.** VASP, PBE with D3, 500 eV, 8×8×3 mesh, relaxation of a Bi₂WO₅.₅ model; band structures, PDOS and charge density (Fig. 3, S6).

**What standard practice requires.** Supercell and vacancy positions, symmetry of the result, a check of the functional's gap behaviour [C-015], formation energies where relied on.

**Assessment.** Gap in reporting; sound for what it is. The calculation is a conventional one and shows what electron doping of the W 5d band does. The model composition does not match what the images imply, the normalisation of N(EF) is unclear (F-06) and the PBE gap exceeds the measured gap.

**Claims affected.** E-01 to E-05, F-06, F-07, H-02.

**What would close it.** The structure files, a calculation with hydrogen as the dopant, and formation energies.

## Topic 9: Statistics, replication and availability

**What the paper does.** One sample per measurement, as far as stated; no count of samples; no data or code statement.

**What standard practice requires.** The number of independent samples, which figures come from the same piece, and a data location [Phase 1 core cards].

**Assessment.** Gap. Nothing indicates that the main effect is irreproducible: the 10-cycle figure and several compounds suggest it recurs. But no count is given and Fig. 1g shows no scatter.

**Claims affected.** A-06, B-02, H-05.

**What would close it.** A statement of the number of films and a deposit of the raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 4, 6, 8; E-01 |
| P-3 | Uncertainty on headline numbers | departs | A-03 (lower bound), F-01, F-05, F-06 |
| P-4 | Uncertainty propagated | departs | F-06 |
| P-5 | Calibration described | not enough detail to tell | A-07; Topic 6 |
| P-6 | Control where effect absent | departs | Topic 2; C-10 |
| P-7 | Alternatives tested | departs | C-10, F-12, G-08 |
| P-8 | Processing steps described | departs | C-05, F-09, F-11 |
| P-9 | Raw data available | departs | F-09, F-11 |
| P-10 | Robustness to processing | departs | F-04, F-05 |
| P-11 | Tier-3 evidence strength | departs | C-06, C-10, G-06, H-01 |
| P-12 | Independent lines of evidence | complies (for the existence of a changed state); departs (for vacancy order) | C-06, B-03 |
| P-13 | Conclusions match results | departs | H-06, H-10, G-06 |
| P-14 | Values beyond limits | complies (the nine orders is a lower bound at the floor); departs (comparison, ξ) | A-03, A-04, F-02 |
| P-15 | Same samples and values everywhere | departs | G-02 (thickness); B-02 ("dozens") |
| P-16 | Numbers recompute | departs (mobility) | F-01, F-03 |
| P-17 | Figures show what the text says | departs | B-01 (Fig. 1c red line), B-02, G-07 |
| P-18 | Separate panels are separate data | departs (Fig. 1g bars identical) | B-02, C-08 |
| P-19 | Number of independent samples | not enough detail to tell | Topic 9 |
| P-20 | Effect sizes with uncertainties | departs | A-03, F-01 |
| P-21 | Selection choices disclosed | departs | C-05, C-07 |
| P-22 | Scatter fits the measurement | departs | B-02 |
| P-23 | Current ratio floor-limited and geometry stated | complies (floor); departs (geometry) | A-03, Topic 3 |
| P-24 | Bare-substrate control | departs | Topic 2; C-10 |
| P-25 | H and N incorporation excluded | departs | G-08, F-10 |
| P-26 | Quantified iDPC with simulation | departs | C-05, C-06 |
| P-27 | Beam and milling damage excluded | not enough detail to tell | Topic 4 |
| P-28 | SHG absorption corrected | departs | D-05 |
| P-29 | PFM artefacts on a conducting film | departs | D-05 |
| P-30 | Raman axes and assignment | departs | D-01, D-02 |
| P-31 | XPS referencing | departs | F-14 |
| P-32 | XPS fits against raw data | departs | F-09, F-11 |
| P-33 | Hopping law identified | departs | F-05 |
| P-34 | Hall density meaningful (Ioffe-Regel) | departs | F-02, F-07 |
| P-35 | ξ formula inputs consistent | departs | F-06 |
| P-36 | DFT model matches experiment; gap comparison | departs | E-01, E-02, E-03 |
| P-37 | Formation energies computed | departs | H-02 |

## Effect on verdicts

No verdict changed.
