# Group A: Sample and normal state

Re-read for this group: Sec. II and III.A-B (pp. 2-4), Figs. 1 and 2(a)-(b), Eqs. 1-2.

### A-01: "single crystal" sample

**Claim (verbatim).** "The In2Bi single crystal sample used in this study was prepared by the melt growth method with the multiple heat treatments." (Sec. II, p. 2)

**Internal evidence.** The abstract ("polycrystalline In2Bi"), Sec. III.A ("the powder X-ray diffraction (XRD) pattern of polycrystalline In2Bi ... the pellet was mechanically polished") and the conclusion ("poly-crystalline In2Bi") all describe a polycrystal. A powder pattern of a polished pellet (Fig. 1) is what a polycrystal gives; no Laue pattern, orientation or single-crystal diffraction is shown. The growth recipe (slow cooling through the melting point) can give large grains, but the paper never shows that the measured specimen is one grain.

**Literature.** Not needed.

**Alternatives.** "Single crystal" may be a leftover phrase; the rest of the paper treats the sample as polycrystalline (e.g., the grain-boundary argument in A-07).

**Standard practice.** T-CRYSTAL-GROWTH item 7 (P-27): a single-crystal claim needs a diffraction test of the specimen. Not done. Which piece was used for each probe is also not stated (P-12).

**Strongest reading.** The samples are melt-grown In2Bi, described elsewhere in the paper as polycrystalline.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II p. 2 vs abstract, Sec. III.A p. 2 and Sec. IV p. 9
- **Would settle it:** a statement of the specimen's form for each measurement, with a Laue or single-crystal diffraction pattern if any was a single crystal.

### A-02: XRD shows no impurity peaks

**Claim (verbatim).** "The diffraction pattern exhibits no impurity peaks, showing good agreement with previous reports[24]." (Sec. III.A, p. 2)

**Internal evidence.** Fig. 1 shows a pattern from 10° to 60° with all visible peaks labelled with (hkl) indices of a hexagonal cell; I see no unlabelled peak at the plot's scale. There is no reference pattern overlay, no lattice parameters, no refinement and no statement of the detection limit. The pattern is from a polished pellet surface, so it samples the surface layer only.

**Literature.** [24] [C-001] reports In2Bi as P63/mmc and shows that air exposure forms In5Bi3 and InBi at the surface; its Supporting Information includes a powder pattern of a mechanically prepared polycrystal, but the paper compares no peak positions or intensities with it, so the "good agreement" cannot be checked.

**Alternatives.** Minor In5Bi3/InBi or elemental In at a few percent could be below detection; In5Bi3 (Tc ≈ 4.2 K) and In (3.4 K) are superconductors. The magnetization and heat-capacity data show a single transition near 5.7-5.9 K, which argues against a large secondary superconducting fraction but not against small amounts.

**Standard practice.** T-XRD items 1-2 (P-28): peaks matched to a named reference entry and a detection limit. Only labelling was done. This is a routine phase check; for the paper's claims a few percent of impurity would not change the conclusions, so the gap is a note.

**Strongest reading.** Within the sensitivity of a laboratory powder pattern, every visible peak indexes to hexagonal In2Bi.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, p. 2; C-001
- **Would settle it:** a Rietveld or Le Bail fit against the P63/mmc In2Bi structure, with the detection limit for In5Bi3, InBi and In stated.

### A-03: In5Bi3 after air exposure

**Claim (verbatim).** "Magnetization was also performed on the samle after 24 h air exposure. A kink was observed around 4.2 K indicating the presence of In5Bi3 as shown in the fig.(2) of supplementary." (Sec. III.C, p. 4)

**Internal evidence.** The evidence is in supplementary Fig. 2, which was not supplied and is not on the arXiv page.

**Literature.** [24] [C-001] independently reports that air exposure produces In5Bi3 with Tc ≈ 4.2 K, so the claim is plausible; plausibility does not substitute for the data.

**Alternatives.** Not assessable without the figure.

**Standard practice.** M-REPRO item 5 (P-30): the paper does not say how long each main measurement's sample was exposed to air before or during mounting.

**Strongest reading.** Not assessable.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C p. 4 (supplementary Fig. 2 not supplied)
- **Would settle it:** the supplementary figure.

### A-04: Tc = 5.86 K, ΔT = 0.1 K, RRR = 57.32

**Check.** Fig. 2(a) inset shows ρ falling from ≈1.25 μΩ cm to zero between ≈5.9 and ≈5.8 K, consistent with ΔT ≈ 0.1 K. Reading ρ(300 K) ≈ 76 μΩ cm and ρ(7 K) ≈ 1.3 μΩ cm from Figs. 2(a)-(b) gives RRR ≈ 58, matching 57.32. The four decimal places imply a precision that the geometry cannot have (the RRR itself is geometry-free, so this is only a note). The zero-resistance floor and the measuring current dependence are not given (P-15, P-26); 10 mA is a large current for a ≈1 μΩ cm sample but the transition is sharp.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: "reflecting the high quality of the sample"

**Claim (verbatim).** "Both ∆T and RRR are reflecting the high quality of the sample." (Sec. III.B, p. 2; abstract)

**Internal evidence.** A 0.1 K resistive width, RRR ≈ 57 for a polycrystal, near-full ZFC shielding (Fig. 3(a): ≈ −0.10 emu/g at 10 Oe; with NL ≈ 0.062 and an assumed density near 8 g cm⁻³ full shielding would be ≈ −0.10 emu/g, so this is my estimate, not the paper's), a sharp heat-capacity jump (Fig. 7) and transitions within 0.25 K across four probes (B-01) together indicate a homogeneous superconducting sample.

**Literature.** Single crystals in [24] [C-001] show Tc 5.9 K and a width < 0.1 K, so this polycrystal is comparable in Tc and width; its critical fields are about twice those of the crystals (see B-11), which suggests shorter electronic mean free path.

**Alternatives.** A sharp resistive transition can come from a percolating path, but the thermodynamic and magnetic probes agree.

**Standard practice.** P-12, P-30: one sample, no composition measurement. For a qualitative "high quality" statement this is enough.

**Strongest reading.** The sample is a homogeneous bulk superconductor with a sharp transition and a high RRR for a polycrystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), 3(a), 7; C-001

### A-06: Fermi-liquid fit 7-20 K

**Check.** Fig. 2(b) inset shows ρ(T) from 7 to 20 K following ρ0 + AT² closely; ρ(7 K) ≈ 1.3 μΩ cm with A = 8.03 × 10⁻³ gives ρ0 ≈ 1.3 − 0.39 ≈ 0.9-1.0 μΩ cm, consistent with 1.0097 μΩ cm. No uncertainties are given and five significant figures are not meaningful, but the values follow from the plotted data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: grain-boundary scattering negligible

**Claim (verbatim).** "The close agreement with the values reported for single-crystalline In2Bi suggests that grain-boundary scattering makes a negligible contribution to the resistivity of polycrystalline In2Bi." (Sec. III.B, p. 3)

**Internal evidence.** No single-crystal values or source are given, so the "close agreement" cannot be checked from the paper.

**Literature.** [24] [C-001] does not report resistivity. The critical fields of this sample are roughly twice those of [24]'s single crystals (B-11), which would rather suggest a shorter mean free path in the polycrystal, not a negligible extrinsic contribution. This is suggestive only, as Hc2 also depends on other factors.

**Alternatives.** Grain-boundary scattering in a dense pellet with large grains can indeed be small; the claim may be true.

**Standard practice.** A comparison needs the reference values and sample geometry uncertainties (P-26).

**Strongest reading.** The residual resistivity is low (≈1 μΩ cm), but no comparison is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 3 (no source or value); C-001
- **Would settle it:** the single-crystal ρ0 and A values with their source, compared with this sample's values and geometric-factor uncertainty.

### A-08: Bloch-Grüneisen fit values

**Claim (verbatim).** "The BG fitting yields ΘD = 95.195(69) K, ρ0 = 2.211(32) µΩ cm, and R = 101.54(70) µΩ cm K−2." (Sec. III.B, p. 3)

**Internal evidence.** The fitted ρ0 = 2.211 μΩ cm exceeds the measured resistivity just above Tc (≈1.25 μΩ cm at 6 K, Fig. 2(a) inset; ≈1.3 μΩ cm at 7 K, Fig. 2(b) inset). Since Eq. 1 adds non-negative terms to ρ0, the model cannot pass through the data at 7-10 K with this ρ0, so the fit either did not cover the low-T end or the quoted ρ0 is wrong. It also disagrees with the Fermi-liquid ρ0 = 1.0097 μΩ cm (A-06). R is given in μΩ cm K⁻², but in Eq. 2 R has the units of resistivity. The quoted uncertainties (e.g. ±0.069 K on ΘD) are fit statistics only.

**Literature.** Not needed.

**Alternatives.** A BG fit weighted toward high T can return a different ρ0; that would make ρ0 a nuisance parameter rather than a physical residual resistivity, which the paper does not say.

**Standard practice.** M-FITTING items 4 and 6 (P-29): fit range, residuals and whether ρ0 was free. Not given.

**Strongest reading.** The 7-300 K curve is described by a BG form with ΘD ≈ 95 K; the fitted ρ0 is not the sample's residual resistivity.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 3; Fig. 2(a) inset and Fig. 2(b) inset
- **Would settle it:** the fit range and residuals, and the fit repeated with ρ0 fixed to the measured value.

### A-09: BG ΘD consistent with specific heat

**Claim (verbatim).** "The obtained value of ΘD is consistent with that estimated from specific-heat measurements." (Sec. III.B, pp. 3-4)

**Internal evidence.** BG gives 95.2 K; specific heat gives 106.11 K (from β with N = 6) and 106.65 K (full Debye fit). The difference is ≈10%, which is ordinary between transport and calorimetric Debye temperatures, as they weight phonons differently. With the correct N = 3 (see D-02), the low-T calorimetric value would be ≈84 K, also within ≈12%. "Consistent" in the loose sense used in the field holds either way; no uncertainties are given for a sharper statement.

**Literature.** Not needed.

**Alternatives.** None that matter.

**Standard practice.** P-3, P-13.

**Strongest reading.** Transport and calorimetric Debye temperatures agree within about 10-15%, which is the usual level of agreement between these methods.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 3; Sec. III.E p. 8

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05 (sample quality), A-06 (ρ0 for any mean-free-path estimate)
- Registry changes made in this phase: none
