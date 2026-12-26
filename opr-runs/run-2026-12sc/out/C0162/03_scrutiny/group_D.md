# Group D: Magnetic interference

### D-01: Fraunhofer pattern observed

**Claim (verbatim).** "We also observe the Fraunhofer diffraction pattern by applying an in-plane magnetic field." (Abstract; p. 8; Fig. 3c)

**Internal evidence.** Fig. 3c shows a central lobe with first minima near ±0.09 T and at least one clear side lobe on each side, in A3 at 5 K. The B = 0 column reaches about 20 uA, above the 15-17 uA of Fig. 3a at the lower temperature of 1.6 K, which is not explained.

**Literature.** Patterns of this kind are standard in c-axis s-cuprate junctions [C-001].

**Alternatives.** An oscillating Ic with side lobes is hard to get without phase interference; what area produces it is a separate question (D-02).

**Standard practice.** Shown for one device; a second would be good to have.

**Strongest reading.** An interference pattern is observed in one NbSe2-Bi2212 junction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** A central lobe and side lobes modulate the supercurrent with field.

### D-02: Tunnelling distance 1.4 nm

**Claim (verbatim).** "Combing these quantities gives rise to a tunneling distance of about 1.4 nm, which is comparable to the thickness (1.5 nm) for half a unit cell of Bi2212." (p. 8)

**Internal evidence.** Phi0/0.1 T = 0.0207 um2; divided by 14 um this is 1.48 nm. The arithmetic is right but the thickness in that relation is the magnetic thickness, d + lambda1 tanh(t1/2 lambda1) + lambda2 tanh(t2/2 lambda2). With NbSe2 50-200 nm thick (p. 6) and lambda about 120 nm, the NbSe2 term alone is 25-82 nm. A 14 um junction would then have a period of 1.8-6 mT or less, not about 100 mT.

**Literature.** Yabuki et al. use flux = (d + 2 lambda) L B for NbSe2 stacks [C-002]; Wang et al. use B = Phi0/[w(d + 2 lambda_c)] for anisotropic electrodes and Phi0/(wd) only for an intrinsic-junction-like layered stack [C-003]. lambda of NbSe2 is about 120 nm [C-004].

**Alternatives.** The interfering region would have to be below about 1 um wide (0.25-0.8 um from the NbSe2 term alone; a small contact or filament), or the pattern may come from a stack of atomically spaced junctions. Nothing in the paper decides.

**Standard practice.** Compare the period with the magnetic thickness (P-18).

**Possible reply.** Yabuki et al. use a much smaller lambda of 5 nm for thin NbSe2 [C-002]. Even then the NbSe2 term is about 5 nm, the period at W = 14 um would be at most about 23 mT, and the conclusion holds. The paper's remark on p. 8 that the current may not spread uniformly does not change the width it uses.

**Strongest reading.** The period corresponds to an area of 0.02 um2. It does not show that a 14 um junction has a 1.4 nm thickness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6; p. 8; C-002; C-003; C-004
- **Would settle it:** Fraunhofer data with both flake thicknesses measured, on junctions of two different widths.
- **Summary:** The formula omits field penetration into the electrodes; the expected period is at least 15 times smaller than observed.

### D-03: Central suppression of current

**Claim (verbatim).** "It indicates that the tunneling current is suppressed in the center of the junction, akin to the behavior previously observed in one of the Pb-Bi2212 junctions [20]." (p. 9, Fig. 3c)

**Internal evidence.** The inset profile (zero over the central 0.2 W) gives nodes at 0.83 and 2.5 times the uniform period, about matching the dashed curve. It is labelled FFT, but no transform, fit criterion or alternative profile is described; a sharp step is not what a band-limited Fourier reconstruction returns.

**Literature.** The abstract of [20] states that its junctions showed homogeneous current density [C-001]; one junction in the body may differ, which was not checked.

**Alternatives.** Magnitude-only data do not fix the phase, so other profiles can fit; flux focusing, a narrower active region or field misalignment also shift nodes.

**Standard practice.** State the inversion method and show residuals (P-7, P-8).

**Strongest reading.** The lobe positions depart from a uniform-junction sinc; where the current flows is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** The inversion procedure and fits of competing profiles, after D-02 is resolved.
- **Summary:** A hand-shaped symmetric step on an unestablished width is not a unique inversion of the data.

### D-04: Persistence in perpendicular field

**Check.** Fig. 3b shows a dark band of about ±3-5 uA out to ±1.5 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** A low-resistance band of a few uA persists to 1.5 T.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
