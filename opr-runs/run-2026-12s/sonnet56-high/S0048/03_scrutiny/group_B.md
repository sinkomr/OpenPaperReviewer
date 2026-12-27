# Group B: Magnetometry

### B-01: the feature near 40 K is the antiferromagnetic transition

**Check.** Fig. 1(f) shows a peak in χ(T) near 38 K, consistent with the published TN [C-008]. The claim calls it an inflection point; the plot shows a maximum, with an unexplained sharp dip at about 34 K in the 100 Oe data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A susceptibility maximum at the known Néel temperature is shown.

### B-02: the measured susceptibility

**Claim (verbatim).** "Susceptibility χ vs T under 100 Oe external magnetic field applied perpendicular to the c-axis measured in zero-field-cooled condition." (Fig. 1(f) caption, p. 4; axis in emu/g/Oe)

**Internal evidence.** The curve shape is shown. Read from the plot, χ(300 K) is about 2.2×10⁻⁶ emu g⁻¹ Oe⁻¹ (1/χ about 4.5×10⁵, ±5%).

**Recomputation (calculation).** With M(CrPS4) = 211.2 g/mol, χ_mol(300 K) = 2.2×10⁻⁶ × 211.2 = 4.6×10⁻⁴ emu/mol. Spin-only Cr³⁺ (g = 2, S = 3/2) has C = 1.875 emu K/mol, so with θ = 40 K, χ_mol = C/(T − θ) = 1.875/260 = 7.2×10⁻³ emu/mol: 15 times larger than plotted. The slope of the drawn 1/χ line, 4.5×10⁵ / 234 K = 1.9×10³, gives C = 211.2/1.9×10³ = 0.11 emu K/mol, about 17 times below 1.875. Using θ between 0 and 66 K changes the first factor between about 13 and 17, so the conclusion does not depend on θ.

**Literature.** A published single-crystal study gives C = 4.13-4.23 emu K/mol for CrPS4 [C-007]; those values are themselves above the spin-only one, and make the gap larger. A second study reports θ = 40.0 K with Curie-Weiss behaviour above 60 K [C-002].

**Alternatives.** A wrong sample mass or unit conversion, or an axis scaled by a constant, would produce this; either leaves the temperature dependence unchanged. Nothing in the paper excludes a large non-CrPS4 fraction in the weighed mass.

**Standard practice.** C and θ are normally reported and compared with the expected Cr³⁺ moment (P-33). Neither is given.

**Strongest reading.** The relative temperature dependence is usable; the absolute scale is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f); C-007
- **Would settle it:** the sample mass, raw moment and unit conversion, and the fitted C and θ.
- **Summary:** The plotted susceptibility is over ten times smaller than Cr³⁺ (S = 3/2) requires.

### B-03: 1/χ departs from Curie-Weiss at T* ~120 K, showing short-range order

**Claim (verbatim).** "The fit deviates from experimentally observed 1/χ around T*~120 K indicating setting in of short-range spin order." (Section 3A, p. 5)

**Internal evidence.** In the Fig. 1(f) inset the data lie above the straight line below about 110 K. No fit range, C or θ is given. The line crosses 1/χ = 0 at about 66 ± 5 K (about 72 K at 2 T, Fig. S3). Because TN is 38 K and χ stays finite there, any line with an intercept at 66 K must be left by the data somewhere above 66 K: the departure temperature is set by the line chosen. In the 2 T inset the data are curved, above the line below about 120 K and slightly below it near 150-250 K, so the "linear" region is not clearly established.

**Literature.** Published data give θ = 40.0 K with Curie-Weiss behaviour above 60 K [C-002], and θ = 19.4 K [C-007]; neither supports a departure at 120 K. Magnetic pair distribution function analysis finds short intrachain ferromagnetic correlations up to 100 K [C-006], which supports short-range correlations above TN by a different method.

**Alternatives.** A temperature-independent term (diamagnetic holder, Van Vleck), not included in the fit, curves 1/χ; so does the choice of fit window.

**Standard practice.** Fit χ = χ0 + C/(T − θ) over a stated window and show the residual, with more than one window (P-10, P-21).

**Strongest reading.** 1/χ curves away from a high-temperature line somewhere above TN; correlations above TN are plausible and have outside support up to about 100 K. The onset temperature of 120 K is not determined by these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f) inset; Fig. S3; C-002; C-006
- **Would settle it:** a fit of χ0 + C/(T − θ) from 200 to 300 K with the residual plotted, repeated for two other windows.
- **Summary:** Curvature above TN is visible, but the 120 K onset depends on an unstated fit whose intercept (66 K) disagrees with published θ.

### B-04: the cusp at TN is suppressed at 2 T

**Claim (verbatim).** "Temperature-dependent magnetisation was also carried out under a higher field of ~2 T, which is shown in the Supplementary Figure S3. At that field, the cusp at TN was suppressed." (Section 3A, p. 5)

**Internal evidence.** Fig. S3 (2 T) still shows a sharp cusp at about 36 K (peak about 6.25×10⁻⁵, about 0.15×10⁻⁵ above the minimum just below it). At 100 Oe (Fig. 1(f)) the peak stands about 0.35×10⁻⁵ above the plateau below it, with a narrow dip near 34 K that is gone at 2 T.

**Literature.** Not needed.

**Alternatives.** "Suppressed" may mean removed or weakened; only the second agrees with Fig. S3.

**Standard practice.** Not applicable.

**Strongest reading.** At 2 T the anomaly is weakened and the dip is gone; a cusp remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** overlaying the 100 Oe and 2 T curves on one axis.
- **Summary:** The cusp is weakened at 2 T but still clearly present.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
