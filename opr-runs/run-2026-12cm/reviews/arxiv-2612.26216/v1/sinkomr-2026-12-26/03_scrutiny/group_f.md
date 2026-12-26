# Phase 3: Group F, Band alignment and dielectric environment

### F-01: type II with ZnSe

**Claim (verbatim).** "Experimental observation of PL quenching of MoSe2 after capping with ZnSe indicates that the scenario of II-type heterojunction is indeed realized." (Sec. 4, Fig. 6a)

**Internal evidence.** The paper quotes ZnSe affinities from 3.2 to 4.09 eV against 3.9 for MoSe2, so the sign of the 0.19 eV offset depends on which value is chosen. Quenching is then used to choose it, and the choice to explain the quenching.

**Literature.** [C-006] reports that for GaAs–ZnSe the computed conduction-band step is 0.7 eV while the affinity difference is 0.02 eV. [C-015], cited for 3.2 eV, concerns muonium levels; its abstract does not give that value.

**Alternatives.** Non-radiative interface or defect states, disorder, optical interference.

**Standard practice.** Band offsets from XPS or STS, or time-resolved PL showing charge transfer.

**Strongest reading.** Type II alignment is one possible cause of the quenching.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4; C-006
- **Would settle it:** Offset measurement by XPS on thin ZnSe on MoSe2.
- **Summary:** Electron affinities allow either type, quenching has other causes, and the paper's own source [27] finds the affinity rule fails by about 0.7 eV at a ZnSe interface.

### F-02: type I with MgSe

**Claim (verbatim).** "A thin layer of MgSe forms the I-type heterojunction with MoSe2, acting as a barrier for the electrons and trapping them inside the MoSe2." (Sec. 4, Fig. 6b)

**Internal evidence.** 0.3×(3.6−2.8) = 0.24 eV and CB step 0.56 eV give a 0.37 eV barrier, arithmetic correct.

**Literature.** [C-007] infers about 30 % for ZnSe/(Zn,Mg)Se wells; it is not a measurement on MgSe/MoSe2.

**Alternatives.** The brighter emission may come from better interface passivation by a spacer.

**Standard practice.** Direct offset measurement.

**Strongest reading.** MgSe, with its larger gap, is a plausible electron barrier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; C-006; C-007
- **Would settle it:** XPS or STS offsets for MgSe on MoSe2.
- **Summary:** Rests on the same affinity rule plus a 30 % valence-offset fraction taken from strained (Zn,Mg)Se quantum wells and extrapolated to pure MgSe.

### F-03: binding energies

**Claim (verbatim).** "The binding energy of MoSe2 laying on the hBN has a value of 236 meV" (Sec. 4, Eq. (1), Fig. 7)

**Internal evidence.** 2π×8.461 Å = 53.16 Å = 5.32 nm. A variational Keldysh calculation by this review (μ = 0.285 m0, trial exp(−r/a)) gives 254, 171, 160, 119 meV at κ = 2.75, 4.5, 4.85, 6.55, near the plotted 236, ~150, 140, 101; with 53.1 nm it gives 50 meV at κ = 2.75. In Eq. (1) as printed the radicand for n = 1 is negative for all these κ.

**Literature.** α2D and masses agree with [C-009]; [C-012] abstract confirms the method, not the formula.

**Alternatives.** Not applicable.

**Standard practice.** Print the correct formula and units.

**Strongest reading.** Model binding energies of order 100–250 meV for these environments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 7; C-009; C-012
- **Would settle it:** Correct Eq. (1) and r0.
- **Summary:** Values are reproducible to about 20 % with r0 = 5.3 nm, but r0 is printed as 53.1 nm and Eq. (1) as printed gives a negative square-root argument.

### F-04: dielectric effect negligible

**Claim (verbatim).** "In such a structure, exciton lines do not shift significantly due to encapsulation [39]." (Sec. 4)

**Internal evidence.** The paper concludes the dielectric effect 'should not play a crucial role', while its own observed shifts are about 8–14 meV.

**Literature.** [C-005], preprint version: hBN substrate alone −2 meV; annealed −12 meV and sandwiched −21 meV relative to pristine MoSe2 on SiO2; trion binding 31 to 28 meV. These include doping changes. Against annealed MoSe2 already on hBN (−12 meV), adding the top hBN is an increment of about 9 meV. They are far below the 96 meV binding-energy change, which supports only the weaker statement that optical shifts are much smaller than binding shifts.

**Alternatives.** Not applicable.

**Defence pass.** The conclusions (Sec. 5) still name "changes in dielectric function" among the possible causes of the shifts, so no conclusion there rests on this dismissal. The Sec. 4 sentence needs correcting; the severity is Minor.

**Standard practice.** Quantify the expected optical shift.

**Strongest reading.** Optical shifts from dielectric screening are much smaller than binding-energy changes, but can be of order 10 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** hBN-capped control on the same growth.
- **Summary:** The cited preprint reports redshifts of 12 meV (on hBN, annealed) and 21 meV (encapsulated) against SiO2; the roughly 9 meV step from the top hBN matches the shifts to be explained.

### F-05: gap value

**Claim (verbatim).** "The band gap of MoSe2 is around 1.66 eV [24]" (Sec. 4, Fig. 6)

**Internal evidence.** Fig. 1 puts X0 at 1.657 eV, and Fig. 7 gives a binding energy of 236 meV, so the paper's own numbers imply a gap near 1.9 eV.

**Literature.** [C-010]: electronic gap 2.18 eV and optical gap 1.63 eV for MoSe2 on bilayer graphene.

**Alternatives.** Not applicable.

**Standard practice.** Use the quasiparticle gap in band diagrams.

**Strongest reading.** The optical gap is about 1.66 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010
- **Would settle it:** Replace with the quasiparticle gap; valence offsets change accordingly.
- **Summary:** About 1.66 eV is the optical (exciton) energy; the single-particle gap of monolayer MoSe2 is larger by the binding energy.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
