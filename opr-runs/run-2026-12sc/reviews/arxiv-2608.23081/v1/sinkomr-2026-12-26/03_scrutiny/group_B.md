# Phase 3: Group B, Structural and magnetic energetics

### B-01: Stage-1 energies

**Claim (verbatim).** "the optimized Cmcm, Pnma, and Pmn21 structures have relative energies of 134.1, 12.7, and 0 meV/f.u." (Sec. IV A, p. 3)

**Internal evidence.** Reported without a table; the U value and convergence criteria are not stated. Pmn21-start lies 12.7 meV below Pnma-start for BaFe2S3, yet Table I lists the Neel structure relaxed from Pmn21 as Pnma; the text does not explain whether these are two different Pnma minima.

**Literature.** Not applicable.

**Alternatives.** Different local minima, or different settings.

**Standard practice.** State U, cutoff and convergence.

**Strongest reading.** The energies are as reported for the unstated settings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A
- **Summary:** Reported calculation; settings are incomplete and the 12.7 meV difference is not reconciled with Table I.

### B-02: Disproportionation removed under Neel order

**Claim (verbatim).** "the alternating leg-bond disproportionation introduced in the experimental Pmn21 structure is largely removed during structural relaxation under the Néel antiferromagnetic configuration" (Sec. IV A, p. 4)

**Internal evidence.** Table III gives d_short = d_long = 2.80 A for the Neel state (BaFe2Se3). No BaFe2S3 bond lengths are shown.

**Literature.** Consistent with magnetostrictive origin of block dimerization [C-009].

**Alternatives.** None significant.

**Standard practice.** Routine.

**Strongest reading.** Shown for BaFe2Se3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Summary:** Table III shows equal leg bonds under Neel order for BaFe2Se3.

### B-03: Magnetic order influences structure

**Claim (verbatim).** "the magnetic configuration strongly influences the stable crystal structure" (Abstract)

**Internal evidence.** Bond lengths (Table III) and relaxed space groups (Table I) differ between magnetic orders at both U values.

**Literature.** Magnetostriction driven by block order is established [C-005]; spin-polarized hybrid-functional relaxations show the same coupling [C-009].

**Alternatives.** Space-group labels depend on symprec and on how spin-up and spin-down Fe are treated; bond lengths do not.

**Standard practice.** Relaxed coordinates are not supplied (P-1).

**Strongest reading.** Within collinear DFT the relaxed bond lengths depend on the magnetic order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables I, III; C-005; C-009
- **Summary:** Bond lengths and relaxed symmetry change with magnetic order, consistent with earlier calculations.

### B-04: GGA gives stripe order for BaFe2S3

**Claim (verbatim).** "For BaFe2 S3 , the GGA (U = 0) calculations reproduce the experimentally observed Stripe antiferromagnetic ground state" (Sec. IV B, p. 4)

**Internal evidence.** Stripe is lowest (0 meV) among four orders.

**Literature.** An earlier GGA study found the same [C-002].

**Alternatives.** Other orders were not tested.

**Standard practice.** Routine.

**Strongest reading.** Among the four orders tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Summary:** Table I and an earlier GGA study agree.

### B-05: U = 3 eV fails for BaFe2S3

**Claim (verbatim).** "introducing U = 3 eV stabilizes the Block-B state with a lower-symmetry structure, which is inconsistent with the experimental magnetic ground state" (Sec. IV B, p. 4)

**Internal evidence.** Block-B is 12.2 meV below Stripe.

**Literature.** Stripe order is observed [C-010].

**Alternatives.** None.

**Standard practice.** Routine.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-010
- **Summary:** Table I shows Block-B below Stripe at U = 3 eV, against experiment.

### B-06: Block-B with Pc at U = 3 for BaFe2Se3

**Claim (verbatim).** "the Block-B configuration becomes the lowest-energy magnetic state and is accompanied by the low-symmetry Pc structure" (Sec. IV B, p. 4)

**Internal evidence.** Table I(b) shows this. "Becomes" is loose: Block-B is already lowest at U = 0 (Table I(a)).

**Literature.** Block order is observed [C-004].

**Alternatives.** None for the calculated result.

**Standard practice.** Routine.

**Strongest reading.** At U = 3 eV, Block-B is lowest and labelled Pc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Table I(b) shows the stated result.

### B-07: GGA favours high symmetry and misses the distortion

**Claim (verbatim).** "the GGA calculations favor relatively high-symmetry structures with small band gaps and do not reproduce the experimentally proposed structural distortion" (Sec. IV B, p. 4)

**Internal evidence.** For BaFe2Se3 at U = 0 the lowest state is Block-B with P21 symmetry, and Block-A (14.5 meV higher) relaxes to Pm, the space group of one experimentally proposed model. Only Neel and Stripe give Pnma or Cmcm. Gaps are small (at most 0.47 eV). No U = 0 state is labelled Pmn21.

**Literature.** An earlier study found pure GGA gives Fe-Fe dimerization of 2.82 and 2.58 A in Block-B BaFe2Se3, matching neutron data [C-001].

**Alternatives.** The Pm label of Block-A is not the Pm structure reported experimentally (different magnetic order).

**Standard practice.** Show U = 0 bond lengths.

**Strongest reading.** At U = 0 the gaps are small; the lowest BaFe2Se3 state is low-symmetry, not high-symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I(a); C-001
- **Would settle it:** U = 0 bond lengths and coordinates compared with experiment.
- **Summary:** Table I shows the U = 0 ground state of BaFe2Se3 is low-symmetry P21, so only part of the statement holds.

### B-08: BaFe2Se3 better reproduced by GGA+U

**Claim (verbatim).** "the experimentally observed magnetic and structural properties of BaFe2 S3 are reproduced more successfully within the GGA calculations, whereas those of BaFe2 Se3 are better reproduced by GGA+U" (Sec. IV B, p. 4)

**Internal evidence.** For BaFe2Se3 both U = 0 and U = 3 give the observed Block-B ground state (Table I). Neither relaxed Block-B symmetry (P21, Pc) equals the reported Pmn21 or Pm. No moments, lattice constants or bond lengths at U = 0 are compared with experiment. The half of the sentence about BaFe2S3 holds (B-04, B-05).

**Literature.** An earlier study of BaFe2Se3 concluded that pure GGA is the best description, with moment 2.88 muB and dimerization 2.82/2.58 A in agreement with neutrons [C-001]. Computed gaps at U = 0 (0.47 eV here; 0.46 eV in [C-005]) are already above the measured 0.13-0.25 eV [C-003, C-004].

**Alternatives.** U = 3 may improve some property not shown.

**Standard practice.** A choice of U needs a property that discriminates (P-16, P-17).

**Strongest reading.** GGA reproduces BaFe2S3 better than U = 3; for BaFe2Se3 nothing shown favours U = 3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; C-001; C-003
- **Would settle it:** Compare moments, bond lengths, lattice constants and gaps at several U with experiment for BaFe2Se3.
- **Summary:** Nothing shown favours U = 3 eV for BaFe2Se3: U = 0 gives the same magnetic ground state and gaps nearer experiment.

### B-09: Stronger localization in BaFe2Se3

**Claim (verbatim).** "BaFe2 Se3 may have a stronger tendency toward electron localization than BaFe2 S3" (Sec. IV B, p. 4)

**Internal evidence.** The stated grounds are the U dependence (which does not discriminate for Se, B-08) and a larger lattice constant; no hopping or bandwidth is reported.

**Literature.** Ordered moments of about 1.2 muB (S) and 2.8 muB (Se) support more localized Fe in the selenide [C-010, C-001].

**Alternatives.** Structural rather than correlation differences.

**Standard practice.** Report bandwidths or moments.

**Strongest reading.** The tendency is plausible from measured moments; the paper's own argument adds little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010; C-001
- **Would settle it:** Calculated bandwidths and moments for both compounds.
- **Summary:** Plausible from measured moments, but the paper's U-based argument does not establish it.

### B-10: Experimental magnetic tendencies reproduced

**Claim (verbatim).** "These results reproduce the experimentally observed tendencies toward Stripe antiferromagnetism in BaFe2 S3 and Block-B antiferromagnetism in BaFe2 Se3" (Sec. V, p. 7)

**Internal evidence.** Table I(a) gives both observed ground states at U = 0: Stripe for BaFe2S3 and Block-B for BaFe2Se3. At the default U = 3 eV, BaFe2S3 comes out Block-B (Stripe +12.2 meV); Sec. IV B says so, and the first sentences of the Sec. V results paragraph name the functional used for each compound (bare GGA for S, GGA+U for Se).

**Literature.** Earlier GGA work agrees for both compounds [C-002, C-001].

**Alternatives.** None.

**Standard practice.** One U for both compounds, or a stated reason for two (P-16).

**Strongest reading.** Both observed tendencies are obtained by the calculations, GGA without U giving both; the adopted U = 3 eV gives only the selenide, as the paper states (see B-08, E-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-001; C-002
- **Caveat:** The statement does not carry over to the U = 3 eV default for BaFe2S3.
- **Summary:** Table I(a) gives both observed magnetic ground states at U = 0; the U = 3 eV failure for BaFe2S3 is stated by the paper.

### B-11: Predicted Pc structure

**Claim (verbatim).** "the calculations predict that the Block-B magnetic ground state in BaFe2 Se3 is accompanied by a lower-symmetry Pc structure" (Sec. V, p. 7)

**Internal evidence.** Pc appears at U = 3 eV from a Pmn21 start. At U = 0 the same state is P21 (Table I); from a Pm start at U = 3 it is Pmn21, 37.8 meV higher (Table IV). No coordinates, atomic displacements in A, tolerance test or statement of how up/down Fe (written as Fe and Co) entered spglib are given.

**Literature.** Infrared-phonon analysis argues for Pm in both paramagnetic and magnetic phases [C-009]; x-ray work reports a polar structure [C-014]. Neither reports Pc in the sources read.

**Alternatives.** Label produced by the spin decoration or by symprec; a lower minimum found only from one start.

**Standard practice.** Robustness to U, start and tolerance (P-19).

**Strongest reading.** At U = 3 eV, J = 0, from a Pmn21 start, the lowest relaxed Block-B cell is labelled Pc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables I, IV; C-009
- **Would settle it:** Publish the relaxed coordinates; redo symmetry analysis with spins merged over several tolerances and U values.
- **Summary:** The Pc label is shown only for U = 3 eV from one start; U = 0 gives P21 and robustness is untested.

### B-12: Block supercell dimensions

**Claim (verbatim).** "The Block-A and Block-B states [Figs. 3(c) and 3(d)] consist of ferromagnetically aligned four-spin blocks (↑↑↓↓) along the ladder direction and were described using a 1 × 1 × 2 supercell" (Sec. III, p. 3)

**Internal evidence.** Sec. III sets a = leg, c = rung. A four-spin block along the leg doubles the period along a, so the cell should be doubled along a in this setting; "1 x 1 x 2" doubles c.

**Literature.** Not applicable.

**Alternatives.** The cell may be given in another setting.

**Standard practice.** State the axes of the supercell.

**Strongest reading.** Block states with the Fig. 3 pattern were computed; the cell notation does not match the stated axes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3
- **Would settle it:** State the supercell vectors.
- **Summary:** The 1 x 1 x 2 notation conflicts with a being the leg direction.

## Group B summary

- Verdicts: 7 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
