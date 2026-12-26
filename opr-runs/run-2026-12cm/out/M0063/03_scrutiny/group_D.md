# Group D: Strain broadening and structural conclusions

### D-01: Printed Stephens constraint

**Check.** Stephens parameters S_HKL have H+K+L = 4; 'S221' sums to 5. §1 names the free trigonal term S211/3, so the printed S221/3 should read S211/3. The abstract of ref. 5 [C-003] does not give the formula.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: §1 p. 2
- **Would settle it:** Correct the index.
- **Summary:** S221 cannot exist in a fourth-order expansion (H+K+L = 4); the paper's own naming indicates S211.

### D-02: Negative S211 does not prove symmetry breaking

**Claim (verbatim).** "For a trigonal structure S211 ≠ 0 is allowed by symmetry, implying a trigonal metric rather than hexagonal, and cannot prove the suppression of the 3-fold axis." (§4, p. 10; §5)

**Internal evidence.** §1 shows that S211 multiplies [3h³−3k³+(k−h)³]l = 2h³+3h²k−3hk²−2k³ times l, which is threefold invariant. The paper reports S211 < 0 but not its value.

**Literature.** Stephens derives conditions on the parameters for each crystal system [C-003].

**Alternatives.** A negative S211 can still matter if the resulting variance surface is negative for some hkl (unphysical); the paper does not report that check.

**Standard practice.** Report the value and confirm a non-negative variance for all hkl.

**Strongest reading.** As written: the sign alone is not evidence of lower symmetry.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §1 p. 2; C-003
- **Summary:** A term allowed by the trigonal Laue class can take either sign without breaking it.

### D-03: Basis of ref. 4's proposal

**Claim (verbatim).** "Fabrykiewicz et al. [4] proposed a monoclinic symmetry for α-Fe2O3 on the basis that the anisotropic strain parameter S211 is negative when using the trigonal structural model." (§4, p. 10)

**Internal evidence.** Asserted.

**Literature.** The abstract [C-002] reports hkl-dependent integral breadths from room temperature to 1100 K and model calculations indicating a monoclinic deformation both below and above T_N = 950 K. The S211 step could not be checked; the full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Address the other evidence of the work, here including its result above T_N, where no magnetic order can drive a distortion. The paper measures only at 300 K and does not mention it.

**Strongest reading.** S211 may be part of ref. 4's argument.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The full text of ref. 4.
- **Summary:** The abstract of ref. 4 says the deformation follows from model calculations of anisotropic broadening; it does not mention S211.

### D-04: Line broadening can mimic lower symmetry

**Check.** The abstract of ref. 23 [C-010] says intensity formerly linked to a monoclinic phase correlates with nanodomains, which supports the general statement. The details about trigonal R3m and the Stephens formalism are not in the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010
- **Summary:** Ref. 23's abstract reports that nanodomains produce diffraction features formerly assigned to a monoclinic phase.

### D-05: Broadening described within trigonal restrictions

**Claim (verbatim).** "In our refinements the anisotropic diffraction line broadening is satisfactorily described within the Stephens restrictions for the trigonal -3m structural model, without requiring any reduction of the crystallographic symmetry." (§4, p. 11)

**Internal evidence.** Only Fig. 1. No strain parameters, no observed against calculated FWHM by hkl.

**Literature.** Ref. 4's case rests on hkl-dependent breadths [C-002].

**Alternatives.** The broadening may be too weak in this 1100 °C sample to discriminate at all: the lower R factors without it (B-02) are consistent with that.

**Standard practice.** Show FWHM against hkl with both models (P-22).

**Strongest reading.** The trigonal fit with Stephens terms looks acceptable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, §3.1 p. 5
- **Would settle it:** Individual-peak widths against hkl compared with both strain models.
- **Summary:** No width comparison, profile R factor or strain value is shown, and the quoted R factors are better without any anisotropic broadening.

### D-06: Diffraction data do not support lowering

**Claim (verbatim).** "high-resolution synchrotron XRPD data show no evidence of monoclinic peak splitting or forbidden reflections. Although the monoclinic refinement yields slightly lower Bragg R-factors (only when the microstrain parameters associated with a significant [00l] component are fixed to zero)" (§5; Abstract ('no experimental evidence'))

**Internal evidence.** B-07, B-08, B-09. The conclusion mentions only the 'slightly lower' Bragg R.

**Literature.** Ref. 3 and 4 report distortions of order 1e-4 [C-001] that are not expected to split peaks visibly.

**Alternatives.** The improvement may be from extra parameters; that needs a valid test (B-11).

**Standard practice.** State the detection limit (P-6).

**Strongest reading.** This pattern shows no directly visible sign of monoclinic symmetry and does not by itself demonstrate it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, §4 p. 8
- **Would settle it:** A stated upper bound on the metric and mode distortion.
- **Summary:** No splitting or forbidden peak is seen, but the monoclinic fit also lowers Rf from 1.34 to 1.07 % and yields a nonzero distortion, so 'no evidence' is stronger than the results.

### D-07: Monoclinic model ruled out

**Claim (verbatim).** "These results further indicate that the monoclinic structural model is inadequate to describe the experimental diffraction data and can therefore be ruled out." (§5)

**Internal evidence.** Fig. 1 right and Table 1: C2/c fits with Bragg R 2.19 % and Rf 1.07 %, both below the R-3c values; §3.1 calls it 'an optimal fit'. The arguments for exclusion are failed convergence (B-06), a test that does not hold up (B-11) and correlations that follow largely from the cell choice (B-14).

**Literature.** Nothing opened excludes a distortion of order 1e-4.

The strongest reply is that the trigonal run without strain broadening has lower Bragg R and Rf (1.74, 1.04 %) than the C2/c fit. Those come from a different peak-shape treatment, under which C2/c did not converge, and the unexplained drop is itself a problem (B-02); it does not exclude a small distortion.

**Alternatives.** A real monoclinic distortion of the size ref. 3 reports; magnetoelastic coupling allows one (A-03).

**Standard practice.** To rule out a subgroup model one needs a stated sensitivity showing that the distortion claimed earlier would have been detected (P-11).

**Strongest reading.** The monoclinic model is not required by these data. It is not excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 1 right
- **Would settle it:** A simulation or measurement showing that a distortion of the size in refs 3 and 4 would have been detected with this sample and instrument.
- **Summary:** With strain broadening in both, the paper's monoclinic refinement fits at least as well as the trigonal one; nothing shown excludes it.

### D-08: Hematite is trigonal at 300 K

**Claim (verbatim).** "Both methods consistently confirm that α-Fe2O3 adopts a trigonal crystal structure" (Abstract; §5)

**Internal evidence.** Tables 1 and 2 agree (a = 5.0358(1) and 5.0359(5) Å). XRPD and PDF use the same total-scattering experiment type on the same sample; neither has a stated sensitivity to the proposed distortion.

**Literature.** The corundum-type average structure is long established (ref. 2, not opened).

**Alternatives.** A distortion below the detection limit (A-03, B-07).

**Standard practice.** State the bound (P-13).

**Strongest reading.** At 300 K this sample is trigonal to within the sensitivity of the measurement: metric departures of roughly 1e-4 or smaller, not excluded and not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3, Tables 1, 2
- **Would settle it:** As D-07.
- **Summary:** The trigonal model is an excellent average description of this sample; 'confirms' and exactly trigonal go beyond the sensitivity shown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
