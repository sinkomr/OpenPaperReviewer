# Group C: Extended three-temperature model and its outputs

Re-read: Sec. III C, III E; Eq. (4); Figs. 4, 6 (Fig. 6 at 250 dpi); SM Sec. II A-D, IV.

### C-01: Only B and C are not taken from the literature

**Claim (verbatim).** "In Eq. (4), we use previously reported parameters [19, 23, 44–58] except for the recombination coefficients B and C." (Sec. III C, p. 6)

**Internal evidence.** SM II lists the eTTM inputs. Several come from the literature: Gep = 1.44e17 W m⁻³ K⁻¹ (from a study of polycrystalline Si, [47] [C-009, record only]), τep ≈ 0.3 ps [23], τpl ≈ 10 ps, Cl = ρcp = 2200 × 850 = 1.87e6 J m⁻³ K⁻¹, and kl = 1.6 W m⁻¹ K⁻¹. Others are not reported values. Ce "although not explicitly measured or reported, was approximated as Ce = τep Gep = 4·10⁴ J m⁻³ K⁻¹". Cp is set to 10% of Cl. The mobility law µ = µd + a(Te − Tl), with a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹, has no cited source. The model as a whole also uses quantities fitted or chosen by the authors: CBF (fitted), EF = 2.8 eV, the CS(t) form, and the per-delay scaling factors floated in Figs. S4/S7 (SM III). I recomputed µe = eτD/m* = 7.33 cm² V⁻¹ s⁻¹ from m* = 0.12 m0 and τD = 0.5 fs, which agrees with the SM.

**Literature.** I checked only the records of the cited sources (Phase 1), not their content for these values.

**Alternatives.** Not applicable (a statement about method).

**Standard practice.** All fixed and chosen parameters should be listed with their sources, and the sensitivity of the extracted B and C to them shown (P-36). The SM gives the list, which is good practice. It shows no sensitivity analysis.

**Strongest reading.** The thermal and coupling constants come from the literature. Ce, Cp, the mobility slope, and the band-filling and Smith-parameter forms are the authors' choices.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Sec. II A-C, III A-B
- **Would settle it:** a table of every eTTM and spectral parameter, marked as literature, estimated or fitted, with the change in B and C when each estimated one is varied.

### C-02: One-dimensional transport is adequate

**Check.** The pump FWHM is 767 µm and the probe FWHM is 63 µm. At the probe's half-width the pump intensity is exp(−4 ln2 (31.5/767)²) = 0.995 of its centre value, so the lateral uniformity holds to ~0.5%. Fig. 6(b) gives LD < 100 nm, which is far below 63 µm. I also recomputed the quoted spot areas: π/4 × 0.0767² / cos 7° = 4.66e-3 cm² and π/4 × 0.0063² / cos 15° = 3.23e-5 cm². Both agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Carrier lifetime ~10 ps near the surface

**Check.** Near the surface Fig. 6(c) gives N ≈ 7e18 cm⁻³. With Table II, τc⁻¹ = 1e5 + 1.3e-9 × 7e18 + 1.5e-27 × (7e18)² = 9.1e9 + 7.35e10 ≈ 8.3e10 s⁻¹, so τc ≈ 12 ps. That is consistent with "approximately 10 ps". The value inherits whatever uncertainty B and C carry (E-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Hot-carrier cooling within the first picosecond

**Claim (verbatim).** "As expected, our modeling indicates that this process primarily occurs within the first picosecond due to strong coupling with the phonon subsystem (Gep)." (Sec. III C, p. 6)

**Internal evidence.** The cooling time is an input, not a result. SM II A sets τep = Ce/Gep ≈ 0.3 ps, and I get 4e4/1.44e17 = 0.28 ps. Fig. 6(a) does show ΔTe falling within ~1 ps, but only because that input was chosen. The model is compared with data at 1 ps and later (Fig. 5e; SM Figs. S2-S7 start at 1 ps). No comparison in the sub-picosecond window is shown, and the IRF and chirp treatment are not described (P-28, P-38).

**Literature.** The paper cites [23], [45] for sub-ps cooling. Only their records were checked.

**Alternatives.** Any τep between ~0.1 and ~1 ps would give the same picture at ≥ 1 ps. The data shown do not distinguish them.

**Standard practice.** To claim a sub-ps timescale, one fits the sub-ps data with the IRF included.

**Strongest reading.** The model adopts a literature sub-ps cooling time. That choice is consistent with the data from 1 ps onwards.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Sec. II A; Fig. 6(a); SM Figs. S2-S7 time axes
- **Would settle it:** model-versus-data comparison for 0.1-1 ps delays, with the instrument response included.

### C-05: Electron temperature elevated over ~100 ps

**Claim (verbatim).** "Importantly, the electronic temperature remains elevated over a timescale of 100 ps due to the relatively slow rate of decay of the optical phonon population [63]." (Sec. III E, p. 9)

**Internal evidence.** In Fig. 6(a), ΔTe peaks at ~12 K and then sits at ~3.5 K from 1 to ~30 ps, locked to ΔTp. Both relax to ΔTl ≈ 1 K by ~200 ps. That is what the model does with Ce = 4e4 J m⁻³ K⁻¹ (SM II A). This Ce is about 280 times the heat capacity of the photoexcited carriers themselves (3/2 N kB = 1.5 × 7e24 × 1.381e-23 ≈ 145 J m⁻³ K⁻¹ at N = 7e18 cm⁻³). For a carrier gas, 0.666 eV of excess energy per carrier (Es = 2.384 eV, Eg = 1.7185 eV) corresponds to ~5000 K, not ~12 K. So Te in this model is an energy-bookkeeping variable with a large assumed heat capacity. A "temperature" a few kelvin above the lattice does not show that carriers stay hot. In the model, "elevated" means a few kelvin.

**Literature.** The support cited, [63] [C-008, record only], is by its title a perspective on carrier cooling in lead-halide perovskites. Whether a hot-phonon bottleneck there transfers to a-Si:H is not argued.

**Alternatives.** Carriers may have fully thermalized into tail states within ~1 ps, with the slow optical-phonon population only heating the lattice. In the model this would make no difference to the optics except through the imposed links of µ and CS to Te/Tp.

**Standard practice.** A claim of long-lived hot carriers is normally backed by a direct probe of carrier energy (e.g. high-energy tail of PL, or spectral shape of the free-carrier response) (P-13, P-31).

**Strongest reading.** In the model, Te follows Tp, which stays ~3 K above the lattice for tens of ps. No evidence is given that the carriers' energy distribution remains hot.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); SM Sec. II A
- **Would settle it:** a measurement of the carrier energy distribution at 10-100 ps, or a fit showing the data require a Te-dependent response beyond ~5 ps.

### C-06: "We observe" a time-dependent diffusion coefficient

**Claim (verbatim).** "Hence, we observe a time-dependent diffusion coefficient (D), directly linked to the carrier mobility." (Sec. III C, p. 6)

**Internal evidence.** D(t) is not observed. It is imposed. SM II C sets µ = µd + a(Te − Tl), with a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹, bounded to 1-7.3 cm² V⁻¹ s⁻¹, and D follows from the Einstein relation (SM Eq. S3). I recomputed Fig. 6(b) from this. At ΔTe ≈ 12 K, µ ≈ 7 gives D ≈ 7 × 0.0254 cm²/s ≈ 18 nm²/ps. At ΔTe − ΔTl ≈ 3.5 K, µ ≈ 2.75 gives D ≈ 7.0 nm²/ps. At the floor µ = 1, D ≈ 2.5 nm²/ps. These match the three levels of the red curve. No measurement sensitive to transport separately (e.g. thickness-, wavelength- or grating-dependent kinetics) is used to test D(t), and no fit with constant D is compared (P-6, P-12).

**Literature.** The bounds µd ~ 0.1-1 and µe > 5 cm² V⁻¹ s⁻¹ are cited to [11], [12], [59]. Records only.

**Alternatives.** A constant D, or no diffusion at all, may reproduce the depth-integrated R/T equally well. That would mean D(t) is not identified by these data. Nothing in the paper excludes this.

**Standard practice.** To report a time-dependent transport coefficient, one shows that the data constrain it, for example by comparing nested models (P-35).

**Strongest reading.** The model contains a D(t) built into its assumed mobility law.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Sec. II C, Eq. (S3); Fig. 6(b)
- **Would settle it:** a fit comparison with D held constant (and D = 0), showing whether the data reject it.

### C-07: Diffusion length dips then grows

**Check.** Fig. 6(b) shows LD falling from ~19 nm at 0.1 ps to ~12 nm at ~1 ps and rising to ~85 nm at 2000 ps, as stated. A rough recomputation gives values of the same order: √(18 nm²/ps × 12 ps) ≈ 15 nm early near the surface, and √(2.5 × 1900) ≈ 69 nm at ~2 ns for N ≈ 3e17 cm⁻³. As a description of the model output this stands. Its physical meaning inherits C-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Optical phonons 1-10 ps; lattice heating beyond 100 ps

**Check.** The SM inputs give τpl = Cp/Gpl = 1.87e5/1.87e16 = 10 ps. Fig. 6(a) shows ΔTp rising over 1-10 ps and ΔTl reaching ~1 K by ~100-200 ps, as stated. This is the behaviour of the chosen constants, as the claim (a model statement) says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (diffusion part of F-03, F-05), C-05
- Registry changes made in this phase: none
