# Group D: La2PrNi2O7

### D-01: 11.5 GPa downturn

**Check.** Fig. 4a, 11.5 GPa: slight turnover. Ref. [18] preprint reports onsets near this pressure [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A weak downturn below about 45 K is visible and worded cautiously.

### D-02: no signature

**Check.** Fig. 4b: V-shaped background, no peak or gap edges. The axis unit (mΩ⁻¹) appears to be wrong (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 11.5 GPa spectrum is a featureless V.

### D-03: reason for null

**Claim (verbatim).** "which may be attributed to a small superconducting volume fraction or pressure inhomogeneity caused by solidification of the pressure-transmitting medium. These observations are consistent with previous reports [18]." (Results, La2PrNi2O7, p. 6)

**Internal evidence.** The paper elsewhere calls the environment isotropic and hydrostatic with a liquid medium.

**Literature.** Ref. [18] supports filamentary or weak superconductivity near these pressures; it used glycerol in its cubic-anvil runs [C-003].

**Alternatives.** Simply weak superconductivity at this pressure explains the null spectrum.

**Standard practice.** P-23.

**Strongest reading.** The null result is compatible with a small superconducting fraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 6
- **Would settle it:** Name the medium and give its solidification pressure and the transition widths.
- **Summary:** No evidence of solidification is given, the medium is not named, and it sits uneasily with the hydrostaticity claimed for the cell.

### D-04: 13.5 GPa drop

**Check.** Fig. 4a: 0.038 to 0.01 ohm. Ref. [18] preprint: onset 66.4 K at 12 GPa with zero at 4.4 K, and higher above [C-003]. The identification relies on that work; this sample shows no zero resistance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The drop matches the onset reported for this compound, although resistance does not reach zero here.

### D-05: ZBCP as strong evidence

**Claim (verbatim).** "displaying a sharp ZBCP that is widely regarded as strong evidence for unconventional superconducting pairing [5,7]." (Results, La2PrNi2O7, p. 6)

**Internal evidence.** Fig. 4d: the normalized peak is 1.065 at 4.2 K, a 6.5% feature.

**Literature.** Ref. [7] attributes a peak to d-wave bound states for in-plane contacts on La3Ni2O7 crystals [C-005]. Ref. [5], read as arXiv:2509.12601v1, finds two s-wave-like gaps; a zero-bias peak seen only at higher temperature in one cell is attributed there to a reduced barrier Z, so [5] does not support the sentence it is cited for [C-006]. Non-ballistic contacts produce zero-bias enhancement [C-012].

**Alternatives.** Heating, critical current, intergrain weak links in a polycrystal.

**Standard practice.** P-9, P-24.

**Strongest reading.** A weak zero-bias peak that some authors read as a sign of sign-changing pairing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-012
- **Would settle it:** Junction-size, direction and field dependence showing the peak is spectroscopic.
- **Summary:** The peak is not by itself strong evidence: contact effects can give it, and cited ref. [5] attributes its own zero-bias peak to a low barrier.

### D-06: hump to 80 K

**Claim (verbatim).** "a discernible hump near zero bias persists up to about 80 K, above which the spectra become indistinguishable from the normal-state background. This behavior is fully consistent with the resistance transition" (Results, La2PrNi2O7, p. 6)

**Internal evidence.** Fig. 4c,d end at 70 K; the background-subtracted 70 K trace (Fig. 4d) still shows a faint broad hump, about half the height of the 60 K one (read from a 600 dpi render), with no fit. The fitted gaps in Fig. 4e end at 60 K and its BCS line uses about 65 K. In Fig. 4c even 40-60 K traces show no clear central hump before background subtraction.

**Literature.** Not a literature matter.

**Alternatives.** None.

**Standard practice.** P-5.

**Authors' reply.** The faint 70 K hump lies close to the resistive onset (Fig. 4a), and the fitted gap and BCS line (Fig. 4e) end near 60-65 K. Stated as "to about 70 K, near the onset", the conclusion that the features track the transition stands.

**Strongest reading.** A faint feature remains in the background-subtracted spectra up to 70 K, the highest temperature shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c,d,e
- **Would settle it:** Show spectra at 70-90 K with the hump, or correct the temperature.
- **Summary:** The data stop at 70 K, with a faint hump still present; neither persistence to 80 K nor disappearance above it is shown.

### D-07: fit quality

**Claim (verbatim).** "The fits capture the ZBCP reasonably well, although small deviations remain, possibly arising from multiple gap components or inelastic scattering effects [1]." (Results, La2PrNi2O7, pp. 6-7)

**Internal evidence.** Fig. 4d: at 30 K the model is clearly narrower than the data; at 4.2 and 10 K it has side minima not seen in the data.

**Literature.** [C-011] gives the model family.

**Alternatives.** Background choice.

**Standard practice.** P-26.

**Strongest reading.** The model reproduces the central peak roughly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Report Δ, Γ, Z, angle and residuals for each temperature.
- **Summary:** Peak heights are followed at low temperature, but the 30 K fit misses visibly and no parameters are given.

### D-08: gap 6 meV

**Claim (verbatim).** "The gap opens just below Tc and increases rapidly upon cooling, reaching a zero-temperature value of Δ(0) ≈ 6 meV" (Results, La2PrNi2O7, p. 7)

**Internal evidence.** Recomputed: 2 x 6/(0.08617 x 65) = 2.14, below the weak-coupling 3.53 (s) and about 4.3 (d), and not discussed. At 40-60 K the points lie about 1-2 meV below the BCS line, so "increases rapidly" below Tc is not what the fitted points show. Background function is not stated.

**Literature.** Cited values are compared in D-09.

**Alternatives.** Background subtraction can create a central hump: at 40 K Fig. 4c is nearly flat while Fig. 4d shows one. Contact effects as in D-05.

**Standard practice.** P-14, P-16 not met.

**Strongest reading.** A fit parameter of a few meV that decreases on warming.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c-e
- **Would settle it:** Raw and normalized spectra with the background shown, fits under alternative backgrounds, and junctions with larger signal.
- **Summary:** Δ rests on an unspecified background subtraction and fit of a 6% peak, departs well below its BCS line, and gives 2Δ/kBTc near 2.1.

### D-09: matches small gap

**Claim (verbatim).** "which is close to the reported value of the small gap in previous studies [5, 6, 32, 33]." (Results, La2PrNi2O7, p. 7)

**Internal evidence.** The comparison mixes La3Ni2O7 crystals and La2PrNi2O7 films.

**Literature.** [5]: 6 meV small gap [C-006]. [32]: 6-8 meV second gap in an ambient-pressure film [C-007]. [6]: smallest about 9 meV, d-wave [C-016]. [33]: a single d-wave gap, c-axis peaks at ±9.7 mV [C-005].

**Alternatives.** Agreement among values spread over 6-10 meV is weak support.

**Standard practice.** P-3.

**Strongest reading.** Comparable in order of magnitude; matches two of the four.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007; C-016
- **Would settle it:** Quote each cited gap with its sample and method.
- **Summary:** Two sources give a small gap near 6 meV; the other two give about 9 and 9.7 meV.

### D-10: DAC gaps

**Check.** Ref. [5], arXiv:2509.12601v1: two-gap structure Δ1 = 23 meV and Δ2 = 6 meV at 23 GPa [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The preprint of ref. [5] states these values.

### D-11: filamentary

**Check.** Fig. 4a shows no zero at 13.5 GPa, and [18] reports bulk superconductivity higher in pressure [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged, and consistent with the absence of zero resistance.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
