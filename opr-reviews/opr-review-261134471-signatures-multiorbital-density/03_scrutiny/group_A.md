# Group A: Model and method

Re-read: Sec. II (pp. 2–3), Sec. III (p. 5), Appendices A–D, Fig. 5, Fig. 6.

### A-01: Amam hoppings plus staggered potential for Am2m

**Check.** The construction is stated explicitly (Eqs. 1–2) and is a standard minimal way of adding a site inequivalence; it is labelled "a first approximation". Whether it is adequate is a question for the results (P-16), not for this method statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Crystal-field splitting used as the pressure parameter

**Claim (verbatim).** "DFT calculations ... have shown that the “crystal-field” splitting parameter is the leading effect at low pressures [38]. Therefore, ∆xz is hereby used to tune pressure." (Sec. II, p. 2)

**Internal evidence.** No mapping from Δxz to GPa is given in this paper; the GPa labels of Figs. 1, 3 and 7 depend on it (P-1). Sec. III limits reliability to below about 3 GPa; all calculations are at 0–1.4 GPa.

**Literature.** [38] (arXiv version, full text) [C-005] computes the crystal-field splitting by DFT for experimental structures at several pressures and argues that "the difference in orbital content induced by crystal-field splitting is the main effect of pressure in the low-pressure limit"; hopping changes are argued to be small, not computed.

**Alternatives.** Pressure also changes bandwidths and octahedral tilts; at 0–1.4 GPa these changes are small, as both papers argue.

**Standard practice.** A one-parameter pressure model is an accepted simplification if stated; the mapping table would be needed to reproduce the GPa axis (P-1).

**Strongest reading.** The claim as written: the choice is stated, and the cited work makes the argument.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 2, Sec. III p. 7; C-005

### A-03: Single-QY order

**Claim (verbatim).** "We have checked that the orthorhombic structure induces a single-QY = (0, π) order." (Sec. II, p. 3)

**Internal evidence.** Asserted; no free energies of QY, QX or double-Q solutions are shown for the parameters used here (U/tz⊥ = 1.98, JH = U/4, ΔCO/U up to 0.06).

**Literature.** [38] [C-005] reports that "assuming QX = (π, 0) yields much smaller TSDW and smaller gain in the free energy" — for the Amam model with JH = U/10 and no imposed charge order.

**Alternatives.** With JH = U/4 and the staggered potential, a different Q or a double-Q state could compete; nothing shown excludes this, though the orthorhombic anisotropy makes QY plausible.

**Standard practice.** A comparison of the free energies of candidate orders for the parameters used (P-13).

**Strongest reading.** QY is favoured in the closely related model of [38]; for the parameter set of this paper it is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 3; C-005
- **Would settle it:** free energies of QY, QX and double-Q solutions at U/tz⊥ = 1.98, JH = U/4, ΔCO/U = 0.06.

### A-04: B1g/B2g labels follow the experimental convention

**Claim (verbatim).** "the B1g and B2g labels used here follow the polarization conventions of the experimental crystallographic coordinate system. They should not be directly identified with the corresponding form factors in an unfolded one-Ni Brillouin zone" (Sec. III, p. 5)

**Internal evidence.** Appendix C defines B2g from (1,0,0) minus (0,1,0) and B1g from (1,1,0) minus (1,−1,0) in the 2-Ni frame and says the 2-Ni convention "exchanges B1g and B2g channels as compared with the 1-Ni convention"; the Fig. 5 caption says "The 1-Ni convention, used in the experiments". The main-text sentence says the experiments use a crystallographic system that should not be identified with the one-Ni zone. The two passages describe the experimental convention differently.

**Literature.** He et al. [26] [C-001] define x and y "along the Ni-O-Ni bond directions" (the 1-Ni frame), with B1g = x'y' probing X/Y and B2g = xy probing the diagonal; Gim et al. [27] [C-002] use the same labels. The paper's B1g vertex (Fig. 2(d)) weights the diagonals of the 2-Ni zone, which are the Ni–O bond directions of the 1-Ni zone, so the computed channels map onto the experimental labels correctly, as Fig. 5 says.

**Alternatives.** If the main-text wording were the operative one, the channel labels would be swapped relative to experiment and every comparison would invert; the vertex maps exclude this.

**Standard practice.** One explicit statement of axes for theory and experiment (P-18).

**Strongest reading.** The computed B1g and B2g channels correspond to the experimental B1g (x'y') and B2g (xy) of [26, 27]; the main-text description of the experimental convention is inconsistent with Appendix C and with [26].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 5, App. C, Fig. 2(c,d), Fig. 5; C-001; C-002
- **Would settle it:** a single statement giving the photon polarization axes of the calculation relative to the Ni–O bonds, matched to [26].

### A-05: Orthorhombic lattice parameters differ by about 2%

**Check.** Plokhikh et al. [43] [C-009] give in-plane parameters 5.44781 and 5.37835 Å at 150 K, a 1.3% difference, within "only 2%". [42] was not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Response contains dressed bubble and ladder diagrams

**Claim (verbatim).** "the full mean-field response function ... is composed dressed bubble and ladder diagrams, where the propagator is the full, self-consistent mean-field one." (App. D, p. 14)

**Internal evidence.** Eq. (D22) contains the integral over the Hubbard–Stratonovich fields; the text then says "within mean-field ... the path integrals over the fields are dropped" and gives Eq. (D23), χ = −Tr[Ĝ Γ̂ Ĝ Γ̂], a single bubble with mean-field propagators. Fluctuations of ϕ and M about the saddle point — which generate the RPA/ladder series and the collective (amplitude, charge) modes — are removed by that step, so Eq. (D23) and the spectra computed from it (Eq. D37) contain no ladder or vertex corrections. The sentence is inconsistent with the paper's own equations.

**Literature.** Devereaux & Hackl [C-006] show that for B1g and B2g in D4h the Coulomb backflow terms vanish at q = 0 ("the backflow terms make no correction"), so omitting long-range screening is justified for these channels; that result does not cover vertex corrections from the local U, JH interactions in an ordered multiorbital state.

**Alternatives.** None makes D23 contain ladder diagrams.

**Standard practice.** A response consistent with a Hartree–Fock ground state includes RPA vertex corrections (P-19); the bare bubble is a common, stated approximation.

**Strongest reading.** The spectra are mean-field bare bubbles with self-consistently dressed (Hartree–Fock) propagators, without vertex corrections.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. D, Eqs. (D22)–(D23), (D37); C-006
- **Would settle it:** the Raman spectra recomputed with RPA vertex corrections in the charge and spin channels, or the statement corrected to "bare bubble".

### A-07: U and JH tuning unimportant

**Claim (verbatim).** "Specific tuning of U and JH becomes unimportant and only qualitatively changes the phase diagram when U is large enough to produce a magnetic insulator." (App. B, p. 11)

**Internal evidence.** No calculation at other U or JH is shown; all results use U/tz⊥ = 1.98, JH = U/4. The sentence is hard to parse as a testable statement (what is "unimportant", and for which quantity).

**Literature.** [38] [C-005] uses JH = U/10 in its main results, so it does not show robustness at JH = U/4.

**Alternatives.** The Raman peak positions depend on Mz2 and Mx2, which depend on U and JH; the energy-scale identification could change with them.

**Standard practice.** Results at two or three U, JH values (P-14).

**Strongest reading.** Nothing beyond a single parameter set is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B p. 11; C-005
- **Would settle it:** Raman peak positions and order parameters for at least two other (U, JH) pairs; to be testable, the sentence should name the quantity that is insensitive to U and JH.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-05, D-06, D-10, E-01, E-02, F-03, F-04, F-08, F-10), A-01, A-03 (B-01)
- Registry changes made in this phase: none in this group
