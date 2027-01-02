# Group B: K and Q valley signals

### B-01: K and Q signals

**Claim (verbatim).** "It reveals features above the valence band at K and Q, which we interpret as photoemission signatures of KK and KQ exciton populations" (p. 3; Fig. 1(d),(e))

**Internal evidence.** Intensity near 1.6 eV is clear at K in Fig. 1(d). At Q it is weak in (d) and clearer in the momentum-time map (e) at 300 K, with a time dependence that follows the pump (Fig. 1(f)).

**Literature.** The same assignment is established for WSe2 [C-007], and exciton photoemission at the exciton energy above the valence band follows from theory [C-008].

**Alternatives.** Hot free carriers would sit at the quasiparticle gap, well above 1.6 eV. Tails of the K feature into the Q window would not have their own delayed rise (Fig. 6(a)).

**Standard practice.** Momentum profiles through both valleys would help; optional.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-007; C-008
- **Summary:** Momentum-separated signals at the exciton energy with distinct dynamics.

### B-02: Q suppression

**Claim (verbatim).** "At 300 K, the Q-valley signal has a peak intensity of approximately 45% of that at K, decreasing to 20% at 150 K and further to 15% at 90 K" (p. 3; Fig. 1(f))

**Internal evidence.** Ratios read from Fig. 1(f) agree with the text within about 0.06. No uncertainties are quoted and only one fluence is shown. The 90 K Q trace is small but above its pre-pulse level.

**Literature.** Not applicable.

**Alternatives.** The suppression is a property of the data under a fixed 1.6 eV pump; what causes it is judged in B-04.

**Standard practice.** Repeats or error bars on the ratios (P-9) are missing; the change from 45 % to 15 % is large compared with the point scatter.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(f)
- **Summary:** The threefold drop is plainly visible.

### B-03: delayed onset

**Claim (verbatim).** "At 300 K, we observe a delayed onset of the Q-valley exciton signal relative to the resonantly excited K-valley exciton signal" (p. 3; Fig. 6(a); p. 9)

**Internal evidence.** Fitted onset shifts are 10-15 fs with 5-10 fs uncertainties (12 ± 5 fs at 225 µJ/cm²) against a 70 fs response. The later Q maximum in Fig. 6(a) is visible, but a slower decay alone moves a convolved maximum later, so the 83 fs figure is not an independent delay.

**Literature.** Delayed Q population is reported for WSe2 [C-007].

**Alternatives.** Different decay shapes convolved with the same response; chirp across the detector is not discussed.

**Standard practice.** A rate-equation fit linking K loss to Q gain would give a transfer time (P-12).

**Strongest reading.** Q rises and peaks later than K; the onset shift itself is at about 1-2.5 standard errors. The paper says this is at the limit of its resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 6(a)
- **Would settle it:** A coupled rate-equation fit of K and Q with a measured cross-correlation.
- **Summary:** Onset shift is marginal and below the time response.

### B-04: thermally activated transfer

**Claim (verbatim).** "This temporal evolution, together with the pronounced suppression of the Q-valley exciton signal upon cooling, supports ultrafast, thermally activated exciton population transfer between the K- and Q-valleys" (p. 3; abstract)

**Internal evidence.** Q appears after K and weakens on cooling (Fig. 1(f)). Using only the three ratios, an Arrhenius form gives an apparent energy of 21 meV between 300 and 150 K, 6 meV between 150 and 90 K, and 12 meV from 300 to 90 K (E = ln(r1/r2)/(1/kT2 − 1/kT1)); not one activation energy, and well below 50 meV. A thermal KQ/KK ratio g·exp(−50 meV/kT), with g about 3-10 for valley count and mass (an assumption of this review), is 0.005-0.016 at 90 K, against 0.15 observed. The intensity ratio is not a population ratio and the system is not equilibrated, so this does not refute transfer; it shows that the data do not by themselves demonstrate activation.

**Literature.** Helmrich et al. [C-009], cited here, find phonon-emission (downhill) scattering from K in MoSe2 bilayers, not thermally activated transfer in monolayers.

**Alternatives.** Pump detuning changes with temperature (A-04): a photon 47 meV below the cold K exciton leaves less energy to reach a state 50 meV higher, so this could by itself suppress Q on cooling. A lower absorbed density alone would cancel in the Q/K ratio; the excess energy does not. Absolute K signal levels at the three temperatures are not given.

**Standard practice.** The excess energy above the exciton should be held fixed across temperature (P-10), and absolute intensities compared (P-4).

**Strongest reading.** Q-valley population appears after K-valley excitation and is much weaker at low temperature under a fixed 1.6 eV pump. Phonon-assisted activation is a plausible contributor, not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f); p. 8; C-001; C-009
- **Would settle it:** Temperature series with the pump tuned to the same detuning from the measured exciton at each temperature.
- **Summary:** Temperature and pump detuning change together.

### B-05: Q decay

**Check.** Fig. 6(b) values lie between about 560 and 615 fs with error bars that overlap, so no fluence dependence is resolved and the mean matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b)
- **Summary:** Constant within errors.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
