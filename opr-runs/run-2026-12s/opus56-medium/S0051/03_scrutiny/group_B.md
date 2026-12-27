# Phase 3: Group B, Interface roughness and what it is said to produce

### B-01: RMS roughness at high pressure

**Check.** The inset's 13.9 nm height scale and granular surface are compatible with an RMS of 2.1 nm. One image, no uncertainty, on an 80 nm film and not on the full stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c) inset
- **Summary:** The value is compatible with the 13.9 nm height scale of the image.

### B-02: RMS roughness at low pressure

**Claim (verbatim).** "a RMS roughness of ∼1nm was observed for the film deposited at an order of magnitude lower pressure" (Results, p. 3; Fig. 2 inset)

**Internal evidence.** The inset's height scale is 1.1 nm. The standard deviation of values confined to a range R cannot exceed R/2, here 0.55 nm, and for a surface of this appearance is nearer R/6 to R/4, about 0.2-0.3 nm. An RMS of 1 nm does not fit the image unless the colour scale is clipped.

**Literature.** None needed.

**Alternatives.** The colour scale may be truncated, the RMS may come from a larger scan, or 1 nm may be the peak-to-valley height.

**Standard practice.** State the scan size and how the RMS was computed.

**Strongest reading.** The low-pressure film is much smoother than the high-pressure film. The contrast may be larger than the factor of two stated, which would help the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c) inset, 1.1 nm height scale
- **Would settle it:** the AFM data file, or the RMS computed from the image shown
- **Summary:** A 1 nm RMS does not fit an image scaled to 1.1 nm unless the scale is clipped; the contrast between films survives and may be larger.

### B-03: Higher saturation field means out-of-plane magnetization

**Claim (verbatim).** "This indicates additional out-of-plane component of magnetization at the rougher interface, consistent with earlier reports[39, 40]." (Results, p. 3)

**Internal evidence.** Only in-plane M(H) is shown, over the first quadrant. No out-of-plane loop, torque, FMR or neutron measurement is reported. At zero field the rough stack keeps slightly more of its in-plane moment (0.744) than the smooth one (about 0.72), which gives no sign of moments turned out of the plane at remanence.

**Literature.** Zhao et al. calculate that roughness raises the in-plane demagnetizing factor [C-013], which would make in-plane saturation harder; that need not mean a static out-of-plane component. [39] is a tight-binding study of Cr-based superlattices and its abstract does not mention saturation or out-of-plane magnetization [C-012]. [40] was not opened (C-015).

**Alternatives.** Domain-wall pinning, a spread of grain anisotropy or strain, and the roughness demagnetizing field all widen an in-plane loop.

**Standard practice.** An out-of-plane loop on the same stack is the ordinary test.

**Strongest reading.** The high-pressure stack is magnetically harder in the plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2(c); C-013
- **Would settle it:** M(H) with the field out of plane, or polarized neutron reflectometry, on both stacks
- **Summary:** A wider in-plane loop shows harder magnetism, not an out-of-plane component; no out-of-plane measurement is shown.

### B-04: Saturation fields 130 and 90 mT

**Claim (verbatim).** "the multilayer deposited at a higher pressure exhibited a higher saturation field of approximately 130 mT, compared to the sample deposited at lower pressure, which showed a saturation field of around 90 mT" (Results, p. 3; Fig. 2(c))

**Internal evidence.** In Fig. 2(c) the branches meet at 90-100 mT (low pressure) and 130-140 mT (high pressure). At 90 mT the low-pressure moment is only 0.94 of its 200 mT value and still rising.

**Literature.** None needed.

**Alternatives.** The numbers are the fields where hysteresis closes, not where the moment saturates.

**Standard practice.** Define the criterion and give a reading uncertainty.

**Strongest reading.** Hysteresis closes near 90-100 mT and 130-140 mT; the ordering is as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** the criterion used, and the loops extended to true saturation
- **Summary:** The values match where the hysteresis closes, not saturation; the moment is still rising at 90 mT.

### B-05: Rashba coupling vanishes at a flat interface

**Claim (verbatim).** "For a bias current perpendicular to an ideally flat Nb-Pt interface the Rashba Hamiltonian, given by HR = αR (E × p) · σ, becomes zero because the inversion symmetry breaking field E and the electron momentum p become parallel." (Results, p. 2)

**Internal evidence.** The argument replaces the momentum operator of every electron by the direction of the net current. In a metal the carriers at the Fermi surface have in-plane momentum whatever the direction of a bias current, so E × p is not zero for them. What averages to zero over the Fermi surface is the spin polarization a normal current induces, not the Hamiltonian.

**Literature.** The theory the paper relies on treats this case. Bergeret and Tokatly take a flat multilayer, current along the normal, with a finite Rashba constant α, and find that α contributes to the triplet-generating term [C-004]. Satchell et al. use the same expression with α nonzero for flat layers with perpendicular current [C-005]. Flokstra et al. report triplets at Nb/Pt interfaces described as flat and clean [C-006].

**Alternatives.** A narrower statement may be meant: at a flat interface a perpendicular current produces no Edelstein polarization. That is reasonable, but it is not what the sentence says and it does not suppress singlet-triplet conversion.

**Standard practice.** Use the cited condition, which restricts the exchange field and not the flatness of the interface.

**Strongest reading.** A perpendicular current does not by itself give a net Rashba spin polarization at a flat interface.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005; C-006
- **Would settle it:** a calculation of the conversion for flat and rough interfaces with the same α
- **Summary:** The cited theory has finite Rashba coupling and triplet generation at flat interfaces with perpendicular current; carriers have in-plane momentum regardless of bias.

### B-06: Roughness enables Rashba coupling

**Claim (verbatim).** "the finite roughness at the Nb/Pt interface enables an interfacial Rashba SOC" (Discussion, p. 5)

**Internal evidence.** Fig. 2(b) is a drawing. No quantity that depends on spin-orbit coupling is measured for either interface.

**Literature.** Rashba coupling is expected at flat interfaces already (B-05) [C-004, C-005].

**Alternatives.** For randomly tilted facets, local E × p terms for a perpendicular current point in all in-plane directions and cancel in the average over a 300 nm pillar unless some direction is preferred.

**Standard practice.** Compare Pt with a light metal at equal roughness (P-27).

**Strongest reading.** Tilted facets change the local direction of the interfacial field. Whether that increases conversion is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 5, Fig. 2(b); C-004
- **Would settle it:** rough devices with Cu in place of Pt, or a direct spin-orbit torque or spin-pumping measurement on both interfaces
- **Summary:** Shown only as a drawing; no spin-orbit quantity is measured, and random tilts average out over the pillar.

### B-07: Roughness carries up the stack

**Check.** The Pt/Ni/Pt line in the SEM side view is wavy in Fig. 3(a) and straight in Fig. 3(c), as stated. The images show the milled face only and no roughness value is extracted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(c)
- **Summary:** The barrier line is visibly wavy in the rough device and straight in the smooth one.

### B-08: Broader 10 K magnetoresistance in the rough device

**Check.** The fitted peaks in Fig. 3 are roughly twice as wide in the rough device and sit at −30 and +24 mT against ± 12 mT. Point scatter is about 0.2 mΩ on peaks of 0.5-1.4 mΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), 3(d)
- **Summary:** The peaks are about twice as wide and lie at higher field in the rough device.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-06
- Registry changes made in this phase: none
