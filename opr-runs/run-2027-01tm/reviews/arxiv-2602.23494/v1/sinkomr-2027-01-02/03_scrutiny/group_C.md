# Group C: Patterned strain and gradient

### C-01: strain patterning

**Claim (verbatim).** "Here, we develop a top-down strategy to pattern transverse strain gradients using helium ion implantation through a lithographically defined mask." (Abstract)

**Internal evidence.** Fig. 3d,e show a periodic 10 um pattern of eps_zz with plateaus about 2 to 2.5 % above the masked stripes, and Fig. 3a-c show the corresponding 0004 peaks. This is direct, local structural evidence.

**Literature.** He strain doping is established [C-005].

**Alternatives.** Resist residue or thickness steps could mimic a pattern in intensity but not a shift of the 0004 peak.

**Standard practice.** One film and one 20 x 10 um area (P-10); enough to show that patterning works.

**Strongest reading.** Masked He implantation produced a stripe pattern of out-of-plane strain, and therefore strain gradients at the stripe edges. The size of those gradients is judged separately (C-05, C-08).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-e
- **Summary:** Nanobeam maps show the intended strain stripes.

### C-02: wafer-scale and reproducible

**Check.** Photolithography and broad-beam implantation can plausibly be scaled, but the paper shows one patterned area and reports no repeat films, wafer map or run-to-run spread.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Strain maps from several films or positions across a wafer.
- **Summary:** No wafer-scale or repeat data are shown.

### C-03: crystallinity after patterning

**Check.** Fig. S5 of the published supplement shows 0002 and 0004 peaks with fringes for the patterned film, broader than the uniform film because two lattice constants are present. This supports retained crystalline order; laboratory fringes do not establish atomic smoothness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014: Fig. S5
- **Would settle it:** A reflectivity fit giving interface roughness.
- **Summary:** Crystalline order is retained; atomic smoothness is not measured.

### C-04: single gradient component

**Claim (verbatim).** "our lithographically defined implantation geometry enables independent and continuous control of a single dominant strain gradient component, while minimizing competing gradients" (p. 3; summary p. 7)

**Internal evidence.** In-plane variation of eps_zz is measured. eps_xx and eps_zx across the boundary are only simulated (Fig. 3f). One dose and one period are shown for patterning, so continuous control of the gradient is not demonstrated.

**Literature.** The published supplement (SRIM, Fig. S1) says He concentration in uncapped films varies sharply in the first few nanometres [C-014]; the patterned film is uncapped, so a depth gradient d eps_zz/dz is expected too. The authors' capped/uncapped comparison finds no magnetic effect of it for uniform films.

**Alternatives.** A vertical gradient common to patterned and uniform uncapped films would not explain a difference between them.

**Standard practice.** Depth-resolved strain or a statement on the vertical gradient (P-2).

**Strongest reading.** The pattern adds an in-plane gradient that is mainly d eps_zz/dx; it is not shown to be the only gradient, nor continuously tuned.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; C-014
- **Would settle it:** Two or more doses and periods, plus a depth profile of c.
- **Summary:** Dominance is plausible; isolation and tunability are not demonstrated.

### C-05: 750 nm effective gradient

**Claim (verbatim).** "Consequently, εzz at each boundary is obtained from the weighted average of this bimodal diffraction signal, leading to an experimentally inferred effective strain gradient ∂εzz /∂x that is laterally broadened over ≈ 750 nm." (p. 3; Fig. 5h)

**Internal evidence.** Fig. 3b shows two separate maxima at the boundary, not one peak at an intermediate Qz. The published Fig. S7 fits two Gaussians: the strained peak stays near 2 % and the unstrained near 0.4 % across the boundary while their intensities exchange over roughly 0.4 to 0.5 um. A weighted average of two fixed values is then a ramp set by the area fraction in the probe (with its tails), not a lattice parameter found at that position. Fig. 5h, the derivative of this ramp, has no unit and its caption cites Fig. 3(b), not 3(e).

**Literature.** Fig. S7 is from the published version [C-014].

**Alternatives.** A sharp step viewed with beam tails, stage drift and a tilted boundary gives the same bimodal signal and ramp. The 40 nm beam has a 144 nm footprint along y only.

**Standard practice.** Deconvolve the measured probe from the boundary, or report the result as an upper limit on the step width (P-14).

**Strongest reading.** The strain changes from unstrained to strained within at most a few hundred nm to about 1 um; no intermediate lattice constant, and so no resolved gradient profile, is observed.

**Severity note.** p. 3 calls the gradient 'effective' and an average of a bimodal signal, and p. 4 says the modelled step is too sharp to measure. The boundaries still lie within that width; the use of 10^6 m^-1 is judged in C-08.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-014: Fig. S7
- **Would settle it:** A knife-edge measurement of the probe and a fit of the boundary as a convolution, or TEM strain mapping of one edge.
- **Summary:** The ramp is an average of two discrete peaks, not a resolved gradient.

### C-06: simulated relaxation length

**Check.** Fig. 3f shows the calculated step rising over roughly -7 to +8 nm for a 20 nm film with free surfaces, as expected when the transition width is set by the film thickness. It holds for that model; real He straggle and mask-edge shape are not included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Expected result of the elastic model described.

### C-07: shear strain negligible

**Claim (verbatim).** "Contributions of the in-plane strain component (εxx ) and the shear component (εzx ) are also plotted in the same graph, clearly indicating their negligible effects on the overall strain gradient in this system." (p. 4, Fig. 3f; used on pp. 6-7)

**Internal evidence.** The film is 20 nm thick, both surfaces are stress-free in the model, and the eigenstrain does not depend on z. The problem is then mirror symmetric about z = 10 nm, so eps_zx is odd in z - 10 nm and vanishes identically on the plane plotted. A zero there says nothing about the shear elsewhere in the film. eps_xx, also plotted, jumps to about +/-0.45 %, which is not negligible beside a 2 % eps_zz step.

**Literature.** The paper's own Eq. 4 makes d eps_zx/dx the only gradient that can change chi_zz linearly.

**Alternatives.** The thickness average of eps_zx is zero in the symmetric model, but the real film has a substrate below and a depth-dependent He profile, both of which break that symmetry.

**Standard practice.** Show eps_zx against x and z, or at a surface (P-6).

**Strongest reading.** In the model, eps_zx is zero on the midplane by symmetry; its size off the midplane and in the real, asymmetric film is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3f, Methods G p. 9, Eq. 4 p. 6
- **Would settle it:** Maps of eps_zx(x, z) with substrate boundary conditions and the SRIM He profile.
- **Summary:** Shear vanishes on the plotted midplane by symmetry alone.

### C-08: gradient of order 1e6

**Claim (verbatim).** "we generate large transverse strain gradients of the order 10^6 m^−1 in epitaxial GdAuGe films" (p. 1; p. 4)

**Internal evidence.** 2 % over 20 nm = 0.02 / 2.0x10^-8 m = 1.0x10^6 m^-1 is a simulated value; the measured figure given is 0.02 / 7.5x10^-7 m = 2.7x10^4 m^-1, 37 times smaller. The text calls them upper and lower bounds (p. 4); the introduction reports the simulated one as what is generated.

**Literature.** None needed.

**Alternatives.** Implantation straggle and mask-edge slope can make the real step much wider than the elastic 20 nm.

**Standard practice.** A measured value with resolution limit (P-14).

**Strongest reading.** The measurement shows a gradient of at least about 3x10^4 m^-1; 10^6 m^-1 is an unverified model estimate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3e,f
- **Would settle it:** A structural measurement with resolution of order 20 nm.
- **Summary:** 1e6 per metre comes from simulation; measurement gives 2.7e4.

### C-09: upper end of platforms

**Claim (verbatim).** "demonstrating that our values lie at the upper end of established functional gradient-engineered systems" (p. 4)

**Internal evidence.** The ranges quoted are 10^5-10^6 m^-1 (bent membranes) and 10^5-10^7 m^-1 (flexoelectric oxides). The measured value here, 2.7x10^4 m^-1, lies below both; even the simulated 10^6 sits in the middle of 10^5-10^7 on a log scale.

**Literature.** Ref 29 was not accessible and ref 30 only as an abstract [C-011, C-012]; the comparison fails on the ranges as the paper states them.

**Alternatives.** None.

**Standard practice.** Compare like with like: measured with measured (P-9).

**Strongest reading.** The simulated local gradient is comparable with other platforms; the measured one is lower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** A measured local gradient above 10^6 m^-1.
- **Summary:** By the paper's own numbers the value is not at the upper end.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-07
- Registry changes made in this phase: none
