# Group A: Structure and barrier

### A-01: hBN alignment

**Check.** ED Fig. 2 shows hBN spots in the MBM regions with fitted twists of +1.6°, +0.3°, -0.8° and -0.9°. Diffraction fixes the angle only modulo 60°, so it confirms axis alignment, not 0° against 180°; the claim as written is about axes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Diffraction confirms axis alignment within about 2°.

### A-02: AB and BA remain the ground states

**Claim (verbatim).** "AB and BA remain the lowest-energy stacking orders in MBM, even with the inserted hBN spacer" (p. 4; Supp. Note 2)

**Internal evidence.** Two intensity levels among domains in tilted first-order DF and one level with dark walls in second-order DF (Fig. 1d,e; Supp. Fig. 2). Under the stated D6 symmetry only AB/BA gives that pair of counts.

**Literature.** No outside source needed; the argument is symmetry plus kinematic diffraction.

**Alternatives.** Saddle-point stacking also gives two first-order levels but two second-order levels, which are not seen. A generic position would give three or more levels. The symmetry argument assumes the energy does not depend on the hBN translation, reasonable for a 2.50 against 3.16 Å mismatch.

**Standard practice.** Atomic-resolution imaging would be direct; optional (P-7).

**Strongest reading.** AB and BA are the low-energy states seen in MBM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e; Supp. Note 2; Supp. Fig. 2
- **Summary:** Intensity-level counting excludes the other stacking classes.

### A-03: Domain walls 3.4 times wider

**Claim (verbatim).** "the domain walls in MBM are wider than those in MM by a factor of 3.4" (p. 5; Fig. 1f; ED Fig. 4)

**Internal evidence.** Fig. 1f: 8.2/2.4 = 3.42. ED Fig. 4 fits with r fixed give 8.23 ± 0.07 and 2.40 ± 0.13 nm, ratio 3.43 ± 0.19 (fit error only). The binned medians follow the expected angle dependence in MBM; MM scatter is large.

**Literature.** Method follows the wall-width analysis of strain solitons cited by the paper (not opened; not relied on).

**Alternatives.** Finite resolution broadens the narrower MM wall more than the MBM wall, which would raise the true ratio, not lower it. Local strain could widen walls; many segments reduce that.

**Standard practice.** One device (T1); number of segments per bin not stated (P-16).

**Strongest reading.** In T1, MBM walls are about 3.4 times wider than MM walls.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; ED Fig. 4
- **Summary:** Two analyses give the same ratio.

### A-04: Barrier about ten times lower

**Claim (verbatim).** "We further find an order-of-magnitude reduction in both the stacking-energy barrier" (Abstract; p. 5)

**Internal evidence.** ΔU_SP ∝ δ^-2 at fixed stiffness (Eq. S4). Recomputed: (8.23/2.40)² = 11.8, about ±1.3 from the fit errors. The sine-Gordon profile and tanh² intensity follow from Eqs. S3 and S1.

**Literature.** The cited prediction gives 2.38 to 0.167 meV per atom for an hBN spacer, a factor of 14 [C-002], the same order.

**Alternatives.** Wider walls could instead reflect a larger effective stiffness in MBM (hBN buckling or strain). Equal stiffness is assumed, not measured; ΔU ∝ K/δ², so a 30% stiffer MBM wall would lower the ratio from 12 to about 9. No plausible stiffness change removes the order of magnitude.

**Standard practice.** One device, one method (P-11). The assumption is stated in the text.

**Strongest reading.** The barrier inferred from wall width is about an order of magnitude lower in MBM, given equal stiffness.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; ED Fig. 4; Supp. Note 3; C-002
- **Summary:** Recomputes and matches theory; rests on one device and a stated stiffness assumption.

### A-05: Less twist relaxation

**Claim (verbatim).** "the layers separated by an hBN spacer undergo less twist-angle relaxation due to weaker interlayer coupling" (p. 5)

**Internal evidence.** MM shows larger domains than MBM in Fig. 1d; the T3 MM region is also close to a single domain (Fig. 3a).

**Literature.** A monolayer hBN spacer suppressing reconstruction has been imaged in MoSe2/WSe2 [C-013].

**Alternatives.** Different local strain or pinning in the two regions could also set the domain size.

**Standard practice.** No twist-angle statistics are given; optional.

**Strongest reading.** MM domains are larger than MBM domains in T1 and T3, consistent with weaker coupling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 3a; C-013
- **Summary:** Seen in two devices and physically expected.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
