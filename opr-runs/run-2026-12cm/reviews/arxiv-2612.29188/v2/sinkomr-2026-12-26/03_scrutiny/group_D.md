# Group D: Dispersion and exchange Hamiltonian

### D-01: Three-dimensional dispersion

**Check.** Fig. 4(f) shows dispersion along L, and the (H,K,0) maps repeat under (1,1,0) but not (1,0,0), as the rhombohedral condition -h+k+l = 3n requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dispersion along L and the rhombohedral periodicity are visible.

### D-02: Low-symmetry minima imply further neighbours

**Check.** The one-dimensional cuts (Fig. 4(g)-(i)) show the minima clearly, including the mirrored weaker copies from the second twin. The added phrase "characteristic of RKKY interactions" is judged under D-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The minimum near 0.18 meV at q* is well resolved and needs further-neighbour terms.

### D-03: Acoustic-optical splitting implies strong anisotropy

**Claim (verbatim).** "A splitting this large therefore points to strong exchange anisotropy, as expected for spin–orbit-coupled f moments" (Sec. IV, p. 7)

**Internal evidence.** The two branches and the absence of intensity below 0.4 meV at (1,-1,-1) place the optical mode near 0.5-0.6 meV (Fig. 4(j)); the weight argument (75%) is correct from sin^2(2 pi z L). The inference "isotropic exchange would leave both modes gapless" holds only if the two Ce moments are antiparallel. With parallel moments an isotropic exchange gives a gapless acoustic and a gapped optical branch.

**Literature.** None.

**Alternatives.** Isotropic coupling with parallel sublattices.

**Standard practice.** P-9.

**Strongest reading.** A large acoustic-optical splitting is established; together with in-plane antiparallel order it would require anisotropy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Sec. IV; Eq. (2)
- **Would settle it:** Settle C-09, then fit both orderings with the same freedom.
- **Summary:** The splitting is observed; that it needs anisotropy assumes the antiparallel state.

### D-04: Twin fraction 0.71(2)

**Claim (verbatim).** "a majority-twin fraction p = 0.71(2), determined from mirror-related features of the excitation spectrum and consistent with the lower bound p ≥ 0.60 from twin-specific nuclear reflections" (Sec. VII, p. 12; Sec. S6)

**Internal evidence.** The soft-mode values 0.71, 0.68, 0.73 agree with each other. The weak Bragg pair gives 0.215, which Sec. S6 says cannot come from twinning alone and does not explain.

**Literature.** None.

**Alternatives.** Stacking disorder or a minor phase (the paper argues against diffuse rods).

**Standard practice.** P-11: a full nuclear refinement of the twin fraction on the INS sample would be usual.

**Strongest reading.** About 70:30 from the inelastic data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, p. 12; Sec. S6
- **Would settle it:** Refine the twin fraction from many nuclear reflections of the INS crystals.
- **Summary:** The value relies on the model intensity ratio; a second Bragg pair disagrees and is set aside.

### D-05: Models reproduce the dispersion and held-out cuts

**Claim (verbatim).** "These models also pass the more stringent test of predicting features that were deliberately withheld from the fit" (Sec. IV, Fig. 5(e)-(h), Fig. S9, p. 9)

**Internal evidence.** Table S10 gives fitted and held-out rms of 0.06-0.10 meV. An independent linear spin-wave code written for this review reproduces E(F), E(q*) and coordination numbers of Table I and S10 for models A and A' (0.302, 0.281, 0.167, 0.211 meV). The held-out set also entered the acceptance cut (rms at most 0.11 meV, Sec. S7), so it is a selection criterion, not a wholly blind test.

**Literature.** None.

**Alternatives.** None needed for the statement as written.

**Standard practice.** P-12: a profile of chi-square against the key couplings would show uniqueness.

**Strongest reading.** The listed models describe the measured branches at harmonic order to about 0.1 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 5(e)-(h), Fig. S9, p. 9
- **Summary:** Held-out rms errors are 0.062-0.089 meV, below the resolution width.

### D-06: Goldstone velocity close to measurement

**Claim (verbatim).** "gives a Goldstone velocity of 1.1 meV Å, slightly below the measured 1.22(5) and 1.3(1) meV Å" (Sec. IV, p. 9; Table I)

**Internal evidence.** The velocities are slopes, but the energies differ much more: model A gives 0.21, 0.34, 0.42 meV at |q| = 0.16, 0.24, 0.32 per angstrom (this review's calculation) against about 0.32, 0.40, 0.52 measured. The measured slope comes with an intercept of 0.11 meV that the gapless model does not have.

**Literature.** None.

**Alternatives.** A small gap or bond-dependent anisotropy omitted from the U(1) model.

**Standard practice.** P-3: overlay the model on Fig. 3(l).

**Strongest reading.** Model slope is near the data slope; model energies near the zone centre are low by 0.06-0.1 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(l); Table I
- **Would settle it:** Plot the model curves on Fig. 3(l).
- **Summary:** Model energies at the lowest measured q are about a third below the data.

### D-07: All found models give J2/J1 near 0.2

**Check.** Table S10 values run from 0.198 to 0.203. This says what was found within the ansatz and selection cuts; what it implies for the material is D-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True of the six parameter sets listed.

### D-08: Material lies just beyond the Lifshitz point

**Claim (verbatim).** "Here we show that metallic Ce2 Zn17 , built from ABC-stacked honeycomb layers, brings such exchange close to the Lifshitz point" (Abstract (PDF), p. 1; Secs. V, VI)

**Internal evidence.** J2/J1 = 0.199 against 1/6 is a 19% margin. It comes from harmonic fits whose leading correction is 3 to 7 times the energies themselves (E-02), with isotropic exchange assumed on six shells but one. No chi-square profile or uncertainty on J2/J1 is shown, although a profile over 0.05-0.30 was run (Sec. VII). The abstract limits the statement to the XXZ models "that we found", and Sec. VI says the exchanges are not unique; Appendix B says the corrections limit their reliability. The opening and closing statements of proximity (abstract, Sec. VI) do not carry that last limit.

**Literature.** The 1/6 classical point [C-001] and Néel survival to about 0.2 and beyond for the isolated layer [C-002, C-003] are confirmed.

**Alternatives.** Other anisotropy patterns (for example the sublattice-rotated family, or anisotropic J1 and J2) could fit with other J2/J1; a self-consistent renormalised fit could move the parameters.

**Standard practice.** P-12, P-13: uniqueness and a beyond-harmonic or field-polarised fit.

**Strongest reading.** Within a seven-parameter XXZ ansatz fitted by linear spin waves, J2/J1 is about 0.2; the data require sizeable further-neighbour couplings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. V; Appendix B
- **Would settle it:** Show the chi-square profile in J2/J1, open the anisotropy on J1 and J2, and refit with an interacting-magnon or exact method.
- **Summary:** Holds inside one restricted family fitted at a level of theory the paper finds uncontrolled.

### D-09: RKKY supplies the competition

**Claim (verbatim).** "RKKY-mediated competition supplies frustration that places the effective spin- 12 honeycomb layers beyond the classical Lifshitz point while the order survives" (Sec. I, p. 2; Abstract)

**Internal evidence.** No band structure, RKKY calculation or Fermi-surface argument is given. An isotropic spin exchange (de Gennes form, the simplest RKKY) projected on this doublet couples in-plane pseudospin components weaker than c components by (g_perp/g_par)^2 = 1.7e-4, which would give c-axis Ising order. The data require in-plane couplings at least comparable to c-axis ones, so any RKKY account must be an orbital-dependent multipolar one, under which there is no reason for isotropic pseudospin exchange on each shell.

**Literature.** Anisotropic multipolar exchange is discussed in the paper's own reference [58], not opened in this review.

**Alternatives.** Superexchange-like or multipolar couplings not of simple RKKY form.

**Standard practice.** P-14.

**Strongest reading.** A metal with a localised f moment and competing couplings out to 9 angstrom, for which conduction-electron mediated exchange is the likely carrier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Eq. (2); Sec. II
- **Would settle it:** A first-principles or tight-binding estimate of the multipolar exchange shell by shell.
- **Summary:** RKKY is a natural candidate, but no calculation supports it and its simplest form contradicts the ansatz.

### D-10: Vertical bond is ferromagnetic and anisotropic in every fit

**Check.** Jp1 is -0.25 to -0.37 meV and Delta_p1 Jp1 is -0.50 to -0.61 meV in every column of Table S10. It is a property of the ansatz (see C-09 for what the ordering assumption does).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Common to all listed sets.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
