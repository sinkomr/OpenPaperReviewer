# Phase 3, group C: Minima and fine structure

### C-01: One, four, six, two minima

**Check.** Minimizing Eq. 1 from 250 random starts gives 1, 4, 6 and 2 global minima at Φ/Φ0 = −0.18, −0.28, −1/3 and −0.38.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. S2
- **Summary:** Recomputed minima of the potential give exactly this sequence.

### C-02: Two bands below CGS come from tunneling

**Claim (verbatim).** "we infer that the two low-lying bands below the CGS flux (Φ/Φ0 < −1/3) arise from tunneling between the two degenerate minima (Fig. 3d)" (Results, p. 4)

**Internal evidence.** Fig. 3d: two NN-VMC bands against one harmonic line.

**Literature.** Standard double-well physics.

**Alternatives.** A second intra-well mode is excluded: the next harmonic mode at −0.38 is 8.5 GHz.

**Standard practice.** Independently checked: excited doublet at 4.698 and 5.361 GHz above the ground state, ground splitting 22 MHz.

**Strongest reading.** The two bands are the tunnel-split excited pair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Exact diagonalization gives two lines split by about 0.7 GHz at flux −0.38, where each well alone has one mode.

### C-03: Tunnel-split bands seen in experiment

**Check.** Fig. 4b,c show lines at 4.83 and 5.54–5.57 GHz at B ≈ −33.9 µT; computed 4.38 and 5.34 GHz at the corresponding flux.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. 4b,c
- **Summary:** Lines near 4.83 and 5.56 GHz are visible, close to the computed pair.

### C-04: Desired potential and symmetric capacitance realized

**Claim (verbatim).** "Overall, the excellent qualitative agreement between the measured and calculated spectra provides strong evidence that the desired Josephson potential V (Eq. 1), along with a properly symmetrized capacitance, has been realized in our device." (Results, p. 4–5)

**Internal evidence.** Theory uses the symmetrized matrix (Eq. S3), not the simulated one (Eq. S2). No calculation with unequal junctions or with Eq. S2 is compared, so the data are not shown to prefer symmetry. The theory–data differences (B-04) are of order 0.1–0.5 GHz, larger than the fine structure of 0.03–0.1 GHz that symmetry breaking would produce.

**Literature.** Ref [15] requires these symmetries [C-002]. Junction spread within a chip of 1.8% is reported for an optimized process [C-005].

**Alternatives.** Junction spread below about 1% would give the same gross spectrum: in the review's harmonic calculation 1% spread changes the lowest mode by about 0.14 GHz between wells. Much larger spread is disfavoured, since the four lines of Fig. 4a span 0.11 GHz (if they are the four wells).

**Standard practice.** P-12, P-13: junction energies and spread are not measured.

**Strongest reading.** The device is well described by the 3×3 crossbar potential with approximately equal junctions and capacitances.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Eqs. S2, S3
- **Would settle it:** Measured junction spread, and a fit that lets EJ values and C entries vary, with the bound it places on asymmetry.
- **Summary:** The spectra support a potential of the form of Eq. 1; they are not shown to distinguish exact symmetry from junction or capacitance asymmetry at about the percent level.

### C-05: Quadruplet above, doublets below

**Check.** Fig. 4a: 5.289, 5.311, 5.391, 5.401 GHz; Fig. 4b: 4.833, 4.866 GHz; Fig. 4c: 5.536, 5.566 GHz, all visible at low power. The below-CGS splitting is about 31 MHz. It is not explained by the ideal circuit, where parity allows one line per band although the computed ground doublet is split by 38 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Four lines above and two per band below the CGS flux are clearly visible.

### C-06: Multiplicity counts populated minima

**Claim (verbatim).** "The multiplicity of each two-tone band reflects the number of populated global minima." (Sec. SIV D, p. S9; applied in Results, p. 5)

**Internal evidence.** Sec. SIV E reports three lines where four are predicted and no count at CGS.

**Literature.** None needed.

**Alternatives.** In the review's diagonalization of the symmetric circuit at Φ/Φ0 = −0.32 (four wells), the lowest excitation already splits over about 70 MHz by tunneling, into transitions near 5.23, 5.26 and 5.30 GHz (three groups, not four). In the two-well regime only one transition per band is allowed by parity; the second appears only when parity is broken.

**Authors' reply.** Where disorder offsets wells by more than the tunneling, states localize and each populated well gives its own line, which yields four and two in the low bands; the paper itself states that higher bands and the CGS point depart from the rule (p. 5, Sec. SIV E). Re-rated Minor: a stated limit, to which a caveat on the general rule suffices.

**Standard practice.** P-5, P-6: no calculation with disorder and tunneling together gives the expected pattern.

**Strongest reading.** The observed multiplets are compatible with four and with two wells, given suitable symmetry breaking.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. SIV E, Fig. S5
- **Would settle it:** A spectrum computed with tunneling, measured C and a disorder model, compared line by line with Fig. 4, including selection rules.
- **Summary:** The counting rule needs disorder-localized wells; in the ideal circuit tunneling and parity give other counts, and higher bands and CGS depart, as the paper says.

### C-07: Same counts visible in NN-VMC

**Claim (verbatim).** "The same fine-structure counts are also visible in the NN-VMC bands in Fig. 3d, although the magnitude of the splittings is comparable to our numerical accuracy." (Results, p. 5)

**Internal evidence.** Fig. 3d shows overlapping bands; the paper states the splittings are at the numerical accuracy.

**Literature.** None needed.

**Alternatives.** Apparent separate traces can be optimization scatter (B-07).

**Standard practice.** P-14. Exact levels at −0.32 give three groups (C-06).

**Strongest reading.** NN-VMC shows bands whose positions agree with experiment; their internal structure is not resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Exact diagonalization of the fine structure.
- **Summary:** Splittings at the level of numerical accuracy cannot be counted, and the exact spectrum shows a different pattern.

### C-08: Splittings compatible with tunneling or imperfections

**Claim (verbatim).** "Fine-structure splittings near the CGS point are compatible with weak tunneling or symmetry breaking due to experimental imperfections." (Abstract, p. 1)

**Internal evidence.** Observed splittings are 30–110 MHz.

**Literature.** Junction spreads of percent order are usual [C-005].

**Alternatives.** The review's ideal-circuit diagonalization gives tunneling splittings of about 70 MHz above and 22–38 MHz below the CGS flux, so tunneling and imperfections both can contribute. The paper's WKB figure (at least 10 kHz) is a weak lower bound.

**Standard practice.** The claim is phrased as compatibility and is met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The sizes of the splittings, 30–110 MHz, fit a combination of tunneling and small asymmetry.

### C-09: Multiplets confirm six minima

**Claim (verbatim).** "the proximity of the four-fold and two-fold multiplets in the low-lying bands, which converge at the critical CGS point, confirms the existence of six minima at the CGS point." (Results, p. 5)

**Internal evidence.** Fig. S5b: the number of lines at CGS is ambiguous. The sum 4 + 2 comes from counts taken at two other fluxes.

**Literature.** None needed.

**Alternatives.** Counting depends on the rule judged in C-06. The crossing of two families at flux 1/3 is expected for this potential and is seen (Figs. 3c, 5a).

**Standard practice.** P-7: an independent probe of the six wells (e.g. single-shot state discrimination) is absent.

**Authors' reply.** The Results state that no count is possible at CGS, and the Discussion (p. 6) says only that fine structure "provides additional evidence for the existence of 6 degenerate minima". The title and abstract do not depend on the count (the abstract says splittings are "compatible with" tunneling or imperfections), so the claim is not marked headline. Re-rated Minor: with "confirms" read as "supports", the conclusions stand.

**Strongest reading.** The data agree with a model in which a four-well and a two-well family cross at flux 1/3; this is indirect support for six wells.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S5b
- **Would settle it:** Single-shot or time-resolved readout resolving the wells at the CGS flux, or a resolved 12-line manifold.
- **Summary:** Six minima follow from the model that matches the data; line counting does not confirm them, since no count is possible at the CGS flux.

### C-10: Shallow local minima unpopulated

**Claim (verbatim).** "The local minima that appear slightly away from the critical point are separated from the global minima by an energy larger than kB T , so they are effectively unoccupied in our experiments." (Sec. SIV C, p. S8)

**Internal evidence.** Table S1 gives local occupation 0.006 at −0.331 and 0.01 at −0.335, although −0.335 is closer to CGS and should have the larger value by more.

**Literature.** None needed.

**Alternatives.** Rounded flux values could explain part of the mismatch.

**Standard practice.** The review computes well offsets of 4.5 GHz at −0.331 and 3.2 GHz at −0.335 (EJ = 68 GHz), giving 0.003 and 0.02 per local minimum at 50 mK. The temperature is not measured, and offsets from junction spread are omitted (D-04).

**Strongest reading.** In the ideal circuit, local minima carry a few percent of the population at most.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** Recompute Table S1 and state how T was obtained.
- **Summary:** Local minima are weakly populated, but Table S1 values do not all follow from the stated potential, and temperature is assumed.

### C-11: Hopping establishes equilibrium

**Check.** Comparing 10 kHz with a 1 Hz sampling rate assumes resonant tunneling. With well offsets far larger than the tunneling (see D-04), transfer needs the environment and is slower by about the squared ratio; no relaxation rate is given. That all predicted line families appear suggests the wells are visited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. SIV A
- **Would settle it:** Measured inter-well switching rate.
- **Summary:** A bare tunnel rate does not give the hopping rate when wells are offset by more than the tunnel matrix element, which is likely with disorder.

### C-12: Higher bands show fewer lines than predicted

**Check.** Fig. S5c carries the blue-diamond marker (below CGS) and shows two lines; S5d carries the orange triangle (above CGS) and shows three, as the caption says. The text cites S5c for three lines and S5d for the doublet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** Exchange the panel labels in the text.
- **Summary:** The three-line panel is S5d, not S5c; the text has the two panel labels exchanged.

## Group C summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
