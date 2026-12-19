# Group B: Electronic structure (DFT)

### B-01: Metallic, multiband band structure

**Check.** Fig. 2(a) shows several bands crossing EF and a finite total DOS at EF in the NM calculation, and Fig. 2(b) keeps dispersive bands at EF in the AFM calculation. Metallicity agrees with the transport anomaly cited from [18]. Routine for an RIn3 intermetallic; settings are given (PBE + SOC, cut-offs, k-meshes), though convergence tests and smearing are not (P-43).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Dirac-like crossing along Γ-X protected by C4z

**Claim (verbatim).** "A prominent linear band crossing is observed along the Γ-X direction near the Fermi level, forming a Dirac like crossing protected by the C4z rotational symmetry." (Sec. III B, p. 3)

**Internal evidence.** Fig. 2(a) shows linear crossings along Γ-X within about 1 eV of EF at the plotted resolution. No irreducible representations, no gap check on a fine k grid, and no statement of the crossing energy are given (P-41). The protecting symmetry is asserted.

**Literature.** Yin et al. [20] (C-007, abstract) report from ab initio calculation "two and one pair(s) of Dirac fermions in the paramagnetic and antiferromagnetic state", "protected by C4z rotation symmetry", and identify by ARPES "a pair of Dirac fermions at 1.5 eV below the Fermi level". The paper cites [20] only for crystal growth, so the agreement and the energy of the crossing are not discussed.

**Alternatives.** A linear-looking crossing at plot resolution can hide a small SOC gap; only a symmetry analysis or a fine-grid check excludes it.

**Standard practice.** Irreps of the crossing bands along Γ-X with SOC, and the energy relative to EF (P-41, P-46).

**Strongest reading.** The NM calculation shows a linear crossing along Γ-X consistent with the C4z-protected Dirac points found by an earlier calculation [20]; protection and position "near the Fermi level" are not shown in this paper.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Sec. III B; C-007
- **Would settle it:** band irreps along Γ-X with SOC and the crossing energy, compared with [20].

### B-03: Dirac crossing persists in the AFM phase

**Claim (verbatim).** "Notably, the Dirac crossing persists even in the AFM phase, indicating the robustness of the symmetry protected band topology against magnetic ordering." (Sec. III B, p. 3)

**Internal evidence.** Fig. 2(b) shows unfolded spectral weight; a small gap at a crossing cannot be read from unfolded weight at this scale, and the C-type order lowers the symmetry (magnetic supercell, moment direction not stated). No magnetic-space-group analysis is given.

**Literature.** C-007 (abstract) reports that a pair of Dirac fermions remains in the AFM state, protected by C4z in the type-IV magnetic space group, so the statement agrees with prior calculation. The same abstract reports no electronic reconstruction in ARPES below TN.

**Alternatives.** Gapping by the magnetic order or by SOC with the moment direction chosen; not excluded here.

**Standard practice.** Magnetic space group, moment direction, and a gap check at the crossing (P-41, P-45).

**Strongest reading.** Consistent with prior calculation [20]; not established by this paper's own figure.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-007
- **Would settle it:** the magnetic space group with moment direction and the band irreps at the crossing in the AFM calculation.

### B-04: "Emergence" of 4f bands in the AFM phase

**Claim (verbatim).** "The emergence of these relatively flat and weakly dispersive Gd 4f bands in the AFM phase highlights the enhanced contribution of localized Gd magnetic moments in the magnetically ordered state." (Sec. III B, p. 3)

**Internal evidence.** Sec. II B states that "For the nonmagnetic (NM) phase, the Gd 4f electrons were treated as core states", whereas in the AFM calculation "the localized Gd 4f electrons were explicitly included". The 4f bands therefore appear in Fig. 2(b) and not in Fig. 2(a) because of this choice of method, not because of magnetic order. A paramagnetic or ferromagnetic calculation with the same 4f treatment would be needed to attribute any change to ordering. No Hubbard U is applied to the 4f shell, so the positions (−4 to −5 eV, +0.3 to +1.0 eV) are not tested against a correlated treatment (P-44).

**Literature.** Not needed; the point follows from the paper's methods.

**Alternatives.** The method itself explains the difference completely.

**Standard practice.** Compare like with like (same 4f treatment), and test U (P-44, P-46).

**Strongest reading.** In the AFM calculation with explicit 4f, the 4f states form flat manifolds; nothing about their "emergence" with order follows.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B; Sec. III B; Fig. 2
- **Would settle it:** a non-magnetic or ferromagnetic calculation with the 4f electrons in the valence and the same settings, ideally with GGA+U.

### B-05: Finite DOS enables RKKY that stabilizes the AFM ground state

**Claim (verbatim).** "The finite DOS at EF indicates the presence of itinerant carriers that can mediate long range Ruderman-Kittel-Kasuya-Yosida (RKKY) exchange interactions between localized magnetic moments, thereby stabilizing the AFM ground state." (Sec. III B)

**Internal evidence.** Finite DOS at EF is shown (Fig. 2). Only the C-type state is calculated; no total-energy comparison with ferromagnetic, A- or G-type order, and no exchange constants from DFT (P-45). The "stabilizing" part is therefore not tested by the calculation.

**Literature.** RKKY coupling of Gd moments in metals is textbook; the specific stabilization of C-type is not computed.

**Alternatives.** Not applicable beyond the missing comparison.

**Standard practice.** Compare energies of candidate orders (P-45).

**Strongest reading.** The compound is metallic with carriers that can mediate RKKY exchange; that this stabilizes the observed AFM state is not shown by the DFT.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B; Fig. 2
- **Would settle it:** DFT total energies for FM, A-, C- and G-type orders, or mapped exchange constants.

### B-06: Coexistence of Dirac fermions and localized moments demonstrated

**Claim (verbatim).** "These results demonstrate the coexistence of itinerant Dirac fermions and localized magnetic moments in GdIn3" (Sec. III B)

**Internal evidence.** The calculation contains both linear crossings and localized 4f states, but neither Dirac fermions nor their coexistence with the moments is measured here; B-02 and B-03 are established only in part.

**Literature.** C-007 (abstract) supports Dirac states in the paramagnetic phase from ARPES and calculation, and reports no reconstruction below TN.

**Alternatives.** None needed beyond B-02/B-03.

**Standard practice.** A claim that something is demonstrated "in GdIn3" needs spectroscopy or transport (P-46).

**Strongest reading.** The calculation is consistent with itinerant Dirac-like bands coexisting with localized 4f moments, as found earlier [20].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02, B-03
- **Basis:** paper: Fig. 2; C-007
- **Would settle it:** ARPES or quantum-oscillation evidence below TN tied to the calculated crossing.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
