# Phase 3: Group C, Mössbauer spectroscopy

### C-01: only divalent Eu

**Claim (verbatim).** "No signal at approximately 0 mm/s confirms that Eu is only in the Eu2+ state and that there are no impurities containing Eu3+" (Sec. III C, p.5; Fig. 5)

**Assessment.** The spectra show one absorption line near −11 mm/s and nothing visible near 0 mm/s, which establishes that Eu is predominantly divalent. No upper limit on an Eu3+ fraction is given; the noise in Fig. 5(b) would hide a component of a few per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** Fit an added Eu3+ line near 0 mm/s and quote the upper limit on its area.
- **Summary:** No detection limit is given, so 'no impurities' is too strong.

### C-02: VZZ grows on cooling through contraction

**Claim (verbatim).** "The absolute value of VZZ increases with decreasing temperature (Fig.6), as could be expected due to the lattice contraction" (Sec. III C, p.5; Fig. 6)

**Assessment.** Fig. 6 gives |VZZ| ≈ 13 (300 K) and 33 (15 K) ×10²⁰ V/m², a ratio of 2.5 with error bars of about 5. Between 300 and 15 K the volume changes by (142.8−141.5)/142.8 = 0.9 % (Fig. 2c). A lattice sum scaling as r⁻³ changes by about the same 1 %. Nothing else in the paper explains the rest. In addition, the paramagnetic line width was fitted at 100 K and fixed elsewhere. A simulation run for this review (full 151Eu quadrupole Hamiltonian, powder average) shows that VZZ = −33 with half width 1.21 mm/s is reproduced by VZZ = 0 with half width 1.35 mm/s to 0.4 % of the line depth (rms). The temperature trend may therefore reflect line width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 6
- **Would settle it:** Fits with the width free at each temperature, with the VZZ–width correlation reported.
- **Summary:** A 1 % volume change cannot give a factor 2.5 on a point-charge scaling, and VZZ is correlated with line width.

### C-03: moment angle of 53 degrees

**Claim (verbatim).** "For EuAgAs we obtained the angle β = (53 ± 1.4)◦ ." (Sec. III C, p.7; Fig. 7(a))

**Internal evidence.** One nearly symmetric 4 K powder spectrum. The quadrupole shift scales as VZZ(3cos²β−1)/2, which vanishes at 54.7°. Simulation for this review: VZZ held anywhere from 0 to −50×10²⁰ V/m², other parameters refitted, reproduces the paper's model to about 0.4 % of the line depth (rms); VZZ near zero also allows β = 0° or 90°. The authors could reply that the paramagnetic spectra fix |VZZ| near 33; for line widths of 1.06–1.30 mm/s they give 22–45, and β then stays at 52–54°. That needs the width assumption (C-02).

**Literature.** Both cited neutron studies report moments in the ab plane: in-plane ↑↑↓↓ order [C-001] and a transverse helix [C-002].

**Alternatives.** β near 90° with small VZZ; a distribution of moment directions.

**Standard practice.** Susceptibility anisotropy (P-13). In molecular-field theory χ normal to the ordered moments stays at χ(TN) [C-003], so collinear antiferromagnetic moments at β to c give χ∥c(0)/χ∥c(TN) = sin²β, 0.64 at 53°. Figs. 9(c) and 10(c) show 0.94–0.96 (β about 76–78°); demagnetization lowers this only to about 0.92–0.93. The 0.1 T curve along c in [C-001], Fig. 2(a), is similar (about 0.92).

**Strongest reading.** With |VZZ| about 30 the powder fit gives 52–54°; the susceptibility and neutron results then stand unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a), Fig. 9(c); C-001; C-002; C-003
- **Would settle it:** Single-crystal Mössbauer with the γ ray along c, or χ²(β, VZZ) contours with the width free.
- **Summary:** The powder fit's angle depends on a width-correlated field gradient and disagrees with the along-c susceptibility and neutron work.

### C-04: moments tilted from c

**Claim (verbatim).** "the Mössbauer spectroscopy results reveal that the Eu2+ magnetic moments are tilted with respect to the crystallographic c axis" (Sec. IV B, p.14)

**Internal evidence.** The sentence gives no angle; 53° is judged in C-03. With the fitted VZZ, β = 0 is excluded (4 % rms misfit in the simulation). With VZZ near zero it is not, but the paramagnetic spectra give a large |VZZ| at the fitted widths. Independently, χ falls below TN for H⊥c but hardly for H∥c (Fig. 9), so the moments are mainly perpendicular to c.

**Literature.** In-plane moments were reported [C-001, C-002].

**Alternatives.** An oblique angle versus moments in the plane: the claim as worded covers both.

**Standard practice.** P-14.

**Strongest reading.** As written: the moments are not parallel to c. This does not establish an oblique tilt.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5–7, 9(a,c); C-001; C-002
- **Summary:** Moments are away from c; this does not support the 53° value or non-collinearity.

### C-05: modulation below TN

**Claim (verbatim).** "we can speculate that a modulation of magnetic moments is present just below TN" (Sec. III C, p.7; Fig. 8)

**Assessment.** The 10 K spectrum needs a width of 1.71 rather than 1.21 mm/s. A spread of hyperfine fields from a modulated structure would do this, and so would slow relaxation near TN or a temperature spread across the absorber. No fit with a modulated model is shown. The paper calls it speculation, so severity is Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** A fit with an incommensurate field distribution compared with a relaxation model, at several temperatures between 8 and 12 K.
- **Summary:** Line broadening just below TN has other ordinary causes; the paper labels this speculation.

### C-06: tilt supports non-collinearity

**Claim (verbatim).** "supporting a departure from a simple collinear magnetic structure." (Sec. IV B, p.14)

**Internal evidence.** The paper states that with an axial field gradient Mössbauer spectroscopy is insensitive to rotation of the moment about c. A collinear antiferromagnet with all moments at one angle to c gives the same spectrum as a helix or cone with that angle.

**Literature.** A collinear in-plane structure (β = 90°) has been proposed [C-001].

**Alternatives.** Collinear tilted or in-plane order with domains: not excluded. The authors could reply that an oblique collinear structure is not a "simple" one; the oblique angle is itself not established (C-03).

**Standard practice.** Neutron or resonant X-ray diffraction is needed to determine relative moment directions.

**Strongest reading.** The Mössbauer data constrain only the angle to c, and only conditionally (C-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C (insensitivity to rotation about c)
- **Would settle it:** Single-crystal polarised neutron diffraction.
- **Summary:** An angle to the c axis says nothing about collinearity.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
