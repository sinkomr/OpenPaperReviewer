# Group A: Thermodynamics and diffraction

### A-01: Transition at 1.59 K

**Check.** The specific-heat peak sits at 1.59 K (Fig. 1(c)). The susceptibility maxima are broad and sit slightly higher, about 1.7 K on a 600 dpi crop of Fig. 1(b), as is usual for an antiferromagnet, so TN is fixed by the heat capacity and the kink, not by the susceptibility maximum. The earlier work reports the same transition [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The specific-heat peak at 1.59 K is sharp and clear.

### A-02: Field anisotropy of the transition

**Check.** The curves and inset of Fig. 1(c),(d) show strong suppression for H along c and weak suppression in-plane. The paper does not model the size of the in-plane shift; with g_perp = 0.055 the in-plane Zeeman energy is about 1.7% of its saturation value at 9 T, so the 6% shift probably needs crystal misalignment or admixture of excited levels. That affects no stated conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly in the field-dependent heat capacity.

### A-03: No magnetic Bragg intensity

**Claim (verbatim).** "Despite the thermodynamic transition, neutron diffraction reveals no additional magnetic Bragg intensity" (Sec. II, Fig. 1(e)-(g), p. 3)

**Internal evidence.** Difference mesh scans at L = 0, 0.5, 1 (Fig. 1(f), Fig. S5) are flat within noise, rocking scans overlap (Fig. 1(g)), and a second crystal agrees (Sec. S3.4).

**Literature.** No external statement is needed.

**Alternatives.** Lack of sensitivity is addressed by the bound of A-04. A large c-axis moment would have been seen.

**Standard practice.** P-5 and P-6 are met: the bound is converted through the nuclear scale factor and symmetry candidates are enumerated (Tables S3, S4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1(e)-(g), p. 3
- **Summary:** Mesh and rocking scans, with a second crystal, show nothing on cooling.

### A-04: Upper bound on the in-plane moment

**Check.** Recomputed: intensity scales as the moment squared, so sqrt(26 counts / 1.0e3 counts) = 0.161 (in units of 1 muB). The domain-average argument is sound. The noise floor rests on pixel scatter, and the nuclear fit has a large reduced chi-square (110, Fig. S4), which limits how exactly the count scale is known.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic from the stated noise floor and counts gives 0.16.

### A-05: Diffraction said inconclusive on a c-axis moment

**Claim (verbatim).** "so neither the diffraction bound on a c-axis moment nor the magnetization data alone are conclusive about the moment direction or a ferromagnetic component" (Sec. IV, p. 9)

**Internal evidence.** The paper gets Delta S/S = 0.64-0.87, so a c-axis moment would be 2.09 muB x (0.13 to 0.36) = 0.27 to 0.75 muB. No c-axis bound is printed. Scaling the in-plane bound by the structure factors of Table S4 (c-axis antiferromagnet, |Qm| about 0.79 at (1,0,1)-type reflections, against a family average of 0.52 in |Qm|^2 for in-plane) gives about 0.16 x sqrt(0.52/0.62) = 0.15 muB. Even the smallest reduced moment is 1.8 times that (3.3 times in intensity).

**Literature.** None needed.

**Alternatives.** Delta S/S was computed for in-plane-ordered models; a c-axis state could have a different reduction, which is the one reading under which the sentence could hold, and it is not computed.

**Standard practice.** P-6: an explicit c-axis bound would be expected.

**Strongest reading.** The diffraction data probably exclude even a strongly reduced c-axis moment; the statement about a ferromagnetic component is a separate matter (C-08).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S4; Sec. S3.4; Sec. IV
- **Would settle it:** Print the c-axis bound from the same mesh scans and structure factors.
- **Summary:** On the paper's own numbers the reduced c-axis moment would still exceed the diffraction sensitivity.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
