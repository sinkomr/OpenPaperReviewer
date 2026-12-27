# Group B: Magnetoresistance, matching and the comparison with YBCO

### B-01: Matching minima in R and peaks in Ic (headline)

**Claim (verbatim).** "Magnetotransport measurements reveal pronounced vortex matching effects, evidenced by minima in magnetoresistance and peaks in critical current at commensurate magnetic fields." (Abstract)

**Internal evidence.** The minima in R(B) are at the first matching field fixed in advance by the written period (Bm = Φ0/a² = 0.2068 T, A-06) and, for 20 and 40 ki/spot, are deep and symmetric in field sign (Fig. 3c-d; at 32 K the 40 ki/spot bridge falls from about 0.08 Ω to about 3 × 10^-3 to 2 × 10^-2 Ω at ±Bm). A weak second feature sits at 2Bm = 0.414 T (Fig. 3d). The 10 ki/spot bridge has weak features at ±0.2 T (Fig. 3b) and the 5 ki/spot bridge none (Fig. 3a). Peaks in Jc(B) at Bm and shoulders at 2Bm are shown for the 40 ki/spot bridge at eight temperatures (Fig. 6a), and Ic(B) at 20 K peaks at 3.4 ± 0.1 mA (Fig. 5c). The resistive features and the Ic peaks agree in position and temperature dependence (they fade above about 30 K, Fig. 6b). Measured Jc is consistent with the Ic and the geometry: 3.4 mA / (98 µm × 49 nm) = 0.071 MA/cm² against 0.077 ± 0.003 MA/cm² read at 20 K and Bm in Fig. 6a (8% apart, inside the thickness uncertainty).

**Literature.** Matching minima in R(B) and peaks in Ic(B) at Φ0/a² are the established signature of vortex commensurability with a pinning array, and [40] (C-001) reports them for He-FIB arrays in YBCO.

**Alternatives.** A commensurability with another length would not sit at Φ0/a² with the observed 2Bm feature and the cos α shift (Fig. 5a). Measurement artefacts (field sweep hysteresis, heating) would not give a signal at this field that grows with dose. Nothing else is needed to exclude them.

**Standard practice.** P-27: the minima at the predicted field, both signs, a second order, and a dose dependence are all there. No unpatterned bridge is shown for the depth of the dips, which is not needed to establish that the features are matching. One bridge per fluence and a single bridge for Ic (P-20) limit the generality, not the reality of the effect.

**Strongest reading.** The claim as written for the 20 and 40 ki/spot bridges (R minima), with Ic peaks for the 40 ki/spot bridge. The 10 ki/spot bridge is weak and the 5 ki/spot bridge shows none.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3c-d, 5c, 6a-b; C-001
- **Summary:** Minima and Ic peaks at the a-priori matching field 0.207 T and 2Bm, for both field signs; strong for 20 and 40 ki/spot.

### B-02: Fluence dependence of the matching

**Claim (verbatim).** "The pinning strength of the CD array becomes substantially stronger with more intense irradiation, as demonstrated by pronounced magnetoresistance minima at Bm = 0.207 T, corresponding to the emergence of vortex matching effects in the bridges with 20 and 40 ki/spot irradiation." (Sec. II.B, p. 3)

**Internal evidence.** The pronounced minima are in the 20 and 40 ki/spot bridges, the weak ones in 10 and none in 5 (Fig. 3). But the four fluences are not a series on one sample. The 5 and 10 ki/spot bridges are on chip A (42 nm, beam current 5.6 pA) and the 20 and 40 ki/spot bridges on chip B (49 nm, 3.2 pA, p. 7-8), and the beam width ("about 21 nm") is quoted once for both. The temperature windows differ by bridge (Fig. 3: 64 to 80 K, 42 to 70 K, 32 to 60 K) because Tc differs (ΔTc from -0.9 to -14.5 K, asserted, A-05). One bridge per fluence, with no uncertainty. The step in matching strength from 10 to 20 ki/spot coincides with the chip change; the Tc shifts of 4.4 K (10) and 5.5 K (20) differ by only 1.1 K between those two.

**Literature.** [40] (C-001) varied the dose on bridges "prepared on the same substrate" with "otherwise identical conditions" (Fig. 4a of [40]); the present series does not.

**Alternatives.** Chip-to-chip difference in film, thickness, beam current or beam width; temperature window relative to Tc; ordinary monotonic dose dependence.

**Standard practice.** P-26: a dose series on one chip with one beam setting, or a stated reason why not.

**Strongest reading.** The bridges with 20 and 40 ki/spot, both on chip B, show pronounced matching; the two bridges on chip A show weak or none. That the strength rises with fluence at fixed everything else is not separated from the chip effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Secs. IV.A-IV.B pp. 7-8
- **Would settle it:** the four fluences written on one chip with one beam setting, or an arrangement that repeats one fluence on both chips.
- **Summary:** The observation holds; the dose trend is confounded with chip, thickness and beam current (A: 5 and 10, B: 20 and 40 ki/spot).

### B-03: Penetration depth of about 200 nm

**Check.** [3] (C-003): "we obtain an estimate for λab ∼ 200 nm (sample A) and λab ≲ 240 nm (sample B)", from the self-field critical current density with ξab, on films from the same recipe on LaAlO3 (42 nm and 49 nm). It is an estimate from a model, as the paper's "previously determined" suggests. The use is not sensitive to it: in a film of d = 45 nm the vortex interaction range is the Pearl length 2λ²/d = 2 × (200 nm)² / 45 nm = 1.8 µm, far above a = 100 nm, and stays above a for any λab above 47 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** [3] estimates λab of about 200 nm for the same-recipe 42 nm film; the matching condition holds for any plausible λab in a film this thin.

### B-04: Two to four times more ions per spot than YBCO

**Claim (verbatim).** "The number of ions per spot required to create comparable matching effects and pinning strengths in the Bi-2212 films was about two to four times larger than for YBCO films" (Sec. III, p. 6; Sec. II.B, p. 3)

**Internal evidence.** The numbers compared are nominal ions per spot: 10 ki/spot in YBCO [40], 20 to 40 ki/spot in Bi-2212. Ions per spot is not a fluence: it becomes one only with the beam width. This paper uses "an estimated FWHM of about 21 nm" (p. 8) at a 100 nm pitch in 42 and 49 nm films. In [40] (C-001) the beam is "an estimated FWHM beam diameter ∅ ∼ 9 nm" (30 keV, spot control 5, 10 µm aperture), the pitch is 20 to 40 nm and the films 26 to 37 nm thick. That 9 nm belongs to spot control 5, which [40] used for its 10 ki/dot arrays (a = 15 to 30 nm); its dose series of Fig. 4a (a = 30 nm, 1 to 10 ki/dot, SC = 4) was written at spot control 4, a wider beam whose width [40] does not state (checked in Phase 7). For a Gaussian spot the peak areal fluence is N × 0.8825 / FWHM²: 10 ki/spot at 9 nm gives 1.09 × 10^16 cm^-2; the Bi-2212 bridges give 4.0 × 10^15 cm^-2 (20 ki/spot) and 8.0 × 10^15 cm^-2 (40 ki/spot). The beam area alone scales the same ion number by (21/9)² = 5.4. Per unit peak fluence the Bi-2212 bridges with pronounced matching saw 0.37 to 0.73 of the YBCO value, not 2 to 4 times more. The comparison also changes the pitch, thickness, substrate and measurement temperature. [40]'s beam estimate is not obviously off: its amorphization dose of 13 ki/dot at 9 nm is 1.4 × 10^16 cm^-2, within a factor of two of the fluence (above 7 × 10^15 cm^-2) at which [52] finds the YBCO (005) XRD peak almost suppressed.

**Literature.** [40] and [52] (C-001, C-002) as above. [40] shows that matching in YBCO depends on dose ("D ≤ 3.5 ki/dot ... do not show matching dips at B2. Only for D = 10 ki/dot ... a clear matching effect").

**Alternatives.** The apparent factor is accounted for by the beam-width ratio alone (5.4, against the claimed 2 to 4), or by pitch and thickness differences, or by a real difference in material sensitivity (channeling, displacement energy, annealing). The paper does not separate them.

**Sensitivity.** Both beam widths are estimates. If the Bi-2212 width were 15 nm, the area ratio would be 2.8 and 20 to 40 ki/spot would correspond to 0.7 to 1.4 times the YBCO peak fluence; at 18 nm, 0.5 to 1.0. For a YBCO beam of 12 nm (a guess for spot control 4) the ratios are 0.65 to 1.3. A fluence ratio of 2 to 4 needs a YBCO beam as wide as the 21 nm used here. The sign of the conclusion (Bi-2212 needs more fluence) is not robust to a 30% change in either width.

**Standard practice.** P-24: compare on peak fluence, dpa or a matched beam. Not done.

**Strongest reading.** In nominal ions per spot, pronounced matching in these Bi-2212 bridges appeared at 20 to 40 ki/spot, against 10 ki/dot in [40]; this does not show that Bi-2212 needs more fluence or damage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 3, Sec. IV.B p. 8; C-001; C-002
- **Would settle it:** peak fluence or dpa for each bridge from a measured beam profile, compared with the YBCO values at the same pitch.
- **Summary:** The ratio of nominal ions per spot ignores a 21 nm against 9 nm beam, a factor 5.4 in fluence; on peak fluence Bi-2212 needed 0.4 to 0.7 of the YBCO value (9 nm beam).

### B-05: Attribution to the absent CuO chains

**Claim (verbatim).** "We attribute this to the absence of CuO chains in Bi-2212, which are known to be particularly sensitive to oxygen displacement and disordering by ion impact in YBCO [58]." (Sec. II.B, p. 3)

**Internal evidence.** There is no measurement in the paper that tests the attribution. The quantity it explains (the factor in B-04) is not established. The following sentences give three other possibilities (higher displacement energies, dynamic annealing, a different kind of defect) and call the mechanism "yet unknown". [58] could not be opened (no identifier; unchecked record), so the statement about chains in YBCO is unverified.

**Alternatives.** Beam width (B-04), thickness and pitch; channeling, which [52] (C-002) finds important for c-axis YBCO films; and the three the paper lists.

**Standard practice.** P-8, P-24: an attribution needs the comparison first and a test of the mechanism.

**Strongest reading.** One of several possible reasons for a difference that has not been shown to exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Sec. II.B p. 3
- **Would settle it:** dpa-matched irradiation of YBCO and Bi-2212 films of equal thickness with the same beam, comparing Tc suppression.
- **Summary:** An explanation for a ratio that is not established, followed in the paper by three alternatives and "yet unknown".

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (D-02, A-06, F-02), B-02 (B-04)
- Registry changes made in this phase: none
