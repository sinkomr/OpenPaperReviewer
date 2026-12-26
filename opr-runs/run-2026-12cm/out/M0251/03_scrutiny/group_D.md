# Group D: hBN orientation and mechanism

### D-01: Same contrast sign in all regions

**Claim (verbatim).** "At the sample tilt angle used here, a given MoS2 stacking order produces the same sign of DF-TEM contrast in all three regions" (p. 7; Supp. Note 5)

**Internal evidence.** With g = 22.96 nm^-1 and β = 5°, φ = g d tanβ (plus curvature) is about 1.3 rad for d = 6.2 Å and 2.0 rad for 9.5 Å, both below π. The tilt series (Supp. Fig. 3c) shows MBM contrast reversing between 7 and 11° and MM not, as required.

**Literature.** The kinematic description follows the cited diffraction work (not opened; the derivation was checked directly).

**Alternatives.** A thicker spacer in one region could push φ past π at 5°; MBM_II follows the same tilt trend as MBM_I, which argues against it. Regions share the same two MoS2 flakes.

**Standard practice.** Tilt-series calibration is the right control (P-18). X and Y labels are chosen per region, so the equal sign at 5° rests on the calculation.

**Strongest reading.** At 5° a given relative displacement gives the same contrast sign in MM, MBM_I and MBM_II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Note 5; Supp. Fig. 3
- **Summary:** Calculation and tilt series agree.

### D-02: hBN rotation reverses polarization

**Claim (verbatim).** "rotating the hBN spacer by 180° reverses the polarization direction for a given MoS2 stacking order" (Abstract; p. 7; Fig. 3)

**Internal evidence.** In one image series MBM_I and MM bright domains grow at positive V while MBM_II dark domains grow (Fig. 3a; ED Fig. 5). ΔA loops of MBM_II are inverted with the full ±15 V range (Fig. 3b). With D-01, the sign of P for a given stacking differs between the two regions. The regions differ by the 180° pick-up rotation; residual twists are equal to 0.1°.

**Literature.** First-principles calculations find the same reversal in a commensurate, strained 3x3/4x4 cell [C-001].

**Alternatives.** Contrast inversion from thickness is excluded by the tilt series. A response driven by neighbouring MM walls would not give an inverted loop over a large connected area. Region-specific artefacts cannot be excluded from one device. Reviewer's consideration (speculation): for rigid, strictly incommensurate lattices, the leading term in the MoS2 potential averaged over hBN translations is unchanged by rotating hBN by 180°, so a full sign change implies higher-order hybridization or buckling effects; this raises the value of replication but is not evidence against the data.

**Standard practice.** Tier 3: replication in a second device and a potential measurement (KPFM or graphene sensing) on both orientations would be expected (P-10, P-11). Neither is shown. The other devices do not record which orientation they have.

**Strongest reading.** In device T3 the two hBN orientations give opposite polarization for the same MoS2 stacking.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a,b; Supp. Fig. 3; ED Fig. 5; C-001
- **Summary:** Inverted loops with a contrast control; one device.

### D-03: Tilt series confirms d

**Claim (verbatim).** "We can confirm that this estimation is correct by looking at the change of the contrast as a function of tilting angle" (Supp. Note 5)

**Internal evidence.** The curves use d = 9.5 and 6.2 Å with a fitted background, at three tilts. Reviewer's bound: MBM contrast positive at 7° and negative at 11° means π/k_z(11°) < d < π/k_z(7°), with k_z = 2.97 and 4.61 nm^-1, so 6.8 Å < d < 10.6 Å. MM still positive at 11° only gives d < 6.8 Å.

**Literature.** Not needed.

**Alternatives.** d is not fitted and no range is quoted; values from about 8 to 10 Å would also reverse between 7 and 11°.

**Standard practice.** A fit of d with its uncertainty, or more tilts near the zero crossing (P-4).

**Strongest reading.** The tilt data are consistent with d = 9.5 Å and show MBM is thicker than MM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Note 5; Supp. Fig. 3c
- **Would settle it:** Fit d as a free parameter to denser tilt data.
- **Summary:** Data bound d to about 7-11 Å rather than confirm 9.5 Å.

### D-04: Theory predicts the sign reversal

**Check.** The source's supplement shows rotating hBN by 180° changes P from -0.50 to +0.30 pC/m for AB stacking in the 86-atom cell with -2.34% hBN strain [C-001]. The paper notes the commensurate approximation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source shows the reversal as cited.

### D-05: A different polarization mechanism

**Claim (verbatim).** "This reveals a polarization mechanism fundamentally different from that of conventional sliding ferroelectrics" (Abstract)

**Internal evidence.** Sign depends on hBN orientation (D-02) and the step is far larger than separation alone would leave (B-04).

**Literature.** Calculations attribute it to hBN buckling and asymmetric hybridization [C-001].

**Alternatives.** A passive-spacer picture cannot give an orientation-dependent sign. Which microscopic mechanism acts is not tested; the text presents the buckling account as theory.

**Standard practice.** Rests on the single-device rotation result (P-10).

**Strongest reading.** hBN takes an active part, so the origin differs from two directly coupled MoS2 layers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8; C-001
- **Summary:** Follows from the orientation dependence; mechanism itself is not identified.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
