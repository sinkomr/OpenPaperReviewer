# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and structure

**What the paper does.** Flashed Nb(110), half a monolayer of Co, STM at 4.2 K, atomic resolution, LEED, DFT relaxation (Figs. 1, 2, App. A, B).

**What standard practice requires.** Real-space and reciprocal-space agreement on the periodicity; energies of competing structures if a ground state is claimed.

**Assessment.** Sound for the (3×1) periodicity. Gap: one DFT cell only. The tight-binding lattice is an ideal triangle with l = 2.48 Å (area 5.31 Å² per site), while the relaxed cell has 5.78 Å² per Co (reviewer's calculation from App. A); this is a minor idealization.

**Claims affected.** A-01 to A-04.

**What would close it.** Formation energies of alternative arrangements.

## Topic 2: Magnetism

**What the paper does.** SKKR couplings and spin dynamics give in-plane FM along [001] (Sec. 2.1).

**What standard practice requires.** A measurement of the direction when a conclusion depends on it; spin-resolved STS on Fe/Nb(110) is an example [C-005].

**Assessment.** Gap: no magnetic measurement. The 0.013 meV/atom in-plane preference comes with no convergence test; the nodal argument needs only an in-plane direction, which is favoured by 0.304 meV/atom. The two first-principles codes agree on the moment (1.31 and 1.35 µB).

**Claims affected.** A-05, A-06, E-01, E-03.

**What would close it.** Spin-resolved STS, XMCD or MOKE.

## Topic 3: Tunneling spectroscopy and energy resolution

**What the paper does.** Nb tip, 300 mK, lock-in with 80 µV r.m.s. modulation, Vstab = 4 mV (Methods 4.1, 4.2).

**What standard practice requires.** A modulation well below the feature width; the resolution quoted with the modulation included. The instrument's own resolution figure is about 100 µeV [C-004].

**Assessment.** Sound: superconducting tip, raw and processed spectra both shown, clean-Nb reference, five islands and one spatial map series. Gap: the modulation broadens by about 0.2 meV (FWHM √3·√2·80 µV), comparable to the structure at ±0.1–0.15 meV. Edge and centre are set-point normalized, a caveat for intensity comparisons.

**Claims affected.** B-01, B-05, B-06, B-08.

**What would close it.** Spectra at a few µV modulation.

## Topic 4: Deconvolution

**What the paper does.** Discretized SIS integral, approximate matrix inverse, Dynes tip with Γ = 10⁻³ meV, Δtip = 1.43 meV (Eqs. (4)–(8)).

**What standard practice requires.** Stated regularization, validation on a substrate spectrum, sensitivity to tip parameters. Deconvolution is used in the field [C-010].

**Assessment.** Gap: none of these. The substrate output has negative values and a bump at zero energy (Fig. 4d), and the modulation is not in the kernel.

**Claims affected.** B-02, B-03, B-05.

**What would close it.** Regularized deconvolution or a forward fit, with parameter variation and the substrate as control.

## Topic 5: Modelling and its link to data

**What the paper does.** Analytic 2×2 model (symmetry, nodes, tilt) and a tuned tight-binding model (Figs. 3, 6, D2, D3).

**What standard practice requires.** Parameters fixed independently where a material prediction is made, and a signature that differs between candidate phases.

**Assessment.** Sound: the symmetry argument and parity of d; the paper states that the tight-binding parameters are tuned, and shows variations without and with stronger spin–orbit coupling. Gap: the double peak appears without spin–orbit coupling, so it does not test the Weyl interpretation; no visible edge states for the main parameters. With the fitted parameters eight of the ten nodes are type II (reviewer's calculation, C-07), against the type-I statement of Sec. 1. Eq. (C5) has two algebra errors. The Fig. D3 caption refers to panels g–i that do not exist and assigns a–c, d–f where the text uses a,b / c,d / e,f.

**Claims affected.** C-05, C-07, D-01, D-03, D-05, E-01, E-02, E-04.

**What would close it.** A prediction that depends on tilt or point nodes, tested.

## Topic 6: Replication and data availability

**What the paper does.** Five islands for point spectra, one island for maps, one preparation for the 300 mK data.

**What standard practice requires.** Statement of independent preparations and tips; data availability.

**Assessment.** Gap: preparations and tips not stated as repeated; no data or code availability statement seen.

**Claims affected.** B-05.

**What would close it.** A second preparation and tip; deposited spectra and deconvolution code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 4 |
| P-3 | Uncertainties on energies | departs | B-05 |
| P-4 | Tip gap, temperature, modulation | departs | Topics 3, 4 |
| P-5 | Control for the effect | departs | E-01; only bare Nb |
| P-6 | Alternatives measured | departs | E-01, E-04 |
| P-7 | Processing described | not enough detail to tell | Topic 4 |
| P-8 | Raw data shown | complies | Fig. 4b,c |
| P-9 | Robustness to processing | departs | Topic 4 |
| P-10 | Evidence proportional | departs | E-01, E-02 |
| P-11 | Independent evidence | departs | E-01 |
| P-12 | Conclusions match results | departs | E-03 |
| P-13 | Instrumental limits | departs | B-01 |
| P-14 | Consistency of samples, values | complies | Extraction, section 4 |
| P-15 | Numbers recompute | departs | C-05 |
| P-16 | Figures match text | departs | B-03, B-09, B-11, D-01 |
| P-17 | Separate data in panels | complies | Figs. 4, 5 show no repeated traces seen |
| P-18 | Sample size stated | departs | Topic 6 |
| P-19 | Choice of positions | not enough detail to tell | B-06 |
| P-20 | Scatter fits measurement | not enough detail to tell | Topic 6 |
| P-21 | Modulation against feature width | departs | B-01 |
| P-22 | Deconvolution on clean Nb | departs | B-02 |
| P-23 | Set-point effects | departs | B-06 |
| P-24 | Magnetization measured | departs | A-06 |
| P-25 | Anisotropy robustness | not enough detail to tell | A-05 |
| P-26 | Edge modes or dispersion | departs | E-01 |
| P-27 | Trivial alternatives excluded | departs | E-01 |
| P-28 | Discriminating, independent model | departs | E-02, C-07 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 later changed C-07 and E-02 (see 07_verification.md).
