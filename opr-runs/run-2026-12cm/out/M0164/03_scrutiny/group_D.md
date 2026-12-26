# Group D

### D-01: Hyperfine couplings

**Claim (verbatim).** "yields hyperfine coupling constants of Ahf = −0.82(5) and −1.58(2) kOe/µB for Cs1 and Cs2, respectively" (Sec. III D, Fig. S7)

**Internal evidence.** Slopes of the Fig. S7 inset recompute to ≈0.8 and ≈1.55 kOe/µB. Sign: Eq. 2 gives negative K for Fig. 5 (resonance above Href), Figs. 6 and S7 plot it positive (axis "−K") but fit it with Eq. 4 as K, which with a positive slope would give positive A.

**Literature.** No outside source needed.

**Alternatives.** Negative A is consistent with the resonance moving to higher field.

**Standard practice.** Plot K with sign, or define the plotted quantity (P-11).

**Strongest reading.** |A| ≈ 0.8 and 1.6 kOe/µB with a negative sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Figs. 5, S7
- **Would settle it:** State that −K is plotted and apply Eq. 4 to K.
- **Summary:** Magnitudes recompute and the sign is physically right, but plots, equations and sign convention are inconsistent.

### D-02: Deviation from K-χ linearity

**Claim (verbatim).** "Below approximately 16 K, deviations from the high-temperature K–χ relation develop, signaling the onset of short-range magnetic correlations." (Supp. VI)

**Internal evidence.** Fig. S7 plots K (NMR at ≈63 kOe) against χ reaching 0.55 cm³/mol, which equals M/H only for a low field such as 10 kOe. At 2 K and 63 kOe the moment is saturated at ≈1.05 µB (Fig. 3b), so M/H ≈ 0.09 cm³/mol. With the paper's A and K0, |K| = |A|M/H predicts ≈1.4 % (Cs1) and ≈2.5 % (Cs2) before the small K0 term, against observed 1.9 and 3.2 %; the low-field χ extrapolation would give about 8 % and 15 %. A thin-plate demagnetization correction (4πM ≈ 0.43 kOe, ≈0.5 % of H) brings the prediction to about 1.8 % and 3.1 %. The paper's 8 K correlation scale does not rest on this plot (Fig. 4b, Fig. S9b).

**Literature.** The K-χ construction assumes χ describes the magnetization that the nuclei see [C-006].

**Alternatives.** Field-induced saturation of M, ordinary for a ferromagnet with θ ≈ 7 K in 63 kOe, produces the flattening without any change in hyperfine coupling or short-range order.

**Standard practice.** Plot K against M(H_res, T)/H_res with demagnetization correction (P-11).

**Strongest reading.** K follows the magnetization upward and flattens at low T; no correlation effect is isolated by this plot.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7, Fig. 3b; C-006
- **Would settle it:** K versus M/H measured at the NMR field on the same crystal.
- **Summary:** The deviation is mainly what magnetization saturation at the NMR field predicts, because low-field χ was used.

### D-03: 8 K scale from 1/T1

**Claim (verbatim).** "Upon cooling, 1/T1 decreases and exhibits a pronounced suppression below approximately 8 K. This temperature scale coincides with the broad magnetic contribution in Cm (T )" (Sec. III D, Fig. 7)

**Internal evidence.** 1/T1 falls steeply below ≈8 K at 64 kOe (Fig. 7). At that field the Zeeman energy gµBH/kB is ≈9 K (g ≈ 2.08), so a ferromagnet is field-polarized and its magnons gapped on the same scale. The paper notes the field dependence and polarization (Sec. III D) but still takes 8 K as the onset scale of correlations (Sec. IV). 1/T1 also rises from ≈4 to ≈8 s⁻¹ between 15 and 45 K, so it is not flat above 20 K. The correlation scale itself also rests on zero- and low-field data (Fig. 4b, Fig. S9b, Fig. S13b), so only the NMR part of the support is lost.

**Literature.** No outside source needed.

**Alternatives.** Field-induced Zeeman gap; no lower-field 1/T1 covers the range above 6 K to separate it from zero-field correlations.

**Standard practice.** A field series across 8 K, including low fields (P-4, P-5).

**Strongest reading.** Low-energy spin fluctuations are strongly suppressed at 2.7-6 K in fields of 45-70 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7, Sec. III D
- **Would settle it:** 1/T1(T) at ≤10 kOe, or show the crossover temperature scaling with field.
- **Summary:** The suppression is real, but at a field whose Zeeman energy (≈9 K) matches the scale, so it is not independent evidence of zero-field correlations.

### D-04: Power-law exponents

**Claim (verbatim).** "1/T1 ∝ T n , with the exponent increasing from approximately 4.2 to 6.5 with increasing field" (Sec. III D, Fig. 7)

**Internal evidence.** My reading of Fig. 7 reproduces exponents of 4.2, 5.4, 6.1 from 4-5 points over 2.7-5.7 K. An activated form 1/T1 ∝ exp(−Δ/T) fits the 64 and 70 kOe points with smaller residuals (rms in ln 0.06, 0.08 vs 0.08, 0.23), with Δ ≈ 16, 21, 23 K at 46, 64, 70 kOe. The gap rises by ≈7 K from 46 to 70 kOe, close to twice the Zeeman change (≈6.7 K for g = 2.08), as two-magnon relaxation in a gapped ferromagnet would.

**Literature.** No outside source needed.

**Alternatives.** Activated behaviour with a Zeeman gap.

**Standard practice.** Compare functional forms (P-6).

**Strongest reading.** The relaxation rate steepens with increasing field; "exponent" is only a local slope.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Tabulate 1/T1 and fit activated and power-law forms.
- **Summary:** Exponents are reproduced, but an activated field gap describes the data as well or better.

### D-05: No anomaly at TN in NMR

**Check.** Figs. 6 and 7 are smooth; the NMR fields exceed the ≈2 kOe that removes the transitions (Fig. 3c). 1/T1 data do not extend below ≈2.6 K, so this statement concerns TN1 mainly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Summary:** Smooth data, as expected above the saturation field.

### D-06: ESR line shape below 8 K

**Claim (verbatim).** "Upon cooling below ∼ 8 K, the ESR line broadens markedly and develops increasing asymmetry, indicating the growth of short-range magnetic correlations and enhanced internal magnetic fields." (Supp. VII, Fig. S9)

**Internal evidence.** Fig. S9a shows that below ≈7 K the H∥c signal resolves into two comparably strong lines and H⊥c gains a second weak line; "broadens and becomes asymmetric" understates this. Resonance fields move up for H∥c and down for H⊥c, by tens of mT, the sign and size of thin-plate demagnetization (4πM ≤ 43 mT) at 3.3 kOe.

**Literature.** No outside source needed.

**Alternatives.** Demagnetization and magnetostatic modes of a platelet, or two inequivalent layers with different fields. Neither is discussed.

**Standard practice.** Sphere-like sample or demagnetization correction, and fits with two lines (P-5).

**Strongest reading.** The magnetization grows on cooling and the spectrum changes markedly below ≈8 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9a-c
- **Would settle it:** Repeat on a sample of different aspect ratio.
- **Summary:** Changes are real, but shape effects can give the shift, and the line splits rather than only broadens.

### D-07: Orbital ground state from g-factors

**Claim (verbatim).** "The relation g ∗ ⊥ > g ∗ ∥ is consistent with a tetragonally elongated Cu2+ environment with the magnetically active dx2 −y2 orbital lying in the CuCl4 plane." (Supp. VII)

**Internal evidence.** Measured g∥c = 2.035, g⊥c = 2.208. For an elongated Cu2+ octahedron with a dx2−y2 hole in the plane normal to c, g∥c would be the largest (about 2.2-2.4), not the smallest. The paper's bond lengths put the long axis in the ab plane (A-04). Long axes alternating between two in-plane directions, exchange-averaged, give g∥c = g_local⊥ ≈ 2.04 and g⊥c = (g_long + g_local⊥)/2, so g_long ≈ 2.38.

**Literature.** K2CuF4, with that alternating arrangement, has g = 2.08 normal to the layer and 2.30 in it [C-004]. The paper's own Ref. [11] attributes ferromagnetism in its CuCl4 layers to alternating long and short bonds at neighbouring Cu sites [C-002].

**Alternatives.** No arrangement with the orbital lying in the CuCl4 layer gives g∥c < g⊥c.

**Standard practice.** Check g-tensor against local axes (P-12).

**Strongest reading.** The g-factors and bond lengths indicate hole orbitals standing perpendicular to the layer, plausibly in alternation (antiferro-orbital), which is a natural source of ferromagnetic in-plane exchange.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9c, Fig. S2d, Table I; C-002; C-004
- **Would settle it:** Angle-dependent ESR in the ab plane and DFT+U orbital occupation.
- **Summary:** g is smallest along c and the long bonds lie in the layer, the opposite of a dx2−y2 orbital in the CuCl4 plane.

### D-08: ESR Curie-Weiss temperature

**Check.** Fig. S9d: 1/I ∝ T − 6 line follows the data up to ≈150 K and departs above; sign and size agree with susceptibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9d
- **Summary:** Positive θ of a few kelvin is shown.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07
- Registry changes made in this phase: none
