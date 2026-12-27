# Phase 5: Methods deep-dive

Topic labels M-1 … M-9 are the ones cited from the Phase 3 blocks. Numbers marked "Calculation" were computed in this review from values given in the paper or read off its figures, with the reading uncertainty stated.

## Topic 1: Anharmonic baseline, fit range and temperature grid (M-1)

**What the paper does.** Every "deviation" in Figs. 2, 3, 7, 8, S5 and S6 is measured against a three-phonon (Klemens/Balkanski) curve, Eq. 1 for frequency and Eq. 2 for width (p. 5), fitted to data above ≈ 120–130 K ("The fit matches well up to 130 K") and extrapolated down. The fit range, parameters and their uncertainties are not stated. The temperature grid is 20 K above 100 K (100, 120, 140 … 300 K), giving ≈ 9 points for a two-parameter fit. The heterostructure fits appear to use different ranges for the isolated layer (whole range, Fig. 7 caption) and the overlap (deviation "from T*").

**What standard practice requires.** A stated fit range chosen independently of the anomaly, the fitted parameters with uncertainties, and the extrapolated baseline with its confidence band [C-007, C-013]. The standard model has quartic terms at high temperature [C-007]. In a material with anomalous anisotropic thermal expansion, a quasi-harmonic lattice term must be separated from the spin-phonon term [C-013]. For CrPS₄, most mode shifts above TN are reproduced by the measured lattice parameters alone [C-001].

**Assessment.** Gap. (a) The onset of a "deviation" can be resolved only to the grid; the paper's own Fig. S6 puts the onset at ≈ 90–100 K, not 120–130 K (B-03). (b) Without a lattice term, a residual cannot be assigned to spin-phonon coupling (B-08, B-09). (c) Different fit ranges in the two heterostructure regions create an apparent anomaly in one region from data equal to the other's (F-05). Sound: the signs of the B1 and B3 anomalies (softening on cooling) and the size of the A3 anomaly (≈ 4 cm⁻¹ against ≈ 0.5 cm⁻¹ scatter) do not depend on baseline details.

**Claims affected.** B-03, B-05, B-08, B-09, F-04, F-05.

**What would close it.** Fits with stated ranges and parameter uncertainties, a plotted baseline band, a lattice-expansion correction using the lattice parameters of [29], and 5 K steps between 80 and 150 K.

## Topic 2: Linewidth model and instrumental resolution (M-2)

**What the paper does.** Eq. 2, Γ = Γ0[1 + 2/(exp(ħω/2kT) − 1)], is the stated width model. The resolution is "~1 cm-1" (p. 3); widths are not said to be deconvolved.

**What standard practice requires.** A width model that includes a temperature-independent term (inhomogeneous plus instrumental) when one is needed, and a stated instrument function [C-007].

**Assessment.** Gap. Calculation: Eq. 2 fixes Γ(T)/Γ(0) by ħω/kT alone. At 300 K the ratio is 9.7 for B1 (85.9 cm⁻¹), 3.7 for B4 (233.5 cm⁻¹) and 9.1 for the In₂Se₃ 90 cm⁻¹ mode. The drawn curves rise by 2.45 (B1, 0.60 → 1.47 cm⁻¹), 2.03 (B4, 0.97 → 1.97) and ≈ 2.3 (In₂Se₃ 90 cm⁻¹, 2.0 → 4.6), read ± 0.05 cm⁻¹. The fitted function is therefore not Eq. 2 as written; it must contain an unstated constant term. Measured widths of 0.56 (B1) and 0.66 cm⁻¹ (B4) at 4 K are below the stated ≈ 1 cm⁻¹ resolution, so either the resolution is better than stated or the widths were deconvolved (B-12).

**Claims affected.** B-05, B-12, F-05.

**What would close it.** The exact fitted width function and parameters, the measured instrument line width, and whether deconvolution was applied.

## Topic 3: Spin-phonon model and Table 1 (M-3)

**What the paper does.** Δω_spin = Δω_total − Δω_anh is fitted with Δω = −λS²φ(T), φ = (1 − T/TN)^γ, S = 3/2 (p. 6; Fig. S6; Table 1). The fitted curves run to ≈ 100 K (B1, B3, A3, A6, A11), ≈ 80 K (B4), ≈ 50 K (A8) and ≈ 45 K (A9).

**What standard practice requires.** An order-parameter form describes ordering below TN [C-008, C-014]; above TN a short-range correlation function is needed. Lattice contributions are separated from spin contributions [C-013].

**Assessment.** Gap. Calculation: since φ ≤ 1, |Δω| ≤ 2.25|λ|. Values read from Fig. S6 at 4 K (± 0.02–0.1 cm⁻¹) exceed this bound for five modes:

| Mode | |Δω(4 K)| (cm⁻¹) | 2.25 × |λ| (Table 1) | φ needed |
|---|---|---|---|
| B1 | 0.31 | 0.24 | 1.31 |
| B3 | 0.62 | 0.56 | 1.10 |
| A3 | 3.8 | 3.09 | 1.23 |
| B4 | 0.19 | 0.14 | 1.41 |
| A11 | 2.0 | 1.69 | 1.19 |
| A6 | 0.78 | 1.10 | 0.71 |
| A8 | 0.60 | 0.59 | 1.03 |
| A9 | 0.65 | 0.72 | 0.90 |

With S(S+1) = 3.75 in place of S² every mode would need φ = 0.4–0.8, so Table 1 may have used a different spin factor from the one stated. Separately, the curves extending to ≈ 100 K show that the temperature in φ is not TN; it is neither stated nor justified. Sign convention: the Fig. S6 legend says "anharmonic fit-exp. data", but the plotted sign is data minus fit (B1 softens on cooling and is plotted negative).

**Claims affected.** B-09 (and, through it, B-10's absolute value, not its ranking).

**What would close it.** Per-mode λ, γ, the temperature used in φ, the spin factor, units and uncertainties.

## Topic 4: Magnetisation: Curie–Weiss analysis and normalisation (M-4)

**What the paper does.** χ = M/H at 100 Oe and 2 T, H ⊥ c, ZFC; a "Linear fit" of 1/χ; T* is taken where the data leave the line (Fig. 1f, S3). No fit range, C, θ_CW or μ_eff is given, and the sample mass is not stated.

**What standard practice requires.** A fit range well above |θ_CW|, θ_CW and μ_eff reported, and μ_eff compared with the free-ion value as a check on normalisation [C-012].

**Assessment.** Gap. Calculation 1 (scale): from the inset, 1/χ(300 K) ≈ 4.5 × 10⁵ g·Oe/emu (± 0.2 × 10⁵) and θ_CW ≈ +63 ± 10 K. These give C_g = (300 − 63)/4.5 × 10⁵ ≈ 5.3 × 10⁻⁴ emu·K/(g·Oe). With M = 211.2 g/mol, C_mol ≈ 0.11 emu·K/(mol·Oe) and μ_eff = √(8C) ≈ 0.94 μ_B, range 0.90–0.99 μ_B. Cr³⁺ (S = 3/2) has 3.87 μ_B (C_mol = 1.87), which predicts χ(300 K) ≈ 3.7 × 10⁻⁵ emu/(g·Oe), ≈ 17× the plotted value. The absolute χ scale is therefore wrong, most simply through the mass used. It does not move the bend temperature (A-04). Calculation 2 (scale of θ_CW): mean-field θ_CW = S(S+1)/(3k_B) Σ zJ, with J1 = 2.96, J2 = 2.09, J3 = 0.51 (FM) and Jc = 0.16 meV (AFM) [C-011]. Assuming one J1 and one J2 neighbour, two or four J3 neighbours and two Jc neighbours, Σ zJ = 5.75–6.77 meV and θ_CW ≈ +83 to +98 K. The coordination numbers are an assumption, and the result moves by ≈ ± 15 K with them. It also assumes that the sums in the Hamiltonian of [25] count each bond once; if they count each bond twice, θ_CW halves to ≈ 40–50 K (Phase 7 note). The argument below uses the θ_CW ≈ +63 K read from the paper's own inset, which lies between the two. A departure from Curie–Weiss near 120 K is thus at ≈ 1.2–2 θ_CW, where it is expected in any such magnet [C-012] (A-05).

**Claims affected.** A-04 (confidence), A-05.

**What would close it.** The mass, fit range, C, θ_CW and μ_eff with uncertainties; dχT/dT or a correlation-length measurement to locate any onset.

## Topic 5: Photoluminescence acquisition and Huang–Rhys extraction (M-5)

**What the paper does.** PL from 1.24 eV upwards, Gaussian decomposition, S = I(0-1)/I(0-0) (pp. 10–11). There is no PL methods paragraph: excitation, power, spectrometer, detector, spectral-response correction and temperature control are all unstated.

**What standard practice requires.** A consistent vibronic decomposition at all temperatures, with area intensities and a detector response correction [C-010]. For CrPS₄ the 2E and 4T2 emissions must be separated, with NIR detection below 1.24 eV, because the emitting state changes between ≈ 100 and 150 K [C-003].

**Assessment.** Gap. Calculation (spacings, centres read ± 1–2 nm, so ± 3 meV per spacing): 120 K gives 29.1, 29.3, 25.4, 24.4 meV; 40 K gives 33.4, 34.5, 28.9 meV; the two 300 K components are 86 meV apart. Conversions: 29 meV = 233.9 cm⁻¹; A4 216 cm⁻¹ = 26.8 meV; B4 233 = 28.9; B5 258 = 32.0; A5 270 = 33.5 meV. Calculation (displacement): S ∝ (ΔQ)², so S going from ≈ 0.25 to ≈ 0.8 needs ΔQ to grow by ≈ 1.8×. Calculation (thermal population): for a 29 meV phonon the Bose factor is 0.06 at 120 K and 0.16 at 170 K, so hot-band replicas are small and the T = 0 ratio is a fair approximation below ≈ 150 K. Sound: the qualitative spectra agree with [31]. Gaps: the high-temperature "S" is a different quantity (D-02, D-03); the emitting-state crossover is not considered (D-04); the spacing does not identify one mode (D-05, D-06).

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-09.

**What would close it.** A PL methods paragraph; NIR and time-resolved PL; replica fits with uncertainties at each temperature.

## Topic 6: Transport and photoconductivity (M-6)

**What the paper does.** Four-probe R(T) at 0.1 μA on cooling (Fig. 4a); two-probe I–V in the dark and under 2 mW at 632.8 nm (Fig. S7), reduced to I_OFF − I_ON at −10 V (Fig. 4b). Sample type, geometry, contacts and resistivity are not given.

**What standard practice requires.** Resistivity with geometry, ohmic contacts verified by I–V, cooling and heating sweeps, and more than one sample. For photoconductivity: power dependence, a check for bolometric effects, and four-probe or ohmic contacts.

**Assessment.** Gap. Calculation: from (272 K, 2.6 MΩ) and (150 K, 8.6 MΩ), E_a = k_B ln(8.6/2.6)/(1/150 − 1/272) ≈ 34 meV; between 115 and 50 K, ≈ 3.5 meV. An intrinsic 1.3 eV gap would change R by ≈ 6 × 10⁹ between 272 and 150 K, against the observed 3.3×, so conduction is extrinsic. The two-probe I–V curves are strongly non-linear (Fig. S7a,b), so contacts shape the photocurrent. Recomputed: I_OFF − I_ON at 300 K = −5.9 × 10⁻⁶ − (−4.3 × 10⁻⁵) ≈ 3.7 × 10⁻⁵ A, matching Fig. 4(b), so the reduction from S7 to Fig. 4(b) is internally consistent.

**Claims affected.** C-01, C-02, C-03, C-05.

**What would close it.** Geometry and resistivity, I–V linearity of the four-probe contacts, a heating sweep, and a second sample.

## Topic 7: Heterostructure design and controls (M-7)

**What the paper does.** One stack: In₂Se₃ (≈ 96 nm) on CrPS₄ (≈ 42 nm) on SiO₂, compared with isolated In₂Se₃ on SiO₂ in the same flake. Raman at 532 nm, laser power not stated, 10–290 K (Figs. 6–8). The CrPS₄ layer of the stack is not measured versus temperature.

**What standard practice requires.** Controls that differ only in the magnetic layer (In₂Se₃ on a non-magnetic vdW layer of similar thickness and thermal expansion), the magnetic layer's own anomaly measured in the stack, direct overlays of overlap and isolated data, and repetition on more than one stack.

**Assessment.** Gap. Calculation (interfacial dilution): a 96 nm In₂Se₃ film has ≈ 100 quintuple layers (≈ 1 nm each, assumed). If coupling acted on 1–2 layers and Raman sampled the film uniformly (532 nm penetration ≈ 100 nm, assumed), a film-average shift of 0.1–0.4 cm⁻¹ would need an interface-layer shift of ≈ 5–40 cm⁻¹. The conclusion survives if the penetration depth is 30–100 nm, because any depth ≫ 1 nm dilutes the interface. It fails only if the signal came mostly from the buried interface, which is not the case for In₂Se₃ on top. Direct comparison: the overlap and isolated widths agree below ≈ 110 K (F-05), and two of the three frequencies agree at 10 K (F-02).

**Claims affected.** F-02, F-04, F-05, F-06, F-07, F-08.

**What would close it.** A control stack, thickness dependence, a second stack, stated laser power, and overlaid data.

## Topic 8: Consistency of T* across techniques (M-8)

**What the paper does.** It treats one T* ≈ 120 K as common to all probes.

**What standard practice requires.** Characteristic temperatures from each probe, each with an uncertainty, compared before being identified (P-10, P-13).

**Assessment.** Gap. Values read from the paper's figures:

| Probe | Where the change is | Source |
|---|---|---|
| Raman frequency residual (Fig. S6) | onset ≈ 90–100 K (Δω ≈ 0 at ≥ 120 K) | B-03 |
| 1/χ departure | gradual, ≈ 110–130 K | A-04 |
| Resistance plateau | ≈ 115–150 K (line at ≈ 133 K) | C-02 |
| Photocurrent | broad maximum 150–200 K (line at ≈ 148 K) | C-03 |
| PL "S" step | between 140 and 170 K | D-03 |
| In₂Se₃ width line | ≈ 110 K | F-05 |
| b-lattice minimum [29] | 140 K | E-01 |

The spread (≈ 90–170 K) exceeds every reading uncertainty (± 10–20 K). The coincidence that the argument rests on is not shown.

**Claims affected.** B-03, B-08, C-02, C-03, D-03, E-10, E-11, E-12.

**What would close it.** One table of onset temperatures with uncertainties, from finer temperature steps in each technique.

## Topic 9: Samples, replication and data availability (M-9)

**What the paper does.** Bulk CVT crystals (number not stated) and one heterostructure. Each quantity comes from a single sweep. There is no data or code statement. The supplementary information is appended and complete.

**What standard practice requires.** The number of samples behind each result, and data in a repository (core cards C-STATISTICS 1 and C-AVAILABILITY 1).

**Assessment.** Gap for replication and data availability. Sound: the supplement is complete, the figure set is broad, and the same crystal growth is described in enough detail to repeat.

**Claims affected.** C-02, C-03, F-04, F-05, F-06 (replication); all (availability).

**What would close it.** The sample count per measurement, a repeat on a second sample for the transport and heterostructure results, and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Fitting described reproducibly | departs | Topics 1–3, 5; B-03, B-09, D-02 |
| P-3 | Uncertainties on key quantities | departs | Topics 3, 5, 8; B-09, D-05, F-01 |
| P-4 | Uncertainty carried into Δω, λ | departs | Topics 1, 3; B-03, B-09 |
| P-5 | Calibration (Raman, temperature, mass, PL) | departs | Topics 2, 4, 5; B-11, B-12, E-06 |
| P-6 | Control where effect absent | departs | Topics 7, 1; B-04, F-03, F-06 |
| P-7 | Analysis choices disclosed | departs | Topic 1; B-04 (mode selection) |
| P-8 | Ordinary alternatives tested | departs | B-08, C-02, D-04, F-06; Topics 1, 5, 7 |
| P-9 | Tier-3 evidence strength | departs | F-07; Topic 7 |
| P-10 | Independent lines agree on T* | departs | Topic 8; E-11 |
| P-11 | Conclusions matched to results | departs | E-09, E-11, F-07, G-04 |
| P-12 | Values beyond established limits | departs | Topics 2, 3, 4 (μ_eff ≈ 0.94 μ_B; widths below resolution; φ > 1) |
| P-13 | Same values everywhere | departs | Topic 8; A-03, C-02 |
| P-14 | Derived numbers recomputable | departs | Topics 2, 3, 5; D-06 conversion complies |
| P-15 | Figures show what text says | departs | A-06, C-02, C-03, D-03, F-05 |
| P-16 | Separate panels show different data | complies | Figs. 7, 8, S10, S11 show independent scatter |
| P-17 | Number of independent samples | departs | Topic 9 |
| P-18 | Effect sizes with uncertainties | departs | Topics 1, 7; F-04 |
| P-19 | Mode selection and T* placement disclosed | departs | B-04; Topic 8 |
| P-20 | Scatter versus error bars | complies | Figs. 2, 7: scatter above T* is of the size of the error bars; used to judge B-03, F-04 |
| P-21 | Anharmonic baseline range stated | departs | Topic 1 |
| P-22 | Spin-correlation model suits regime | departs | Topic 3 |
| P-23 | Laser heating controlled | complies | B-11 (TN feature at nominal TN); not enough detail to tell for 532 nm (Topic 7) |
| P-24 | Curie–Weiss range, θ_CW, μ_eff | departs | Topic 4 |
| P-25 | Consistent Huang–Rhys decomposition | departs | Topic 5; D-02 |
| P-26 | PL emitting-state change considered | departs | D-04; Topic 5 |
| P-27 | Heterostructure strain/heating controls | departs | Topic 7; F-02, F-06 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts were written with these calculations already in hand.
