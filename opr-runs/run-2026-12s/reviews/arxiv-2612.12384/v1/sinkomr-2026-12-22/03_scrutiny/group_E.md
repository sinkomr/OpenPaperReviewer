# Scrutiny, group E: Field-induced states and electronic transport

### E-01: Plateau sequence

**Check.** Fig. 9c shows the steps including the narrow 1/6 and 5/6 ones; C-001 reports them at 1.8 K. Table 1 lists only 1/3 and 2/3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 7a, 9c; C-001
- **Summary:** Visible in the 2 K and 1.8 K magnetization.

### E-02: Origin of the plateaus

**Check.** C-001 reproduces the M(H) curves by Monte Carlo with exchange to fourth neighbours and dipolar terms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Modelled in the cited study with couplings to fourth neighbours.

### E-03: Field-induced structures

**Check.** C-001 refines the three major plateaus. C-002 says the 1/6 configuration is unclear, so 'each' should read 'each major'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-001; C-002
- **Summary:** Refined for the three major plateaus; the 1/6 and 5/6 structures are not determined.

### E-04: Distortion splits Dirac cone

**Internal evidence.** Fig. 8a is a sketch without bands of HoAgGe.

**Literature.** C-004 draws the same sketch, but concludes that its large value comes from Weyl points 'due to TRS breaking rather than inversion symmetry breaking'.

**Alternatives.** Exchange splitting and spin-orbit coupling in the field-polarized state can create the nodes.

**Standard practice.** Band structure with and without distortion.

**Strongest reading.** A distorted lattice lacks an inversion centre in one layer; the splitting mechanism is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; C-004
- **Would settle it:** Calculated bands separating distortion from magnetic order.
- **Summary:** Only a schematic is shown, and the cited study attributes its Weyl points to time-reversal breaking.

### E-05: Large anomalous Hall conductivity

**Internal evidence.** Fig. 8b reads about 1100 at 2 K and 2250 at 12 K (to about 100). 12 K is above T2. The Fig. 8 caption calls panel (b) resistivity; its axis is conductivity.

**Literature.** C-004 states both values. Calculation from Fig. 9c,b (H//b, another study): sigma ~ rho_AH/(rho_a rho_c) = 3.3e-7/(8.0e-5 x 2.3e-5) = 180 per ohm per cm at saturation (260 with the in-field resistivities), 4 to 6 times smaller.

**Alternatives.** Field direction, Hall geometry, sample, and the subtraction of a field-linear term could all contribute to the difference; neither source settles it.

**Standard practice.** Show raw rho_yx, the ordinary-term fit and rho_xx for each geometry (P-12).

**Strongest reading.** A large anomalous Hall conductivity is reported for H//a by one study.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; C-004
- **Summary:** Matches the figure and the cited study; the scale differs from the other transport study.

### E-06: Intrinsic AHC beats known antiferromagnets

**Internal evidence.** Fig. 8d compares five antiferromagnets (up to about 500). The scaling fit is not shown. Sec. 4 says the value is 'comparable to those reported for other typical AFM systems'.

**Literature.** C-004 claims the value surpasses all known antiferromagnets from the same short list.

**Alternatives.** Two-resistivity scaling over a narrow T range can misassign intrinsic and extrinsic parts.

**Standard practice.** A systematic survey and the fit with uncertainty (P-12).

**Strongest reading.** The quoted intrinsic value is large and exceeds the five antiferromagnets plotted.

**Severity.** Minor: Sec. 4 claims only 'comparable to those reported for other typical AFM systems', which stands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8d, Sec. 4; C-004
- **Would settle it:** Show the scaling fit with uncertainty and a systematic comparison.
- **Summary:** Five selected antiferromagnets do not establish a record, and Sec. 4 says only 'comparable'.

### E-07: Weyl points cause the AHC

**Internal evidence.** No calculation is shown in the review.

**Literature.** C-004 computes bands 'for the FM state considering magnetic moment along the a-axis' and reports qualitative agreement. It does not compute the ice-rule plateau states that exist below T2 at intermediate field.

**Alternatives.** Plateau-state band folding (C-002) or extrinsic scattering could contribute.

**Standard practice.** A calculation in the measured magnetic state.

**Strongest reading.** DFT for a polarized state finds Weyl points near the Fermi level with a Berry-curvature Hall response of similar order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; paper: Sec. 3.2
- **Would settle it:** Berry-curvature calculation for the measured field-induced states.
- **Summary:** The calculation is for a ferromagnetic state, and agreement with experiment is only qualitative.

### E-08: Hall hump observed

**Check.** Fig. 8c shows a residual peaking near 1.6 micro-ohm cm at 2 K and about 3 T, as C-004 reports. This is a statement about the residual of a particular decomposition; its meaning is E-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c; C-004
- **Summary:** A residual of this size is shown after the stated subtraction.

### E-09: Hump is a topological Hall effect

**Internal evidence.** The topological part is what remains after removing R0 H + Rs M. Fig. 9b shows anomalous Hall resistivity of about 0, −0.18, −0.06 and −0.33 μΩ cm as M rises through the plateaus (H//b), so the AHE is not proportional to M; Sec. 3.3 also reports different values at equal M. The structures of Sec. 3.1 are in-plane Ising spins: for coplanar spins Si.(Sj x Sk) = 0, so scalar spin chirality vanishes.

**Literature.** C-004 attributes the residual to non-coplanar structures and cites C-001 for them; C-001 obtains its field structures by reversing spins 'with negligible rotation from their local Ising axis'. The supplement of C-002 says the usual topological-Hall subtraction is not directly applicable to HoAgGe because metamagnetic transitions change the bands.

**Alternatives.** Band reconstruction at each metamagnetic transition, state-dependent Berry curvature and multiband ordinary Hall effect all give a hump. The C-002 preprint supplement reports out-of-plane components ordering near 2.5 K (1.5(6) Bohr magnetons on the 2/3 plateau, without a better refinement), so non-coplanarity is possible at 2 K; it is not established, and the residual persists to 11 K (Fig. 8c).

**Standard practice.** Independent evidence of chirality, or a decomposition that does not assume AHE proportional to M (P-13).

**Strongest reading.** A non-monotonic Hall signal not described by R0 H + Rs M.

**Severity.** Critical: the hump (E-08) and the large AHC (E-05) are judged as separate claims, so no narrower form of 'topological' remains, and no passage supplies the missing evidence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Secs. 3.1, 3.3; C-001; C-002; C-004
- **Would settle it:** Neutron measurement of any out-of-plane or non-coplanar order in the field range of the hump.
- **Summary:** The residual assumes a Hall term proportional to M and needs non-coplanar spins; neither is shown.

### E-10: Nonlinear transverse signal

**Check.** Fig. 8e: about 4 nV at 1.8 K and 2 nV at 3 K near 170 kA/m^2; 7.5, 9 and 16 K are within about 0.4 nV of zero with the opposite sign. C-005 (abstract) agrees. A reversal control with the two time-reversal states is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8e; C-005
- **Summary:** Quadratic signal at 1.8 and 3 K, near zero at higher temperatures.

### E-11: Symmetry accounts for both nonlinear effects

**Internal evidence.** Fig. 8e shows essentially no signal at 7.5 and 9 K, inside the range where the same group is assigned. The next sentence asks for experiments to see whether a signal 'emerges below T2'.

**Literature.** C-005: the signal 'remains nearly zero' between 7 and 11.6 K, which its authors call incompatible with previous magnetic toroidal assignments, and reassign the two phases.

**Alternatives.** Symmetry may allow the response while its size is small in the partially ordered phase, or the domain population may cancel it.

**Standard practice.** Report the disagreement and test with a domain-selecting field history (P-14).

**Strongest reading.** The group permits both responses; symmetry does not say why one is absent between T1 and T2.

**Severity.** Minor: the end of Sec. 3.2 already leaves open whether a finite signal emerges below T2 and asks for experiments; the missing report of C-005 is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8e; C-005
- **Would settle it:** Zero-field nonlinear transport between 7 and 11.6 K after domain selection.
- **Summary:** The cited transport study finds no signal from 7 to 11.6 K and disputes the earlier assignment; the review leaves this out.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-08
- Registry changes made in this phase: none
