# Group D: Reflectometry

The recomputation used below: Parratt recursion with Névot-Croce factors on the Table 4 stacks (top block once, repeat 199 times, Si at 2.2 g/cm³, substrate σ assumed 0.2 nm), s and p averaged at 4.47 nm, optical constants from the periodictable 2.1.0 package [C-003]. It contains no resolution smearing or scale factor, so integrated peak area (degrees × reflectance) is the fairer comparison with the plotted curves. See `05_methods.md`, topic 4.

### D-01: Joint fit determines structure

**Claim (verbatim).** "The reflection curves measured at both wavelengths were fitted jointly for each multilayer system to determine the parameters of the multilayer structures" (p. 17)

**Internal evidence.** Fig. 6 shows close agreement between data and fits, and the Table 4 periods reproduce the peak angles to within about 0.7° at 4.47 nm, which 0.01 nm rounding explains. But the Table 4 parameters give higher 4.47 nm reflectance than the plotted fits: peak 0.147, 0.214, 0.233 against 0.128, 0.127, 0.183; area 0.144, 0.240, 0.226 against 0.112, 0.147, 0.144 (plot over model 0.78, 0.61, 0.64). Smearing Cr/C:N to the plotted 1.09° width leaves a peak of 0.19.

**Alternatives.** Different optical constants, or a fitted scale factor or background per curve, none reported. A common scale does not reconcile the three ratios, and neither do rounding of Table 4, the roughness convention, or shared constants varied within 0.7-1.5 times with a common scale and resolution (Cr/C and Cr/C:N peaks stay about 15-20% off, in opposite senses). Constants specific to the a-CNx spacer could (see D-02).

**Standard practice.** Report optical constants, resolution, scale, fixed parameters, bounds and uncertainties (P-19, P-20). None is given.

**Strongest reading.** A model of this family can describe each curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 4, Fig. 6; C-003
- **Would settle it:** The refnx script and data.
- **Summary:** Table 4 does not reproduce the plotted 4.47 nm fits, and the fit settings needed are not reported.

### D-02: Nitridation narrows interfaces

**Claim (verbatim).** "Although reactive nitridation narrows the interfacial transition regions" (abstract)

**Internal evidence.** The only evidence is σ in Table 4: 0.42-0.43 nm for Cr/C, 0.29-0.32 nm for Cr/C:N, without uncertainties. Two mirrors whose 4.47 nm peak reflectances are equal (0.128, 0.127) and whose spacer constants differ little would be expected to have similar σ. With Table 4 values the model gives Cr/C:N 1.46 times the Cr/C peak; it stays 1.42-1.50 when carbon δ is scaled ±25%, Cr δ ±20% or absorption by 1.5 (changes common to both mirrors). Changing only the a-CNx spacer does more: a δ about 2.5 times the composition-based value would reproduce the plotted Cr/C:N peak with σ = 0.29 nm.

**Alternatives.** σ and the thickness ratio Γ are correlated. Setting Cr/C:N to σ = 0.42 nm and Γ = 0.44 (the Cr/C value) in the Table 4 stack gives a 4.47 nm peak 0.133 (measured 0.127), area 0.137 (plotted 0.147), a Cu Kα first peak 0.37 and second 2.1e-4, comparable with Fig. 6c (about 0.3 and 2.5e-4, read from a log axis). With σ = 0.29 and Γ = 0.48 the 4.47 nm peak is 0.216. This is a spot check, not a refit, but it shows that an unnarrowed solution is at least as compatible with the measured heights. A narrower solution could still fit with a scale factor or fitted spacer constants; neither is reported.

**Literature.** [12] reports that passivation, a different treatment, narrows the Cr-on-C interface [C-001].

**Standard practice.** Parameter uncertainties and correlation analysis (P-20); an independent interface measurement such as TEM.

**Strongest reading.** One fit solution, of unexamined uniqueness, has smaller σ.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table 4, Fig. 6b-d; C-003
- **Would settle it:** A posterior (MCMC) analysis of σ and Γ for both mirrors with all settings reported, or cross-section TEM.
- **Summary:** The narrowing rests on one unreported fit that its own parameters do not reproduce.

### D-03: 18% agrees with earlier work

**Check.** Fig. 6f gives 0.183. The abstract of [12] reports a record 20.2% for passivated Cr/C at 4.47 nm [C-001], about 10% higher in relative terms; the paper does not state the difference, the period match or an uncertainty. The "same nitrogen partial pressure" is not given as a number (P-12).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Period and passivation conditions of both mirrors.
- **Summary:** The direction and rough size agree; the earlier value is higher than 18%.

### D-04: No reflectance gain with co-nitriding

**Claim (verbatim).** "it fails to enhance reflectance at 4.47 nm" (abstract)

**Internal evidence.** Fig. 6b, d: peak 0.127 against 0.128. The Cr/C:N peak is wider (1.09° against 0.81°, read from a 300 dpi crop, ±0.05°), and the area in degrees is 1.3 times larger (0.147 against 0.112). Part of that is geometry: width in angle scales with tan θ (72.1° against 69.45°). Per unit tan θ, that is in wavelength-relative terms, the excess is about 13% in area and 16% in width. The paper reports only peak values, which is what it means by reflectance (Fig. 6, Rmax). The mirrors differ slightly in period, Γ and incidence angle; one of each; the nitrogen fraction of this mirror is not stated.

**Alternatives.** Period drift or different resolution conditions broadening the Cr/C:N peak.

**Standard practice.** State widths and integrated reflectance; replicate (P-15, P-16).

**Strongest reading.** The measured peak reflectance of this Cr/C:N mirror equals that of the Cr/C mirror.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, d
- **Summary:** Measured peak reflectance is unchanged; the co-nitrided peak is modestly broader, for one mirror of each.

### D-05: Passivation gives 18%

**Claim (verbatim).** "post-deposition passivation boosts reflectance to 18%." (abstract)

**Internal evidence.** Fig. 6f: measured 0.183 against 0.128 for Cr/C, a difference large compared with the plotting scatter. One mirror each; no reflectometer calibration uncertainty; the deposition system of each mirror is not stated.

**Literature.** [12] independently reports a gain from nitrogen passivation of carbon layers [C-001].

**Alternatives.** Run-to-run differences between single mirrors.

**Strongest reading.** As written, for this mirror.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6f; C-001
- **Summary:** The measured peak is 18%, and earlier work reports the same direction of effect.

### D-06: Passivation-model width comparable to the layer

**Claim (verbatim).** "in a composite model accounting for carbon passivation, this thickness becomes comparable to that of the carbon layer itself." (p. 18)

**Internal evidence.** Table 4 has σ = 1.01 nm on the 1.01 nm carbon layer. That σ sits between C and C0.9N0.1, whose optical constants are nearly equal: in the recomputation, changing it from 0.3 to 1.01 nm changes the 4.47 nm peak by about 1% (0.236 → 0.233). The data therefore do not determine it (P-20).

**Alternatives.** It is a free parameter that drifted to an arbitrary value.

**Strongest reading.** The table lists that value; it says nothing about the real interface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table 4; C-003
- **Would settle it:** Uncertainty on that σ.
- **Summary:** The 1.01 nm width is between optically near-identical layers and is not constrained.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05
- Registry changes made in this phase: none
