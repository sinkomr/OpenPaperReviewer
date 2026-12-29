# Scrutiny, group A: Sample and pristine diffraction model

### A-01: Holder adds no Bragg peaks

**Check.** The Ti–Zr null alloy is a standard null-coherent container, and the paper measured the empty cell for background (p.2). No residual cell peaks are visible in Fig. 1 at the scale shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard null-matrix cell; empty cell measured.

### A-02: Paracrystalline disorder broadens peaks

**Check.** The argument that uncorrelated neighbour-distance fluctuations accumulate with distance is the textbook paracrystal result the paper cites (Guinier). Eq. 11 divides by 2R+g and omits the wall spacing h, which looks like a notational slip; σg is never given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard paracrystal argument.

### A-03: Lattice-constant expression

**Claim (verbatim).** "The distances are expressed in terms of the lattice constant d = 2(R + (1 − x f n )h + g ), i.e., dn = dtn" (§2.3, p.4)

**Assessment.** With Table 1 values the printed expression gives d = 2(9.65 + 0.25×3.6 + 3.07) Å = 27.24 Å and Q10 = 4π/(√3 d) = 0.266 Å⁻¹. The data and fit peak at 0.30 Å⁻¹ (Fig. 2). d = 2(R + (1−xfn)h) + g = 24.17 Å gives 0.300 Å⁻¹, so the printed bracket is a typo for that.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3, Table 1, Fig. 2
- **Would settle it:** Correct the bracket or state the code's definition of g.
- **Summary:** As printed, the formula puts the (10) peak at 0.266 Å⁻¹, not the measured 0.30 Å⁻¹.

### A-04: Bundle size

**Claim (verbatim).** "The size of the most representative bundle (see inset in Fig. 2) corresponds to a radius of 2.7 nanotube diameters which amounts to maximum pair distance of 5.29 Å." (§3.1, p.6)

**Assessment.** Neighbouring tube axes are about 24 Å apart, so a maximum pair distance of 5.29 Å is impossible. The inset's 31 disks have a largest separation of √28 = 5.29 lattice constants, about 128 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.1, Fig. 2, Table 1
- **Would settle it:** State the unit.
- **Summary:** 5.29 is in lattice constants (√28), about 128 Å, not 5.29 Å.

### A-05: Pristine fit quality

**Check.** Fig. 2 shows data and model coinciding through the 0.30 Å⁻¹ peak and the shoulder. The fit has seven free parameters, two of which (AP, Ain) describe background; residuals, R² and BIC are not reported, and small departures near 1.8 Å⁻¹ lie outside what the model is meant to describe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 shows close agreement over 0.12–0.8 Å⁻¹.

### A-06: Agreement with the earlier reciprocal-space fit

**Claim (verbatim).** "both comparing well with the previous results, namely, σ p = 0.2 and g = 3.2 (see Table 1)." (§3.1, p.6)

**Assessment.** The quoted values are not those in Table 1 (0.17 and 3.07 ± 0.02 Å). They may be the earlier study's values, but the sentence points to Table 1. The earlier study's full text was not reached [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1, Table 1
- **Would settle it:** Tabulate old and new parameters side by side with uncertainties.
- **Summary:** Table 1 gives σp = 0.17 and g = 3.07, not the quoted 0.2 and 3.2.

### A-07: Wall spacing agrees with literature

**Claim (verbatim).** "the parameters here determined agree well with previously reported studies. More specifically, g = 3.2 Å have been reported in [47] (here 3.1 Å) and h = 3.6 Å in [47, 7]." (§3.1, p.6)

**Assessment.** The abstract of [47] gives an inner–outer spacing of 0.36 ± 0.01 nm [C-007]. In this paper h is a manually set value without uncertainty (Table 1), so it is an input consistent with the literature rather than a determination. The inter-tube gap of [47] is not in its abstract and was not checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-007
- **Would settle it:** Say that h is fixed from the literature and quote where [47] gives g.
- **Summary:** h = 3.6 Å agrees with [47]'s abstract; h was not fitted here, and [47]'s g was not seen.

### A-08: Few multiwall impurities

**Check.** Fig. 1 and Fig. 2 show only a weak broad feature near 1.8 Å⁻¹. The qualitative inference is reasonable; no quantitative level is claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A weak 1.7–1.9 Å⁻¹ feature is consistent with little stacked-graphitic material.

### A-09: Water uptake during loading

**Claim (verbatim).** "during the load of the sample in its holder a small proportion of water was adsorbed significant enough to need a hydrogen inelasticity correction." (§3.1, p.6)

**Assessment.** The pristine fit needs an exponential term, which the paper attributes to water. No mass change, inelastic spectrum or second correction method is shown. Residual solvent, C–H groups, imperfect cell or vanadium subtraction would also leave a sloping term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1, Fig. 2
- **Would settle it:** A measured hydrogen content (mass, TGA or incoherent cross-section) of the loaded sachet.
- **Summary:** Water is inferred from the need for an exponential background, with no independent check.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
