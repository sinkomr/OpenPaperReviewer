# Group C: Dispersion model and extraction of the phase stiffness

### C-01: Quantifying the velocity gives λL and ρs

**Claim (verbatim).** "Quantifying this velocity enhancement allows the extraction of London penetration depth λL , and thus ρs ." (p. 1; Abstract 4: "quantitatively encodes the phase stiffness")

**Internal evidence.** The chain is: measure v_meas = Δs/τmax; treat it as ⟨v_g⟩; invert the model ⟨v_g⟩(ρs) of Fig. S3c, built from Eq. S129 with measured ω0 and v0 (v0 from the bare flake via Eq. S130), AFM thicknesses L and h, and d = 1.54 nm. I recomputed it from Eqs. S96, S129 and S130 (work/R0011/chk2.py, chk3.py) with σ = FWHM/(2√(2 ln 2)) and |A|² = e^(−k²σ²). It gives v0 = 7.61 km/s (paper 7.58), the bare average 5.88 km/s (paper 5.90), and Fig. S3c to within about 0.15 km/s (7.49 km/s at 54.5 K against 7.62; 59.5 K for 7.62 km/s against 54.5 K). So the inversion is reproducible. Its sensitivity (anchored at 7.62 km/s): 1% in the heterostructure velocity changes ρs by about 7%; 3% in the bare velocity by about 18%; 10% in the beam width by about 15%; 5% in h or L by about 2 to 4%; doubling d doubles ρs. The paper gives no uncertainty for any input, none for ρs (Fig. 4b, d have no error bars), and the estimator bias of up to 6.5% (Fig. S2b, A-04) may or may not be applied. No independent measurement of λL on this flake is shown. Fig. 4b gives 1/λL² ≈ 10 µm⁻² (λL ≈ 310 nm) at 46 K, shorter than the λL,ab ≈ 400 nm that Colson et al. report at 0.5Tc for crystals of higher Tc by another method [C-002]; this is a difference of samples and methods and is recorded as a question (Q-8), not an error.

**Literature.** The precedent [C-001] extracted λL from spin-wave wavelength in a ferromagnet and checked it against independent nano-SQUID values, at about 3 GHz in a conventional superconductor. The present extension (antiferromagnet, cuprate flake, about 26 GHz, vortex state) has no such check.

**Alternatives.** The extracted ρs could differ from the static stiffness through finite-frequency response (D-03), vortex contributions in a parallel field, a degraded surface layer on the exfoliated flake, the choice of d, a non-Gaussian excitation profile, or a temperature-dependent bare reference. Nothing in the paper tests these.

**Standard practice.** A new penetration-depth method is validated against an established one on a comparable sample and given an uncertainty budget (P-3, P-4, P-25).

**Strongest reading.** Group-velocity changes of CrSBr magnons on BSCCO convert, through a model reproducible from the SI, into λL and ρs of the right order (ρs/k_B of tens of K to about 100 K), with relative changes well captured; the absolute scale has no stated uncertainty or independent check and could be off by tens of percent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3 to 6; SI Eqs. S96, S129, S130, Fig. S2b, Fig. S3c; Fig. 4b, d; C-001; C-002
- **Would settle it:** the same λL(T) from an independent method on the same flake (mutual inductance, microwave resonator or magnetization), and an uncertainty budget from v0, ω0, L, h, d, σ and the S2b bias.
- **Summary:** The inversion is reproducible, but no uncertainty and no independent check support the absolute ρs.

### C-02: The dispersion relation

**Claim (verbatim).** "incorporating this electromagnetic coupling into the" … "equation yields the dispersion relation" (p. 4, Eqs. 3 and 4)

**Internal evidence.** SI Secs. 1.1 to 1.4 derive Eq. 3 from the dipolar tensor, the superconductor's self-consistent field and the Landau-Lifshitz equations; I did not re-derive every step. I checked that Eq. 3 is dimensionally consistent (4ω0v0/L has units s⁻² and η/λL² is dimensionless), that η has the structure of the published form with κ → 1/λL [C-001: (kλ+1)² − (kλ−1)² e^(−2h/λ)], that the bare relation Eq. S85 (ωTωM = 2ω0v0/L) gives the paper's v0 and ω0 consistently, and that the numerical chain of C-01 reproduces Fig. S3c. The SI keeps only in-plane (ab) currents (p. 9) and shows that σ1 only enters as damping (p. 14); the dispersion used is that of the σ2 (London) response.

**Literature.** [C-001] derives the same coupling for a ferromagnet.

**Alternatives.** Not a measurement claim.

**Standard practice.** A derivation extended from a published one should reduce to it in a limit; the structure does so.

**Strongest reading.** Eq. 3 follows from the stated model (London screening, in-plane currents, magnetostatic dipolar fields) and is internally consistent; its applicability under the conditions of the data is a separate question (C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3, 4; SI Secs. 1.1 to 1.4, Eqs. S79 to S85, S129; C-001
- **Summary:** Derived in the SI, consistent in structure and units with the published precedent and reproducible numerically.

### C-03: The dispersion steepens as λL decreases

**Check.** Fig. 3c, read at 300 dpi: at k = 0, ω+ ≈ 33.7 GHz for all curves; at ky = 2 µm⁻¹, ≈ 36.8 GHz without superconductor, ≈ 37.1 GHz for λL = 600 nm and ≈ 37.8 GHz for λL = 300 nm. The slope near k = 0 therefore rises as λL falls, as stated. The calculation field and temperature are not given, and the k = 0 frequency (33.7 GHz) differs from the 26 GHz of the worked example (SI p. 24); this is a labelling question (Q-3) and does not affect the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3c shows the stated trend.

### C-04: Simulations reproduce the key features of Fig. 1f, g

**Claim (verbatim).** "The simulations reproduce the key features of the experimental results shown in Figs. 1(f,g) with λL as the only free parameter." (p. 5)

**Internal evidence.** Fig. 3d, e (Δt = 1.77 ns; bare CrSBr and λL = 300 nm) show the same qualitative pattern as the last panels of Fig. 1f, g: a lobed, a-axis-directed wavepacket that extends farther with the superconductor. There is no overlay, no propagation-front position measured on both, and only one value of λL; "key features" is not defined. The simulated frequency scale (33.7 GHz, Fig. 3c) differs from the experimental one in the SI (26 GHz).

**Literature.** Not needed.

**Alternatives.** Many models would give a farther-travelling front from a higher velocity; the figure compares pattern, not number.

**Standard practice.** A model-data comparison normally states the metric (front position, lobe angle) and the parameter used for each condition (P-16, P-18).

**Strongest reading.** The simulation reproduces the qualitative lobe pattern and the extension of the front for one value of λL; no quantitative agreement is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, g; Fig. 3d, e; p. 5
- **Would settle it:** the measured and simulated front positions against delay for the same conditions.
- **Summary:** Qualitative resemblance only; no metric and a frequency-scale mismatch.

### C-05: No adjustable parameters

**Check.** The inputs ω0, v0, L, h and d are measured or fixed and λL is obtained by inversion, so no quantity is tuned to match the data; as a statement about parametrization it is correct. It does not mean the result is free of uncertainty: the inputs carry uncertainties (the recomputation in C-01 shows large sensitivity to the bare velocity, the beam width and d), and d = 1.54 nm is a discrete modelling choice (the bilayer spacing). Those points are judged in C-01 and D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True as a statement about fitting; uncertainties are treated under C-01.

### C-06: Layer stiffness from the penetration depth

**Check.** Eq. 6, ρs = (1/λL²)(ħ²c²d/16πe²), follows from the London equation for pairs of charge 2e and a phase-gradient energy density (ρs3D/2)(∇θ − 2eA/ħc)² (SI Eqs. S122 to S128). With Λ = 2λL²/d this gives (π/2)ρs = k_BT ⇔ Λ = Φ0²/(16π²k_BT), the standard Beasley-Mooij-Orlando condition for the universal jump (derived here from Eq. 6; not read from the source). Numerically, ρs/k_B = 54.5 K corresponds to λL = 420 nm for d = 1.54 nm, and the right-hand axis of Fig. 4b (100 K ↔ about 10.5 µm⁻²) is consistent with it. d = 1.54 nm is half the BSCCO c-axis period and matches the spacing 1.5 nm used in [C-002]. The abstract of [5] was opened (C-005); its derivation was not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 6 is a correct conversion for a layer of thickness d and is consistent with the standard jump condition.

### C-07: Using Eq. 3 to obtain λL(T) across the transition, in field

**Claim (verbatim).** "we first determine λL (T ) from ⟨vg ⟩(T ) using the magnon dispersion relation of the heterostructure (Eq. 3)" (p. 5)

**Internal evidence.** Eq. 3 is the σ2-only (London) dispersion. In the SI the neglected σ1 enters through a damping term whose size relative to the λL term is σ1/σ2 (SI Eq. S80: 8πωTωMσ1η/c² multiplying the first time derivative against 2ωTωMη/λL² multiplying the frequency squared). For a normal-state in-plane conductivity of 10⁵ S/m (assumed, not from the paper) and ω = 2π × 26 GHz, σ1/σ2 stays below about 10% until ρs/k_B falls below about 2 K: harmless at the step top, relevant only at its bottom. The data are taken at 0.15 to 0.40 T with Josephson vortices present; the vortex-lattice response at 26 GHz (pinning, flux flow) is not addressed, and only in-plane currents are kept (SI p. 9). The precedent saw no vortex effects, in another system at 3 GHz [C-001]. A uniform 187 nm film is assumed.

**Literature.** [C-001] states its approximation range (kinetic inductance dominates; k²λL² ≪ 1); Eq. 4 here is the general form.

**Alternatives.** A vortex-dynamics contribution near Tc that Eq. 3 would read as superfluid stiffness.

**Standard practice.** A model used across a transition is checked against the conditions of its approximations at the transition (P-26).

**Strongest reading.** Eq. 3 is adequate for ρs well above a few K; its use through the vortex state is untested, and ρs below a few K is affected by neglected damping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. S79 to S83, p. 9, p. 14; Fig. 4; C-001
- **Would settle it:** the complex dispersion with σ1 from a two-fluid model, compared with the measured magnon damping against temperature.
- **Summary:** Neglected damping matters only at the bottom of the step; the vortex response in field is untested.

### C-08: The worked inversion at 59 K

**Check.** Fig. S3c is monotonic, with ⟨v_g⟩ rising from 5.9 km/s at ρs = 0 and passing 7.62 km/s at ρs/k_B ≈ 54.5 K (read to ±2 K), as stated; my independent recomputation gives the same shape and 7.49 km/s at 54.5 K, 1.7% lower (C-01). The numbers in the example are consistent: (9.63 − 5.50) µm / 0.541 ns = 7.63 km/s; the SI quotes 7.62 km/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The inversion in Fig. S3c is single-valued and reproduces to 1.7% in velocity.

### C-09: A contactless, local, all-optical measurement

**Check.** The descriptors are judged here and the correctness of the stiffness values in C-01. Contactless and all-optical: yes (A-07). Local: the foci are 1.4 µm wide (FWHM) lines, the separations are 5.5 to 16.5 µm and the BSCCO flake is 187 nm thick, so the value is an average over a strip a few to ten µm long and over the flake thickness; Fig. 1a (scale bar 100 µm) shows flakes tens to over a hundred µm across, so locality on the scale of a few to ten µm is plausible, though the spatial resolution is not characterised and no spatially resolved map of ρs is shown (see F-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2a; SI Sec. 6.1
- **Summary:** Contactless, all-optical and micrometre-local as described; accuracy of ρs is judged in C-01.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-03, F-01), C-02 (B-05), C-06 (D-03), C-07 (D-03)
- Registry changes made in this phase: none
