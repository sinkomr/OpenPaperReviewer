# Group B: Transport measurements

### B-01: Coulomb blockade, no critical current

**Claim (verbatim).** "Current-voltage characteristics do not reveal any critical current and instead display the presence of threshold voltage and finite activation energy, consistent with the Coulomb blockade." (Abstract)

**Internal evidence.** Fig. 2 (right) shows current flat at zero to about ±60 µV on the plotted scale, then switching; Fig. 3(a) shows the flat region closing with temperature. Every fitting choice tried in this review gives a positive activation energy at 10–60 µV.

**Literature.** Coulomb blockade in long arrays of this kind is reported in [C-001] and [C-002].

**Alternatives.** A broken or resistive junction would not give a threshold and strong temperature dependence of this form. Filtering or amplifier offset are not discussed, but the symmetric blockade argues against an offset.

**Standard practice.** A leakage or noise floor would be good to show (P-3); not needed for this claim.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** The blockade and its thermal lifting are visible in the data.

### B-02: Current oscillations

**Check.** Read period in Fig. 2 (middle) is 0.38–0.4 mV against 2Δ/e = 0.40 mV. Haviland et al. describe quasiparticle branches separated by 2Δ0/e in arrays [C-001]; [23–25] were not opened and nothing rests on them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Period matches twice the gap voltage.

### B-03: Threshold range

**Claim (verbatim).** "we find a clear evidence of the Coulomb blockade of the current across the array, with the threshold voltage in the range of ∼ 60 − 90 µV" (p. 2)

**Internal evidence.** The right panel of Fig. 2 marks a switching region from about 57 to 91 µV; the negative side switches near −80 µV.

**Literature.** Switching-voltage spread in such arrays is reported in [C-002].

**Alternatives.** Electrical noise can reduce a switching voltage, so 60–90 µV is a lower-side estimate of an ideal zero-temperature threshold.

**Standard practice.** A histogram of switching voltages over repeated sweeps would quantify the range (P-7); optional for a range.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Visible directly in the I–V curve.

### B-04: Arrhenius law

**Claim (verbatim).** "We find that the temperature dependence is well described by the Arrhenius law, I(V) ∝ exp[−E(V)/kBT]" (p. 2)

**Internal evidence.** Fits are to I on a linear scale, so the few points near 100–143 mK dominate. Refitting the plotted points (extracted from the vector figures; linear fits reproduce Fig. 3(c) to 0.1 µeV) as ln I against 1/T gives, for I > 1 pA, 46, 33, 33, 31, 21, 13, 17 µeV at 10–70 µV, against 41, 30, 26, 24, 19, 12, 8. With a 0.2 pA cut: 50, 41, 43, 36, 36, 25, 17 µeV. At 10 µV the ln I line is good (R² = 0.98). At 60 and 70 µV the points scatter by large factors and are non-monotonic; these biases lie in the switching region. Verification re-extracted the points from a rendered image and reproduced the linear and 1 pA fits; the 0.2 pA values at 40–60 µV depend on how near-zero markers are read (37, 32, 19 µeV). Linear-scale least squares suits additive noise; weightings that mix a noise floor with a 10–15 % fractional error give 43–49, 34–41, 29–35, 25–30, 21–28, 14–18, 9–10 µeV. Data at 166.6 and 194 mK are shown in insets but not fitted, without a reason.

**Literature.** Haviland et al. discuss activation measurements of arrays [C-001]; no benchmark for the fitting choice was verified.

**Alternatives.** A temperature-dependent prefactor, a second activated channel, electron overheating or switching noise would each bend ln I against 1/T.

**Standard practice.** ln I against 1/T with a stated window, weights and error bars (P-10). Needed, since the values change with the choice.

**Strongest reading.** The current is strongly thermally activated, roughly exponential in 1/T at 10–40 µV over about 75–143 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. S1
- **Would settle it:** Publish I(T) tables and fit ln I with a stated window and uncertainties.
- **Summary:** Activation is evident, but one Arrhenius law with one energy is not established at all biases.

### B-05: Activation energy falls with bias

**Check.** E falls with V in all three fitting variants (B-04), apart from small reversals in the noisiest points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Fig. S1
- **Summary:** The trend survives refitting.

### B-06: Activation energy value

**Claim (verbatim).** "The corresponding activation energy is E0/kB ≈ 0.48 K (E0 ≈ 42 µeV)." (p. 2, V ≈ 10 µV)

**Internal evidence.** The linear-scale fit reproduces 41.0 µeV (bootstrap 16–84 %: 39–49 µeV). ln I fits give 45.6 ± 3.9 µeV (I > 1 pA) and 50.4 ± 3.2 µeV (I > 0.2 pA). Noise-weighted refits made in verification give 43–49 µeV; a cut at 2 pA gives 30 µeV. No uncertainty is quoted. A fit report hidden in the text layer of the PDF's page 7, matching the 20 µV panel, gives ±14 % on its exponent.

**Literature.** None needed.

**Alternatives.** Noise floor and current offset affect the low-temperature points.

**Standard practice.** An uncertainty and fit window (P-2).

**Strongest reading.** E at 10 µV is most plausibly between about 40 and 50 µeV; the fit to this bias is shown in Fig. 3(b), and the paper's order-of-magnitude comparisons (p. 4, p. 6) survive that range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. S1(a)
- **Would settle it:** Fit with uncertainties on ln I and a measured current offset.
- **Summary:** Right order, but method-dependent at about the 25 % level; needs an uncertainty.

### B-07: Extrapolated threshold

**Claim (verbatim).** "we refine its experimentally found value by extrapolating E(V) to E → 0 leading to Vth ≈ 87 µV." (p. 2)

**Internal evidence.** A straight line through the Fig. 3(c) values reaches zero at 86 µV. The same line through the ln I refits gives 96 µV (I > 1 pA) or 102–111 µV (I > 0.2 pA, depending on how near-zero markers are read); noise-weighted refits give 86–94 µV, a fit with a free offset 71 µV, and fits above 75 mK only 78 µV. The paper's own theory curves are convex, not straight; fitting the charge-e form of Eq. (15) to the Fig. 3(c) values gives 102 µV.

**Literature.** None.

**Alternatives.** The linear form is an assumption, not a consequence of either soliton model.

**Standard practice.** Quote a range over extrapolation forms and fits (P-4).

**Strongest reading.** The paper gives 60–90 µV from switching (p. 2) and 90–110 µV as admissible fit values (p. 5), but its comparison and conclusion use 87 µV without uncertainty. The threshold is of order 0.1 mV, about 70–110 µV, consistent with the switching data of Fig. 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); Fig. 4; Fig. S1
- **Would settle it:** Switching statistics plus E(V) refits with a theory-consistent form.
- **Summary:** 87 µV depends on the fit scale and the assumed straight line.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04, B-05, B-06, B-07
- Registry changes made in this phase: none
