# Group D: Method comparison

### D-01: Underestimate at high frequency

**Check.** Read from the vector curves of Fig. 4a: type 2 / type 1 = 0.80 at 4.36 and 0.85 at 4.30 GHz; type 3 / type 1 = 0.79 and 0.81. Type 2 crosses above type 1 near 4.272 GHz, which the next sentences of the paper cover. 'Slightly' is a relative shortfall of about 20%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 4a; the shortfall is about 20% in relative terms.

### D-02: Effective-mode method near the critical point

**Check.** Type 2 reaches 50% at 4.2608 and 4.2464 GHz while type 1 peaks near 4.2525. Between those two frequencies Fig. 4a plots no type-2 value. The curve ends at 50%, the point where the splitting equals twice the coupling in Eq. (6) and beyond which the inversion has no real solution on the same branch. The text says only that the method crosses 50% early and leaves it late, not that it returns no number.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Eq. (6)
- **Would settle it:** State the interval where the method returns no value.
- **Summary:** It overestimates on approach, and no value is plotted between 4.2464 and 4.2608 GHz.

### D-03: Unperturbed mode stays below 50%

**Check.** The type-3 curve peaks at 37.3%. My model reproduces about 37%: with Q resonant with the lower mode the upper mode is pushed up by about 1 MHz, so the splitting exceeds 2 gC-bus. The C-bus pair alone would give 50% at resonance, so the 'unperturbed' frequencies still carry a shift due to Q.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True of the plotted method; the cause is a residual Q-induced shift of the upper mode.

### D-04: Effective-mode method as an upper estimate

**Claim (verbatim).** "The effective-mode method provides a good upper estimate of D and is fairly accurate at low D." (Sec. IV, p.6)

**Internal evidence.** Fig. 4a, vector data. Type 2 lies below type 1 for all fU above about 4.272 GHz, that is for every D(full) below about 18% on the high-frequency side: 17.35 vs 17.48% at 4.2725, 5.3 vs 6.3% at 4.30, 1.39 vs 1.73% at 4.36 (20% low). It lies above type 1 between 4.261 and 4.272 GHz and on the low-frequency side (3.7 vs 3.0% at 4.241; 27.4 vs 17.9% at 4.245, 53% high). Between 4.2464 and 4.2608 no value is plotted. The paper's Sec. III says types 2 and 3 'slightly underestimate D in the high-frequency region', which this conclusion does not carry over.

**Literature.** At large detuning a two-mode (g/Delta)^2 with the direct Q-C coupling omitted gives a ratio 1/(1 + (gQ-C/gC-bus)^2) = 1/1.287 = 0.78 [C-003], matching the plotted 0.80.

**Alternatives.** Plot reading cannot explain it: the values come from the curve coordinates in the PDF, and my independent model shows the same ordering.

**Standard practice.** P-9, P-14, P-20: a conservative bound must hold over the stated range.

**Strongest reply for the authors.** Sec. IV recaps Sec. III, which says the second and third methods 'slightly underestimate D in the high-frequency region' and offers the upper estimate only 'near the critical point' (p.5); 'fairly accurate at low D' is a separate, weaker statement about low D; and in the gap the method can be read as saying D is at least 50%, which is still conservative. Answer: the Sec. III wording is a real restriction, but the conclusion drops it and calls the method a good upper estimate of D, so the limitation is ignored where the recommendation is made. A per-state definition of D does not rescue it: at 4.40 GHz the more dressed computational state carries 0.95% against about 0.83% from the two-mode formula with gC-bus. A reader who treats this as a wording slip could rate it Minor, hence Confidence Medium.

**Strongest reading.** The effective-mode value exceeds the full-model value near the critical region (where it exists) and on the low-frequency branch; on the high-frequency branch at D below about 18% it is a lower estimate, within about 20%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Sec. III, p.5
- **Would settle it:** A table of type 1-3 values with the sign of the difference, restating the bound with its range.
- **Summary:** Its own curves put the method below the full model for all D under about 18% on the high-frequency side.

### D-05: Range of validity of the unperturbed method

**Claim (verbatim).** "The unperturbed-mode method is reliable only at low D, because it underestimates non-computational-state dressing near the critical value." (Sec. IV, p.6)

**Internal evidence.** Type 3 / type 1 on the high-frequency branch: 0.74 at 4.2525, 0.86 at 4.261, 0.83 at 4.28, 0.79 at 4.36 GHz. The relative shortfall is 14-26% everywhere on that branch; on the low-frequency branch it shrinks to zero at 4.240. So the absolute error is small at low D but the relative error is not smaller there. The cause at low D is that the method omits gQ-C (factor 1.29), not anything special to the critical region.

**Literature.** Same (g/Delta)^2 limit [C-003].

**Alternatives.** If 'reliable' is meant in absolute percentage points, the statement holds.

**Standard practice.** P-19: the two estimates should include the same couplings before they are compared.

**Strongest reply for the authors.** 'Reliable' is meant in points of D: the error is about 0.4 points below D = 2% and about 13 points at the critical frequency, and Sec. III (p.5) already says the second and third methods 'slightly underestimate D in the high-frequency region'. Accepted: the limitation is stated by the paper, so the finding is a caveat (relative error does not shrink at low D) and the recommendation survives.

**Strongest reading.** The method is within about 0.4 points of the full model at D below 2%, and about 20% low in relative terms across the high-frequency branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Eqs. (5), (6); C-003
- **Would settle it:** Add gQ-C to the reduced models, or state that they estimate only the bus-coupler share.
- **Summary:** Error is small in points at low D, but the method is about 20% low at low D too, because it omits the Q-C coupling.

### D-06: Full method said not to extend to several couplers

**Claim (verbatim).** "The reverse projection used in the first method no longer works straightforwardly when several couplers are involved. This is a clear advantage of the second and third methods" (Sec. III, p.5; Sec. IV, p.6)

**Internal evidence.** No argument or example is given. With N couplers the same quantity is the sum, over the computational eigenstates, of their weight on coupler basis states (the paper's own Eq. (1)), or equivalently the sum over all non-computational eigenstates of their weight on Q and bus. Exact diagonalisation of the larger matrix gives it directly; the paper's formula for types 2 and 3 has the same form.

**Literature.** Multi-mode participation is routinely computed from the eigenvectors [C-002, C-003].

**Alternatives.** One could mean that assigning eigenstates to couplers is ambiguous at strong hybridisation; summing over the computational states avoids the assignment except for identifying those states.

**Standard practice.** P-9: a stated advantage needs a demonstration.

**Strongest reply for the authors.** The wording is hedged ('straightforwardly'): the reverse projection as defined starts from the one non-computational eigenstate, and with N couplers there are N such states to identify. Answer: the same quantity is obtained from the computational eigenstates' weight on coupler basis states, the form the paper itself writes for types 2 and 3, so no coupler eigenstate needs identifying.

**Strongest reading.** Types 2 and 3 are smaller matrices; that is a convenience, not an ability the full method lacks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1); Sec. III, p.5
- **Would settle it:** Show a multi-coupler case where the projection fails.
- **Summary:** The reverse projection generalises directly by summing over eigenstates; no obstacle is shown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
