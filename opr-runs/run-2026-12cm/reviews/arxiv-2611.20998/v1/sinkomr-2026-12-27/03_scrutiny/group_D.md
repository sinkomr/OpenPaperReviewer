# Phase 3: Group D, Temperature dependence and gaps

### D-01: Insulating behaviour to high temperature

**Check.** Figs. 3a,b, S7 and S9 show peaks that decrease with temperature and remain clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks fall with temperature but remain visible to 100-170 K.

### D-02: Hopping at low temperature

**Check.** The flattening below about 30 K is shown, and earlier work describes hopping regimes in gapped bilayer graphene [C-007], [C-008]. No hopping law is fitted, so the statement is only one of consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Saturating resistance at low T is the familiar disorder-limited behaviour of gapped bilayer graphene.

### D-03: Activated gaps and their values

**Claim (verbatim).** "Temperature-dependent transport reveals activated gaps" (Abstract)

**Internal evidence.** Fig. S10 gives 47.6, 52.0 and 56.4 meV for fit windows starting at 75, 80 and 85 K: a steady rise, so no window-independent slope is reached. For Δ = 50 meV, exp(Δ/2k_BT) changes only fivefold between 75 and 130 K. At nearly the same gate point Fig. 3c gives 50 ± 4 meV and Fig. S9c 65 ± 5 meV. The error bars of Fig. 3c,d (±1-6 meV) are fit errors and omit the window. The paper states the window sensitivity itself.

**Literature.** Activation energies in gapped bilayer graphene depend on disorder and on the temperature range [C-008].

**Alternatives.** Crossover from hopping to activation gives a slope that rises with temperature.

**Standard practice.** A window-independent range, or a fit including hopping (P-12).

**Strongest reading.** The abstract claims activation only, and that holds: the peaks are thermally activated at high T with a scale of order 30-65 meV. The paper itself states that the values are window-sensitive (p. 4; SI I.B; Fig. S10). The values and V_SL trends are judged in D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c,d, S9, S10
- **Summary:** Activated behaviour with a scale of tens of meV is shown; the individual values carry a fit-window systematic that the paper states.

### D-04: V_SL dependence of the gaps

**Claim (verbatim).** "For IS1, ∆ initially increases with VSL , saturating for higher values. By contrast, IS2, which emerges around VSL = −3.6 V, shows only a weak dependence of ∆ on VSL ." (Results, p. 4)

**Internal evidence.** Fig. 3c,d shows the trend. IS2 is tracked from |V_SL| = 1.4 V in Fig. S5b, and Fig. S7b (-3 V) shows two maxima although SI p. 13 calls it a single peak; -3.6 V is where the fits start, not where the state emerges. Values carry D-03.

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** Within one fixed fitting procedure, the IS1 value rises then levels and the IS2 value is flat from -3.6 to -4.6 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c,d, S5b, S7b
- **Would settle it:** Window-independent gaps over the full V_SL range.
- **Summary:** The plotted trend is as described, but IS2 is present well below 3.6 V and the trend carries the window systematic.

### D-05: Larger gaps attributed to the graphite gate

**Claim (verbatim).** "This difference may arise from a pristine gap resulting from reduced charge disorder when using a graphite gate instead of a metal gate, as previously reported [35]." (SI p. 13)

**Internal evidence.** Fig. S9 and Fig. 3c are the same device with the same gates; only the swept voltage differs. The work cited compares separate devices built with different gate materials [C-006], which does not transfer.

**Literature.** —

**Alternatives.** Different fit windows, temperature ranges or cool-downs.

**Standard practice.** —

**Strongest reading.** The two analyses disagree by about 30% for an unexplained reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9, Fig. 3c; C-006
- **Would settle it:** Refit both data sets with one window.
- **Summary:** Both gates are present and biased at every point of either sweep, so sweeping one does not change the disorder.

### D-06: Gaps consistent with theory

**Claim (verbatim).** "the magnitudes of ∆ for both the peaks IS1 and IS2 are in order-of-magnitude agreement with our theoretical calculations (see Fig. 1c-d)" (Results, p. 4; Abstract)

**Internal evidence.** SI p. 33: "we use α = 0.55, which yields a gap consistent with experimental estimates". The interlayer term scales as (1-2α): α = 0.51 gives a fifth of the value at 0.55, so the neutrality gap is set by the choice. The amplitudes also carry the factor of two of B-01. The miniband gap that IS2 would correspond to is about 8-10 meV in Fig. 1c,d, against about 40 meV measured: within an order of magnitude, but not a sharp test. The abstract says "consistent with theory".

**Literature.** —

**Alternatives.** —

**Standard practice.** A prediction with no parameter tuned to the quantity compared.

**Strongest reading.** The paper claims order-of-magnitude, qualitative agreement and says the values are sensitive to the fit and to α (SI I.C, II.C). With α chosen to match, the model gives gaps of the measured order; this is not an independent confirmation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI p. 33, Fig. 1c,d; C-004
- **Would settle it:** Gaps from independently determined parameters, compared state by state.
- **Summary:** Model and measured gaps agree only in order of magnitude, with α chosen to match the experiment; this is a consistency of scale, not an independent test.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
