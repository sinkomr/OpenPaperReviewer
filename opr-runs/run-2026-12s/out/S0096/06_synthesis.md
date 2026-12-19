# Review of "Anomalous temperature dependence of the band gap in TiNCl"

| | |
|---|---|
| Paper | arXiv:2611.20499, version v1 (16 Nov 2026), with the ancillary Supplemental Material |
| Notices on the paper | none found (arXiv listing opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: the outside sources behind the findings were read at abstract level only, and the sources listed as unverified in Appendix B (C-006 to C-010, C-012 to C-014, C-017 to C-019) were confirmed as records at most, or not looked up, and not opened.

## 1. Summary

The paper reports PL from a pressed TiNCl pellet between 6 and 300 K and extracts a "band gap" by fitting a thermally broadened Boltzmann edge. The fitted gap falls by about 4 meV between 6 and about 40-50 K, then rises by about 26 meV to 300 K. Powder XRD (5.7-300 K) and PBE calculations at the measured lattice parameters give a thermal-expansion contribution of about −1.4 meV, so expansion does not account for either the fall or the rise. A two-oscillator Bose-Einstein fit reproduces the curve, and the fitted effective energies (8.9 and 1.2 meV) are matched with features of a calculated phonon density of states. What holds: the high-temperature rise (seen in the raw PL peak, the fitted edge and the diffuse-reflectance edge), the exclusion of thermal expansion, and the lattice data. What does not yet stand as written: the 4 meV low-temperature dip as a property of the gap (no uncertainties, one pellet, about half of it comes from the model's thermal-offset assumption), and the assignment of the two fitted oscillators to specific phonon groups (E1 is loosely set, E2 not set at all, and no electron-phonon coupling or isotope test is made). The single most important reason is that the headline quantities rest on a five-parameter fit to about 18 uncertainty-free points of a fitted spectral parameter.

**In plain language.** The authors shine a laser on a TiNCl pellet and watch the colour of its glow change with temperature. Above about 50 K the glow shifts clearly to higher energy, and they show that the crystal's expansion cannot be the reason. At the lowest temperatures there is a much smaller shift in the other direction (a few thousandths of an electron-volt), which is hard to separate from the way the data were analysed. Their picture, that two groups of lattice vibrations pull the energy in opposite directions, is reasonable but is matched to the calculation by closeness of numbers, not by a test.

## 2. What the paper establishes

- Structure and expansion (A-03, A-04, C-01, C-02): no extra peaks or jumps in 11 patterns between 5.7 and 300 K; ΔV/V = 0.84 % with the c axis expanding about 0.64 % and a, b about 0.1 %; the volume is flat to ± 0.05 % below 40 K. The numbers recompute from Table S1 and the Appendix fit reproduces them.
- The PL spectra (B-01, B-02): the PL peak moves from ≈ 1.273 to ≈ 1.32 eV between 6 and 300 K, and by eye a peak redshift of ≈ 1.3 meV occurs between 6 and 30-35 K.
- Thermal expansion (C-03, C-04): the calculated gap at the measured lattice changes by ≈ −1.4 meV against the observed +26 meV, and no lattice change exists where the dip is. The conclusion holds even if the PBE sensitivity is wrong by several times.
- Model form (D-01, D-03, D-05): the two-term Bose-Einstein curve fits the data within ≈ 1 meV, one term cannot give a dip, and the authors say plainly that E2 is an effective scale.
- Calculation (E-01 to E-07): the PBE gap, the phonon spectrum without imaginary modes, a Cl-dominated double peak at 10-11 meV and a small DOS spike at 1.2 meV, and the comparison with E1 and E2 are as described.
- Role of electron-phonon renormalization (F-01): by exclusion of expansion it is the expected cause of the rise above 50 K; the abstract words it as a suggestion.
- Contrast and precedent (B-06, F-05, F-06): a monotonic decrease is the usual behaviour, and the cited CuCl and chalcopyrite papers do describe anomalous Eg(T) with opposite-weight oscillators.

Done well: measuring lattice parameters at each temperature and using them in the calculation; the Appendix fit that checks the volume against a Bose-Einstein form; the stated caution about E2; the supplement with the fits at six temperatures, the excitation dependence and the lattice table.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ≈ 4 meV low-temperature dip rests on an untested emission model (B-04, B-05)

What is wrong. Eg is a fit parameter of a thermal-edge model whose assumptions (free carriers thermalized at the lattice temperature, no localized or bound emission) are not tested. At 6 K kBT = 0.5 meV is far below the ≈ 12-15 meV width, and the model places the peak above Eg by about 0.5 meV at 6 K and about 2 meV at 30 K (calculation for Gaussian widths of 5-9 meV). The raw peak moves by 1.3 meV (Fig. 1c), the fitted Eg by 3-4 meV (Fig. 3), so about half of the dip is the assumed thermal offset. Eg has no error bar, the dip has ≈ 12 points of ≈ 1 meV scatter, one pellet and one cool-down are described, laser heating at ≈ 3 mW in a pressed pellet is not examined (A-02), b(T) and the 10-40 % low-energy shoulder are not shown or modelled (B-03), and F(R) exists at 6 and 300 K only with a ± 5 meV edge (Fig. 2). The decrease-then-increase pattern is the first half of the S-shaped peak shift known for localized emission, in which the width narrows while the peak redshifts (C-001; C-002). Nonmonotonic Eg(T) is real in other materials (C-003, C-004), so the effect is plausible; the question is whether this pellet's PL measures it. The rise above 100 K is not affected.

What would resolve it. Eg with fit uncertainties, b(T), carrier temperature fitted; a second pellet and a warming run; excitation spectra or F(R) at 6-100 K; PL width and intensity against T.

#### I-2: The fitted oscillator energies and their assignment to phonon groups are not constrained or tested (D-02, F-02, F-03, F-04)

What is wrong. Table I gives E1 = 8.93 and E2 = 1.24 meV with no uncertainty. The two terms nearly cancel at 300 K (+104 and −62 meV). In a calculation using noise-free model data at 19 temperatures mimicking Fig. 3 with σ = 1 meV (assumptions stated in D-02), E1 is only known to ≈ 4-12 meV (7-11 meV if E2 is fixed), and E2 is unconstrained from near 0 to ≈ 6 meV, with A2 from −1 meV to below −200 meV at equal fit quality. The paper acknowledges that E2 is an effective scale (D-05) but the abstract and Table I give 1.2 meV as a characteristic phonon energy. The match to the DOS is a numerical proximity: E1 lies 1-2 meV below a Cl double peak at 10-11 meV (the "ab initio E1 = 10.6 meV" is the minimum between its peaks), a Ti/Cl peak at 23-24 meV is unmentioned although modes to ≈ 25 meV contribute above 100 K, and the "pronounced" 1.2 meV DOS peak is a spike 30 % above a continuum of low-energy states (Fig. 7b). No electron-phonon coupling is calculated (left to future work, p. 6) and no isotope or Raman test is made, as C-003 did for CuCl. An order-of-magnitude check (F-02) shows the assignment is plausible, not that it is established.

What would resolve it. The fit covariance and a profile of χ² against E1 and E2; points between 50 and 100 K; 35Cl/37Cl isotope substitution or a mode-resolved electron-phonon calculation; the van der Waals treatment of the interlayer phonons.

## 4. Minor and cosmetic points

- A-02: the weak-excitation test is shown at 15 K only and the line in SM Fig. S2(b) is a guide to the eye fitted to five points; spectral shape is not quantified.
- B-03: the fit window and residuals are not given; the model omits the low-energy shoulder at all temperatures.
- D-04: opposite signs follow from the BE form; they do not by themselves show two electron-phonon contributions.
- D-06: the Appendix statement that E_eff differs from E1 and E2 and is "consistent with" an electron-phonon interpretation tests nothing; no outcome is stated that would count against it.
- G-01: the claim that the optical properties of TiNCl are largely unexplored was not checked by a full literature search.
- The text says the minimum is "near 50 K" (abstract, p. 4); the fit in Table I places it at ≈ 41 K, and the lowest plotted point is at 50 K, the last before the gap to 100 K, so the data do not fix the position of the minimum.
- Table I lists "ab initio E1 = 10.6 meV", the minimum between two DOS peaks (Fig. 6 caption), and E2 = 1.24 meV in both rows.
- No data or code availability statement; the PL spectra and fitted parameters are not deposited.
- Fig. 1(c) shows guide lines for the peak shift but no peak positions; Fig. 3 has no error bars on Eg or on the DFT points; the 6 K F(R) spectrum is very noisy below 1.28 eV.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[14] (CuCl) and [30] (chalcopyrites) support their use: the abstracts describe two opposite-weight oscillators for anomalous Eg(T), and the chalcopyrite order is reversed (C-003, C-004); both tested or compared their assignments (isotope shifts; DOS correlation), the first by a measurement the TiNCl paper does not make. [32] supports the Fan and Debye-Waller statement (C-005). [11] was confirmed as a record only (C-006); the comparison it supports is general knowledge and the other abstracts are consistent with it. [16] and [31] were confirmed as records and not opened (C-009, C-008). Two sources the paper does not cite, on S-shaped PL shifts from localization (C-001) and band-tail blue shifts (C-002), were read at abstract level and underlie the alternatives in I-1. The 18 records looked up in Phase 7 (authors, title, venue, year and identifier) matched; none carries a notice. [12] is a book chapter without identifier and was not looked up (C-019).

## 7. Methods

Sound: lattice parameters with uncertainties from refinement at 11 temperatures, with the volume recomputing from the table and reproduced by the Appendix fit; the use of the measured lattice at each temperature in the DFT test; the explicit offset in Eq. (1); the supplement showing the fits at six temperatures and the excitation dependence. Gaps: the PL line-shape model (Eg and b not separable at low T, carrier temperature not fitted, low-energy side unmodelled), absorption edges at two temperatures only, one pellet, no uncertainties on Eg or on the BE parameters, thin coverage between 50 and 100 K, DFT without a stated van der Waals treatment or a functional check, no data deposit.

## 8. What would settle the open questions

1. The smallest set that would resolve I-1: Eg(T) with fit uncertainties, b(T) and a fitted carrier temperature, on a second pellet and on cooling and warming, plus F(R) or PL-excitation spectra at 6, 20, 40, 60 and 100 K with a stated edge fit.
2. PL width and integrated intensity against T and a power series at 30-50 K, to separate localization or heating from an intrinsic shift.
3. Resolving I-2: the covariance of the BE fit and the Δχ² profile for E1, E2; additional points at 50-100 K.
4. 35Cl/37Cl (and 14N/15N) isotope substitution of the PL gap, or a first-principles mode-resolved electron-phonon renormalization, with the interlayer phonons recomputed with a stated dispersion correction; low-temperature Raman or neutron data for the 1-2 meV and 10-11 meV modes.
5. A hybrid-functional check of the strain sensitivity of the gap, with an uncertainty on Eg^calc.
6. A data deposit of the spectra and fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: PL emission is interband; Eg from PL tracks the gap | established in part |
| B-05: Eg falls, has a minimum near 50 K, then rises | established in part |
| B-06: contrast with the monotonic decrease in conventional semiconductors | established |
| C-04: thermal expansion negligible | established |
| D-02: fitted E1 = 8.9 meV, E2 = 1.2 meV | established in part |
| E-04: E1 near a Cl-dominated band in the DOS | established |
| E-05: E2 close to the 1.2 meV DOS peak | established |
| F-01: electron-phonon interactions play an important role | established |
| F-02: low-/higher-energy phonons drive the decrease/increase | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Samples made by the route of [16] | 1 | Supported | none | Medium |
| A-02 | PL excitation in the weak, linear regime | 2 | Partially Supported | Minor | Medium |
| A-03 | No structural transition 5.7-300 K | 1 | Supported | none | Medium |
| A-04 | Lattice expansion largest along c | 1 | Supported | none | High |
| B-01 | PL blueshift at higher T | 1 | Supported | none | High |
| B-02 | Small PL redshift at the lowest T | 2 | Supported | none | Medium |
| B-03 | Convolution model reproduces the PL | 2 | Partially Supported | Minor | Medium |
| B-04 | PL-edge/F(R) match shows interband emission | 2 | Partially Supported | Major | Medium |
| B-05 | Eg(T) has a minimum near 50 K | 3 | Partially Supported | Major | Medium |
| B-06 | Contrast with monotonic decrease in conventional semiconductors | 2 | Supported | none | Medium |
| C-01 | Relatively small thermal expansion | 1 | Supported | none | High |
| C-02 | One-oscillator fit of ΔV/V: E_eff = 20.1 meV | 1 | Supported | none | High |
| C-03 | DFT gap at measured lattices hardly changes | 2 | Supported | none | Medium |
| C-04 | Thermal expansion negligible | 2 | Supported | none | Medium |
| D-01 | Two-oscillator model reproduces Eg(T) | 2 | Supported | none | Medium |
| D-02 | Fitted E1 = 8.9 meV, E2 = 1.2 meV, A1, A2 | 2 | Partially Supported | Major | Medium |
| D-03 | A single BE term cannot give a dip | 1 | Supported | none | High |
| D-04 | Dip is competition of two opposite-sign terms | 2 | Partially Supported | Minor | Medium |
| D-05 | E2 is an effective scale | 1 | Supported | none | High |
| D-06 | E_eff differing from E1, E2 is consistent with e-ph | 1 | Unsupported | Minor | High |
| E-01 | PBE gap 0.623 eV against 1.27 eV | 1 | Supported | none | Medium |
| E-02 | Band structure agrees with [31] | 1 | Supported | none | Low |
| E-03 | Stable phonons without imaginary frequencies | 1 | Supported | none | Medium |
| E-04 | E1 near the Cl double peak in the DOS | 2 | Supported | none | Medium |
| E-05 | E2 close to the 1.2 meV DOS peak | 2 | Supported | none | Medium |
| E-06 | Double peak is Cl-dominated | 1 | Supported | none | High |
| E-07 | No other prominent DOS features in range | 1 | Supported | none | Medium |
| F-01 | Electron-phonon interactions play an important role | 2 | Supported | none | Medium |
| F-02 | Low-/higher-energy phonons drive decrease/increase | 3 | Partially Supported | Major | Medium |
| F-03 | E1 represents the Cl-dominated modes | 2 | Unsupported | Major | Medium |
| F-04 | E2 reflects acoustic phonons at the 3D-2D crossover | 2 | Unsupported | Major | Medium |
| F-05 | Fan and Debye-Waller description | 1 | Supported | none | Medium |
| F-06 | Precedents in CuCl and chalcopyrites | 1 | Supported | none | Medium |
| G-01 | Optical properties of TiNCl largely unexplored | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cho et al., Appl. Phys. Lett. 73, 1370 (1998), "S-shaped" temperature-dependent emission shift (not cited by the paper) | abstract | confirmed |
| C-002 | Eliseev et al., Appl. Phys. Lett. 71, 569 (1997), blue temperature-induced shift and band-tail emission (not cited by the paper) | abstract | confirmed |
| C-003 | Göbel et al., Phys. Rev. B 57, 15183 (1998) = ref. [14] | abstract | confirmed |
| C-004 | Bhosale et al., Phys. Rev. B 86, 195208 (2012) = ref. [30] | abstract | confirmed |
| C-005 | Allen and Cardona, Phys. Rev. B 23, 1495 (1981) = ref. [32] | abstract | confirmed |
| C-006 | Cardona and Kremer, Thin Solid Films 571, 680 (2014) = ref. [11] | metadata | unverified |
| C-007 | Makuła et al., J. Phys. Chem. Lett. 9, 6814 (2018), band gaps from UV-Vis spectra (benchmark for P-27) | metadata | unverified |
| C-008 | Yin, Ylvisaker, Pickett, Phys. Rev. B 83, 014509 (2011) = ref. [31] | metadata | unverified |
| C-009 | Tanaka et al., Mater. Res. Bull. 153, 111896 (2022) = ref. [16] | metadata | unverified |
| C-010 | O'Donnell and Chen, Appl. Phys. Lett. 58, 2924 (1991) = ref. [13] | metadata | unverified |
| C-011 | Perdew, Burke, Ernzerhof, Phys. Rev. Lett. 77, 3865 (1996) = ref. [21] (PBE) | abstract | confirmed |
| C-012 | Yamanaka et al., Nature 392, 580 (1998) = ref. [1] | metadata | unverified |
| C-013 | Tanaka, Kataoka, Yokoya, Condens. Matter 7, 33 (2022) = ref. [3] | metadata | unverified |
| C-014 | Kasahara et al., Physica C 514, 354 (2015) = ref. [4] | metadata | unverified |
| C-015 | Kataoka et al., J. Phys. Soc. Jpn. 88, 104709 (2019) = ref. [9] (photoemission, G-01) | abstract | confirmed |
| C-016 | Sugimoto et al., Low Temp. Phys. 49, 870 (2023) = ref. [10] (STM/STS, G-01) | abstract | confirmed |
| C-017 | Tanaka and Hirao, Materials 19, 2998 (2026) = ref. [17] | metadata | unverified |
| C-018 | Allen, Mod. Phys. Lett. B 34, 2050025 (2020) = ref. [33] | metadata | unverified |
| C-019 | Cardona and Gopalan, Progress in Electron Properties of Solids 10 (1989) = ref. [12] | none | unverified |

## Appendix C: Limits of this review

- Outside sources were read at abstract level (via the OpenAlex record of each DOI); no full text was opened. Statements resting on the unverified sources are marked as such: B-06 (C-006; Medium confidence), E-02 (C-008; Low), A-01 (C-009; Medium), the benchmark for P-27 (C-007), the GaAs thermal-expansion precedent cited by the paper in C-04 (C-010) and the Fan/Debye-Waller statement's second source (C-019, F-05). No Critical finding or Contradicted verdict exists.
- G-01 (the optical properties of TiNCl are largely unexplored) was not checked against a systematic literature search; the verdict is Cannot Evaluate.
- The PL spectra, the fitted Eg values and the DFT inputs were not available; values were read from figures at 300 dpi with ± 0.5 meV (Fig. 3) to ± 5 meV (Fig. 2 edges) uncertainty. The profile calculation in D-02 uses synthetic data at assumed temperatures and an assumed σ = 1 meV; it estimates how well data like Fig. 3 could constrain the parameters and is not a refit of the paper's data.
- The offset between peak and Eg (B-05) was computed for assumed Gaussian widths of 5-9 meV; the actual fitted b is not reported.
- The strain sensitivity of the PBE gap and the statement that PBE underestimates gaps were not checked in a source in this run.
- No DFT calculation was repeated and the Rietveld refinements were not repeated.
