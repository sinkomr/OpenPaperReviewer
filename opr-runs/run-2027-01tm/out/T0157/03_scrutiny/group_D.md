# Group D: Nernst and thermoelectric response

### D-01: Maximum of 0.98 µV/K near 40 K

**Check.** Fig. 5a's 40 K curve saturates at 0.93–0.98 µV/K, and σxxSyx from it (1.09×10⁶ S/m × 0.97 µV/K ≈ 1.06, less a small σyxSxx term) reproduces αyx ≈ 1.02 A K⁻¹m⁻¹ in Fig. 5b. Fig. 5d disagrees (D-03). No uncertainty or thermometry is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5a, Fig. 5b and Eq. 3 agree on this value.

### D-02: Sign reversal of SAyx near 100 K

**Claim (verbatim).** "Concurrently, the anomalous Nernst coefficient SAyx reverses its sign around the same temperature…" (Abstract)

**Internal evidence.** In Fig. 5a the low-field steps point one way at 10–80 K and the opposite way at 120 K and above, with the 100 K curve near zero. Fig. 5b and 5d show the same crossing in α. The reversal is visible in raw field sweeps and does not depend on any decomposition.

**Alternatives.** A contact or field-polarity error would not flip sign smoothly at one temperature. Competing positive and negative contributions can cross zero without any electronic transition; that bears on F-03, not on the observation.

**Standard practice.** Repetition on a second crystal is not reported (P-14).

**Strongest reading.** As written: the crossing is smooth, at about 100 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sign change is directly visible in the field sweeps.

### D-03: SAyx(T) plotted in Fig. 5d

**Claim (verbatim).** "Figure 5(d) displays the temperature dependence of both the anomalous Nernst thermopower, the ANC, and the Seebeck coefficient." (pp. 6–7)

**Internal evidence.** The black SAyx points in Fig. 5d are about 0.7 of the plateaus in Fig. 5a at every temperature: 10 K 0.31 vs 0.42; 20 K 0.61 vs 0.84; 40 K 0.69 vs 0.97; 60 K 0.58 vs 0.82; 140 K 0.37 vs 0.52; 160 K 0.43 vs 0.62 µV/K (ratios 0.68–0.74, reading ±0.03). The red αA points agree with Fig. 5b, and Eq. 3 closes with Fig. 5a, not with Fig. 5d (40 K: 0.69 µV/K would give α ≈ 0.75, against 1.02). Fig. 6 also plots values matching Fig. 5a.

**Alternatives.** Extrapolating the plateaus to zero field changes them by a few per cent, not 30 %.

**Strongest reading.** The shape and sign change in Fig. 5d are right; its SAyx scale is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b,d, Fig. 6, p. 6
- **Would settle it:** replotting Fig. 5d from the Fig. 5a data.
- **Summary:** Fig. 5d's anomalous Nernst values are about 30 % below the paper's other data.

### D-04: Definition of the ANC

**Check.** The inline formula has αAyx on both sides (αAyxSxx), which is dimensionally inconsistent. Eq. 3 above it correctly uses σyxSxx, and Fig. 5b,d agree with Eq. 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 6, Eq. 3
- **Would settle it:** writing σAyx in the inline formula.
- **Summary:** Typographical error that does not enter the plotted values.

### D-05: Sign reversal of αAyx

**Check.** Fig. 5b and the red points of Fig. 5d are negative at 10–80 K, about zero at 100 K and positive above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 5b,d.

### D-06: Size compared with other materials

**Check.** Co3Sn2S2 reaches about 3 µV/K (C-006), above 0.98. The other comparisons agree with the positions plotted in Fig. 6; their sources [13, 30, 58] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-006
- **Summary:** Consistent with Fig. 6 and the one source checked.

### D-07: Above the conventional-ferromagnet band

**Check.** In Fig. 6 most YCo3 points lie above the shaded band, by up to a factor of a few, and one (120 K) sits at its edge. The band and the other materials' values were not checked against their sources. The 10–80 K data, larger still, are not plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** As plotted, most points exceed the band.

### D-08: ANE dominated by the intrinsic mechanism

**Claim (verbatim).** "…providing evidence for the dominant role of an intrinsic Berry curvature mechanism." (p. 6)

**Internal evidence.** The evidence is Fig. 6 and the Hall analysis. No skew or side-jump contribution to α is estimated, and no intrinsic α is calculated.

**Literature.** Exceeding magnetization scaling says the signal is not simply proportional to M; it does not by itself say which microscopic mechanism produces it.

**Alternatives.** Skew scattering, which the paper's own Hall fit makes large (C-07); magnon drag; ordinary multiband terms combined with the measured σxy and Sxx.

**Standard practice.** Compare the measured α with a Berry-curvature calculation as a function of energy, or vary disorder (P-6, P-23).

**Strongest reading.** The ANE is large for its magnetization, which is compatible with a Berry-curvature origin without showing it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 4d
- **Would settle it:** calculated αxy(T) from the band structure compared with Fig. 5d, or a disorder series.
- **Summary:** Position on a magnetization plot does not identify the mechanism, and no calculation or disorder test is given.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
