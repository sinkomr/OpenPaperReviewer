# Phase 3: Group D, Atomistic simulations

### D-01: IL-DMI mainly sets the bias in the model

**Check.** Fig. 4(b): −4.5 to +4.5 mT as D_y goes from +0.3 to −0.3 µeV, with near zero at D_y = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The simulated bias is odd and close to linear in D_y.

### D-02: IEC enhances or reduces the bias

**Claim (verbatim).** "antiferromagnetic interlayer exchange enhances the bias, whereas ferromagnetic exchange reduces it relative to the IL-DMI effective field in the parameter regime studied" (Abstract)

**Internal evidence.** Fig. 4(d): |B_EB| 3.5–5.0 mT for J < 0 and 0.75–1.75 mT for J > 0, against B_D = 3 mT. At J = 0 it is 2.0 mT, not 3; the statement is about the value relative to B_D and holds, but the offset at J = 0 is unexplained (D-03).

**Literature.** Not applicable.

**Alternatives.** Step size of 0.5 mT gives 0.25 mT resolution in B_EB, smaller than the separations.

**Standard practice.** One set of anisotropies; the stated restriction to this regime is appropriate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** All antiferromagnetic points exceed 3 mT and all ferromagnetic points fall below it.

### D-03: Analytic explanation

**Claim (verbatim).** "Rearranging these equations results in BEB = BD /" (Sec. II B, p. 7)

**Internal evidence.** The algebra follows from the two switching conditions, and the paper offers the picture as qualitative (p. 7). As a direction of change relative to B_D it matches Fig. 4(d). Beyond that it does not: at J = 0 the simulation gives 2.0 mT (formula 3.0); |B_EB| is largest at J = −0.2 (5.0 mT) and falls to 3.5 mT at J = −1.0, while 1/(1 − |J|δ) rises with |J|. Loop width is also symmetric in |J| in the text, whereas the same two equations give width 2B_K/(1 + Jδ).

**Literature.** Not applicable.

**Alternatives.** Domain-nucleation switching in the 30 × 60 system, which the macrospin threshold omits.

**Standard practice.** An analytic estimate is compared with the numbers it explains.

**Strongest reading.** The formula gives the sign of the difference between J < 0 and J > 0 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Overlay the formula on Fig. 4(d) with δ computed from the anisotropies.
- **Summary:** The formula gets the direction of the IEC effect relative to B_D, but not the simulated value at J = 0 or the trend with antiferromagnetic |J|.

### D-04: Parameter regime

**Check.** K_x^top = 0.5 µeV and K_z^bot = 3 µeV (p. 6); Fig. 4(c),(d) uses |J| up to 1.0 µeV, twice K_x^top. The statement holds for D and for the fixed J = −0.3 µeV, and against the terms K_z^top = −10 µeV and K_z^bot = 3 µeV that keep the layers perpendicular to each other; it fails only against K_x^top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4(d)
- **Would settle it:** Restrict the statement to D and J = −0.3 µeV, or show the top-layer direction at large |J|.
- **Summary:** J is swept to ±1.0 µeV while the top layer's in-plane easy-axis term is 0.5 µeV.

### D-05: IL-DMI necessary and fixes the sign

**Claim (verbatim).** "these simulations show that the IL-DMI is necessary for the chiral exchange bias and determines its sign" (Sec. II B, p. 7)

**Internal evidence.** Eq. (1) has easy axes exactly along x and z, so with D = 0 symmetry forbids an odd bias.

**Literature.** Tilted anisotropy shifts loops in perpendicular films [C-009, C-010].

**Alternatives.** Tilt plus J (B-02) is absent from Eq. (1) by construction.

**Standard practice.** A sufficiency result for one mechanism does not show necessity.

**Strongest reading.** In this Hamiltonian, D is needed for the bias and sets its sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Eq. (1)
- **Would settle it:** Run the model with D = 0, J ≠ 0 and a 1° tilted bottom easy axis.
- **Summary:** Necessity holds within a model that has no tilted anisotropy, the other route to the same bias.

### D-06: Definition of the bias field

**Check.** Fig. 5(b) switches near −25 (descending) and +65 mT (ascending) and is plotted as +20 mT; (|−25| − |65|)/2 = −20 mT. The derivation on the same page takes B1 as the ascending branch.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 7; Figs. 4(a), 5
- **Would settle it:** Swap the branch labels.
- **Summary:** With B1 on the descending branch, as stated, the formula has the opposite sign to the plotted loop centre.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05
- Registry changes made in this phase: none
