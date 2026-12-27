# Group B: Electronic structure and exchange (DFT)

### B-01: YI ground state

**Check.** YI is lowest of the three ordered configurations listed (4.4 eV and 1.1 eV per cell below YII and YIII). The claim is limited to these three.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Table S1
- **Summary:** Energies and lattice constant support it among three orderings.

### B-02: Ordered half-metal, moment

**Check.** Spin-down DOS is strongly suppressed at E_F. The total moment 2.96 muB agrees with Z-24 = 27-24 = 3 for this Heusler class (reviewer arithmetic; rule recalled, unverified). Some spin-down bands approach E_F, hence 'nearly'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a-c); SI Table S2
- **Summary:** Gap-like spin-down DOS and 2.96 muB match the Slater-Pauling value of 3.

### B-03: Disorder makes it metallic

**Claim (verbatim).** "The introduction of disorder thus destroys the half-metallic nature and drives a transition to a metallic state." (Abstract; Sec. III B, Figs. 2, S3)

**Internal evidence.** Fig. 2(d-f) shows finite DOS in both channels for the 50% Fe-Ru and Mn-Ge cell; SI Fig. S3 shows the same for 50% Fe-Ru and Fe-Mn. At 25% Fe-Ru the effect is weak, as the SI states.

**Alternatives.** Single small ordered supercells stand in for random disorder; other arrangements were not sampled.

**Standard practice.** P-13: several configurations or SQS/CPA would be better; optional.

**Strongest reading.** For the supercells computed, 50% mixing removes the half-metallic gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d-f); SI Fig. S3
- **Summary:** Shown for the computed 50% supercells.

### B-04: Gradual transition with disorder

**Check.** Fig. S3 shows 25% to 50% progression for both swap types; only two concentrations are sampled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S3
- **Summary:** SI DOS shows progressive filling for two disorder types.

### B-05: Ordered exchange pattern

**Claim (verbatim).** "The Fe–Fe interactions [Fig. 3(b)] are predominantly ferromagnetic at nearest-neighbor distances, indicating strong direct or hybridization-mediated exchange." (Sec. III B.2, Fig. 3(b))

**Internal evidence.** At 4.17 A, Fig. 3(b) shows values from about -0.7 to +1.35 meV, with many negative points; the majority sign is not evident. In F-43m the 4a site has point symmetry -43m and its twelve fcc neighbours at a/sqrt(2)=4.17 A form one orbit, so an ordered collinear calculation should give one J per shell (derivation). The same holds for Mn-Mn in Fig. 3(c) and for Fig. 3(a). The nearest-neighbour values are also small (about 1 meV).

**Alternatives.** The points may be orbital-pair contributions, a lower-symmetry cell, or poorly symmetrised Wannier functions; the paper does not say.

**Standard practice.** P-13: document what each point is and check equivalent pairs agree.

**Strongest reading.** Fe-Fe couplings in the ordered phase are small; their sign is not established from the figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** A table of J per neighbour shell with symmetry-equivalence check.
- **Summary:** Values at one distance range from -0.7 to +1.35 meV, which symmetry should forbid.

### B-06: Disorder enhances exchange magnitude

**Claim (verbatim).** "In the disordered phase [Fig. 3(d–f)], the overall magnitude of the exchange interactions is enhanced compared to the ordered structure." (Sec. III B.2, Fig. 3)

**Internal evidence.** Read from the 300 dpi panels: ordered total spans about -42 to +53 meV with several points beyond 20 meV; disordered total spans about -11 to +15 meV except one point near 95 meV. Mn-Mn magnitudes do rise (about 10 against 2.4 meV).

**Alternatives.** 'Enhanced' may refer to the single strong Fe-Fe pair or to Mn-Mn, which the sentence does not say.

**Strongest reading.** One Fe-Fe pair and several Mn-Mn couplings are larger in the disordered cell; the overall magnitudes are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(d)
- **Would settle it:** Shell-resolved J tables and summed J0 for both cells.
- **Summary:** Apart from one 95 meV point, disordered totals are smaller; the competing-coupling conclusion does not use this sentence.

### B-07: Competing couplings from disorder

**Claim (verbatim).** "show that such disorder modifies exchange interactions, leading to competing ferromagnetic and antiferromagnetic couplings" (Abstract; Sec. IV)

**Internal evidence.** Fig. 3(f) shows Mn-Mn couplings of both signs up to about 10 meV (ordered: about 2.4 meV). Fig. 3(a-c) shows that the ordered cell already has FM and AFM couplings, as the text says, so disorder does not create the competition. The ordered-cell values are themselves doubtful (B-05).

**Alternatives.** Numerical or projection artefacts in J; the single disordered supercell.

**Standard practice.** P-13: Monte Carlo or a frustration measure was not given, though 'spin dynamics' are said to be examined.

**Strongest reading.** In the computed supercell, disorder strengthens Mn-Mn exchange of mixed sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Monte Carlo T_C and ground state for both cells with symmetry-checked J.
- **Summary:** Disorder changes J and strengthens Mn-Mn competition, but the ordered cell already shows both signs.

### B-08: RKKY-type oscillation

**Claim (verbatim).** "The oscillatory nature of Jij with distance, together with its gradual decay, suggests the presence of longrange exchange mediated by conduction electrons, consistent with RKKY-type interactions." (Sec. III B.2)

**Internal evidence.** Metallic exchange is often RKKY-like, but no cos(2 k_F r)/r^3 comparison or k_F is given; sign changes at different distances across different species do not show it.

**Alternatives.** Direct or superexchange varying by pair type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** J(r) per species pair with an RKKY fit.
- **Summary:** No fit of J(r) to an oscillatory form; scatter at fixed distance is large.

### B-09: Disorder raises moment via Fe

**Claim (verbatim).** "the 50% Fe–Ru and Mn–Ge antisite disorder leads to a significant enhancement of the total magnetic moment. This increase is primarily driven by the strengthening of Fe magnetism" (Sec. III F, Fig. 7(a))

**Internal evidence.** Fig. 7(a) totals 2.96, 3.02, 5.77 muB/f.u. SI Fig. S4 gives for Fe-Ru-only 50% a total near 4 muB, so the value depends on the chosen supercell. SI Table S2 lists ordered m_Fe = +0.149 muB while Figs. 7(a) and S4 show a negative ordered Fe bar (about -0.06).

**Alternatives.** Other arrangements could give ferrimagnetic alignment and a lower moment; only ferromagnetic-type solutions are reported.

**Standard practice.** P-8, P-13.

**Strongest reading.** In this 16-atom cell, 50% Fe-Ru and Mn-Ge swapping raises the moment to 5.77 muB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a); SI Table S2; SI Fig. S4
- **Would settle it:** Tabulate site moments per configuration and test antiparallel initial states.
- **Summary:** True for the computed cell; depends strongly on swap type, and ordered Fe sign conflicts.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-09
- Registry changes made in this phase: none
