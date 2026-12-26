# Group E: Model and mechanism

### E-01: Hybridisation parameters

**Check.** They are fit results (Methods, p. 18) with no uncertainty. Eq. (1) gives t_c ≈ 44 meV from t_e,B = 24 meV when the first bracket term is squared, as dimensions require; it is printed unsquared (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted values, internally consistent apart from a printing error in Eq. (1).

### E-02: Calculations reproduce the opposite shifts

**Claim (verbatim).** "Microscopic zone-folding calculations reproduce the opposite shifts when the van der Waals gap and interlayer tunnelling strength are varied" (Abstract; Fig. 4c,d)

**Internal evidence.** Fig. 4c,d varies one parameter, t_X−IX (= t_e,B). No van der Waals gap enters. t_h,B = 66 meV, the larger of the two fitted couplings, is held fixed, although a gap change alters conduction and valence tunnelling alike.

**Literature.** The model of [23] contains both interlayer conduction and valence tunnelling [C-002].

**Alternatives.** Re-implementation for this review (05_methods.md, Topic 4): with t_h fixed, dE/dt_e is −1.9, −0.9 and +1.5 to +1.7 for the three branches, close to Fig. 4d. With t_h scaled in proportion to t_e it is −2.9, −1.4 and about −0.8: all three move the same way. The highest branch stops opposing the lowest when t_h's fractional change exceeds about 0.7 of t_e's.

**Standard practice.** All distance-dependent parameters vary together, or the choice to freeze them is justified (P-25).

**Strongest reading.** Varying conduction tunnelling alone produces opposite shifts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 13, p. 18
- **Would settle it:** Show Fig. 4d with t_h and E_Y varying with gap, using computed decay lengths.
- **Summary:** Opposite shifts are obtained by varying conduction tunnelling only; the re-implementation loses them if valence tunnelling scales with it.

### E-03: Tunnelling modulation 0.85 meV

**Check.** The slope m = 1.77 is close to the re-implementation (1.5 to 1.7 with t_h fixed), and 0.85/24 = 3.5 %. But it divides the D-05 value, which is not a resonance shift, by a slope that depends on holding t_h fixed. No uncertainty.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 13
- **Would settle it:** Resonance-fit energy shift and a gap-consistent slope.
- **Summary:** Inherits an unvalidated energy shift and a model-dependent slope.

### E-04: The LBM modulates exciton hybridisation

**Claim (verbatim).** "The coherent layer breathing mode modulates exciton hybridization in a moiré heterobilayer" (Title)

**Internal evidence.** A 0.61 THz mode modulates the hybridised resonances (C-01), with opposite spectral orientation at the two ends (D-02). The mode identity is open (C-07) and the model link depends on which tunnelling is varied (E-02). The amplitude of the hybridisation change is not established (E-03).

**Literature.** [46] attributes oscillations in MoSe2/WS2 to modulation of the moiré potential [C-006].

**Alternatives.** Modulation of the interlayer exciton energy E_Y through the gap, of the valence tunnelling, of intralayer energies through strain (as [34] proposes for MoSe2/WSe2 [C-005]), or of dielectric environment. The strain or dielectric routes would tend to shift branches alike and are disfavoured by D-02; an E_Y modulation shifts the branches in the same direction in the re-implementation and is also disfavoured, but the combinations are not tested.

**Standard practice.** Alternatives compared quantitatively (P-7, P-11).

**Strongest reading.** A coherent out-of-plane-type mode modulates the hybridised B excitons in a way that a change of conduction-band tunnelling can account for.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; C-005; C-006
- **Would settle it:** Resolve C-07 and E-02; repeat on a second aligned device.
- **Summary:** A coherent mode modulates the hybrid excitons; that it is the LBM and acts through tunnelling as modelled is likely but not shown.

### E-05: Initial compression

**Claim (verbatim).** "Analysis of the phase of the oscillations shows that the optical pump induces an initial compression of the heterobilayer." (Abstract)

**Internal evidence.** The oscillation at half period (5.6–5.8 ps) shows the lower group red-shifted and hX_B,3 blue-shifted, read as larger coupling, hence smaller gap. The step from phase to compression uses the model's sign of dE/dt and the assumption that only t_e changes (P-24).

**Also.** Fig. 4b, read as a resonance shift, would give the opposite sign to Fig. 4a (D-05).

**Literature.** Photo-induced interlayer electrostatic attraction, which favours compression, is one of the generation mechanisms in [34] [C-005].

**Alternatives.** With t_h varying too, the lowest branch still indicates larger coupling, but the model then no longer gives the observed sign for hX_B,3, so the sign rests on a model that has not been shown consistent. No gap–energy relation is computed.

**Standard practice.** Phase uncertainty and a signed, independently checked coupling (P-5, P-24).

**Strongest reading.** The data and the frozen-t_h model together suggest an initial compression (the Discussion says "suggests").

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c; p. 14
- **Would settle it:** A gap-resolved calculation of the branch energies, or a direct structural probe such as ultrafast electron or X-ray diffraction.
- **Summary:** Compression follows only within the one-parameter model; the abstract's "shows" is stronger than the evidence.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
