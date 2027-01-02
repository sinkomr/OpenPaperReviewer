# Phase 3: Group D scrutiny

### D-01: GGA metallic

**Check.** Fig. 3a shows bands crossing E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 3a

### D-02: SOC gap 60.7 meV

**Check.** The gap read from the vector Fig. 3b is 60.8 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure gives the same value

### D-03: Band inversion at X

**Check.** Fig. 3 shows only total and 5f weight, so inversion is not visible in it; Deng et al. find d-f inversion at X in PuB6 by parity analysis [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Established with the cited literature

### D-04: U localizes 5f

**Check.** Fig. 3c moves the occupied 5f weight below E_F into narrower groups.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 3c

### D-05: Linear-response U

**Check.** The calculation is only in the Supplemental Material. The figures use 4.5 eV, not 3.74 eV, without showing that results are unchanged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply Supplemental Sections III-V.
- **Summary:** Evidence is in material not available

### D-06: Gap for U below 6.5 eV

**Check.** Evidence is only in the Supplemental Material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply the U-dependent band structures.
- **Summary:** Evidence is in material not available

### D-07: GGA agrees with LDA of Ref. 31

**Check.** Both Fig. 3b and Deng et al. Fig. 4 give a small-gap insulator with 5f bands on both sides of E_F and d-f mixing at X [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Band features match by eye

### D-08: GGA+U agrees with LDA+DMFT

**Claim (verbatim).** "our computed band structure shows great agreement with Ref.[31], … and our GGA+U (panel (c)) to their LDA+DMFT results" (p. 4)

**Internal evidence.** Fig. 3c: gap about 97 meV (indirect), occupied 5f-derived bands mostly 0.3 to 0.7 eV below E_F.

**Literature.** Deng et al. Fig. 3b: narrow 5f quasiparticle bands within 0 to -0.2 eV, a flat band near -0.12 eV, and a gap of order 15 meV read from the figure [C-001]. Deng et al. also state that plain LDA has a low-energy gap structure quite similar to LDA+DMFT, with only a slightly larger gap [C-001], so adding U in DFT+U moves the spectrum away from the DMFT one. Lu and Huang also find flat 5f bands around the Fermi level and a very small gap at X [C-006].

**Alternatives.** The authors could reply that the agreement meant is qualitative: both are insulators with d-f inversion at X and the same index (D-09). The sentence is about the computed band structure, which the paper calls in great agreement, with no such restriction.

**Standard practice.** A comparison on the same energy scale, with gap values, would show this (P-28).

**Strongest reading.** Both methods give an insulating state; the low-energy spectrum differs: gap several times larger and 5f states several times deeper in DFT+U.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-001; C-006
- **Would settle it:** Overlay DFT+U on the DMFT spectral function over ±0.2 eV.
- **Summary:** DFT+U gap and 5f positions differ several-fold from DMFT

### D-09: Z2 = (1,111)

**Check.** The paper's parity products or Wilson loops are in the Supplemental Material only. The same index was predicted by Deng et al. with LDA+DMFT [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Table of parity products at the TRIM points.
- **Summary:** Calculation not shown; value matches the prior prediction

### D-10: Surface band at X-bar

**Check.** Surface bands are only in the Supplemental Material. Deng et al. find (001) surface states around both Gamma-bar and X-bar [C-001].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Supply the slab spectrum.
- **Summary:** Surface spectrum not shown

### D-11: Calculations support topology

**Claim (verbatim).** "The topological nature of PuB6 is further supported by the theoretical calculations" (Abstract)

**Internal evidence.** Fig. 3 shows an SOC-induced gap; the invariant and surface states are not shown (D-09, D-10). The DFT+U state used is an imposed non-magnetic one that the paper says lies above metallic magnetic solutions.

**Literature.** Deng et al. predict the same index independently with LDA+DMFT [C-001].

**Alternatives.** The authors choose the non-magnetic state to match experiment and DMFT (p. 2), which is a fair physical reason, but it also means the check is not independent of them. A different DFT+U solution could have different parities; not shown.

**Standard practice.** Parity table and surface spectrum in the paper or supplement (P-28).

**Strongest reading.** The non-magnetic DFT+U state is consistent with the prior DMFT prediction of a strong topological insulator; it adds limited independent support.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 and p. 4; C-001
- **Would settle it:** Show the parity analysis and the energies of the competing solutions.
- **Summary:** Rests on an imposed state and material not shown

### D-12: GGA+U captures properties accurately

**Claim (verbatim).** "GGA+U can accurately capture electronic, topological, and lattice properties of PuB6" (Summary; Abstract)

**Internal evidence.** Electronic: differs from DMFT at low energy (D-08). Topological: index not shown (D-09). Lattice: phonons are computed (Fig. 4) but compared with no measurement or DMFT result. The main text compares no relaxed lattice constant with 4.129 A; it says the Supplemental Material, not available here, covers the effect of U on the lattice. The paper states that DFT+U magnetic solutions are lower in energy and metallic.

**Literature.** Deng et al. and Lu and Huang give the DMFT reference [C-001, C-006].

**Alternatives.** Agreement on insulating character and parity could follow from band filling and SOC alone.

**Standard practice.** An accuracy claim needs a benchmark for each property, shown or supplied (P-14, P-28).

**Strongest reading.** A constrained non-magnetic GGA+U calculation reproduces an insulating state and the reported topological index of DMFT, at lower cost.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, Figs. 3-4; C-001
- **Would settle it:** Compare lattice constant and phonons with experiment, and bands with DMFT on a meV scale.
- **Summary:** No phonon benchmark shown; low-energy electronic structure differs from DMFT

### D-13: Cheaper than DMFT

**Check.** Static DFT+U is much cheaper than charge-self-consistent DFT+DMFT with a quantum Monte Carlo solver; no timing is given and none is needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Well known difference in cost

### D-14: Why magnetic solutions win

**Check.** DFT+U is a single-determinant static mean field: it does not represent a fluctuating many-body singlet without symmetry breaking, and it lowers its energy by forming ordered moments. That is the usual reason magnetic solutions are lower; the sentence states close to the reverse (reviewer judgement).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Reword: DFT+U cannot describe the non-magnetic correlated state except by symmetry-broken solutions.
- **Summary:** The limitation exists but is described the wrong way round

### D-15: Dynamical stability

**Check.** Fig. 4 shows no imaginary modes on the 2x2x2 interpolation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4

### D-16: Phonons indicate d-f hybridization

**Check.** No reference calculation without hybridization (e.g. U varied, or a non-f hexaboride) is shown. Flat low rare-earth branches are a general cage-compound feature, seen in LaB6 which has no f electrons [C-012]. The comparison with SmB6 [C-013] could not be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-012
- **Would settle it:** Same calculation for LaB6 or for PuB6 with hybridization switched off.
- **Summary:** No control separates hybridization from ordinary cage-mode dispersion

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
