# Group D: muon site and dipole fields

### D-01: muons occupy site I

**Claim (verbatim).** "The implanted muons predominantly occupy the single global minimum electrostatic site (Site I, E = 0.000 eV)." (p. 5)

**Internal evidence.** Table 2 lists three minima from electrostatic energies. No calculation settings, muon relaxation of the lattice or zero-point treatment is given.

**Literature.** MuFinder and CASTEP are cited as tools [22], [23].

**Alternatives.** A relaxed calculation could move the site; site II lies 1.87 Å from a Co2+ ion.

**Standard practice.** State functional, supercell and relaxation (P-18).

**Strongest reading.** Site I is the lowest of the candidates computed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Would settle it:** the calculation settings and relaxed structures.
- **Summary:** The site calculation is not described enough to assess.

### D-02: static-field ratio 22.2

**Claim (verbatim).** "This splitting leads to a squared-field ratio of ⟨|Bxy,A,B |2 ⟩/|Bxy,C |2 ≈ 22.2" (p. 6)

**Internal evidence.** A dipole sum made for this review (a = 5.32 Å, c = 7.01 Å, Co at z = 1/2, in-plane moments 0, +m, −m, identical layers, 80 Å sphere) gives for site I 27.8, 29.5 and 6.0 mT per µB, a ratio of 23 with the moments along a. The split into two strong and one weak translate holds for all 12 symmetry-equivalent positions. The ratio depends on the in-plane angle of the moments, which U(1) symmetry leaves free: 23, 17, 13, 9, 20 at 0°, 15°, 30°, 60°, 90°. It also assumes identical stacking of the layers, while [12] reports an incommensurate out-of-plane propagation vector [C-001].

**Literature.** [25] gives the Y-state configuration [C-002].

**Alternatives.** Not applicable.

**Standard practice.** State angle and stacking (P-18).

**Strongest reading.** For frozen in-plane moments along a and identical layers, the ratio is about 22.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** the ratio averaged over angle with the measured stacking.
- **Summary:** Reproduced at one moment angle; it ranges about 9–23 with angle.

### D-03: the splitting accounts for the 2:1 signals

**Claim (verbatim).** "Crucially, the Y -state sublattice splitting of the lowest-energy muon site naturally accounts for the 2 : 1 two-component relaxation dynamics" (Summary)

**Internal evidence.** The splitting needs three-sublattice order. The same fixed 2:1 fractions are used, from 0.02 K to 0.9 K and at 1.753 K, well above TN ≈ 0.15 K, and λ2 is the same from 0.02 to 0.9 K (it is lower, 0.11 µs^-1, at 1.753 K). Without that order the three translates are equivalent and give one rate. The paper's own Δ1 and Δ2 at 1.75 K differ by 2.4 for what would then be one site. The fractions were first taken from fits (B-04) and then explained.

**Literature.** None needed.

**Alternatives.** The 2:1 split of a static or slowly fluctuating internal field into a fast-decaying part and a slow "tail"; two muon sites; a distribution of rates approximated by two exponentials.

**Standard practice.** Show that the two-component structure appears only where the order exists (P-8).

**Strongest reading.** In a frozen Y state the static field at site I splits 2:1 (D-02). Short-range correlations above TN are not shown to reproduce this.

**Reply from the paper.** The explanation is about the ordered Y state (pp. 5–6), where the split is a possible origin of two components. But the paper offers it for the fixed fractions of Eq. (1), used at every temperature, and nothing in the data changes at TN that would tie the two components to the order: λ2 is the same from 0.02 to 0.9 K. So the narrower statement is a hypothesis the data do not test.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: p. 4, Eq. (1)
- **Would settle it:** free fractions against temperature through TN, and a calculation of the rates for the fluctuating state.
- **Summary:** The same two components persist far above the order that the explanation requires.

### D-04: vanishing form factor blinds λ2

**Claim (verbatim).** "destructive interference from anti-aligned in-plane moments causes this form factor to vanish at the three-sublattice ordering wavevector Q = (1/3, 1/3, 0)" (p. 6)

**Internal evidence.** The form factor of a site is F(q) = Σ_R D(r − R) e^{iq·R}. Moving the muon by a lattice vector R0 multiplies it by e^{iq·R0}, so |F(q)|² is identical for the three translates that the paper itself calls translationally equivalent (Fig. 4 caption). It cannot vanish for one and not the others. The small static field on one translate comes from the phase of F(Q) relative to the frozen moments, not from |F(Q)| = 0. From the same dipole sum, the transverse part of F(Q) has magnitude of about 29 mT per µB for x-moments and 21 mT per µB for y-moments, not zero. The propagation vector reported by [12] is also not (1/3, 1/3, 0) [C-001].

**Literature.** [26], [27] are general relaxation theory.

**Alternatives.** λ2 may be temperature-independent because it is not coupled to the Co order (for example a different stopping environment), or because the two-exponential split is not physical.

**Standard practice.** Compute |F(Q)|² (P-4).

**Strongest reading.** In the ordered state, translates see different static fields. That does not make one of them blind to critical fluctuations above TN.

**Reply from the paper.** The authors could say that the anti-aligned B and C moments cancel at one translate (p. 6, Fig. 4c). This has force below an ordering temperature that fixes which sublattice is which: in the dipole sum the weak translate stays at 4.7–6 mT per µB for every in-plane angle, against 16–30 mT at the others, so it would couple weakly to rotations of the in-plane phase. It does not rescue the statement about |F(Q)|², and it does not apply above TN, where the three translates are equivalent and where λ2 is already flat.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; paper: p. 6
- **Would settle it:** an explicit |F(q)|² map for site I.
- **Summary:** Translationally equivalent sites share the same |F(q)|², so it cannot vanish on only one.

### D-05: ratio underlies λ1/λ2

**Claim (verbatim).** "capturing the disparity of the magnitude of in-plane fields underlying the experimental λ1 /λ2 ratio." (p. 6)

**Internal evidence.** Unscaled λ1/λ2 is about 61 (M I, 0.021 K), 10 (M II, 0.099 K) and 6 (M III, 0.118 K). The computed ratio is 9–23 depending on angle and refers to static fields, not to fluctuation spectra.

**Literature.** None.

**Alternatives.** Any large ratio would have been called consistent.

**Standard practice.** State which experimental ratio is compared (P-4).

**Strongest reading.** Both ratios are much larger than one. The wording (p. 6) claims only that a large field disparity underlies a large rate ratio, not numerical agreement; that weaker statement is what stands, subject to D-03, and no conclusion uses the number 22.2 further.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 4
- **Would settle it:** a predicted λ1/λ2 from the fluctuation spectrum, compared with a stated run.
- **Summary:** Both ratios are large, but measured values span 6 to 61, so no numerical agreement is shown.

### D-06: muons blind to the Sz order

**Claim (verbatim).** "the muons are exclusively sensitive to transverse fluctuations in the ab-plane (Bx , By ) and “blind” to the longitudinal static field (Bz ) generated by the Sz solid order" (p. 7)

**Internal evidence.** With Pµ ∥ c a static Bz does not depolarize. But the dipole tensor mixes components: Sz moments also make static Bx, By at a general site. In the same dipole sum, with identical layers these nearly cancel at site I (z ≈ 0, under 1 mT per µB); with a one-sixth out-of-plane modulation, used as a stand-in for the incommensurate stacking [C-001, C-004], they reach about 10 mT per µB. So the Sz order is not excluded as a source of static depolarization.

**Literature.** [16] is a primer; not opened beyond its record [C-009].

**Alternatives.** Static transverse fields from incommensurate Sz order or from in-plane order.

**Standard practice.** Compute the static field of the measured structure (P-8, P-18).

**Strongest reading.** Depolarization comes only from field components normal to c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** dipole fields for the refined incommensurate structure.
- **Summary:** Static Bz is invisible, but Sz order can itself produce static transverse fields.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
