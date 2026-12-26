# Group B: Electronic structure and exchange (DFT)

Passages re-read: pp. 3–5 (Sec. II, III B), Figs. 2 and 3 (cropped at 300 dpi), SI pp. 17–20 (Table S2, Figs. S2–S5).

### B-01: ordered phase nearly half-metallic

**Check.** Fig. 2(b,c) shows a spin-down gap spanning EF with the spin-up channel metallic. Calculation: FeRuMnGe has 8 + 8 + 7 + 4 = 27 valence electrons, so the Slater–Pauling rule gives Mt = 27 − 24 = 3 µB/f.u. The computed 2.96 µB/f.u. (Table S2) agrees, which fits a (nearly) half-metallic state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The spin-down gap at EF and a moment of 2.96 µB/f.u., close to the Slater–Pauling 3 µB, are consistent.

### B-02: disorder destroys half-metallicity

**Claim (verbatim).** "The introduction of disorder thus destroys the half-metallic nature and drives a transition to a metallic state." (p. 4; Abstract)

**Internal evidence.** Fig. 2(e,f) for the "50% Fe-Ru and Mn-Ge" cell, and SI Fig. S3(b,d) for the 50% Fe–Ru and 50% Fe–Mn cells, all show finite spin-down DOS at EF. Every 50% configuration computed is metallic in both channels, so the conclusion does not hinge on which configuration Fig. 2 shows (see B-10). Each disorder level is one 16-atom ordered supercell, not a configurational average (P-24).

**Literature.** No source is cited. Special quasirandom structures or averaging over configurations are the usual way to represent random disorder [C-008, abstract].

**Alternatives.** A particular supercell arrangement could close the gap while others do not; three independent 50% cells all doing so makes this unlikely to change the conclusion.

**Standard practice.** Several configurations, or an SQS or CPA treatment (P-24). This would firm up the result but is optional for the qualitative statement.

**Strongest reading.** In every 50% antisite supercell computed, the spin-down gap at EF closes, so the calculated electronic state is metallic; no transport measurement tests this in the sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d–f); SI Fig. S3
- **Summary:** All three 50% antisite supercells computed show spin-down states at EF; it is a single-cell calculation per configuration.

### B-03: gradual half-metal-to-metal transition with disorder

**Check.** SI Fig. S3 and SI p. 18: at 25%, Fe–Ru disorder leaves the spin-down gap nearly intact, while Fe–Mn disorder already fills it; at 50% both are metallic. With two disorder levels per type, "gradual" rests on two points, and on the Fe–Mn rather than the Fe–Ru path at 25%. That is consistent with the statement as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SI DOS at 25% and 50% for two swap types show the gap filling progressively.

### B-04: ordered phase has competing couplings, FM dominates

**Claim (verbatim).** "For the ordered phase [Fig. 3(a)], the total exchange interactions exhibit competing ferromagnetic (FM) and antiferromagnetic (AFM) couplings among the first few nearest neighbors. However, the FM contributions dominate, resulting in an overall ferromagnetic behavior." (p. 4)

**Internal evidence.** Fig. 3(a) shows couplings of both signs: at ≈ 2.55 Å from ≈ −41 to ≈ +54 meV, at ≈ 2.95 Å from ≈ −24 to +10 meV, at ≈ 4.15 Å from ≈ −17 to +15 meV (reading ±2 meV). The competition is shown. That "FM contributions dominate" is not quantified: no summed J0 per sublattice, no mean-field or Monte Carlo TC, and the plotted FM and AFM points are of similar number and size. About 25 distinct J values appear at a single distance in a cubic ordered cell, where symmetry allows only a few pair types (Fe–Mn, Fe–Ge, Ru–Mn, Ru–Ge). How the points were generated (orbital-resolved, supercell images) is not explained (P-25).

**Literature.** TB2J gives Jij with unit-normalized spins [C-007]; the paper states no convention.

**Alternatives.** The ordered ground state could be ferrimagnetic: Fig. 7(a) shows a small Fe moment antiparallel to Mn.

**Standard practice.** Report J0 = Σj J0j or a TC estimate to support "dominate" (P-25).

**Strongest reading.** The ordered cell has competing FM and AFM couplings of comparable size among near neighbours; FM dominance is asserted, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** The summed exchange J0 per magnetic sublattice, or a mean-field TC, for the ordered cell.
- **Summary:** Competing signs are visible in Fig. 3(a), but FM dominance is not quantified.

### B-05: exchange magnitude enhanced by disorder

**Claim (verbatim).** "In the disordered phase [Fig. 3(d–f)], the overall magnitude of the exchange interactions is enhanced compared to the ordered structure." (p. 5)

**Internal evidence.** Fig. 3(d) has one point at ≈ +95 meV (an Fe–Fe pair at ≈ 2.45 Å, Fig. 3e). Every other point lies between ≈ −12 and ≈ +15 meV. In Fig. 3(a) the ordered couplings span ≈ −41 to ≈ +54 meV. Apart from that single pair, the disordered couplings are smaller, not larger (reading uncertainty ±2 meV, well below the differences).

**Literature.** None cited.

**Alternatives.** "Overall magnitude" could mean a summed J0, which one 95 meV pair could dominate. That is not shown.

**Standard practice.** As B-04.

**Strongest reading.** The largest single coupling increases (one Fe–Fe pair), while most couplings decrease in magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 3(d,e)
- **Would settle it:** Summed J0 per sublattice for the ordered and disordered cells.
- **Summary:** Only one Fe–Fe coupling grows; the other disordered couplings are smaller than in the ordered cell.

### B-06: total exchange predominantly positive, stronger FM ordering

**Claim (verbatim).** "The total exchange [Fig. 3(d)] remains predominantly positive, indicating stronger ferromagnetic ordering." (p. 5)

**Internal evidence.** Fig. 3(d) has many negative couplings (to ≈ −12 meV at 2.65, 2.95 and 4.5 Å), comparable to the positive ones (to ≈ +15 meV), plus the single +95 meV pair. "Predominantly positive" is not quantified, and "stronger ferromagnetic ordering" would imply a higher computed TC or J0, which is not given. The FM Fe–Fe pair at ≈ 2.45 Å requires Fe on a site neighbouring another Fe at less than a/2. That is not possible if Fe is confined to 4a/4b (separation a/2 ≈ 2.95 Å) (geometry; see B-10).

**Literature.** None cited.

**Alternatives.** The strong FM pair may be specific to one antisite arrangement in the 16-atom cell.

**Standard practice.** J0 or a TC estimate, over more than one configuration (P-24).

**Strongest reading.** One very strong FM Fe–Fe coupling appears in the disordered cell; whether the net exchange is more ferromagnetic is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d,e)
- **Would settle it:** Mean-field or Monte Carlo TC from the computed Jij for the ordered and disordered cells.
- **Summary:** Negative couplings are as frequent and as large as positive ones apart from one pair; no net measure is given.

### B-07: oscillatory Jij consistent with RKKY

**Check.** Fig. 3 shows sign changes with distance and a decay to below ≈ 3 meV beyond 5 Å in both cells. This is the usual reading for metallic Heusler compounds, and "consistent with" is no stronger than the evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Jij changes sign with distance and decays, consistent with conduction-electron-mediated exchange.

### B-08: stronger Mn–Mn competition and frustration in the disordered cell

**Claim (verbatim).** "In contrast, the Mn–Mn interactions in the disordered structure [Fig. 3(f)] exhibit stronger competition between FM and AFM couplings. ... This enhanced competition reflects increased magnetic frustration in the disordered lattice." (p. 5)

**Internal evidence.** Mn–Mn couplings go from ≈ −2.3 to +2.3 meV (ordered, Fig. 3c) to ≈ −10.5 to +5.5 meV (disordered, Fig. 3f), with AFM nearest neighbours at ≈ 3.0 Å. The stronger competition is shown. Frustration (no spin arrangement satisfies all bonds) is not computed: there is no ground-state search, frustration index or Monte Carlo.

**Literature.** None cited.

**Alternatives.** Competing bonds need not frustrate if the lattice geometry lets them be satisfied (for example, antiparallel Mn antisite moments in a ferrimagnet).

**Standard practice.** A spin-configuration energy comparison or a Monte Carlo simulation with the computed Jij.

**Strongest reading.** Mn–Mn couplings of both signs become several times larger in the disordered cell; frustration is inferred, not computed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,f)
- **Would settle it:** A classical Monte Carlo or ground-state search with the computed Jij.
- **Summary:** Larger mixed-sign Mn–Mn couplings are shown; frustration itself is not calculated.

### B-09: disorder modifies exchange, leading to competing FM and AFM couplings

**Claim (verbatim).** "Theoretical calculations show that such disorder modifies exchange interactions, leading to competing ferromagnetic and antiferromagnetic couplings" (Abstract)

**Internal evidence.** Fig. 3 shows that disorder modifies the exchange (B-05, B-06, B-08). But the paper itself reports competing FM and AFM couplings already in the ordered cell (B-04, p. 4), with larger couplings of both signs than in the disordered cell apart from one Fe–Fe pair. So the calculation shows a change in which pairs compete (stronger mixed-sign Mn–Mn, one strong FM Fe–Fe), not that disorder brings competition about. The disordered cell is one supercell whose atomic arrangement is ambiguous (B-10).

**Literature.** None specific.

**Alternatives.** The competition could be intrinsic to the ordered compound, and would then be present at any disorder level.

**Standard practice.** Exchange computed for several disorder levels and configurations, with a net measure (J0, TC) (P-24, P-25).

**Strongest reading.** In DFT, antisite disorder rearranges the exchange: Mn–Mn couplings of both signs grow and one strong FM Fe–Fe coupling appears. Competing FM and AFM couplings exist with or without disorder.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a–f), p. 4 (ordered phase "exhibit competing ferromagnetic (FM) and antiferromagnetic (AFM) couplings")
- **Would settle it:** Exchange for several disorder fractions and configurations with a net measure of competition (e.g. J0 by sublattice, Monte Carlo ground state).
- **Summary:** Disorder changes the exchange, but competing couplings already exist in the ordered cell by the paper's own account.

### B-10: 50% configuration consistent with experiment

**Claim (verbatim).** "To investigate the effect of lattice disorder, B2 type antisite disorder of 25% and 50% was introduced, with the 50% swapping configuration is consistent with the experimental observations." (p. 4)

**Internal evidence.** Three things weaken this.
- The experimental disorder fraction is not determined (A-05; p. 4).
- The disordered cell is described inconsistently. The main text and Figs. 2, 3 and 7(a) say "Fe–Ru and Mn–Ge"; Sec. III B.1 and SI pp. 17–18 describe Fe–Ru and Fe–Mn swaps only; Fig. S5 again says "Fe-Ru and Mn-Ge". No SI figure documents a Mn–Ge swap.
- Fig. 3(e) has an Fe–Fe pair at ≈ 2.45 ± 0.1 Å. Fe confined to 4a/4b sites (Fe–Ru swaps) has Fe–Fe separations of a/2 ≈ 2.95 Å or more, so this pair implies Fe on a 4c/4d site. That is Fe–Mn or Fe–Ge exchange, which XRD cannot detect for Fe–Mn (A-04). The Fig. 7(a) moments for "50%" (Fe ≈ 2.1, total 5.77 µB/f.u.) match neither SI Fig. S4 panel exactly.

**Literature.** None.

**Alternatives.** The computed cell may contain an antisite type that the XRD neither shows nor excludes.

**Standard practice.** State the atomic positions of each supercell and show that the simulated diffraction pattern of the computed cell matches the measured one.

**Strongest reading.** A 50% antisite cell reproduces the absence of (111) in simulation (Fig. 1(a), lower inset, p. 4), so the 50% B2 configuration is consistent with the XRD. Which cell was used for Figs. 2, 3 and 7(a), and whether it corresponds to the sample, is not established, and its 5.77 µB/f.u. moment is not consistent with the measured ≈ 1.6–1.8 µB/f.u. (F-08).

*Verification (Phase 7):* verdict changed from Unsupported to Partially Supported. The claim says only "consistent with", and the narrower statement above (consistency with the XRD) is established by the paper's own simulation; severity Major is unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1(a) lower inset; Fig. 3(e); SI pp. 17–18, Figs. S2, S4, S5
- **Would settle it:** The atomic positions of the 50% cell used in Figs. 2, 3 and 7(a), with its simulated XRD pattern.
- **Summary:** A simulated 50% B2 pattern matches the XRD, but the DFT cell is described three ways and its moment does not match experiment.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (B-10 changed in Phase 7)
- Claims that other groups depend on: B-06, B-09, B-10
- Registry changes made in this phase: none
