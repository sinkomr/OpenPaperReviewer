# Group B: Gap, pseudogap and order parameter

### B-01: Gap of 16 meV at 10 K

**Claim (verbatim).** "The magnitude of the superconducting gap is quantified by fitting the symmetrized EDC at kF … which yields a finite size of ~16 meV." (p. 3)

**Internal evidence.** Fig. 1g shows a clear two-peak structure at about ±16 meV; Fig. 2c gives 16.4 ± about 1.7 meV. With TC,onset = 60 K, 2Δ/kBTC = 32.8 meV / (0.08617 meV/K × 60 K) = 6.3; with 33 K it is 11.5. The fit's free parameters and their values are not given, and extended data Fig. 2 is not supplied.

**Literature.** Comparable values are reported for related films [C-002, C-011].

**Alternatives.** A gap of another origin would give similar peaks; see B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, 2c
- **Summary:** The peak separation is visible in the data; fit details are missing.

### B-02: Coherence peaks and back-bending

**Check.** Fig. 1h shows peaks whose position is closest to EF at kF and moves away on both sides, as expected for Bogoliubov-like dispersion; the spectra are noisy but the trend is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h
- **Summary:** Back-bending is visible in the symmetrized EDCs.

### B-03: Gap shrinks on warming

**Check.** Fig. 2c reads 16.4, 16, 15.4, 13.8, 12.8, 5, 0, 0 meV from 10 to 90 K. Error bars of adjacent points overlap, but the trend and the closed spectra at 70 and 90 K are clear. The 60 K value (bar 0-10 meV) is compatible with zero and no dip is resolved in that spectrum in Fig. 2d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d
- **Summary:** The reduction with temperature is clear; the 60 K point is unconstrained.

### B-04: No pseudogap

**Claim (verbatim).** "A superconducting state is observed without a pseudogap state" (Abstract)

**Internal evidence.** At one momentum, symmetrized EDCs at 70 and 90 K show a single peak at EF, so no peak-split gap is resolved there; this is real evidence against a large gap far above 60 K. Three things limit it. (1) The gap is 12.8 ± 3 meV at 50 K and 13.8 meV at 40 K, temperatures at or above the resistive zero (33-38 K) and above the diamagnetic onset (about 20 K) [C-003]; "no pseudogap" holds only if TC means the 60 K onset. (2) The 60 K point cannot locate the closing: Δ = 5 ± 5 meV. (3) Symmetrized-EDC splitting cannot see a gap smaller than the line width, and Fig. 3b, the paper's own spectral-weight measure, has already lost 16 % of its total 90-to-10 K change by 70 K, above the onset. This may be ordinary normal-state temperature dependence, but the paper does not discuss it. The paper does define the absence relative to the transport onset (p. 3), which answers (1) in its own terms, not (3).

**Literature.** For (La,Pr,Sm)3Ni2O7 on SrLaAlO4, a study by an overlapping group applied the spectral-weight method with a 150 K reference and reported suppression persisting above TC,onset, which it read as a pseudogap [C-002]. That is another film and substrate, so it does not contradict this result, but it shows the test that is needed here (P-17). References 28 and 29 concern spin-density-wave suppression in other films, not the gap above TC [C-005, C-006].

**Alternatives.** A preformed-pair or fluctuation gap between 33 and 60 K, or a filling-in gap whose peaks merge before the suppression ends, would give the same symmetrized EDCs. Nothing shown excludes either.

**Standard practice.** A spectral-weight analysis against a reference well above TC, a finer temperature step near the closing, TC verified on the measured film (P-19), and more than one momentum.

**Strongest reading.** At the measured diagonal kF, no resolved gap remains at 70 K and above, so no large pseudogap extends far above the 60 K onset on that band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 2c, 2d, 3b; C-002; C-003
- **Would settle it:** spectral-weight and EDC analysis from 30 to 150 K in 5 K steps on a film whose transport is measured after ARPES.
- **Summary:** No gap is resolved at 70 K, but the gap persists in the resistive state and small suppression is not excluded.

### B-05: Gap opens at TC and marks the order parameter

**Claim (verbatim).** "The observed superconducting gap opens at TC with prominent coherence peaks, illustrating the emergence of nonzero order parameter upon entering the superconducting state." (Abstract)

**Internal evidence.** The gap closes between 50 and 70 K, consistent with the 60 K onset. Coherence-like peaks are seen up to 50 K. The dashed "BCS-like" curve passes through five points with bars of ±2-3 meV and one point of ±5 meV; it does not fix the closing temperature better than about ±10 K. "TC" here can only be the onset: the film is still resistive there, and a resistive onset is a crossover, not the temperature of symmetry breaking. A pairing gap in ARPES measures the pair amplitude, not phase order.

**Literature.** In cuprates, ARPES gaps persisting into the resistive state are well documented, as the cited method paper's introduction states [C-001].

**Alternatives.** Pairing without long-range phase coherence between about 35 and 60 K gives the same data.

**Strongest reading.** A gap with coherence peaks develops on cooling somewhere between 50 and 70 K, close to the resistive onset, and is large at 10 K in the coherent state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1b, 2c; C-003
- **Would settle it:** gap or coherence weight against temperature, finely spaced, compared with superfluid density on the same film.
- **Summary:** The gap follows the onset, not a demonstrated phase transition.

### B-06: No competing order of any kind

**Claim (verbatim).** "our results establish a pure superconducting state without any possible competing order [28,29]." (p. 3)

**Internal evidence.** The only evidence is the absence of a resolved gap above 60 K at one momentum. No measurement sensitive to spin, charge or structural order is made.

**Literature.** References 28 and 29 are X-ray spectroscopy studies of other films; they report that static spin-density-wave order is suppressed as superconductivity emerges and describe it as competing with superconductivity [C-005, C-006]. Neither shows that this film is free of every competing order.

**Alternatives.** An order that does not gap this momentum (spin-density wave nested elsewhere, oxygen-order) would be invisible.

**Strongest reading.** No competing gap is resolved at the measured momentum above 60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: p. 3, Fig. 2; C-005; C-006
- **Would settle it:** resonant X-ray or muon measurements for spin and charge order on the NdAlO3 film.
- **Summary:** One-momentum ARPES cannot exclude every competing order.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
