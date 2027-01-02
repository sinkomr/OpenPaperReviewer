# Phase 3: Group E, Calculated topology

### E-01: Monolayer inversion and gap

**Check.** Fig. 2(c) marks the inverted parities and a small positive gap. Tang et al. and Cucchi et al. describe a d-d inversion [C-003, C-008]. The U value is not given in the main text; the sign and size of the gap are functional-dependent [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-003; C-008
- **Summary:** The parity labels in Fig. 2(c) and published analyses agree; the gap value depends on the functional.

### E-02: Monolayer Z2 = 1

**Check.** Z2 = 1 for monolayer 1T'-WTe2 is predicted [C-001], seen spectroscopically [C-003] and in edge transport [C-002]. The identification rests on this literature as much as on Fig. 3(d), whose crossing count is hard to read.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d); C-001; C-002; C-003
- **Summary:** The calculated Z2 = 1 agrees with established theory and transport.

### E-03: Calculated edge states

**Check.** Fig. 3(a) shows edge states crossing the gap region, as expected for Z2 = 1. This is a calculation, not an observation; the paper says 'calculated'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** Fig. 3(a) shows calculated edge branches linking valence and conduction continua.

### E-04: Bilayer Z2 = 0

**Claim (verbatim).** "In contrast, bilayer WTe2 is found to be topologically trivial (Z2 = 0)." (p. 6)

**Internal evidence.** The result is stated from the Wannier-centre flow; the crossing count in Fig. 3(e) cannot be verified at the printed resolution. The calculated bilayer gap along GammaX is very small, and a Z2 needs it to stay open everywhere.

**Literature.** Cucchi et al. call the bilayer a topologically trivial insulator at low temperature [C-008]; Fei et al. see no bilayer edge conduction [C-010].

**Alternatives.** A functional that closes the bilayer gap would leave Z2 undefined for the metal at fixed filling [C-008].

**Standard practice.** Direct gap over the full zone and functional dependence (P-12, P-14).

**Strongest reading.** In the GGA+U calculation the bilayer is trivial.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e); C-007; C-008; C-010
- **Summary:** Two stacked inverted layers give an even count, and published studies describe the bilayer as trivial.

### E-05: Bilayer edge states

**Claim (verbatim).** "In contrast to the monolayer, these states do not bridge the gap but are instead entirely terminated within the valence or conduction bands, resulting in a trivial insulating phase." (p. 6)

**Internal evidence.** Fig. 3(b) spans -1 to 1 eV with unlabelled edge branches; the gap is of order tens of meV.

**Literature.** Consistent in outcome with E-04.

**Alternatives.** An even number of crossings is also trivial and would look similar.

**Standard practice.** An enlarged edge spectrum with edge branches identified.

**Strongest reading.** Trivial bilayer, from E-04.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Edge spectrum within 0.1 eV of E_F.
- **Summary:** The bilayer gap is too small compared with the plot's energy range to see whether any edge state spans it.

### E-06: Consistent with bilayer transport

**Check.** Fei et al.: 'we see no edge conduction in bilayers' [C-010]. The same study did not reach quantization in monolayers either, so the discriminating fact is the absence of edge conduction, not of quantization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010
- **Summary:** Fei et al. report no edge conduction in bilayers.

### E-07: Trilayer Z2 = 1

**Claim (verbatim).** "The well-separated bands allow for the well-defined calculation of the Z2 invariant, and the result (Z2 = 1) reveals the system's nontrivial topology despite its overall semimetallic character." (p. 7)

**Internal evidence.** Fig. 2(c) shows only GammaX, where trilayer valence and conduction bands come very close at E_F. The text argues separation 'in momentum space near the zone center'; what a Z2 needs for a metal is a direct gap at every k between the band sets. Fig. 4 labels the case "local direct gap", and p. 7 says the trilayer topology rests mainly on calculation. Fig. 3(f) cannot be counted by eye. No minimum direct gap is quoted.

**Literature.** The Z2 classification is for insulators [C-012]; it extends to a semimetal only with a continuous direct gap. Gap signs in this material change with functional [C-008].

**Alternatives.** A band touching away from GammaX, or a different functional or stacking, could change or remove the invariant.

**Standard practice.** Minimum direct gap over the 2D zone, and the result with HSE06 and for the relaxed stacking (P-12, P-14).

**Strongest reading.** Under the stated calculation, a Z2 = 1 is obtained for the trilayer band set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); paper: Fig. 3(f); C-012; C-008
- **Would settle it:** A 2D map of the direct gap and Z2 under both functionals.
- **Summary:** A Z2 = 1 is reported without a minimum direct gap or a second functional; the gap it requires is shown only along one line of the zone.

### E-08: Z2 oscillation

**Claim (verbatim).** "Topological Z2 invariant is shown to oscillate between 1 and 0 with the addition of layers" (Abstract; p. 4, 7)

**Internal evidence.** Data: N = 1, 2, 3 giving 1, 0, 1. Page 7 says the index 'is expected to oscillate'. Fig. 4 places a 'Trivial Semimetal' at N = 4 with no calculation; the alternation would require Z2 = 0 there, which is not computed and for a semimetal requires its own direct-gap test.

**Literature.** None needed.

**Alternatives.** Band overlap grows with N, so a direct gap need not survive at N >= 4 and the sequence may end.

**Standard practice.** Calculations for N = 4 and beyond.

**Strongest reading.** The calculated Z2 is 1, 0, 1 for N = 1, 2, 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 7
- **Would settle it:** Z2 and minimum direct gap for N = 4 to 6.
- **Summary:** Calculated for one, two and three layers only; continuation is expectation.

### E-09: Origin in interlayer coupling

**Claim (verbatim).** "originating from the interlayer coupling-induced change in band crossing." (Abstract)

**Internal evidence.** No calculation varies the coupling, separates the layers or tracks where inversions occur. Derivation: Z2 adds modulo 2 over decoupled insulating layers, so N layers each with Z2 = 1 give N mod 2, that is 1, 0, 1 for N = 1-3, the reported sequence. Z2 cannot change under a deformation that keeps the direct gap open [C-012], so coupling matters for the invariant only if it closes and reopens a gap, which is not shown.

**Literature.** A Z2 change requires the bulk gap to vanish at the transition [C-012].

**Alternatives.** Layer counting (odd/even) of weakly coupled QSH layers explains the sequence without any coupling-induced change.

**Standard practice.** Z2 as a function of interlayer spacing or coupling strength, with gap closings identified.

**Strongest reading.** Interlayer coupling changes the bands (the trilayer becomes semimetallic, bilayer edge branches separate); it is not shown to cause the alternation.

**Headline.** Not counted as headline (changed in Phase 7): the clause is an appended explanation that no result, figure or conclusion builds on. The conclusion (p. 7) says only that the phases are "intimately related to the changes in the electronic bands", which stands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: p. 6-7; C-012
- **Would settle it:** Recompute Z2 while increasing the interlayer spacing: if 1, 0, 1 persists with no gap closing, coupling is not the origin.
- **Summary:** Uncoupled QSH layers would already give 1, 0, 1, and no calculation isolates the role of coupling.

### E-10: Trivial semimetal at N = 4

**Claim (verbatim).** "Fig. 4. Topological properties phase diagram of WTe2." (Fig. 4, N = 4 label 'Trivial Semimetal')

**Internal evidence.** Figs. 2 and 3 stop at N = 3. The text gives no N = 4 result. The quoted words are the caption; the claim judged is the phase label the figure assigns at N = 4.

**Literature.** None.

**Alternatives.** Four layers could lack a continuous direct gap, leaving no Z2 to assign.

**Standard practice.** A calculation for every labelled thickness.

**Strongest reading.** The label is an extrapolation of the alternation, which p. 7 says "is expected"; the figure has no gap marker at N = 4. Marking the label as expected leaves the conclusions unchanged; the extrapolation in the abstract is judged in E-08.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 3
- **Would settle it:** Z2 calculation for N = 4, or mark the label as expected.
- **Summary:** No measurement or calculation for four layers is shown or mentioned.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-07, E-08
- Registry changes made in this phase: none
