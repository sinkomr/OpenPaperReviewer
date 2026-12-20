# Group D: First-principles results for the model structures

Passages re-read for this group: p. 2 (computational paragraph), p. 4, Table I, Fig. 5 cropped at 400 dpi, SM section S3, SM Figs. S2, S3, SM Table S2.

### D-01: Co2FeAl is ferromagnetic with an integer moment

**Check.** Table I gives parallel Co and Fe moments at every strain and Fig. 5(a) a total of 5.000 µB per formula unit at zero strain. This is the Slater–Pauling value Nv − 24 = 29 − 24 = 5 [C-002], and an independent calculation finds "5.0 µB" [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I and Fig. 5(a) give parallel moments and 5.000 µB per formula unit, the Slater–Pauling value also found in earlier calculations.

### D-02: Co2FeAl moments vary weakly and monotonically with strain

**Check.** In Table I the Co moment goes from 1.158 to 1.188 µB and the Fe moment from 2.930 to 2.996 µB between −5 % and +5 %, both monotonic; the total in Fig. 5(a) stays at 5.000 µB under compression and reaches 5.0215 µB at +5 %. An earlier calculation finds changes of similar size [C-003]. The strain is called "uniaxial" in the text and in the caption of Fig. 5 and "epitaxial" in the caption of Table I; how the cell was strained is not stated (P-30).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Site moments change by under 3 % and the total by under 0.5 % across ±5 % strain, monotonically.

### D-03: Al2CoFe is dynamically and thermodynamically stable

**Claim (verbatim).** "The structure is both dynamically and thermodynamically stable, as the phonon dispersion calculations reveal no imaginary modes, and the computed formation energy is negative" (p. 4)

**Internal evidence.** SM Fig. S3 shows a phonon dispersion with no negative frequencies along the plotted path. Five distinct curves can be told apart, where a cell with four atoms has twelve branches; degeneracy may account for some of the difference, and the figure does not allow a check. The formation energy is said to be in Fig. S3 but is given nowhere in the paper or the SM, neither as a number nor as the reference states used.

**Literature.** None cited.

**Alternatives.** A compound can have a negative formation energy from the elements and still be unstable against other compounds of the same elements. The paper does not compare Al2CoFe with any competing phase.

**Standard practice.** The formation energy stated with its references, and stability judged against competing phases (P-31, an unverified judgement of this review).

**Strongest reading.** The model cell has no unstable phonon along the path shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; SM Fig. S3, SM S3
- **Would settle it:** the formation energy with its reference states, and the energy relative to competing Co–Al, Fe–Al and Co–Fe–Al phases.
- **Summary:** Phonons along one path show no imaginary modes, but the formation energy is not given and stability against competing phases is not examined.

### D-04: Zero-strain state of Al2CoFe

**Claim (verbatim).** "reveal antiparallel Co-Fe coupling, with Co carrying a negative moment (∼ - 0.708 µB ) and Fe a positive moment (∼ 1.887 µB ), resulting in a substantially reduced total moment per formula unit" (p. 4)

**Internal evidence.** Table I has these values at 0 %. Three things about this row do not fit the rest of the paper. (1) Co + Fe = 1.179 µB, while Fig. 5(b) plots 1.98 µB at 0 %; the difference, +0.80 µB, would have to sit on Al and in the interstitial region, where at the other strains the same difference is between −0.49 and −0.01 µB. (2) The Fe moment, 1.887 µB, is lower than at every other strain on either side (2.729 at −1 %, 2.492 at +1 %), so the zero-strain point lies off the trend of both branches. (3) The text points to "Table I in SM" for these moments; the SM has no such table. No total energies are given for the parallel and antiparallel states at any strain, so it is not shown that the antiparallel state is the ground state at zero strain (P-27).

**Literature.** DFT+U is known to give several self-consistent solutions whose selection depends on U, on the starting point and on the lattice geometry [C-007, abstract only; established there for oxides].

**Alternatives.** A metastable or differently converged solution at zero strain. Nothing in the paper excludes it.

**Standard practice.** Energies of the competing magnetic states at each strain, and one consistent total moment (P-3, P-4, P-27).

**Strongest reading.** The calculation reports an antiparallel Co moment at zero strain. That this is the ground state, and what the total moment is, are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 5(b); p. 4; C-007
- **Would settle it:** total energies of the parallel and antiparallel solutions at each strain, and a table of all site and interstitial moments.
- **Summary:** Table I reports the antiparallel state, but its Co + Fe sum (1.18 µB) disagrees with Fig. 5(b) (1.98 µB) and no energies show it is the ground state.

### D-05: Inverted strain response of the Al2CoFe model

**Claim (verbatim).** "displays an inverted strain response: compressive strain enhances the total magnetic moment, while tensile strain suppresses it" (p. 4; Fig. 5(b))

**Internal evidence.** Compression. Fig. 5(b) gives 3.14 to 3.15 µB at −1 to −5 % against 1.98 µB at 0 %; the Co + Fe sums of Table I are 3.53 to 3.64 µB against 1.18 µB. Both show a larger moment under compression, though they differ from each other by 0.4 to 0.5 µB.

Tension. Fig. 5(b) gives 1.48 µB at +1 % and 1.40 µB from +2 to +5 %, below the 1.98 µB at 0 %. The Co + Fe sums of Table I are 1.592, 1.885, 1.746, 1.654 and 1.408 µB at +1 to +5 %, all above the zero-strain sum of 1.179 µB. The figure and the table are both internally stated results of the same calculation, and they give opposite answers on whether tension lowers the moment relative to zero strain. The answer turns on the zero-strain point, which is the anomalous one (D-04).

Form of the response. Within each branch the plotted moment is flat: 3.14 to 3.15 µB over four per cent of compression, 1.48 to 1.40 µB over four per cent of tension. The whole effect is one step between −1 % and +1 %, with a single calculated point inside it. No point lies between 0 and ±1 %.

The strain is "uniaxial" in the text and "epitaxial" in the Table I caption (P-30).

**Literature.** None for this compound.

**Alternatives.** Two different self-consistent solutions on the two sides of zero strain, with the selection set by convergence and not by energy (P-27) [C-007, abstract only]. No energies are given to exclude it.

**Standard practice.** One table of total and site moments that agrees with the figure, energies of both magnetic states against strain, and a strain grid fine enough to resolve the change (P-3, P-4, P-27).

**Strongest reading.** At 1 % compression and beyond, the model converges to a state with parallel Co and Fe moments and a total moment well above that of the zero-strain and tensile states. Suppression by tension relative to zero strain is shown by Fig. 5(b) and not by Table I.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 5(b); Table I; p. 4
- **Would settle it:** a table of total moments including Al and interstitial parts at each strain, with the energies of both magnetic solutions, on a grid of 0.1 to 0.2 % between −1 % and +1 %.
- **Summary:** Compression raises the model's moment in both Fig. 5(b) and Table I; tension lowers it in the figure but raises the Co + Fe sum in the table, and the response is a single step.

### D-06: Co moment reverses sign under compression

**Claim (verbatim).** "Under compressive strain, the Co moment undergoes a spin-flip (sign reversal, Table I) and aligns parallel to the Fe moment" (p. 4)

**Internal evidence.** Table I: the Co moment is +0.861 to +0.908 µB from −5 to −1 % and −0.601 to −1.157 µB from 0 to +5 %; the Fe moment is positive throughout. The claim describes this correctly. Its limits are those of D-04 and D-07: no energies show that each solution is the lowest at its strain, the tensile-side Co moments are not monotonic (−0.900, −0.601, −0.785, −0.911, −1.157), which the paper notes on p. 6, and the dependence on U is not shown.

**Literature.** None for this compound.

**Alternatives.** As in D-05, a change of converged solution; this would still be a sign reversal in the calculation as reported.

**Standard practice.** Energies of both states (P-27) and a U test (P-28). The claim, as a statement of what the calculation gives, does not need them; a statement that the reversal is the ground-state behaviour would.

**Strongest reading.** The claim as written: in the reported calculation the Co moment is parallel to Fe under compression and antiparallel at zero and tensile strain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Table I shows the Co moment positive at every compressive strain and negative at zero and tensile strain, with Fe positive throughout.

### D-07: Results insensitive to U

**Claim (verbatim).** "It is seen that any change in the U parameters around these values does not impact the results significantly." (p. 2)

**Internal evidence.** No calculation with other U values is shown in the paper or the SM, and "the results" and "significantly" are not specified.

**Literature.** For Co2XAl compounds the calculated polycrystalline magnetostriction "using PBE+U ... is approximately 50% lower than the corresponding values without U", while the total moments are relatively insensitive to the functional [C-002]. So U changes magnetoelastic quantities in this family even where it leaves the moment unchanged. Which self-consistent solution a DFT+U calculation reaches depends on the magnitude of U [C-007, abstract only].

**Alternatives.** The sign reversal of the Co moment may or may not survive at U = 0; the paper does not say.

**Standard practice.** The key result shown for U = 0 and for a range around the chosen values (P-28).

**Strongest reading.** None beyond the assertion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SM S3 (no U test); C-002; C-007
- **Would settle it:** Table I recomputed for U = 0 and for U changed by ±1 eV on each element.
- **Summary:** The insensitivity to U is asserted with no data, in a compound family where U is known to change magnetoelastic results.

### D-08: Al is the dominant nearest neighbour in the model

**Check.** SM Table S2 gives Co–Fe 2.46 Å, Co–Al 2.46 Å, Fe–Al 2.85 Å for Co2FeAl and Co–Fe 2.86 Å, Co–Al 2.47 Å, Fe–Al 2.47 Å for Al2CoFe. For a = 5.69 Å, a√3/4 = 2.46 Å and a/2 = 2.85 Å, so the distances are those of the cell in SM Fig. S2(c), where Al fills all eight (1/4,1/4,1/4)-type sites. In the model every Co and every Fe atom therefore has eight Al nearest neighbours and no Co or Fe nearest neighbour. The claim follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The supplementary distances show each Co and Fe with eight Al nearest neighbours at 2.47 Å and Co–Fe pushed out to 2.86 Å.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-05, D-06); D-05 and D-06 (E-02, E-03, E-08)
- Registry changes made in this phase: none
