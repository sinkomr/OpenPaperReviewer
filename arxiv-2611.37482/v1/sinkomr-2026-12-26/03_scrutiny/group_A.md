# Phase 3: Group A

### A-01: Range suited to fractal dimension

**Claim (verbatim).** "has provided access to slit smeared scattering cross-sections … and length-scales suitable for understanding the fractal dimension of the network formed by casein micelles (CM) and early stages of CM cluster growth in gels." (Abstract)

**Internal evidence.** Figs. 1 and 2 show slit-smeared data from about 4–5×10⁻⁴ to 7.5×10⁻³ Å⁻¹ (ungelled to 10⁻² Å⁻¹). With R = 437–536 Å, qR = 1 at q ≈ 1.9–2.3×10⁻³ Å⁻¹, so the window below the particle scale is only about half a decade (5×10⁻⁴ to 2×10⁻³). 1/ξ for ξ = 3600–4400 Å is 2.3–2.8×10⁻⁴ Å⁻¹, below the lowest gel datum. Reviewer calculation (Topic 3): with R and PD as in Table 3, changing Df from 2.15 to 2.85 at 0.15 g/mL changes log10 of the smeared model by 0.028 rms (about 7 %), maximum 0.09, after a free scale factor.

**Literature.** Teixeira (1988) [C-007] notes that simple power laws deviate near the limits of the fractal range (abstract).

**Alternatives.** The fitted values may reflect the fixed size distribution and the choice of Q window more than the network; nothing in the paper excludes this.

**Standard practice.** A fractal assignment normally shows the fit over a clear power-law window (P-14).

**Strongest reading.** The instrument delivers slit-smeared cross-sections over about 5×10⁻⁴–7×10⁻³ Å⁻¹ that respond to gelation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 6, Sec. 2.6; C-007
- **Would settle it:** Fitted curves over all gel data, with the change in χ² when Df and ξ are moved, and parameter correlations.
- **Summary:** The Q range is accessed; its ability to fix the network's Df and ξ with ~500 Å primary particles is not shown.

### A-02: Variable temporal resolution

**Claim (verbatim).** "event mode acquisition enables variable temporal resolution of the early stages of gel formation from a sol indicating the growth of clusters." (Abstract)

**Internal evidence.** Sec. 2.5 says the single event file could be binned afterwards; every result uses 20 min frames and only selected frames are fitted.

**Literature.** Zuo et al. [C-004] describe the instrument; the access read does not demonstrate kinetic rebinning.

**Alternatives.** None needed: the capability is inherent in event recording; the gap is demonstration.

**Standard practice.** Show the data at another binning (P-5).

**Strongest reading.** Data were recorded in event mode and analysed as 20 min frames.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; C-004
- **Would settle it:** The same run binned at two or more frame lengths.
- **Summary:** Event mode permits rebinning, but only fixed 20 min frames are shown.

### A-03: Smearing applied to model

**Check.** Sec. 2.6 states the model was smeared with slit length 0.020 Å⁻¹ and width 0.0002 Å⁻¹ and the data left as measured. This is standard; Zuo et al. [C-004] compare slit-smeared sphere models with data from this instrument. The approximation is stated as such by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6, Fig. 3; C-004
- **Summary:** The method is stated and standard.

### A-04: Micelle contrast and volume fraction

**Claim (verbatim).** "The SLD value of the casein micelles was estimated based on previously reported compositional information, 3.08 × 10-6 Å-2." (Sec. 2.6, Eqs. 1–3, Table 2)

**Internal evidence.** The paper takes φ = c_casein × 4 mL/g (micelle volume including its solvent) and SLD 3.08×10⁻⁶ Å⁻², the dry-casein value. If dry casein occupies about 0.73 mL/g (typical protein partial specific volume; assumption, not checked against a source), casein fills 0.73/4 ≈ 18 % of that volume and the rest is D2O-rich serum: SLD ≈ 0.18×3.08 + 0.82×6.1 ≈ 5.6×10⁻⁶ Å⁻², contrast ≈ 0.55×10⁻⁶ instead of 3.0×10⁻⁶, a factor of about 30 in intensity. Reviewer calculation (Topic 4): sphere × hard-sphere with Table 3 sizes, the stated φ and contrast and slit length 0.02 Å⁻¹ gives at Q = 3×10⁻³ Å⁻¹ about 4.2×10³ cm⁻¹ at 0.15 g/mL and 1.2×10³ cm⁻¹ at 0.025 g/mL; the ungelled curves in Fig. 1 show about 540 and 100 cm⁻¹, 8 to 12 times less. The observed values lie between the two contrasts. Contrast enters Eq. 1 only as a prefactor, so with a free scale factor the fitted radius and PD do not depend on it, and Fig. 3 shows fits that follow the data.

**Literature.** Ramya et al. [C-002] use the same SLD and voluminosity, so agreement with them is not independent.

**Alternatives.** A scale factor other than 1 would absorb the mismatch; the paper says only size parameters were refined (Sec. 3.1) and states no scale. An error in absolute calibration would also shift intensities, but not by the concentration-dependent amount needed.

**Standard practice.** Absolute intensity is normally checked against composition (P-15).

**Strongest reading.** The stated inputs are what was used; they do not describe a solvated micelle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6, Table 2, Fig. 1, Fig. 3
- **Would settle it:** State the scale factor used in each fit, and recompute with a micelle SLD that includes the solvent inside it.
- **Summary:** Dry-casein SLD is assigned to micelles given a swollen volume of 4 mL/g; the two are inconsistent, and no scale factor is stated to account for the model intensity mismatch.

### A-05: Q definition

**Claim (verbatim).** "(Q = (2π/λ) sin(θ/2), where λ is the wavelength of the scattered radiation" (Abstract)

**Internal evidence.** The abstract prints 2π/λ and also calls the scattering angle q.

**Literature.** The authors' USANS preprint [C-002] writes q = 4π/λ sin(θ/2).

**Alternatives.** Typographical error, most likely; data reduction is said to follow the instrument paper.

**Standard practice.** —

**Strongest reading.** The reduction presumably uses the standard definition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Abstract; C-002
- **Would settle it:** Correct the formula and confirm the reduction used 4π.
- **Summary:** Q is (4π/λ) sin(θ/2), not (2π/λ) sin(θ/2).

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
