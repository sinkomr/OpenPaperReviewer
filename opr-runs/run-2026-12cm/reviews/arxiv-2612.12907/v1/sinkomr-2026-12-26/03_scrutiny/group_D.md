# Group D

### D-01: one master curve for all parameters

**Claim (verbatim).** "no matter which parameter was changed in order to attain a given level of adherence (measured peel force), we observe the same geometrical change of shape of the debonding region." (§6.2)

**Internal evidence.** At high overlap (about 1600–2600 J/m²) cyan and green lie close to red. Elsewhere they do not. At 360–500 J/m² the damaged-tape series has e ≈ 0.17–0.27 mm and at 290–333 J/m² the chemistry series has e ≈ 0.09–0.11 mm (Fig. 19); α is about 84–92° against 112–120° (Fig. 18), far outside error bars. e peaks near 650 J/m² for green and cyan and near 900 for velocity. At 750–950, α is 75–80° (chemistry) against 55–67° for much of the velocity series. The velocity and chemistry series barely overlap: chemistry has no point between 920 and 3900 J/m², so Fig. 17 alone cannot test their collapse.

**Literature.** Not needed.

**Alternatives.** Γ may not be a sufficient state variable; damaged or contaminated surfaces change interfacial adhesion and bulk response separately.

**Standard practice.** A collapse claim needs overlapping ranges and a measure of residuals (P-7, P-10).

**Strongest reading.** The series follow broadly similar trends and agree within scatter in part of the middle range; they do not collapse below about 1000 J/m².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 17–19
- **Would settle it:** Matched-Γ tests from each parameter, with repeat scatter.
- **Summary:** Similar trends, but series differ by about a factor of two in e below 500 J/m².

### D-02: one image gives the adherence

**Claim (verbatim).** "a single image from the side of the debonding region during steady-state peeling can be used to assess the adherence energy" (§6.2)

**Internal evidence.** α, e, l_s and R_c are each non-monotonic in Γ, so one of them can correspond to several Γ. ε_f rises monotonically (Fig. 17a). No inversion is carried out and no prediction error on held-out data is given.

**Literature.** None needed.

**Alternatives.** A calibration would be specific to tape, thickness, backing, angle and velocity–chemistry range.

**Standard practice.** A proposed test method needs an accuracy figure (P-3).

**Strongest reading.** For this tape and backing, ε_f read from images, after calibration, would rank adherence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 17
- **Would settle it:** Blind prediction of Γ from images of conditions not used in calibration.
- **Summary:** Only a calibrated, monotone metric could do this; accuracy is untested.

### D-03: Time–Temperature–Interface Equivalence

**Claim (verbatim).** "This original and surprising result, which could be named Time-Temperature-Interface Equivalence" (§6.2)

**Internal evidence.** No peel series varies temperature; temperature enters only the tensile rescaling (Fig. 5). The velocity–interface part rests on D-01, which fails at low Γ.

**Literature.** Rate–temperature superposition of peel curves is established for PSAs [C-001]; its transfer to this tape in peel is not tested here.

**Alternatives.** Similar shapes at equal Γ may follow from mechanics: force and bending stiffness set the backing shape.

**Standard practice.** A named equivalence needs all three variables varied and a shift rule (P-7).

**Strongest reading.** Velocity and surface chemistry give broadly similar shapes where their series meet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: §6.2, Figs. 11, 17–19; C-001
- **Would settle it:** Peel tests over temperature, with a shift factor compared with a_T.
- **Summary:** Temperature was never varied in peel; only an approximate velocity–interface similarity is shown.

### D-04: negligible large-strain zone at low adherence

**Claim (verbatim).** "the large strain region of size ls is almost vanishing. Most of the adhesive thickness is thus undamaged (no sphere/matrix debonding)" (§6.3)

**Internal evidence.** Fig. 17b gives l_s = 2.0–2.7 mm at 117–178 J/m²: larger than a0 = 1.2 mm and about 20 times a0/10 = 0.12 mm, which §6.3 says it is smaller than. Fig. 17a gives ε_f of only 0.1–0.3 there (0.4–0.5 at 290–333).

**Literature.** None needed.

**Alternatives.** l_s as defined in §6.1 (from the backing circle centre) may measure bending length rather than the damaged zone; then it cannot be used as the damaged-zone size.

**Standard practice.** No direct damage observation during peel.

**Strongest reading.** At the lowest Γ the adhesive is only slightly stretched (Fig. 17a, §6.3; Fig. 18a), so little foaming is expected; the plotted l_s cannot then be the damaged-zone length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6.1, §6.3, Fig. 17a,b
- **Would settle it:** A direct measure of the damaged-zone length.
- **Summary:** Small fibril strains support little stretch at very low Γ, but the plotted l_s is not small.

### D-05: elastica radius describes the initial decrease

**Check.** Calculation: the Fig. 17c curve is 0.31·(E_b h_b³/Γ)^½, so it carries a prefactor that Eqs. 10–11 omit. It follows the data within about 10 % near 900–1700 J/m² but gives about 11 mm at 117 against 7.4 mm, and 7.0 at 290 against 4.9. It assumes an elastic backing (C-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 17c
- **Would settle it:** State the prefactor and include plasticity.
- **Summary:** Trend matches roughly; prefactor unstated and backing not elastic.

### D-06: suction length means near-incompressibility

**Check.** The reading relies on a simulation in the ESI, not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §6.3
- **Would settle it:** The ESI simulation and a volume measurement.
- **Summary:** Supporting simulation not supplied.

### D-07: foaming complete above 2000 J/m²

**Claim (verbatim).** "In the large adherence regime Γ > 2000 J/m2 the foaming is complete through the whole thickness a0 of the adhesive, as witnessed by the vanishing of the suction length e." (§6.5)

**Internal evidence.** e also vanishes at the lowest Γ (Fig. 17f), where the paper says foaming is absent, so e = 0 alone does not indicate foaming. At 2000–2600 J/m² some points still have e of about 0.02 mm (cyan up to 0.04). Damage through the thickness is not observed during peel.

**Literature.** None.

**Alternatives.** Vanishing meniscus could reflect geometry (front ahead of the load line) as much as compressibility.

**Standard practice.** Needs imaging of cavities across the thickness (P-14, P-15).

**Defence.** §4.2 point D and Figs. 12 and 18(e,f) show an aligned fibrous region crossing the whole thickness at strong adherence, and ε_f of 6–10 is an average over a0. This supports large stretch through the thickness, not that debonding is complete.

**Strongest reading.** Above about 2600 J/m² the adhesive stretches through its thickness with no measurable meniscus.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 17f, §6.3, §6.5
- **Would settle it:** Post-peel or in-situ sections showing debonded spheres through a0.
- **Summary:** A vanishing meniscus is seen at high Γ; complete foaming through the thickness is not witnessed by it.

### D-08: debonding angle constant near 45°

**Check.** Fig. 17e: α is 85–95° at 2000–2800, 77–79° at 3100–3300, 61–62° near 4000 and 50–52° at 5000 J/m². It is neither constant nor 45° (the text cites Fig. 17a).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 17e
- **Summary:** α falls from about 95° to 50° across the regime.

### D-09: radius scales as fibril extension

**Claim (verbatim).** "we expect the bending radius RC to increase in a proportional way to the maximum fibril extension af − a0: RC = Γ/σ̄ ≃ af − a0" (§6.5)

**Internal evidence.** Calculation: af − a0 = a0 ε_f. At 2162 J/m²: 7.6 mm against R_c = 2.84 mm (2.7×). At about 3300: 8.6 against about 3.5 mm (2.5×). At 5000: 12 against 7.5 mm (1.6×). With σ̄ ≈ 0.4 MPa, Γ/σ̄ = 5.4 mm at 2162, twice R_c. The stated σ̄ ~ 400 MPa is a unit slip for 400 kPa.

**Literature.** None.

**Alternatives.** Bending stiffness and plasticity of the backing are not negligible, and the cohesive zone is not a quarter circle of uniform load.

**Standard practice.** A scaling should be plotted against data (P-9).

**Defence.** §6.5 then states only that l_s, R_c and af − a0 "become of the same magnitude and grow together", which the data allow; the §7 conclusions rest on ε_f and the EFM, not on Eq. 14.

**Strongest reading.** R_c and af − a0 both increase at high Γ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 12–14, Fig. 17a,c
- **Would settle it:** Plot R_c against a0 ε_f.
- **Summary:** R_c differs from af − a0 by 1.6–2.7 and is not proportional.

### D-10: Euler–Laplace crossover at 2800 J/m²

**Claim (verbatim).** "Γ < hb (Ebσ̄2)1/3 ≃ 2800J/m2 (16) which is close to location of the observed change of slope of the measured radius of curvature RC in Fig. 17c." (§6.5)

**Internal evidence.** Calculation: R_E < R_L means (E h³/Γ)^½ < Γ/σ̄, so Γ³ > E h³ σ̄², that is Γ > h_b(E_b σ̄²)^⅓: Eq. 16 has the inequality reversed. The value 2870 J/m² follows with σ̄ = 0.4 MPa and prefactor one. With the prefactor 0.31 used for the Fig. 17c curve, the crossover is 2870 × 0.31^(2/3) ≈ 1300 J/m².

**Literature.** None.

**Alternatives.** The minimum of R_c may instead come from backing plasticity or the change in ε_f(Γ).

**Standard practice.** Order-one factors must be kept when a numerical match is claimed (P-13).

**Defence.** Eqs. 10–11 are written as scalings (∼), so only an order of magnitude is meant, and the §7 conclusions do not use Eq. 16.

**Strongest reading.** The order of magnitude of the crossover is about 10³ J/m².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 10, 15, 16, Fig. 17c
- **Would settle it:** Restate with consistent prefactors.
- **Summary:** Inequality reversed, and the paper's own prefactor moves the crossover to about 1300 J/m².

### D-11: constant aspect ratio

**Check.** Fig. 17d: l_s/R_c is 1.4–1.7 up to 2800 J/m² and 2.3–2.45 at 3900–5000 J/m², beyond the error bars of about ±0.3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 17d
- **Summary:** The aspect ratio grows with Γ in the large regime.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: D-08 split into D-08 (angle) and D-11 (aspect ratio)
