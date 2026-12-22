# Group D: Electronic structure

### D-01: Relaxed geometry

**Check.** Differences are within 2.1% (PBE) and 2.3% (PBEsol). Table III's experimental Pd–Pd, Bi–Pd, M–Pd and M–Bi values follow from Table II, and Bi–Bi follows once the omitted Bi4 site is restored (A-05). Only shortest contacts are compared, not coordinates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Summary:** Shortest contacts agree to about 2%.

### D-02: N(EF) with SOC

**Check.** Fig. 6(b) labels the same values, and γ=13.8 mJ mol−1K−2 follows from 5.86 (2.359 per state/eV). Convergence settings are stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Internally consistent and recomputable γ.

### D-03: Bi states at EF

**Claim (verbatim).** "First-principles calculations including spin–orbit coupling describe a metal whose states at the Fermi level are dominated by Bi 6p orbitals" (abstract; III.E; Fig. 6)

**Internal evidence.** Bi carries 61% of N(EF), Pd 20%, Yb 17%, with 98% captured by the projection; Fig. 6(d) resolves Bi 6p.

**Literature.** The Ca analogue also has Bi p with Pd d near EF [C-001].

**Alternatives.** Projection choice (Löwdin) changes fractions somewhat, not the ordering.

**Standard practice.** Met; the 6p share of the Bi total is not quoted as a number.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c,d
- **Summary:** Projected DOS shows Bi dominance.

### D-04: 1% DOS agreement

**Claim (verbatim).** "with a density of states within 1% of that of the isoelectronic compound Ca3 Pd4 Bi8" (abstract)

**Internal evidence.** The abstract places this inside the sentence on calculations 'including spin–orbit coupling'. The 1% is 5.46 against 5.41, computed scalar-relativistically (Fig. 5 caption; II.B). The Ca compound was never computed with spin–orbit coupling, and the Yb value with it is 5.86, 8% above the scalar Ca number.

**Literature.** The source's LDA value for Ca is 5.04 [C-001], showing method dependence of several per cent.

**Alternatives.** With spin–orbit coupling on both, agreement might again be close; not computed.

**Standard practice.** Compare at one level of theory (P-15).

**Strongest reading.** Without spin–orbit coupling the two N(EF) agree within 1%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; Fig. 5; III.E
- **Would settle it:** Run the Ca compound with spin–orbit coupling, or say 'scalar-relativistic' in the abstract.
- **Summary:** The 1% figure is scalar-relativistic, not from the SOC calculation.

### D-05: Inert 4f shell

**Claim (verbatim).** "consistent with a filled and chemically inert 4f shell." (abstract; III.E)

**Internal evidence.** II.B freezes the 4f shell in the core, 'so that Yb is divalent by construction'. Similarity to the Ca compound and agreement of geometry therefore cannot show that the 4f shell is filled or inert; 4f states cannot hybridise by construction. The filled shell is supported by magnetization (B-02), not by this calculation.

**Literature.** None needed.

**Alternatives.** A calculation with 4f in valence (DFT+U), or a trivalent-core comparison, could have disagreed.

**Standard practice.** Test the valence with a model that allows it to differ (P-15).

**Strongest reading.** Given a closed 4f core, the remaining electronic structure is nearly that of the Ca compound. The paper states the construction but still offers the result as consistency.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: II.B; III.E
- **Would settle it:** Repeat with 4f in valence (DFT+U) or compare with a trivalent-Yb calculation.
- **Summary:** The 4f shell was frozen, so the calculation cannot test it.

### D-06: Curves above −2 eV

**Check.** Fig. 5(b) shows only small differences above −2 eV against large ones below. The coefficient itself cannot be recomputed without data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Difference curve is small above −2 eV.

### D-07: Agreement with literature N(EF)

**Check.** Ref. 22 gives 5.04 states eV−1 per f.u. (LDA, TB-LMTO) [C-001], 7% lower, reasonable agreement for different methods. Ref. 21 was not read [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Within 7% of the one source read.

### D-08: Geometry confirms Yb2+

**Claim (verbatim).** "The good agreement with the experimental geometry suggests that the Yb2+ assignment is correct and the 4f electrons are spectators at the Fermi energy." (III.E, p.6)

**Internal evidence.** Shortest contacts agree to about 2% with a divalent core. No trivalent-core relaxation shows that the alternative fits worse, and 'spectators' is assumed by freezing 4f. Magnetization supports Yb2+ independently (B-02).

**Literature.** None.

**Alternatives.** A trivalent core would also relax to a similar cell-constrained geometry within a few per cent (untested).

**Standard practice.** Compare both valences.

**Strongest reading.** The geometry is compatible with Yb2+.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.E; II.B
- **Would settle it:** Relax with a trivalent Yb pseudopotential and compare.
- **Summary:** Compatible with Yb2+, but no alternative was tested.

### D-09: p3/2 over-representation

**Check.** 2.88/2.00 = 1.44, matching the quoted 44%; Fig. 6(d) shows 6p3/2 well above 6p1/2 near EF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Summary:** Ratio and percentage are consistent.

### D-10: Origin of the N(EF) increase

**Claim (verbatim).** "The origin of the increase of N (EF ) lies in the Bi 6p manifold, which spin–orbit coupling splits into j = 1/2 and j = 3/2 components" (III.E, p.6)

**Internal evidence.** The same paragraph states that the Yb, Pd and Bi contributions increase comparably. No scalar-relativistic projected fractions are given, and the j-resolved ratio describes the SOC state, not the change.

**Literature.** None.

**Alternatives.** A rigid redistribution of hybridised bands near EF.

**Standard practice.** Decompose the change in N(EF) by element and orbital.

**Strongest reading.** N(EF) rises by 0.40 with spin–orbit coupling; its origin is not isolated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.E
- **Would settle it:** Tabulate scalar and SOC projected N(EF) by orbital.
- **Summary:** The paper says all elements rise comparably; origin not isolated.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
