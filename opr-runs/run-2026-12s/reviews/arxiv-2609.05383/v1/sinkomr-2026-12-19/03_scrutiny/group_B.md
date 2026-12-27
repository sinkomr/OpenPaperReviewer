# Group B: Polarized neutron reflectometry

### B-01: High-field state is aligned with the field, small deviations at the interfaces

**Check.** In Fig. 4d mx ≈ 2.8 × 10^-6 Å^-2 and my stays within ≈ 0.3 of zero (≤ ≈ 6° at the largest wiggles, ≈ 20 and ≈ 80 nm). That matches "approximately 5°" to the reading. Methods (p. 11) describe the high-field fit as uniformly magnetised sublayers aligned with the field, which sits oddly with a fitted my; the effect is at the edge of what a fit can tell. The remark "as expected for this iron film" (non-saturation at 110 mT) is stated without reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4d shows mx dominant and my within about 5° at the interfaces.

### B-02: 1.3 μB per Fe atom from PNR and SQUID at 110 mT

**Check.** Fig. S3a gives ≈ 1.3 ± 0.1 μB at 110 mT. The PNR SLD of 2.8 × 10^-6 Å^-2 corresponds to 1.2 μB for bulk Fe atom density (calculation: 8.49 × 10^22 cm^-3 × 0.2695 × 10^-12 cm/μB × 1.3 μB = 2.97 × 10^-6 Å^-2), so the two agree. The value is 0.6 of bulk Fe (2.2 μB) and the SQUID reaches only 1.55 μB at 1 T; that deficit is not discussed (checked against A-05 and E-02, where Ms = 1.7 × 10^6 A/m is used).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** PNR SLD and SQUID agree on about 1.3 μB/Fe; the low value is unexplained but not the claim.

### B-03: Finite spin-flip signal at remanence

**Check.** Fig. 4g shows R+− and R−+ well above the instrument floor over most of the q range (≈ 10^-3–10^-2), against ≈ 10^-4–10^-3 in the high-field state (Fig. 4b); a transverse moment at remanence is established qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spin-flip reflectivity at remanence in Fig. 4g shows a transverse magnetisation component.

### B-04: Four polarisation channels were fitted

**Claim (verbatim).** "The depth dependence of the magnetization was determined by fitting the four polarization channels." (Sec. 2.2, p. 6)

**Internal evidence.** Methods, p. 11: "Therefore, only the SF (R+ −) and both NSF (R++ and R− −) channels of the reflectivity were fitted," because R+− and R−+ are unequal. Three channels, not four.

**Literature.** Not applicable.

**Alternatives.** Either the sentence in Sec. 2.2 is loose or the Methods is. The unequal spin-flip channels can carry information about the handedness of the twist; leaving R−+ out is not a problem in itself but should be stated once and consistently.

**Standard practice.** State the channels fitted and show the fit to all four (P-22, P-14).

**Strongest reading.** The depth profile was fitted to three of the four channels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2 p. 6 against Methods p. 11
- **Would settle it:** a statement of which channels entered the fit, and the fit to R−+ shown.
- **Summary:** Main text says four channels were fitted; Methods says three.

### B-05: Opening angle of about 68° from the uniform-pitch model

**Claim (verbatim).** "The reconstructed profile gives a spin-spiral configuration with an opening angle of approximately 68˚, as illustrated schematically in Fig. 4(j)." (Sec. 2.2, p. 7)

**Internal evidence.** The remanent state is fitted with "a uniform-pitch spiral model, in which the magnetization magnitude is kept constant and the magnetization direction changes by an equal angular increment" (p. 6), so a monotone uniform twist is built in. No parameter uncertainties, χ², q-resolution or alternative model is shown. The paper itself says (p. 7) "the exact profile depends on the model assumed and the quality of the fit". My reading of Fig. 4i (re-read at 500 dpi in Phase 7) gives a bottom angle of ≈ 45 ± 3° from x (mx ≈ my ≈ 1.2 at z ≈ 12 nm) and a top angle of ≈ −17 ± 4° (my ≈ −0.4 to −0.5, mx ≈ 1.4–1.6 at z ≈ 75–80 nm), i.e. ≈ 62 ± 6° against the quoted 68°, about 1σ apart: the quoted angle agrees with the figure within my reading uncertainty. More important: the fitted SLD magnitude at remanence is ≈ 1.7 × 10^-6 Å^-2, ≈ 0.6 of the 110 mT value (≈ 2.8), and the SQUID remanence of the same sample is ≈ 0.6 of its 110 mT value (0.78 against 1.3 μB, Fig. S3a). In a laterally uniform state every layer keeps |m| at the saturated value whatever its direction, so a per-layer SLD of ≈ 0.6 of the high-field value is what lateral averaging over domains of different orientation, an out-of-plane component or a reduced moment would give; the SQUID projection of a coherent 50–68° twist on its bisector would be ≈ 0.9 (cos 25–34°, field orientation not stated), not 0.6. The uniform-pitch model cannot show which applies, and the specular PNR cannot tell a depth-dependent twist from a depth-dependent mixture of laterally separate domains.

**Literature.** Standard PNR practice for non-collinear profiles is to fit all channels and compare models [C-009; C-006]; neither was opened beyond its record (unverified); the argument here does not rest on them.

**Alternatives.** Lateral domains averaged by the beam; an out-of-plane component (SI p. 16 reports up to 10% remanence loss for 5 nm Fe on Pt ≥ 8 nm); a non-uniform pitch. Nothing in the paper excludes them for the PNR sample.

**Standard practice.** χ², uncertainties, alternative models, off-specular or spin-flip checks (P-22, P-23, P-9).

**Strongest reading.** The remanent PNR data are consistent with a twist of about 55–70° in the in-plane direction between the lower and upper film, with a moment reduced to ≈ 0.6 of the high-field value; the exact angle and its uncertainty are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, 4i; p. 6–7; Fig. S3a
- **Would settle it:** all four channels fitted with a free-angle profile and a laterally averaged domain model, reporting χ², parameter uncertainties and the moment magnitude, plus a domain-sensitive probe (off-specular PNR or Kerr microscopy).
- **Summary:** The ≈ 68° agrees with Fig. 4i within reading error; it rests on an imposed uniform model with no stated uncertainty, and a 40% moment drop is unexplained (carried by D-01).

### B-06: Lower film near the BEA, rotating toward the TEA without reaching it

**Claim (verbatim).** "The my depth profile reveals that the magnetization in the lower part of the Fe layer is oriented closer to the BEA and gradually rotates through the film thickness toward the crossed TEA, without reaching complete alignment with the TEA." (Sec. 2.2, p. 6–7)

**Internal evidence.** Fig. 4i: my falls from ≈ 1.2 at z ≈ 10 nm to ≈ −0.35 near the top, with a staircase shape from the 10 sublayers. The top end is ≈ 17° on the TEA side of x while the TEA is 35° from x, so the top does not reach the TEA, as stated. The word "gradually" and the uniform rotation are partly imposed by the equal-increment model (B-05).

**Literature.** NFS (Group C) gives an independent twist with similar end angles in the thick-Pt region (D-07).

**Alternatives.** As in B-05.

**Standard practice.** As in B-05.

**Strongest reading.** The fitted profile shows a monotone rotation from near the BEA at the bottom to about 18° short of the TEA at the top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i, j
- **Would settle it:** the same free-angle fit as in B-05.
- **Summary:** The profile agrees with the text but its uniform shape is built into the model.

### B-07: The 0.5 mT guide field does not move the magnetisation

**Check.** 0.5 mT is ≈ 1% of the anisotropy field (μ0Hk ≈ 62 mT for Ku = 5.25 × 10^4 and Ms = 1.7 × 10^6; calculation 2Ku/Ms = 61.8 mT). The SQUID loop (Fig. S3a inset) shows little slope within ±1 mT. It is plausible, though the guide field is along the earlier saturation direction (Q-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 0.5 mT field is about 1% of the anisotropy field, so it should not change the state appreciably.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
