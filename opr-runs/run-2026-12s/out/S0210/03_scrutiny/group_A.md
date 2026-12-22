# Group A: Lattice response and elasticity

### A-01: peak widths unchanged

**Claim (verbatim).** "no change in width, showing that the applied stresses indeed lead to lattice parameter changes, with no measurable damage" (p.2)

**Internal evidence.** Peak shifts show that strain reaches the flake. The widths under Fc are not unchanged: split pseudo-Voigt fits to a 600 dpi render give black→blue FWHM 0.149→0.166° (800), 0.142→0.174° (8 -1 0), 0.120→0.129° (601), and the Kα1–Kα2 valleys of the blue curves are visibly filled. Under Fb widths are close to pristine.

**Literature.** Not needed.

**Alternatives.** Strain inhomogeneity under c loading, a tilt spread projected into 2θ, or render noise. The paper shows no width analysis.

**Standard practice.** Widths quoted per load, and a return to zero load (P-4).

**Strongest reading.** No obvious damage, and little broadening under b load.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Tabulated widths for each load from the raw 2D data, and an unloading scan.
- **Summary:** Peaks broaden by about 7–23 % under c load; only the b-load widths are roughly unchanged.

### A-02: shear negligible

**Claim (verbatim).** "We thus consider the contribution of shear negligible, and that the monoclinic structure is preserved during deformation." (p.3)

**Internal evidence.** Angle changes (≤0.1°) are within ±0.1° bars, so monoclinic symmetry is preserved to that resolution. The resolution is coarse compared with the strains: 0.1° is 1.7 mrad, against strains of 1–8 × 10⁻³, and the lattice lengths are sensitive to it (see A-05).

**Alternatives.** Small real β or γ drifts (the fits in Fig. 4 do slope) are not excluded.

**Standard practice.** P-11.

**Strongest reading.** No angle change above about 0.1° is resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, p.3
- **Would settle it:** Angles with uncertainties of order 0.01°, or their covariance with a, b, c.
- **Summary:** Shear is bounded only at the 0.1° level, which is not small for this analysis.

### A-03: signs of strain

**Check.** Fig. 4 shows extension along the pulled axis and contraction of b under c load and of a, c under b load. Fig. 3 peak shifts under b load reproduce a ≈ −0.15 % and b ≈ +0.7 % independently (8 -1 0 against 800). The exception, a expanding under c load, is flagged by the paper itself and judged in A-05; the sentence here concerns the b-load configuration.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** b-load strains in Fig. 4 agree with the Fig. 3 peak shifts.

### A-04: 300 K lattice data suffice

**Claim (verbatim).** "All lattice parameters measurements were performed at 300K, seen the weak thermal expansion of NbSe3" (p.2)

**Internal evidence.** Asserted. The load is changed at 250 K and the sample cooled to 15 K on polyimide, whose contraction differs from that of the flake; the transmitted strain at Tc is not measured.

**Alternatives.** Load-dependent strain transfer or slip on cooling.

**Standard practice.** Lattice parameters at or near Tc under load, or a strain-transfer check (P-3, P-12). The device is stated to work at low temperature.

**Strongest reading.** Room-temperature strains indicate the direction and rough size of the low-temperature strain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, p.4
- **Would settle it:** XRD under load at about 145 K and 60 K.
- **Summary:** Weak NbSe3 expansion does not establish the strain state on polyimide at Tc.

### A-05: unconventional Poisson ratios under c load

**Claim (verbatim).** "Here, we have νca < 0, meaning that a expands when pulling along c, and νcb > 1, which corresponds to a stronger deformation along b than along the pulling direction." (p.4)

**Internal evidence.** Fig. 4 fits give, at Fc = 20 N, a +0.08 %, b −0.75 %, c +0.39 %. No uncertainty is given for any ν. Calculation from the monoclinic d-spacing: the three reflections constrain b only through (8 -1 0), with weight 0.10, and c only through (601), with weight 0.04, so lengths rest on 3D peak directions and angles. At fixed |q|, γ ± 0.1° moves b by about ∓0.5 % and β ± 0.1° moves a by about ±0.06 %, comparable to the c-load effects (−0.75 %, +0.10 %). Fig. 3 cross-check: peaks barely move under Fc (−0.018, +0.011, −0.017°). With angles held constant, as the text assumes, the quoted a predicts about −0.08 to −0.10° for (800). With Fig. 4's fitted angle drifts, the prediction is −0.043, +0.028, −0.032°, leaving residuals of 0.015–0.025°, against ≤0.018° under Fb. From |q| alone with those angles, b is about −0.4 % rather than −0.75 % (reading uncertainty about ±0.15 %). This is a tension of 2–3 standard reading errors, not a disproof.

**Literature.** Poisson ratios of anisotropic solids are not bounded as isotropic ones are [C-005], so the values are possible; they need correspondingly good evidence.

**Alternatives.** (i) Angle changes within the stated errors; (ii) a substrate-bonded flake is not under free uniaxial stress, so in-plane strain ratios can mix flake and substrate (the reviewer's reasoning; for scale, TbTe3 on the same kind of device showed an in-plane ratio near 1, which that paper attributes to the material's weak interlayer coupling [C-004]); (iii) non-uniform or slipping strain under c load (A-01). None is excluded by a measurement.

**Standard practice.** Uncertainties on ν, reflections that constrain b and c directly (0k0-, 00l-rich), load cycling, a second sample (P-2, P-4, P-11, P-12).

**Strongest reading.** Under c load Fig. 4 indicates c extends and b contracts; whether b contracts more than c extends, and whether a expands, is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3 and 4, pp.2–4; C-005
- **Would settle it:** c-load XRD on reflections with large k and l components, with full covariance of a, b, c, α, β, γ, repeated over load cycles.
- **Summary:** The unusual ratios have no uncertainty, depend on angles known to 0.1°, and sit uneasily with Fig. 3.

### A-06: Ec five times Eb

**Claim (verbatim).** "we find that Ec is 5 times larger than Eb , proving the high mechanical anisotropy of NbSe3" (p.4)

**Internal evidence.** Derivation: Ec/Eb = νcb/νbc = 1.67/0.33 = 5.1 uses reciprocity for free uniaxial stress. The paper's own equations εb = σb/Eb = 0.75 % and εc = σc/Ec = 0.45 % give Ec/Eb = 1.67 σc/σb. Forces are nearly equal (20.6 and 19.6 N); 5 then requires σc ≈ 3σb, which is neither stated nor measured. The ratio also inherits A-05.

**Alternatives.** Substrate constraint makes reciprocity inapplicable.

**Standard practice.** Stress in the sample, or an independent modulus (P-14).

**Strongest reading.** The strains per unit force differ between b and c by a factor of about 1.7, under unknown stresses.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: pp.3–4
- **Would settle it:** Measured in-sample stress for both loadings, or an independent Ec and Eb.
- **Summary:** The factor of 5 rests on A-05 and disagrees with the direct strain ratio unless unmeasured stresses differ threefold.

### A-07: only foams exceed one

**Claim (verbatim).** "Only some foams exhibit Poisson’s coefficients greater than one [26]." (p.4)

**Internal evidence.** Citation only.

**Literature.** Ting and Chen show that anisotropic elastic solids can have arbitrarily large positive or negative ratios and call large values in cubic materials physically realistic [C-005]. A foam paper does not show exclusivity.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** Ratios above one are uncommon, and have been reported in foams.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** A source surveying measured ratios in crystals.
- **Summary:** Exclusivity is not shown, and anisotropic elasticity allows large ratios in crystals.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none directly
- Registry changes made in this phase: none
