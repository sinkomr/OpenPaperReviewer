# Group C: rf wire spectroscopy and E_M

### C-01: rf technique

**Claim (verbatim).** "we have developed an rf measurement technique that resolves low-energy wire-end states and directly measures their energy splitting with µeV precision." (Abstract)

**Assessment (evidence, literature, alternatives, standard practice).** Fig. 4 shows resonances splitting and sign-alternating difference signals where E_M is large (up to ~10 µeV) and E_M values of 1–2 µeV with error bars of about ±1.5–2 µeV where it is small. 'µeV precision' holds as an order of magnitude. The energy scale rests on a lever arm of 0.45 meV/mV from electrostatic simulation, with no uncertainty (P-2). Ref. [61] [C-003] states single-µeV resolution for a related method. Checklist: P-2, P-14.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5
- **Summary:** Parity-dependent resonance shifts are resolved at the level of one to a few µeV.

### C-02: Resolution

**Claim (verbatim).** "the resolution of ∼ 1 µeV significantly exceeds that of conductance measurements which can resolve EM of about the half-width-half-max of a temperature broadened conductance peak EM ∼ 1.76kB T ≈ 7.6 µeV for T = 50 mK." (Sec. 3, p. 6)

**Assessment (evidence, literature, alternatives, standard practice).** 1.76 × k_B × 50 mK = 1.76 × 4.31 µeV = 7.58 µeV, which agrees. The 1 µeV figure is what the authors 'expect' from lever arm and DAC step; no DAC step, null test or injected offset is shown. Error bars in Fig. 4(g) are about ±1.5–2 µeV. The method is still finer than the 7.6 µeV transport estimate. Checklist: P-2, P-14.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g)
- **Would settle it:** A measured noise floor of the shift estimator, for example on two identical injector states.
- **Summary:** The 1 µeV resolution is an expectation; plotted error bars are about ±2 µeV.

### C-03: E_M in region of interest

**Check.** Colour-bar inversion of Fig. 5(d) inside the contour gives a median of about 1.7 µeV and a 10th–90th percentile of 1.3–2.4 µeV, which is of the order of 1 µeV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Inside the contour the map reads mostly 1.3–2.4 µeV.

### C-04: E_M below 1 µeV

**Claim (verbatim).** "This technique reveals extended parameter regimes consistent with EM < 1 µeV, i.e. smaller than our experimental resolution." (Sec. 1, p. 1; Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** Plotted values sit mostly above 1 µeV: medians about 1.2 µeV (QD2) and 1.7 µeV (QD1) in the grey region of Fig. 4(g), and about 1.7 µeV in Fig. 5(d). With error bars of ±1.5–2 µeV they are compatible with zero, so 'consistent with < 1 µeV' is not excluded, but 'below our resolution' is better stated as E_M at or below the estimator floor, ≲ 2–3 µeV. A magnitude-of-shift estimator is biased upward near zero, which the paper does not discuss. Checklist: P-2, P-14.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g), Fig. 5(d)
- **Would settle it:** An upper limit with confidence level from the estimator's measured noise distribution.
- **Summary:** The data bound E_M at about 2–3 µeV; they do not show it is below 1 µeV.

### C-05: Majorana oscillations

**Claim (verbatim).** "The high resolution, combined with the ability to resolve left-right correlations of wire-end states even at finite energies, enables the observation of small-amplitude Majorana oscillations [86, 87]." (Sec. 3, p. 6)

**Assessment (evidence, literature, alternatives, standard practice).** Fig. 4(g) shows E_M rising and falling with V_wp. No dependence on field or length is analysed against an oscillation model, and disordered or trivial states also move in energy with gate voltage. As a statement of capability it is plausible; as an observation it is not shown. Checklist: P-4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g)
- **Would settle it:** E_M against B and V_wp compared with the predicted oscillation pattern.
- **Summary:** E_M varies with gate voltage, but no test identifies it as Majorana oscillation.

### C-06: Correlated regions

**Check.** The threshold selects signal presence, and Fig. 5(d) supplies the low energy. This supports near-zero (not exactly zero) states coupled to both end dots. It does not distinguish Majorana from trivial states, which the passage does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Signal on both ends in at least 7 of 10 cutter settings, with small E_M, supports low-energy states seen from both ends.

### C-07: Threshold robustness

**Claim (verbatim).** "While the exact boundary of the identified region is in general sensitive to the details of the thresholds used in the above analysis, the qualitative features are robust to variations of those parameters." (Sec. 3, p. 7)

**Assessment (evidence, literature, alternatives, standard practice).** Only S/σ > 2.5 and 7/10 are shown. Checklist: P-5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** The map of Fig. 5(c) at two or three other thresholds.
- **Summary:** No threshold variation is shown.

### C-08: Scalable tuning

**Claim (verbatim).** "We have also developed a scalable tuning protocol based on dispersive quantum-dot readout, enabling parallel characterization of multiple NWs." (Sec. 5, p. 9)

**Assessment (evidence, literature, alternatives, standard practice).** All rf data are from the top wire of one tetron. Locality makes parallel use plausible; it is a design property, not a demonstrated one. Established: an rf tuning protocol that works on one wire. Checklist: P-7, P-11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, one nanowire
- **Would settle it:** The protocol run on two or more wires at once.
- **Summary:** The protocol is demonstrated on one nanowire; parallel operation is not shown.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
