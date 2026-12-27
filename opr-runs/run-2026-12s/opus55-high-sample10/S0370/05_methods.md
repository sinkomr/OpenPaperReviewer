# Phase 5: Methods deep-dive

Nine topics. Each covers a technique or processing chain whose choices affect several claims at once.

## Topic 1: Structural characterization and quantification of disorder

**What the paper does.** Room-temperature Cu-Kα PXRD with a FULLPROF Rietveld fit (p. 2, Fig. 1a). There are no agreement factors, no refined model and no occupancies (Q-17). Patterns simulated in VESTA for 25% and 50% B2 disorder are compared by eye with the (111)/(200) region (Fig. 1a, lower inset). EDX gives the composition with errors of 3.6–6 at.% (Fig. 1d). The structure-factor expressions (Eqs. 1–3) explain why (111) measures Fe–Ru and Mn–Ge contrast.

**What standard practice requires.** Quantify order from superlattice intensity ratios (order parameters from I200/I220 and I111/I220) or from refined occupancies. Same-period constituents call for a technique with element contrast: synchrotron (anomalous) XRD, neutron diffraction, Mössbauer or EXAFS [C-006]. In FeRuMnGa, neutron diffraction rejected a B2 model that XRD had suggested [C-001].

**Assessment.** Sound in part: the phase identification, the lattice parameter and the absence of (111) are shown clearly (A-01–A-03). Gap: the degree and type of disorder are not quantified. Mn–Ge mixing is not resolvable with Cu-Kα (f(Mn) ≈ 25, f(Ge) ≈ 32 at low angle). My structure-factor estimate (calculation, f ≈ Z, with Lorentz–polarization and multiplicity) gives I111/I200 ≈ 4.0 for the ordered structure, 0.53 with Fe–Ru mixing alone and 3.5 with Mn–Ge mixing alone. The missing (111) therefore points to Fe–Ru mixing and says little about Mn–Ge. Disorder beyond B2, as in FeRuMnGa, is not tested.

**Claims affected.** A-04, A-05, B-10, F-09, G-02, G-03, G-09, G-12.

**What would close it.** Rietveld refinement with occupancies and agreement factors, plus neutron diffraction or anomalous XRD near the Fe, Mn or Ge edges.

## Topic 2: DFT representation of disorder

**What the paper does.** VASP/PBE on the ordered Y-I cell (lowest of three ordered variants, Table S1). Disorder is represented by a 16-atom (4 f.u.) supercell with one (25%) or two (50%) atomic swaps (SI pp. 17–18). The main text labels its disordered cell "50% Fe–Ru and Mn–Ge"; the SI computes Fe–Ru and Fe–Mn swaps (B-10). No total energies of the disordered cells are given (Q-14).

**What standard practice requires.** Random disorder is normally represented by special quasirandom structures or by averaging over configurations [C-008, abstract]. Energetics are needed before calling a disordered state "stabilized".

**Assessment.** Sound: the ordered ground state is chosen by energy, the relaxed lattice parameter agrees with experiment within 0.3% (A-07), and the 2.96 µB/f.u. moment matches Slater–Pauling (B-01, F-02). Gap: one small supercell per disorder level is a specific ordered arrangement. Its moments and Jij (an Fe–Fe pair at 2.45 Å, implying Fe on a 4c/4d site) may not represent random B2 disorder. The configuration is described three different ways.

**Claims affected.** B-02, B-03, B-05, B-06, B-08, B-10, F-01, F-06, F-08, F-09, G-13.

**What would close it.** Several configurations, or SQS, per disorder level, with their total energies. A clear statement of which configuration underlies Figs. 2, 3 and 7(a).

## Topic 3: Exchange constants and their use

**What the paper does.** TB2J (Wannier functions, Green's function, infinitesimal rotations) on the ordered and disordered cells. Jij is plotted against distance (Fig. 3) for H = −Σ Jij Si·Sj (Eq. 4). The spin normalization and double counting are not stated. The couplings are not used to compute TC or θP, although the methods say they were "employed to examine the spin dynamics" (Q-23).

**What standard practice requires.** State the convention (TB2J uses unit-normalized spins) [C-007]. Compare a measurable consequence, such as a mean-field or Monte Carlo TC, with experiment.

**Assessment.** Sound: the method is established and the oscillatory, decaying Jij is physically reasonable (B-07). Gap: with no convention and no derived TC, the magnitudes cannot be compared with the 161 K transition. "Enhanced", "predominantly positive" and "competing" are read from scatter plots without a net measure (B-05, B-06). By the paper's own account, competing signs exist in the ordered cell (B-04).

**Claims affected.** B-04, B-05, B-06, B-08, B-09, G-05, G-13.

**What would close it.** The convention; J0 = Σj Jij per sublattice; TC from the Jij for ordered and disordered cells.

## Topic 4: dc magnetometry: normalization, units and field history

**What the paper does.** VSM M(T) at 0.1 and 1 T (Fig. 4, emu mol⁻¹ Oe⁻¹), M(H) at 2–200 K (Fig. 7, emu/g), relaxation at 10 Oe (Fig. 6, emu/g). The magnetization quoted in the text is in µB/f.u. Sample mass, demagnetization correction and calibration are not given (P-5).

**What standard practice requires.** One normalization stated and used throughout; field history for every protocol; a demagnetization correction where low fields are used.

**Assessment.** Gap. The three figures disagree in scale by more than an order of magnitude (calculation, 1 µB/f.u. = 19.63 emu/g = 5585 emu/mol). Fig. 4 gives ≈ 1.6 µB/f.u. at 2 K, 0.1 T and ≈ 1.8 µB/f.u. at 1 T. Fig. 7 gives 0.031 µB/f.u. at 5 T. Fig. 6 gives 0.5–0.63 µB/f.u. at 10 Oe, forty times the demagnetization limit of a sphere (0.26 emu/g). The relaxation curves fall although the protocol describes a field being switched on (E-01). Each figure on its own shows the expected shapes; their magnitudes cannot all be right.

**Claims affected.** E-01, E-02, E-03, F-03, F-04, F-06, F-07, F-08.

**What would close it.** The sample mass and normalization for each figure; M(H) in µB/f.u. consistent with Fig. 4; the actual field history of Fig. 6.

## Topic 5: ac-susceptibility processing and dynamic-scaling fits

**What the paper does.** χ′ and χ″ at six frequencies, 97–6771 Hz, with 1 K steps and smoothing lines (Fig. 5a,b). Tf(ν) is taken from χ″ by an unstated procedure (D-02). There are three fits. A power law with Tg ≈ 71.7 K is said to come from "Tf against log(ν)" (p. 8), with τ = 2π/ν written but τ = 1/(2πν) plotted. An Arrhenius fit is not shown. A Vogel–Fulcher fit uses ν0 taken from the power-law τ0.

**What standard practice requires.** Fix Tg independently or fit it with its uncertainty when there are few points and a small Tf shift [C-004]. Fit the VF law in the form Tf = Ea/[kB ln(ν0/ν)] + T0, with T0 < Tf [C-003, C-005].

**Assessment.** Sound: the Mydosh parameter (0.0065 recomputed) and the rejection of the Arrhenius law (Ea/kB ≈ 2.6 × 10⁴ K, τ0 ≈ 10⁻¹⁵⁸ s recomputed) are correct (D-03, D-07). Gap, and the most consequential one in the paper:
- The Tf shift (≈ 0.9 K) is comparable to the 1 K step, so each Tf has an uncertainty of a few tenths of a kelvin.
- The power-law parameters correspond to Tg ≈ 72.4 K, not the stated 71.7 K. Over Tg = 71.7–72.45 K, τ0 moves from 10⁻¹⁴ to 10⁻⁸ s (D-05).
- The VF "fit" is a straight line of Tf against log10(ν0/ν), not 1/ln(ν0/ν). Its slope and intercept are the quoted 0.49 K and 75 K, and T0 lies above every Tf (D-08).
Every derived quantity downstream (T0/Ea, the Tholence ratio, the Table I comparison) inherits this (D-09, D-10, G-07, G-08).

**Claims affected.** D-02, D-04, D-05, D-06, D-08, D-09, D-10, D-11, D-12, G-07, G-08, G-10.

**What would close it.** The Tf values with uncertainties; a power-law fit with Tg free and the covariance of Tg, zν′ and τ0; a VF fit in the stated form; data over a wider frequency range.

## Topic 6: Controls that separate a glass from dynamics within a ferromagnet

**What the paper does.** It infers a cluster glass coexisting with FM order from the ZFC–FC split, the χ″ peak and its frequency shift, and relaxation at 10 and 40 K (Secs. III C–E).

**What standard practice requires.** Glass-specific tests: memory and rejuvenation, aging with tw, Tf against dc field (AT line) [C-005]. Re-entrant states below a ferromagnetic transition have been suggested not to be true spin glasses [C-003].

**Assessment.** Gap. None of these tests is reported. There is no measurement where the glass signature should be absent, such as relaxation between Tf and TC, or ac data in a dc field. The χ′ anomaly is a step, not a cusp. A ≈ 72 K feature persists at 1 T in dc data (C-03). Domain-wall pinning or a spin reorientation in the FM state would account for the observations as well (D-11, E-03).

**Claims affected.** C-03, D-11, D-12, E-03, G-10, G-11.

**What would close it.** Memory and aging protocols below 72 K; Tf(Hdc); relaxation above Tf; neutron diffraction through 72 K for a spin-reorientation signature.

## Topic 7: Heat capacity

**What the paper does.** Cp(T) in zero field with a Debye fit (Fig. 4d). ΘD ∼ 355 K and γ = 0.008 J mol⁻¹ K⁻² (SI). The SI's Cp figure is missing ("Fig. S1" is the structure figure), and so is the low-temperature fit. The main text says long-range order is "evident" with no λ anomaly. The SI says the absence of a λ feature means the transition "is not associated with long-range magnetic ordering".

**What standard practice requires.** Show Cp with the lattice contribution subtracted, through both TC and Tf, before drawing conclusions from the absence of anomalies.

**Assessment.** Gap. The absence of an anomaly at Tf does not discriminate, because none is visible at TC either. The two texts reach opposite conclusions from the same data. Cp(300 K) ≈ 104 J mol⁻¹ K⁻¹ against 3nR ≈ 99.8 J mol⁻¹ K⁻¹ is reasonable (calculation).

**Claims affected.** C-08, C-09, G-11.

**What would close it.** The magnetic Cp (or entropy) after a lattice subtraction, and one consistent interpretation.

## Topic 8: Comparison across the FeRuMnX series

**What the paper does.** Only FeRuMnGe was made and measured here. All FeRuMnSi and FeRuMnGa values come from refs. [9] and [12] (Table I). The comparison links disorder, exchange and ground state across the three compounds (Sec. III G).

**What standard practice requires.** Comparable samples and one disorder metric for all members. Same-method calculations for each compound. Control of other variables (lattice parameter, electron count, preparation).

**Assessment.** Sound: the Ga values in Table I agree with ref. [12] [C-001]. Gap: there is no disorder metric for any compound, and under the paper's B2 model ref. [12]'s neutron occupancies would make FeRuMnGa more disordered than FeRuMnGe (G-02). There are no calculations for Si or Ga (G-05). Si and Ge are isoelectronic but differ in lattice parameter by 2% (G-09). The tabulated T0 for FeRuMnSi also exceeds its Tf (Q-22), so the VF comparison may share the problem of Topic 5.

**Claims affected.** G-02, G-05, G-06, G-07, G-08, G-09, G-12.

**What would close it.** Occupancies for each compound by the same technique; a disorder series of one compound; Jij for all three.

## Topic 9: Availability, uncertainties and sample identity

**What the paper does.** There is no data or code statement. Uncertainties are given for a few quantities (a, zν′, β, Ea/kB, T0) but not for Tf, Tg, τ0, µeff, θP or the moments. The samples were "annealed at 1073 K for three and five days", without saying which was measured (Q-18). The ac range is 50–85 K in the methods and 60–80 K in the caption (Q-20).

**What standard practice requires.** Data availability for the figures; uncertainties with their origin; sample identity for each dataset.

**Assessment.** Gap. The missing uncertainties on Tf and Tg hide the fragility of the ac-dynamics parameters (Topic 5). Readers cannot redo the fits without the data.

**Claims affected.** D-02, D-05, D-12, F-03, A-05.

**What would close it.** A data deposit for Figs. 1 and 4–7 with Tf(ν) tables; uncertainties throughout; sample labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind results available | departs | Topic 9 |
| P-2 | Analysis repeatable from description | departs | Topics 1, 2, 5; E-01 |
| P-3 | Headline quantities carry uncertainties | departs | Topic 9; D-02, E-02, F-03 |
| P-4 | Uncertainties propagated (Tg, ν0) | departs | Topic 5; D-05, D-08 |
| P-5 | Calibration, mass, demagnetization | departs | Topic 4; E-01 |
| P-6 | Null where glass signature absent | departs | Topic 6; E-03 |
| P-7 | Analysis choices fixed beforehand | not enough detail to tell | Topic 5; D-05 |
| P-8 | Ordinary alternatives tested | departs | Topics 6, 8; D-11, G-09 |
| P-9 | Abstract matches results in scope | departs | G-09, G-10, G-12; F-08 |
| P-10 | Independent measurements per headline | departs | Topic 1; A-04, G-09 |
| P-11 | Values beyond established limits | departs | Topics 4, 5; D-08, E-01 |
| P-12 | Values and units consistent | departs | Topics 2, 4; F-01, B-10 |
| P-13 | Derived numbers recomputable | departs | D-03, D-10, F-03, G-06 |
| P-14 | Figures show what text says | departs | Topics 4, 5; F-03, D-08, E-01 |
| P-15 | Raw-to-value steps described | departs | Topic 5; D-02 |
| P-16 | Robust to processing choices | departs | Topic 5; D-05, C-06 |
| P-17 | Number and identity of samples | departs | Topic 9 |
| P-18 | Fit errors match scatter and points | departs | Topic 5; D-05, E-02 |
| P-19 | Order quantified; second technique | departs | Topic 1; A-04, A-05 |
| P-20 | Tf defined; S vs canonical values | departs | D-02, D-04 |
| P-21 | Tg fixed or fitted with uncertainty | departs | Topic 5; D-05 |
| P-22 | VF in proper form, T0 < Tf | departs | Topic 5; D-08 |
| P-23 | Glass-specific tests used | departs | Topic 6; D-11, E-03 |
| P-24 | Random disorder modelled by averaging | departs | Topic 2; B-10 |
| P-25 | Heisenberg convention stated | departs | Topic 3; B-04 |

## Effect on verdicts

No verdict changed.
