# Group D: Calculated energies

### D-01: Nitride V barrier

**Claim (verbatim).** "Initiating decomposition in a fully occupied metal sublattice requires the concurrent migration of both V and Al atoms, which necessitates overcoming a V diffusion migration barrier of at least 2.35 eV/atom at ζAl = 0.58" (p. 28-29, Fig. 5a)

**Internal evidence.** Fig. 5a: the lowest V barrier at ζAl = 0.58 is about 2.35 eV, and Al barriers there are lower.

**Literature.** Hans et al. [C-001] also find Al bulk diffusion easier than V in (V,Al)N.

**Alternatives.** Grain-boundary paths have lower barriers than the bulk; APT shows segregation at boundaries from 700 °C.

**Standard practice.** Single-image NEB without stated climbing image (P-18).

**Strongest reading.** As a bulk, perfect-crystal statement within this model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-001
- **Summary:** Reads correctly from Fig. 5a, bulk model only.

### D-02: Vacancies before migration

**Check.** Vacancy concentration (∝ exp(-Ef/kT)) and jump rate (∝ exp(-Eb/kT)) are both thermally activated; Eb > Ef does not imply that several vacancies form before any jump. No concentration estimate is given. Used only to motivate averaging three values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 29
- **Would settle it:** An estimate of vacancy concentration and jump rate at the annealing temperatures.
- **Summary:** Does not follow from the two energies.

### D-03: Nitride Ea

**Claim (verbatim).** "the average minimum Ea of 4.52 ± 0.25 eV/atom, was calculated by averaging the three lowest individual Eb for V (2.63 ± 0.24 eV/atom, see Figure 5 a)) and the three lowest individual Ef values" (p. 29, Fig. 5a,b)

**Internal evidence.** 2.63 + 1.89 = 4.52 and sqrt(0.24² + 0.06²) = 0.25. The ± is the spread of three configurations, not a model uncertainty.

**Alternatives.** The averaging rule (three lowest, V only) is a choice (P-8).

**Standard practice.** Convergence and NEB checks not shown (P-18, P-19).

**Strongest reading.** As the output of the stated rule.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 29, Fig. 5a,b
- **Summary:** Arithmetic correct for the stated rule.

### D-04: Oxynitride metal barrier

**Claim (verbatim).** "decomposition can only occur in a fully occupied metal sublattice when both Al and V are mobile, corresponding to a minimum Eb of 0.39 eV/atom at ζAl = 0.50." (p. 30, Fig. 5c)

**Internal evidence.** Fig. 5c at ζAl = 0.50 has V points near 0.25 eV and Al points near 0.4 eV, so both can move at about 0.39 eV.

**Alternatives.** Cell without metal vacancies, so negative Ef values for metals appear (Fig. 5d).

**Standard practice.** P-18.

**Strongest reading.** As a model result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** Matches Fig. 5c.

### D-05: Minimum concurrent non-metal Ea

**Check.** 1.28 + 3.43 = 4.71, but 3.43 eV is the N value; at ζAl = 0.67 the two O vacancies cost 5.72 and 5.90 eV (read ± 0.1), so 4.71 eV does not give O a vacancy to move into.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Would settle it:** Report Eb and Ef separately for N and O.
- **Summary:** 4.71 eV uses an N formation energy for concurrent N and O motion.

### D-06: Average minimum non-metal Ea of 6.95 eV

**Claim (verbatim).** "the average minimum Ea of 6.95 ± 1.50 eV/atom was calculated by averaging the three lowest individual Eb for N (1.93 ± 0.61 eV/atom, see Figure 5 c)) and the three lowest individual Ef values (5.02 ± 1.37 eV/atom, see Figure 5 d)) at ζAl = 0.67." (p. 30, Fig. 5c,d; graphical abstract)

**Internal evidence.** The arithmetic is right (1.93 + 5.02 = 6.95). Two problems. (1) The barriers are N only, while the three formation energies are one N (3.43) and two O (5.72, 5.90): their mean is 5.02 and sample standard deviation 1.38, reproducing 5.02 ± 1.37. (2) It is not a minimum: the same rule on Fig. 5c,d gives, for N, about 2.2 eV at ζAl = 0.33 (Eb ≈ 0.15, Ef ≈ 2.0) and 3.2 eV at 0.50 (Eb ≈ 0.4, Ef ≈ 2.8), readings ± 0.2 eV. Both are below the nitride's 4.52 eV. Not marked headline: the abstract does not state this; it is a results or conclusions statement behind E-01/E-02.

**Literature.** Not applicable.

**Alternatives.** Restricting to O gives a consistent quantity: at ζAl = 0.33, Ef 3.93 + Eb 2.9 ≈ 6.8 eV; at 0.67, about 5.8 + 1.7 ≈ 7.5 eV (O barriers at 0.50 are hidden in the figure, but the three O formation energies there average about 5.1 eV, so an O-only Ea exceeds 4.52 eV there too). The authors can answer that both non-metals must move, so O sets the minimum; the paper's own choice of N barriers does not follow that rule, and its value cannot be checked at every environment from Fig. 5.

**Standard practice.** P-8, P-12.

**Strongest reading.** Oxygen vacancies are the costliest defects in the model (3.9-6.2 eV), so an O-specific activation energy above the nitride's 4.52 eV is likely; 6.95 eV as defined is not it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d; p. 30
- **Would settle it:** Tabulate Eb and Ef per species and environment and state the selection rule once.
- **Summary:** Mixes N barriers with mostly O formation energies; lower values exist in Fig. 5.

### D-07: Oxygen formation energy 5.02 eV

**Claim (verbatim).** "the exceptionally high Ef for oxygen of 5.02 ± 1.37 eV/atom constitutes the rate-limiting step for atomic transport on the non-metal sublattice." (Conclusions, p. 37; p. 31)

**Internal evidence.** Fig. 5d at ζAl = 0.67 holds two O points (5.72, 5.90) and one N point (3.43). 5.02 ± 1.37 is their mean and spread, not an oxygen formation energy. O-only values are 3.9-6.2 eV (eight sites, mean about 5.4 eV, calculation), all above every N value (1.8-3.6 eV). The correct number is therefore higher, and the conclusion that O vacancies are the costliest to form stands (Fig. 5d, p. 33). Not marked headline: the abstract does not state this; it is a results or conclusions statement behind E-01/E-02.

**Literature.** Kümmerl et al. [C-003] also find O vacancy formation highest, in a Cr system.

**Alternatives.** The ± 1.37 eV comes from mixing two species.

**Standard practice.** P-12.

**Strongest reading.** O vacancy formation (3.9-6.2 eV) is costlier than N (1.8-3.6 eV) in this cell.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d; C-003
- **Would settle it:** Quote O-only statistics.
- **Summary:** 5.02 eV averages one N and two O values; O-only values are higher, so the qualitative conclusion stands.

### D-08: Single-image NEB accuracy

**Check.** Rests on [50] [C-008], not opened (ordered TiN-V matrix per its title). Fig. 5c shows barriers near zero in disordered oxynitride environments, where a single image without climbing may miss the saddle (P-18; Henkelman et al. [C-013]).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12; C-013
- **Would settle it:** Climbing-image NEB with 3-5 images on the lowest and three-lowest paths.
- **Summary:** Source not opened; test not shown for this disordered system.

### D-09: Functional cited

**Check.** Reference [44] is the PBEsol paper [C-004], not the PBE functional. Either the citation or the stated functional is wrong; they give lattice constants about 1 % apart, which matters for B-08. Literature: [C-004] introduces PBEsol as a revised PBE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: ref. [44]
- **Would settle it:** State the VASP GGA tag used.
- **Summary:** Cited reference is PBEsol, text says PBE.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07
- Registry changes made in this phase: none
