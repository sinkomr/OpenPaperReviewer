# Group C: Saturation magnetization, anisotropy constant and magnetostriction

### C-01: Ms increases under compression and decreases under tension

**Claim (verbatim).** "we observed that Ms increases under compressive strain but decreases under tensile strain, as shown in Fig. 4 (a) which is opposite to trend typically reported." (p. 3)

**Internal evidence.** Fig. 4a (read at 300 dpi, ±0.1×10^5 A/m): Ms ≈ 10.2 at 0%, 11.65 at −0.25% (+14%), 7.95 at +0.25% (−22%). There are no error bars, no repeat measurements, and the paper does not say whether each point is the same film re-bent or a different film. Four checks of plausibility, all from the paper's own numbers:

1. *Absolute scale.* Ms = 1.02×10^6 A/m at 0% with Al ≈ 52 at.% means Co + Fe ≈ 48 at.%. Taking the atom density of the DFT cell (4 atoms in 46.0 Å^3, 8.7×10^28 m^-3; ±10% for an amorphous film) the moment is 2.6 µB per Co/Fe atom (about 2.5 if Co + Fe is 50 at.%). That exceeds the Fe moment in bcc Fe (about 2.2 µB, recalled, not opened here) and the Slater–Pauling maximum of Fe–Co alloys (about 2.45 µB, recalled), in a film diluted with half Al. The paper's own DFT model gives 1.99 µB per formula unit at 0%, i.e. 0.40×10^6 A/m, a factor 2.5 below the measurement. Either the thickness/volume used for normalisation, the composition, or the model is off.
2. *Magnitude of the effect.* A 0.25% uniaxial strain changes volume by (1 − 2ν)ε ≈ 0.08–0.13% for ν = 0.25–0.35. For an itinerant magnet with dlnMs/dlnV of order 1–3 (an assumed range, speculation) that is a 0.1–0.4% change in Ms, against the observed 14–22%, i.e. roughly 35–300 times more (ν = 0.25–0.35). This is an assumption-dependent estimate, not a bound: near a magnetic instability dlnMs/dlnV can be far larger, as the paper's own DFT model implies, so the point supports the call for replication rather than excluding the effect.
3. *Measurement on a bent film.* SQUID on a bent PI film, with the field direction vs local film normal changing along the curve and a film moment of a 25 nm layer, needs a stated protocol; none is given. A 5 mm curvature radius on a 5 mm long piece gives only about a 4% projection error by my estimate (cos-averaging over ±0.5 rad), far from 22%, but a volume or area error from cutting or stretching is not excluded.
4. *Sample-to-sample variation.* If separate films were made for each strain (the paper mentions pre-bent deposition), Ms differences of 10–20% from thickness (25 nm nominal), composition or interface mixing with Ta and Cu are unexceptional for sputtered films, and no repeat shows otherwise.

Curves are smooth with 3–5 points each and no scatter (P-22).

**Literature.** Refs [42]–[46] are cited for the general statement that strain alters hybridisation; they are not for this system and were not opened. The usual trend is not documented by cited Heusler Ms-vs-strain measurements (see E-01).

**Alternatives.** Normalisation errors; separate samples; bending artefacts; interface and cap-layer contributions; slight composition drift. The paper's evidence excludes none (P-8).

**Standard practice.** Strain-dependent Ms normally needs repeat samples or cycling, uncertainty, and the bending protocol for the magnetometer (P-3, P-5, P-7, P-19, P-20).

**Strongest reading.** In the series shown, the apparent Ms (moment divided by nominal volume) rises on one bending sign and falls on the other. That this is a property of the film is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; p. 4 and Fig. 5b (model Ms 0.40×10^6 A/m); p. 2 (Al ≈ 52 at.%)
- **Would settle it:** Ms on the same film on repeated bend-and-return cycles with error bars, with moment, area and thickness measured independently, plus a flat control film of the same batch.
- **Summary:** one unreplicated series without error bars; absolute Ms is above any plausible value for 48 at.% Co+Fe and 14–22% changes at 0.25% strain are far above magnetovolume estimates

### C-02: Strain dependence of Ku

**Claim (verbatim).** "Ku decreases monotonically with tensile strain, whereas under compressive strain it exhibits a non-monotonic variation." (p. 3)

**Internal evidence.** Fig. 4b does show the stated trend for the plotted quantity: Ku ≈ 0.88×10^6 J/m³ at 0%, 0.72, 0.65, 0.50 at +0.03, +0.12, +0.25%, and 0.81, 0.77, 0.96 at −0.03, −0.12, −0.25% (±0.01). What is not shown is that this quantity is the in-plane uniaxial anisotropy. The text says Ku is "extracted from the hard-axis saturation field" without saying which hard axis or which loops (Fig. 4 caption: "M–H hysteresis data"). If Ku = Ms·Bk/2 is the in-plane constant, Bk = 2Ku/Ms ≈ 1.26 T at +0.25% (Ms 0.795×10^6 A/m) and 1.65 T at −0.25% (Ms 1.165×10^6). The hard-axis MOKE loops of Fig. 2b,c (±0.25%) are linear and reach only about 0.5 of saturation at 30 mT, so saturation is near 55–60 mT by extrapolation (this extrapolation is uncertain, but even three times larger would leave Ku ≈ 10^5 J/m³, five times below Fig. 4b). The 0% hard-axis loop (Fig. 2c, blue) saturates at about 10–25 mT, i.e. Ku ≈ 0.5–1.3×10^4 J/m³ against 0.88×10^6. A second reading fits the numbers better: the out-of-plane hard-axis field (Fig. S8, not supplied) is set by the shape anisotropy μ0Ms²/2, which is 6.5×10^5 J/m³ at 1.02×10^6 A/m. Computed at all seven points of Fig. 4a,b, Ku divided by μ0Ms²/2 is 1.09–1.35, and Ku rises and falls with Ms² (0.96/0.50 = 1.9 against (1.165/0.795)² = 2.1). So Ku in Fig. 4b may be a demagnetising-dominated out-of-plane quantity that follows Ms, not a magnetoelastic constant. This reading is the reviewer's inference from the plotted numbers; the paper does not say it.

**Literature.** Typical in-plane Ku for soft Co2FeAl-type films is of order 10^3–10^4 J/m³ (recalled; unopened).

**Alternatives.** Ku taken from out-of-plane loops (above); loops of other samples in the SM; a different convention. A unit slip (erg/cm³ vs J/m³) is a factor 10 only.

**Standard practice.** State the saturation field and axis used and show the loop it came from (P-9, P-11, P-24).

**Strongest reading.** Fig. 4b plots a quantity labelled Ku with the stated trends. That it is the in-plane uniaxial anisotropy is not shown, and it does not match the in-plane loops of Fig. 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Fig. 2b,c (hard-axis loops); p. 3 ("extracted from the hard-axis saturation field")
- **Would settle it:** the loops used for each Ku, with the axis and the saturation field read off each.
- **Summary:** the plotted trend is as stated, but Ku is not shown to be the in-plane constant: it implies fields of 1.3–1.7 T against Fig. 2 loops near 0.06 T, and tracks μ0Ms²/2

### C-03: Positive magnetostriction

**Claim (verbatim).** "While the films exhibit a conventional positive magnetostriction coefficient" (abstract)

**Internal evidence.** With E_ME = (3/2)λσ sin²θ, a positive λ means a tensile stress along x makes x the easy axis and compressive stress makes the perpendicular direction easy. That is what Figs. 2–3 show (B-01). The route the paper names, "Ku ∝ λσ", does not by itself fix the sign: in Fig. 4b,c Ku falls as tensile stress grows, which has the opposite slope to a positive λ if Ku is the anisotropy along the stress axis (see C-04). The sign therefore rests on the easy-axis observation.

**Literature.** Positive λ for Co2FeAl on Kapton [47] [C-003, abstract: "λCFA = 14 × 10−6"].

**Alternatives.** Substrate-induced or growth anisotropy following the strain sign for another reason; unlikely given the symmetry of the response.

**Standard practice.** A sign from easy-axis rotation is routine.

**Strongest reading.** The sign of λ is positive, qualitatively, from the easy-axis behaviour; the numerical value is judged in C-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-003
- **Summary:** easy axis follows the tensile direction, as for λ > 0; the Ku route is not consistent but the sign stands

### C-04: λ = 4.8×10^-6, "consistent with previous reports"

**Claim (verbatim).** "The extracted value λ = 4.8 × 10−6, is consistent with previous reports" (p. 3)

**Internal evidence.** Fig. 4c plots Ku (0.71, 0.65, 0.50×10^6 J/m³) against "Stress(σ)" at about 6.5, 26 and 54 with no unit, and a linear fit with negative slope. Using Kme = (3/2)λσ:
- If σ is in MPa, the slope is −(0.21×10^6 J/m³)/(47.5×10^6 Pa) = −4.4×10^-3, so |λ| = (2/3)(4.4×10^-3) ≈ 2.9×10^-3, 600 times the stated value. The three stress values correspond to strain 0.03, 0.12, 0.25%, giving an effective modulus σ/ε = 21.7 GPa for all three, which is odd for a metal film on PI.
- If σ is in GPa the slope gives |λ| ≈ 2.9×10^-6, near the stated value, but then 0.25% strain would need a modulus of 21.6 TPa, which is impossible.
- Either way the fit slope is negative (with the paper's E_ME = (3/2)λσ sin²θ a negative Ku-versus-σ slope would indicate λ < 0, against the positive λ the paper reports), and the line has a large intercept (≈ 0.73×10^6 J/m³ at σ = 0), so Ku is not proportional to σ.
- Stated λ = 4.8×10^-6 with σ = 54 MPa gives Kme = 3.9×10² J/m³, against a measured ΔKu of 2×10^5 J/m³ (500 times larger); with σ = 0.5 GPa (E ≈ 200 GPa, my assumption) Kme = 3.6×10³ J/m³, still 60 times smaller.
The fit uses three points, all tensile, from a single series. The stated value cannot be reproduced from the figure under either unit reading, and the unit is not given, so this is a failure to show the value rather than a proof that it is wrong; the derivation is said to be in SM section S8, which was not supplied.

**Literature.** Ref [47] reports λCFA ≈ 14×10^-6 for a 20 nm Co2FeAl film on Kapton by bending [C-003, abstract], 3 times the paper's value. Ref [48] is a DFT study of Co2XAl magnetostriction; its abstract states agreement with experiment but not a value [C-007]. So "consistent with previous reports" is not shown by the cited sources, which differ in composition and structure.

**Alternatives.** The number came from SM S8 by another route (not supplied); the Ku used may be the quantity discussed in C-02.

**Standard practice.** Show stress with units, the modulus used, the fit with uncertainty, and the reference λ values compared (P-4, P-17, P-18, P-21, P-23, P-25).

**Strongest reading.** The paper gives a λ of order 10^-6 without a derivation reproducible from Fig. 4c.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4c, p. 3, p. 5; C-003
- **Would settle it:** stress with units and modulus, the Ku(σ) fit with uncertainty and intercept, and the reference value the authors compare with.
- **Summary:** the unitless Fig. 4c gives |λ| ≈ 3×10^-3 for MPa (or a 21 TPa modulus for GPa), a negative slope and a large intercept; the stated value is not reproduced; ref. [47] gives 14×10^-6

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
