# Scrutiny, group D: DFT energetics and spin model

### D-01: Near-degeneracy

**Claim (verbatim).** "the FM and AM configurations lie only 0.11 and 0.40 meV/f.u. above the AFM ground state, respectively." (Abstract, p. 1; Table I)

**Internal evidence.** VASP (.64 potentials, U = 6 eV) gives 0.40 and 0.11. The same Table I's all-electron column gives 0.8 for AM. The methods say the .54 potentials put FM-x lowest, against experiment. The all-electron runs with SOC used a 3×3×3 mesh, coarse for a metal at the 0.1 meV level. No convergence or U test is shown. The abstract quotes only the VASP values.

**Literature.** Jin et al. (U = 8 eV, three functionals) put FM-z 6.8–12.7 meV/f.u. above A-type AFM [C-001], where this paper has FM-z 0.65 meV above it (1.05 − 0.40). Codes agree well on equations of state [C-010], but that does not make 0.1 meV differences in a correlated magnet converged.

**Alternatives.** Near-degeneracy may reflect the U and potential choice.

**Standard practice.** P-22.

**Strongest reading.** In the stated VASP setup the three collinear states lie within 0.4 meV/f.u. Their order is not robust.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; paper: Sec. V; C-001, C-010
- **Would settle it:** k-mesh and cutoff convergence to below 0.02 meV/f.u., a U scan, all potentials and codes in one table, and helical configurations in a doubled cell.
- **Summary:** The numbers hold for one setup; all-electron and other potentials change them by as much as the gaps.


### D-02: Origin of the ground state

**Claim (verbatim).** "These calculations not only clarify the origin of the observed ground state but also reveal the remarkable near-degeneracy among the AFM, AM, and FM phases" (Sec. II, p. 4)

**Internal evidence.** Table I compares four collinear states. No exchange mechanism is extracted beyond the model tested in D-05 and D-06.

**Strongest reading.** In one setup the period-4 state is lowest among those tried.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Sec. V
- **Would settle it:** An exchange decomposition (for example from several non-collinear configurations) showing why period-4 order wins.
- **Summary:** The calculations give energies of assumed states; they do not explain their origin.


### D-03: Anisotropy energy

**Claim (verbatim).** "our calculations reveal only a very small magnetocrystalline anisotropy energy (∼ 0.07 meV/f.u. for the (0,0,1/2) AFM), favoring moment alignment along the a-axis, consistent with the neutron diffraction results" (Sec. II, p. 4)

**Internal evidence.** Table I gives FM-z − FM-x = 0.94 meV/f.u., 13 times the quoted 0.07. Calculation: the corresponding anisotropy field 2K/m = 2 × 0.94 meV / (7 µB) = 4.6 T, well above the saturation-field difference of about 1 T in Fig. 2b. The neutron data cannot fix the in-plane direction (C-04).

**Literature.** Jin et al. also find small in-plane anisotropy [C-001].

**Strongest reading.** The computed AFM anisotropy is small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 2b
- **Would settle it:** Tabulate the AFM anisotropy energies and explain the FM-state value.
- **Summary:** The agreement with neutrons is empty, and Table I implies a much larger FM anisotropy.


### D-04: Heisenberg spiral

**Claim (verbatim).** "a simple Heisenberg model favors a spin-spiral ground state" (Abstract, p. 1)

**Internal evidence.** With J3 < 0 the chain minimum is cos θ = −J2/4J3. With the paper's J3 = −J2/1.95 θ ≈ 61°; with values solved from Table I (J2 = 0.145, J3 = −0.128 meV) θ ≈ 73° and the spiral is 0.021 meV/f.u. below ↑↑↓↓.

**Alternatives.** Longer-range couplings, which a metal with RKKY exchange can have, could select a commensurate state without biquadratic terms.

**Strongest reading.** As written, for a model with two interlayer couplings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Eq. (1)
- **Summary:** Within the two-coupling chain, a spiral lies below the period-4 collinear state for either parameter set.


### D-05: Biquadratic stabilization

**Claim (verbatim).** "the inclusion of non-Heisenberg biquadratic coupling stabilizes the observed commensurate AFM phase." (Abstract, p. 1)

**Internal evidence.** For any collinear state (Si·Sj)² = S⁴, so the −B2 term adds the same energy to FM, AM and ↑↑↓↓. Their differences cannot determine B2. The spiral ansatz is non-collinear, but no DFT energy for one is reported. The text's B2 = 1.52 J3 with J3 < 0 makes B2 negative, which by Eq. (2) would disfavour collinear order; Fig. 4b plots B2/|J3| ≈ +1.45.

**Literature.** Biquadratic couplings are an established way to favour collinear order [C-013, C-014, C-015]; these sources do not give a value for EuAgAs.

**Alternatives.** Further-neighbour exchange, single-ion or dipolar terms; or the order is not collinear (C-02).

**Strongest reading.** A positive B2 of sufficient size would make ↑↑↓↓ the model minimum: from the Table I ratio, above about 0.18 |J3|.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 4b, Sec. II
- **Would settle it:** Total energies of non-collinear period-4 states (the angle between layers scanned) to measure B2, plus longer-range couplings.
- **Summary:** B2 cannot be obtained from the collinear states computed, and no non-collinear energy is reported.


### D-06: Extracted couplings

**Claim (verbatim).** "From first-principles, we directly extract the values of J2, J3, B2 from the energy difference between associated magnetic structures. We find J2 = 0.1meV, J3 = −J2 /1.95 and B2 = 1.52J3" (Sec. II, p. 7)

**Internal evidence.** The paper's expressions give E(FM) − E(↑↑↓↓) = −J2 − 2J3 and E(AM) − E(↑↑↓↓) = J2 − 2J3. Table I (0.11, 0.40) then gives J2 = 0.145 meV, J3 = −0.128 meV, J2/|J3| = 1.14; the all-electron values give 1.56. The quoted J2 = 0.1, J3 = −0.051 give 0.003 and 0.20 meV, not 0.11 and 0.40. The ratio does not depend on the bond-counting or S² convention. B2 drops out of every collinear difference (D-05).

**Alternatives.** Unreported states or a different Hamiltonian; neither is described.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; paper: Eqs. (1)–(2)
- **Would settle it:** Write out the energy of each computed state and the linear solve; report non-collinear energies.
- **Summary:** The quoted couplings do not reproduce Table I, and B2 cannot come from it.


### D-07: TN estimate

**Claim (verbatim).** "We use J2 to estimate TN ≈ S(S + 1)J2 /(3kB ) = 6.09K, comparable to the experimental T ≈ 12K." (Sec. II, p. 7)

**Internal evidence.** The arithmetic is right (15.75 × 0.1 meV / 3kB = 6.09 K). But mean-field TN is set by J(q) at the ordering vector, where the J2 term cos(qc/2) is zero, and includes the ferromagnetic J1 that the paper does not evaluate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** A mean-field or Monte Carlo TN from J(q) at the ordering vector including the in-plane J1.
- **Summary:** J2 cancels at the ordering vector and the in-plane coupling is omitted, so the agreement is not a test.


## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
