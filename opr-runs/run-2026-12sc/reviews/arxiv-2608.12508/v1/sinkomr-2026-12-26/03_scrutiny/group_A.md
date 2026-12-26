# Phase 3: Group A, Samples and measurement

### A-01: High-resistance junctions and current detection

**Check.** Fig. 5 shows zero-bias dI/dV of 0.3e-7 (units not printed; siemens would mean about 30 MOhm) and App. A names the lock-in excitation and amplifier. The individual junction resistances are not listed, so 'reaching 100 MOhm' rests on the authors' statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. A; Fig. 5
- **Summary:** Raw conductance in Fig. 5 is compatible with junctions in the megaohm range and the amplifier is named.

### A-02: Equipotential criterion for the film electrode

**Claim (verbatim).** "In order to ensure an equipotential electrode for tunneling, we require that the resistivity of the junction be at least two orders of magnitude larger than the sample resistance." (p.2, Samples)

**Internal evidence.** Stated only. No junction resistances are given. Fig. 7 shows R(T)/R(10 K) rising up to tenfold at low T, so the ratio changes with temperature and annealing.

**Literature.** Sherman et al. used a junction at least one order of magnitude above the film sheet resistance and listed the barrier resistances [C-001].

**Alternatives.** If the ratio failed, part of the bias would drop along the film and widen the dip in exactly the most resistive states.

**Standard practice.** P-25: resistances per junction are normally listed. The claim needs them.

**Strongest reading.** The authors applied a stated criterion; compliance is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, no junction resistances given
- **Would settle it:** A table of junction resistance and film sheet resistance at the lowest temperature used, per sample and annealing state.
- **Summary:** No junction resistance is reported for any sample, so the criterion cannot be checked.

### A-03: Range of samples

**Check.** Fig. 7 shows R(T) curves that turn down at low T and others that rise up to tenfold, matching the stated range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 shows curves from downturning (superconducting) to strongly rising.

### A-04: Number of films

**Claim (verbatim).** "This trend was found for nine measured films as shown in Fig. 1 (b)" (p.2, The gap at high disorder)

**Internal evidence.** App. A: 'Four samples were measured'. Fig. 7 shows samples 1, 2, 3 and 5 with 3 + 2 + 2 + 2 = 9 curves. Fig. 1b has nine filled markers and one open marker. The caption of Fig. 1b says each sample has its own colour, yet there are about seven colours, and the two circled points, said in Fig. 1a to be one sample, are red and blue.

**Literature.** No outside source bears on this.

**Alternatives.** 'Films' may have been used for measured states. Then nine states of four films is the sample size, and the states of one film are not independent.

**Standard practice.** P-20 requires the unit of replication. It changes how much the trend in Fig. 1b shows.

**Strongest reading.** About nine measured states on four films. The Fig. 1 caption says that points are annealing stages of the same samples, and App. A (p.7) gives four samples, so the paper itself discloses the structure of the data; the trend stands as states of four films.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A, p.7; Fig. 7, p.8
- **Would settle it:** A table mapping every Fig. 1b marker to a film and annealing stage.
- **Summary:** App. A and Fig. 7 give four samples; nine matches the number of annealing-state curves.

### A-05: Normalization by the 9 T spectrum

**Claim (verbatim).** "The final normalized dI/dV result is obtained by dividing the two plots, this is done to remove effects that are persistent at high magnetic fields." (Fig. 5 caption, p.7)

**Internal evidence.** Fig. 5 (raw data, to the authors' credit) shows that the 9 T curve itself drops by a factor of about 4.8 between 15 mV and zero bias. Fig. 6 shows zero-bias saturation between 5 and 9 T in perpendicular field for one unidentified sample.

**Literature.** Sherman et al. used the same procedure at 11 T and stated its two assumptions: superconductivity fully suppressed and normal-state DOS hardly field dependent; their curves were indistinguishable from 7.5 T [C-001].

**Alternatives.** A pairing gap surviving 9 T would be divided out; a field-dependent Coulomb or localization anomaly would be left in the ratio.

**Standard practice.** P-24. The claim needs the assumptions shown for the disorder range used.

**Strongest reading.** The ratio isolates the part of the zero-bias suppression that changes between 0 and 9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5 and 6; C-001
- **Would settle it:** Raw 0 T, 5 T, 7 T and 9 T spectra over the full bias range for the most and least disordered states.
- **Summary:** Division removes a large field-independent dip only if the 9 T state holds no gap and the background does not depend on field; this is shown only at zero bias for one sample.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: splits or merges, or none: none
