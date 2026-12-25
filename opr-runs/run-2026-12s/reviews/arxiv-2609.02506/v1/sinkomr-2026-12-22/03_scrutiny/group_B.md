# Group B: Electronic structure and exchange (DFT)

### B-01: Y-I ground state and lattice constant

**Claim (verbatim).** "Total-energy calculations reveal that the Type-YI ordered arrangement is the ground-state configuration of FeRuMnGe." (III.B.1, p. 4, Table S1)

**Internal evidence.** Table S1: Y-I is lowest by more than 1 eV per cell among the three ordered arrangements; calculated a = 5.88 A against 5.89 A measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: III.B.1, p. 4, Table S1
- **Summary:** Table S1 shows Y-I lowest of the three ordered arrangements.

### B-02: ordered phase nearly half-metallic

**Claim (verbatim).** "which exhibits nearly half-metallic behavior for ordered structure, characterized by a metallic spin-up channel and a semiconducting spin-down channel." (III.B.1, p. 4, Fig. 2(a-c))

**Internal evidence.** DOS shows a nearly empty spin-down channel at the Fermi level; the moment 2.96 muB/f.u. is close to the Slater-Pauling value of 3 for 27 valence electrons.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III.B.1, p. 4, Fig. 2(a-c)
- **Summary:** Fig. 2 and the near-integer moment agree.

### B-03: disorder gives a fully metallic state

**Claim (verbatim).** "The introduction of disorder thus destroys the half-metallic nature and drives a transition to a metallic state." (III.B.1, p. 4; abstract)

**Internal evidence.** The 50 % Fe-Ru and Mn-Ge cell has finite DOS in both channels (Fig. 2f).

**Alternatives.** Other 50 % configurations could differ in detail; only one 16-atom cell per concentration is described (P-11). Finite DOS in disordered Heuslers is the usual outcome.

**Strongest reading.** In the computed disordered cell the half-metallic gap is lost.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f)
- **Summary:** The computed disordered cell is metallic in both spin channels; a single configuration is shown.

### B-04: gradual loss of half-metallicity with disorder

**Claim (verbatim).** "With increasing disorder, the system progressively loses its half-metallic character and evolves toward a metallic state." (SI sec. 2, p. 17-18; Fig. S3)

**Internal evidence.** Fig. S3 studies Fe-Ru and Fe-Mn swaps. The XRD-inferred disorder is Fe-Ru with Mn-Ge; Fe-Mn mixing is not inferred anywhere. The main text announces these studies as a correlation with disorder extent (P-11).

**Strongest reading.** For the Fe-Ru and Fe-Mn cells computed, 50 % swaps remove the half-metallic character.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; Sec. III.A
- **Would settle it:** The same series for Fe-Ru with Mn-Ge swaps over several configurations.
- **Summary:** The concentration series uses swap types that differ from the inferred experimental disorder.

### B-05: FM dominance in the ordered phase

**Claim (verbatim).** "However, the FM contributions dominate, resulting in an overall ferromagnetic behavior." (III.B.2, p. 4, Fig. 3(a))

**Internal evidence.** Fig. 3(a) shows large positive and negative couplings (about +55 and -40 meV). No shell-weighted sum J0 or mean-field temperature is given, so dominance cannot be read off the scatter plot. The DFT collinear solution (2.96 muB/f.u.) is consistent with a ferromagnetically aligned Mn sublattice.

**Strongest reading.** The ordered ground state found is magnetically ordered with a net moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table S2
- **Would settle it:** Summed J0 per sublattice, or a Monte Carlo transition temperature.
- **Summary:** No coupling sum is given to show FM dominance.

### B-06: disorder enhances exchange magnitude

**Claim (verbatim).** "In the disordered phase [Fig. 3(d–f)], the overall magnitude of the exchange interactions is enhanced compared to the ordered structure." (III.B.2, p. 5, Fig. 3(d-f))

**Internal evidence.** Apart from one Fe-Fe coupling of about 95 meV, total couplings in Fig. 3(d) lie within about -11 to +15 meV, smaller than the ordered extremes of -40 to +55 meV. Mn-Mn couplings do grow (to about -11 meV from -2.4). The 95 meV pair sits at about 2.46 A, while the nearest Fe-Fe separation produced by Fe-Ru/Mn-Ge swaps on the ideal lattice is a/2 = 2.95 A (a sqrt(3)/4 = 2.55 A needs Fe on a Mn or Ge site). Relaxation spreads other distances, so this is a question, not a proof of an error.

**Alternatives.** Strong local relaxation; a different disorder cell (for example Fe-Mn swaps) plotted.

**Strongest reading.** Some couplings, notably Mn-Mn and one short Fe-Fe pair, are larger in the disordered cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(d-f)
- **Would settle it:** The structure file of the cell used and a table of J_ij by pair and shell, with J0.
- **Summary:** Apart from one short Fe-Fe pair, total couplings are smaller in the disordered cell; the abstract and conclusion claim only that they are modified.

### B-07: disorder leads to competing exchange

**Claim (verbatim).** "Theoretical calculations show that such disorder modifies exchange interactions, leading to competing ferromagnetic and antiferromagnetic couplings, and drives the system from half-metallic to metallic." (abstract)

**Internal evidence.** The paper's ordered phase already has competing FM and AFM couplings ('the total exchange interactions exhibit competing ... couplings', III.B.2; Fig. 3a). Disorder therefore changes the distribution, mostly strengthening Mn-Mn AFM near-neighbour terms (Fig. 3f); it does not create competition. The metallicity part is B-03. No quantitative measure of frustration is compared between the two cells.

**Standard practice.** One configuration, no error from configuration sampling (P-11).

**Strongest reading.** Disorder alters the exchange couplings and increases competition among Mn-Mn pairs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.B.2; Fig. 3(a), 3(f)
- **Would settle it:** A frustration measure, for example the ratio of summed AFM to FM couplings, for several ordered and disordered cells.
- **Summary:** Competing couplings exist already in the ordered cell; disorder modifies them rather than creating competition.

### B-08: Fe-Fe interaction controls the magnetism

**Claim (verbatim).** "Overall, in all these systems, the Fe–Fe interaction primarily controls the magnetic nature of the compound." (III.G, p. 11)

**Internal evidence.** For ordered FeRuMnGe, Fe-Fe couplings lie within -0.7 to +1.4 meV (Fig. 3b) against total couplings of up to about 55 meV (Fig. 3a), and the Fe moment is 0.149 muB against 2.85 muB on Mn (Table S2). Fe cannot primarily control that phase. No Fe-Mn couplings are shown, though these presumably hold the large values. For the Si and Ga compounds no analysis is given.

**Strongest reading.** In the disordered cell, which the paper takes as the sample, one Fe-Fe pair (about 95 meV) is by far the largest coupling (Fig. 3d, 3e). That rests on a single pair at an unexplained distance in one configuration, so it does not establish control of the magnetism, and nothing is shown for Si or Ga.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(b), 3(d), 3(e); Table S2
- **Would settle it:** Sublattice-resolved J0 including Fe-Mn.
- **Summary:** Fe-Fe control is shown only through one short pair in the disordered cell, not for the ordered cell or for the Si and Ga compounds.

### B-09: Fe moment turns on with 50 % disorder

**Claim (verbatim).** "Fe undergoes a transition from weak antiparallel moments in the ordered phase to strong ferromagnetic moments upon the introduction of 50% disorder." (III.F, p. 9, Fig. 7(a))

**Internal evidence.** Fig. 7(a) shows a small negative Fe bar for the ordered cell, but Table S2 lists m_Fe = +0.149 muB, and the listed moments sum to the total 2.96 only with the positive sign. The large Fe moment at 50 % is plotted consistently.

**Strongest reading.** Fe carries a small moment in the ordered cell and a large parallel moment in the 50 % cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(a); Table S2
- **Would settle it:** Corrected table or figure.
- **Summary:** Table S2 and Fig. 7(a) disagree on the sign of the ordered Fe moment.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
