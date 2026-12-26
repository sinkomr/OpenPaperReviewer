### E-01: Ground-state correlations

**Check.** Reviewer's Lanczos (24 sites, periodic) and DMRG (72 sites, open) calculations of the Table I chain: ⟨S·S⟩ = −0.61 on J10, +0.12 on J5, +0.15 on J11, negative on the other seven bonds. Agrees with the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by exact diagonalization.

### E-02: Dominant simplex across J3 and J7

**Claim (verbatim).** "The dominant correlations are those within six-site simplexes formed by two neighbouring triangles connected through J3 and J7 ."

**Internal evidence.** The two ways of pairing neighbouring triangles differ only in the connecting bonds: J3 and J7, or J2 and J9. The paper's Fig. 5b draws J3 as a faint bond and J2, J9 as clearly stronger ones; no values are tabulated. The reviewer's DMRG of the Table I chain (72 sites, open, bond dimension 80, both chain terminations) gives bulk ⟨S·S⟩ = −0.20 (J3) and −0.49 (J7) against −0.34 (J2) and −0.43 (J9): sums 0.70 and 0.77, and in bond energy J⟨S·S⟩ about 40 and 55 K. Periodic 24-site Lanczos agrees (−0.22, −0.49, −0.35, −0.44).

**Literature.** [22] finds simplex singlets for equal couplings [C-002], which does not say which pairing a distorted lattice selects.

**Alternatives.** The authors could mean that J7 is the strongest single connecting bond. That does not make the J3–J7 simplex dominant, since J3 is the weakest of the four.

**Standard practice.** Quote bond correlations for both pairings.

**Strongest reading.** J10 carries the strongest correlation; of the two pairings, the one across J2 and J9 is somewhat stronger, and neither is sharply selected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Table I
- **Would settle it:** Tabulated DMRG ⟨S·S⟩ for all bonds and the sum for each pairing.
- **Summary:** The connecting correlations are larger across J2 and J9 than across J3 and J7.

### E-03: Correlation length

**Check.** Fig. 5c: exponential fit with ξ = 8.1 on N = 240 over about three decades. Not independently recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit matches the plotted points.

### E-04: Spin gap

**Claim (verbatim).** "The finite-size scaling of the spin gap [Fig. 5(d)] yields ∆ ≈ 0.043 J10 ≈ 3.8 K."

**Internal evidence.** Fig. 5d points (6.05, 5.42, 5.12, 4.95, 4.85 % of J10) extrapolate linearly to 4.2–4.3 %; the figure label says 4.2 % (3.7 K) and the text 0.043 (3.8 K). No uncertainty is given.

**Literature.** None cited.

**Alternatives.** Extrapolation form and truncation error could move the value by a few tenths of a kelvin (a quadratic fit gives 4.34 %).

**Standard practice.** Uncertainty from fit form and bond dimension (P-2).

**Strongest reading.** The chain model has a gap of about 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Extrapolation reproduces; 0.042 and 0.043 should be reconciled.

### E-05: Calculated Cmag/T

**Claim (verbatim).** "The calculated Cmag /T reproduces the broad maximum around 20 K and, in addition, displays a sharp peak at about 2.5 K [Fig. 3(c)]"

**Internal evidence.** Fig. 3c shows calculated Cmag/T = 1.30 at 20–25 K, 0.64 at 50 K, 0.11 at 103 K and a 3.7 J mol⁻¹ K⁻² peak at 2.5 K. Exact and finite-temperature Lanczos results for the Table I chain (12–24 sites) give 0.25–0.31 (22 K), 0.25–0.27 (30 K), 0.13 (50 K) and 0.025 (100 K) per formula unit: the plot is 4.4–5 times larger from 30 to 100 K, where sizes agree, and at least 4 times larger at 22 K. The high-temperature limit C = (3/16)RΣJ²/T² = 2.4 J mol⁻¹ K⁻¹ at 103 K (0.023 J mol⁻¹ K⁻²) agrees with the Lanczos value, not with the plot. The plotted curve integrates to about 80 J mol⁻¹ K⁻¹ or more, against a bound of 17.3.

**Literature.** Entropy bound [C-001].

**Alternatives.** A different normalisation (more spins per mole) would explain it; none is stated, and the measured curve it is compared with is per formula unit.

**Standard practice.** Check calculated curves against sum rules and limits (P-9).

**Strongest reading.** The model has structure in C(T), but the plotted amplitude is wrong and the agreement near 20 K compares two incorrect curves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3c; C-001
- **Would settle it:** The numerical C(T) data with their normalisation, and the integrated entropy.
- **Summary:** Plotted curve is several times what the stated Hamiltonian allows.

### E-06: Upturn matches the calculated peak flank

**Claim (verbatim).** "whose high-temperature flank is consistent with the upturn in the experimental data."

**Internal evidence.** Measured Cmag/T falls to a minimum at 4.5 K and rises only below it; the plotted calculation rises from about 10 K downward and is 3 times the data at 6 K. Its amplitude is in question (E-05).

**Literature.** None.

**Alternatives.** Any low-temperature contribution would give a rise (B-05).

**Standard practice.** A quantitative comparison after correcting the normalisation.

**Strongest reading.** Both curves increase below some temperature. The text adds that the anomaly appears weaker in experiment (p. 5), and no headline rests on this comparison, hence Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 3c
- **Would settle it:** Corrected calculation against Cp below 2 K.
- **Summary:** Onset temperature and size do not match as plotted.

### E-07: Remnant of symmetry breaking

**Check.** The equal-coupling DMRG result is asserted without a figure, and the evolution of the 2.5 K peak from equal to Table I couplings is not shown. The absence of a finite-temperature transition in a chain is standard.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** C(T) for couplings interpolated between equal and Table I values.
- **Summary:** Interpretation not tested.

### E-08: Susceptibility agreement

**Claim (verbatim).** "The calculated susceptibility agrees qualitatively with the experiment at high temperatures (Fig. 3(a))."

**Internal evidence.** Plotted calculated χ is 1.29, 0.87, 0.39 (10⁻² emu per formula unit) at 30, 100, 295 K; data are 1.51, 0.80, 0.33. Reviewer's results for Table I give about 1.07, 0.73, 0.33, and 3 × 0.375/(295 + 42) = 0.33. The plotted curve is about 1.19 times too high. The corrected curve meets the data at 295 K and falls below them on cooling, still qualitatively similar.

**Literature.** Curie–Weiss law.

**Alternatives.** Normalisation or g error in the plotted curves.

**Standard practice.** Verify the high-temperature limit (P-9).

**Strongest reading.** As written: the word is "qualitatively". The plot itself needs correction, and its 4 T curve is compared with data at 0.1 and 1 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Table I
- **Would settle it:** Replotted χ at 0.1 and 1 T with stated normalisation.
- **Summary:** Qualitative agreement holds, although the plotted calculation is about 1.19 times too high.

### E-09: Model plateaus

**Check.** Lanczos ground states of the Table I chain (12, 18, 24 sites) give wide 1/3 and 2/3 steps and only a narrow or size-dependent 1/2 step, as claimed for existence. Their field ranges differ from those plotted (E-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Existence of both plateaus reproduced.

### E-10: Measured M(H) follows the calculated sequence

**Claim (verbatim).** "The measured M (H) qualitatively follows this sequence, with the region of reduced slope at M ≈ Ms /3 and the steep rise toward 2/3 Ms near 50 T."

**Internal evidence.** The match rests on the field positions in Fig. 4a: calculated 1/3 at about 34–46 T and 2/3 at 55–81 T, against data with a flattening near 32 T and a steep rise at 50 T. The reviewer's DMRG of the Table I chain (48 sites, g = 2) puts the 1/3 plateau at about 51–71 T and 2/3 at about 81–124 T; periodic 12–24 site diagonalization agrees on the upper edges. The plotted points match these after compressing the field axis by about 1.5. So at 32 T the model has M/Ms ≈ 0.25, at 50 T it is only reaching 1/3 while the data pass 0.45 at their steepest, and at 62 T it sits near 1/3 while the data reach 0.65.

**Literature.** [22] describes plateaus at 0, 1/3, 1/2, 2/3 for equal J1 = J2, a different model [C-002].

**Alternatives.** A g factor cannot close the gap: it would need g ≈ 3, and Ti3+ has g < 2. A lower U raises the couplings. Adding J1 and J6 barely changes the saturation field (134 T). An error in Table I, not in the field axis, is possible; either way text and figure are inconsistent.

**Standard practice.** Check the saturation field against the one-magnon value (P-9).

**Strongest reading.** The data have a slope minimum near Ms/3 and a maximum of dM/dH at 50 T. With the stated couplings the model does not place its features there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 4a
- **Would settle it:** The code's field-to-coupling conversion, and a replot of Fig. 4a.
- **Summary:** Stated couplings put the plateaus about 1.5 times higher in field than plotted.

### E-11: Saturation near 90 T

**Claim (verbatim).** "The theory predicts saturation at ∼ 90 T."

**Internal evidence.** For H = ΣJ S·S the fully polarised state is unstable to one spin flip at gµB Hs = −(lowest one-magnon energy). The Table I chain gives Hs = 133 T for g = 2. A two-site variational bound needs no model assembly: Ti4 has ΣJ = 248.5 K and Ti5 161.8 K, joined by J9 = 81.1 K; the lower eigenvalue of [[−124.25, 40.55],[40.55, −80.9]] K is −148.6 K, so Hs ≥ 148.6/1.343 = 110.6 T. The paper's own classical curve agrees: it was run with S = 1/2, g = 2 and plotted against H/√3 (Supp. Sec. 5 C), and nears saturation at about 75 T on that axis, about 130 T unscaled. The classical and one-magnon saturation fields coincide for this Hamiltonian.

**Literature.** Textbook one-magnon result.

**Alternatives.** g > 2.4 would be needed to reach 90 T even at the bound.

**Standard practice.** P-9.

**Strongest reading.** Saturation for these couplings lies above 110 T, near 133 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 4a
- **Would settle it:** Recomputed Fig. 4a with the conversion stated.
- **Summary:** Predicted value is below a rigorous lower bound from Table I.

### E-12: Plateaus as quantum effects

**Check.** The cMC curve at 1 K is featureless, and the quantum model has plateaus independent of the field-axis problem. Classical thermal plateaus at higher temperature are not examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Contrast between cMC and quantum ground state holds.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-09, E-10
- Registry changes made in this phase: none
