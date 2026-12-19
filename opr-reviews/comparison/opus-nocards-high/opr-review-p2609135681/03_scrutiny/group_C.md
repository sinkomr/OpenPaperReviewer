# Group C: Normal-state transport and hopping analysis

Re-read before judging: Figs. 1, 5, 6, 7 and pp. 2, 4–5 of the text. I digitized Fig. 1 (legend colours traced per curve), Fig. 5 (the 3D-Mott curve, 365 points from 5.0 to 48.9 K), Fig. 6 (all three panels) and Fig. 7 (25 markers; log axes calibrated from the minor ticks). The scripts are in the work folder.

### C-01: Increasing N2 flow raises sheet resistance

**Claim (verbatim).** "Increasing nitrogen flow drives an increase in sheet resistance" (Abstract)

**Internal evidence.** Fig. 1, the only figure indexed by N2 flow, shows R(T)/R(90 K). It is normalized, so it gives no sheet resistance. In Fig. 7, colour encodes p(N2) (0.02–0.10, no unit stated). Within the 4.82 W/cm² triangles, R□ rises with p(N2): the purple points (≈0.025) sit at 15–25 Ω/□, teal at 50–70 Ω/□, and green (≈0.07) at 130–270 Ω/□. Across power densities the ordering breaks down. The highest-R□ films (2.41 W/cm² circles, about 600–750 Ω/□) have low p(N2) (≈0.035–0.04, dark blue) (P-15, P-21). The R□ temperature is unstated.

**Literature.** Higher N2 fraction gives nitrogen-rich ZrNx in reactive sputtering [C-010], consistent with the direction.

**Alternatives.** Sputtering power changes the Zr flux and hence the N/Zr arrival ratio. R□ may therefore follow the N/Zr ratio rather than N2 flow itself. Power and N2 flow are confounded in the data shown.

**Standard practice.** A table of R□ against N2 flow at fixed power and temperature (P-19).

**Strongest reading.** At fixed sputtering power (shown for the 4.82 W/cm² series), higher p(N2) gives higher R□. Across powers, R□ is not set by p(N2) alone.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Fig. 7
- **Would settle it:** R□ (with its temperature) against N2 flow for each power series

### C-02: Increasing N2 flow suppresses Tc and gives non-metallic conduction

**Check.** Fig. 1 shows, for flows of 1.1, 1.5, 2, 3, 4 and 6 sccm, that zero resistance is reached at progressively lower temperature: about 2.8, 2.7 and 2.3 K for 1.1–2 sccm, none down to 1.68 K for 3 sccm (at most a ≈1–2 % downturn below about 2 K, which may be the "onset" the caption mentions), about 0.1 K for 4 sccm, and none for 6 sccm. R(T)/R(90 K) at 5 K rises from about 1.1 to about 1.65. This is plainly shown for one series. Power and temperature for this series are not stated. The 4 and 6 sccm curves agree within about 0.05 above 1.5 K yet end in opposite ground states (P-18); they are distinguishable, so they are not the same data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: T−1/4 gives the most extended linear regime

**Check.** I digitized the 3D-Mott curve in Fig. 5 and replotted it. Linear fits give R² = 0.9984 for ln R against T−1/4, 0.9885 against T−1/2, and 0.9447 against 1/T, so among the three forms shown the ranking is as stated. Two notes. The data span 5.0–48.9 K, not the 15–50 K of the caption (see C-06). And ln R against ln T, a form the paper does not test, is equally linear (R² = 0.9986; see C-04) (P-24).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Transport is 3D Mott variable-range hopping

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" … "We therefore identify 3D Mott VRH as the dominant conduction mechanism between 15 K and 50 K." (Abstract; Sec. III p. 5)

**Internal evidence.** The only evidence is that ln R is close to linear in T−1/4 (Figs. 5–6). The fitted T0 values are what decide whether this is hopping.
- Fig. 7 and the text give T0 ≈ 10⁻⁵–10⁻¹ K; my digitized range is 5.6×10⁻⁵ to 0.68 K. The Fig. 5 slope gives T0 = 0.054 K.
- The measurements are at 5–50 K, so T0/T is 10⁻⁶ to 10⁻¹, and the Mott exponent (T0/T)^(1/4) is 0.03–0.6.
- The resistance changes are correspondingly small. In Fig. 5, R(5 K)/R(50 K) = 1.15. Over 15–50 K the change is about 6 %, and the lowest-T0 films would change by only about 1 %.
- The paper does not comment on T0 being far below the measurement temperature (P-14).

**Literature.** The Mott hopping distance is R_hop = (3/8)ξ(T_M/T)^(1/4), and "the criterion for the Mott VRH conduction, Rhop,Mott / ξ > 1" must be satisfied over the fit range [C-001]. In that study, a film with T_M = 1250 K was already "slightly too small to meet the Mott criterion" [C-001]. Here R_hop/ξ = (3/8)(T0/T)^(1/4):
- 0.12 at 5 K and 0.07 at 50 K for the Fig. 5 film;
- at most 0.23 (T0 = 0.68 K at 5 K) for any film in Fig. 7;
- down to about 0.01 for the lowest-T0 films.

Meeting the criterion would need T0/T > (8/3)⁴ ≈ 51, that is T0 above about 250–2500 K over the stated windows. That is about 2.5 to 7.5 orders of magnitude above the fitted values. The corresponding hopping energy (1/4)kT(T0/T)^(1/4) would be below 0.15 kT, so there is no thermally activated hop. In granular conductors as well, VRH applies only when the hopping length exceeds the grain size; once it does not, "the VRH picture does not work anymore" [C-002].

**Alternatives.** Quantum corrections in a disordered or granular metal: σ(T) = a + b ln T is observed in metallic granular films [C-002]. For Fig. 5, ln R against ln T gives R² = 0.9986 (5–49 K) and 0.9980 (15–49 K), indistinguishable from the Mott form (0.9984, 0.9985). Weak-localization and interaction corrections are the same family. The paper excludes none of these (P-7, P-24).

**Standard practice.** Check the Mott criterion (P-23) [C-001]. Resolve the exponent, e.g. with w = −d ln R/d ln T (P-24; my unverified judgement). Measure magnetoresistance. Show R diverging as T → 0; the 6 sccm film instead saturates at R/R90K ≈ 6 below about 0.1 K (Fig. 1).

**Strongest reading.** Over 5–50 K the resistance of the more resistive films rises weakly on cooling, by a few to about 15 %, and the rise can be parametrized by ln R ∝ T−1/4 (or equally by ln T). The fitted parameters lie far outside the regime in which Mott VRH applies, so the data are not evidence of hopping between localized states.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5; Fig. 7; Sec. III p. 5 (T0 ∼10⁻⁵–10⁻¹ K); C-001; C-002
- **Would settle it:** the reduced activation energy w(T) for each film down to the lowest temperature, together with the Mott criterion R_hop/ξ evaluated from the fitted T0 and magnetoresistance

### C-05: High-temperature disordered-metal regime

**Claim (verbatim).** "At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence characteristic of a disordered metallic regime. … The data in this temperature range are best described by a monotonic, metallic–like conduction model rather than activated or hopping–based transport." (Sec. III, p. 4)

**Internal evidence.** No figure shows 150–250 K data with a model comparison. The only data in that range are in Fig. 6, plotted against T−1/4. There, the top panel's resistance still rises on cooling (dR/dT < 0, not metallic in sign), and the middle panel has a minimum near 75 K. The "metallic–like conduction model" is not named or shown, and neither is the crossover "between approximately 150 K 50 K" (P-9, P-17).

**Literature.** Not applicable.

**Alternatives.** Not assessable without the fits.

**Standard practice.** Show the data and the competing fits.

**Strongest reading.** Above about 150 K the resistance varies weakly with temperature.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 4; Fig. 6
- **Would settle it:** R(T) from 50 to 300 K with the named model fitted

### C-06: Fit window and the obscured region below 15 K

**Claim (verbatim).** "This window is the focus of the present analysis: at higher temperatures the films behave as disordered metals, while below ∼15 K the intrinsic hopping behavior is obscured by resistance saturation or the onset of superconductivity." (Sec. III, p. 4)

**Internal evidence.** The window is given inconsistently:
- 15–50 K in the text, the Fig. 5 caption and the Fig. 8 text;
- 5–50 K in the Fig. 7 caption.

The Fig. 5 axes run to T−1/4 = 0.67 and 1/T = 0.2 K−1, that is down to 5 K, and the data stay linear there. The fits in Fig. 6 (top and middle panels) follow the data down to T−1/4 ≈ 0.76 (about 3 K), with the departures at the high-temperature end. So the figures show no obscuring below 15 K for the films plotted. Which window produced the T0 values of Figs. 7 and 8 cannot be determined (P-10, P-15, P-21).

**Literature.** Not applicable.

**Alternatives.** Different films may need different windows. The paper does not say which films were fitted where.

**Standard practice.** State the fit window per film, and show that T0 is robust to it (P-10).

**Strongest reading.** Fits were made over windows somewhere between 3–5 K and 50 K. The 15 K lower bound is not what Figs. 5–7 show.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 axes and caption; Fig. 6; Fig. 7 caption; Sec. III pp. 4–5
- **Would settle it:** the fit window for each film and T0 refitted over a common window

### C-07: VRH range narrows with deposition temperature (Fig. 6)

**Claim (verbatim).** "As shown in Fig. 6, room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 K, while films deposited at 250 ◦C deviate from VRH behavior below ∼ 8 K. Films deposited at 500 ◦C show little evidence of 3D Mott VRH above 1.9 K" (Sec. III, p. 5)

**Internal evidence.** The Fig. 6 panels carry no deposition-temperature labels. Reading them in the text's order (top room temperature, middle 250 °C, bottom 500 °C), the figure does not match the description.
- Top: the line follows the data from T−1/4 ≈ 0.45 to 0.76, i.e. about 24 K to 3 K. It departs only above about 25 K, not "down to ∼15 K".
- Middle: the data follow the line for T−1/4 ≳ 0.55 (T ≲ 11 K). They depart at higher T, through a minimum near 75 K. They do not "deviate … below ∼8 K".
- Bottom: ln R changes by under 0.01 (under 1 %) from 1.9 to 300 K, with a minimum near 43 K. The fitted line is almost flat (T0 of order 10⁻⁹ K), which is a metallic film, as the text says.

The caption's "ZrN15 data was smoothed" uses a sample name that is defined nowhere; the smoothing method is not given (P-8, P-17).

**Literature.** Not applicable.

**Alternatives.** A different panel order. No order makes "deviate below 8 K" match a panel whose departures are all on the high-T side.

**Standard practice.** Label the panels; mark the fit windows; state the smoothing method.

**Strongest reading.** Three films show progressively weaker low-temperature resistance rises, the last almost temperature-independent. This would fit less disorder at higher growth temperature if the panel order is as the text implies.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Sec. III p. 5
- **Would settle it:** a labelled Fig. 6 with R□, growth temperature and fit window per panel

### C-08: Higher deposition temperature reduces disorder

**Claim (verbatim).** "This change indicates a reduction in disorder with increasing deposition temperature, consistent with prior growth studies in which lower deposition temperatures lead to more insulating behavior under otherwise comparable conditions.28,29" (Sec. III, p. 5)

**Internal evidence.** The only evidence is Fig. 6, which is unlabelled (C-07). No XRD, SEM or R□ is shown for the heated films.

**Literature.** Ref. 28 reports, for MBE ZrN on GaN, "decreasing superconducting critical temperature … as the deposition temperature is reduced" and "metallic to dielectric behavior with colder deposition" [C-008]. That is the same direction, in a different growth method, measured optically. Ref. 29 could not be read [C-009].

**Alternatives.** Heating also changes nitrogen incorporation, oxygen uptake and stress. These are not measured.

**Standard practice.** Structural and compositional data for the heated films (P-12, P-27).

**Strongest reading.** Heated films are more metallic. This agrees in direction with MBE ZrN, but "reduction in disorder" is not measured independently.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 6; C-008; C-009
- **Would settle it:** XRD, SEM and composition for films grown at room temperature, 250 °C and 500 °C

### C-09: T0 increases monotonically with R□ over four orders of magnitude

**Claim (verbatim).** "T0 increases monotonically with increasing R□." (Sec. III) and "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude." (Abstract)

**Internal evidence.** Fig. 7 shows 25 room-temperature films. The fitted T0 rises from about 6×10⁻⁵ K at 15 Ω/□ to 0.4–0.7 K at 670–750 Ω/□, a span of about 4.1 decades in T0 over about 1.7 decades in R□. The rank correlation is clearly positive. Individual points are not monotonic: at about 130 Ω/□, T0 values of 1.1×10⁻³ and 3.5×10⁻³ K; at 208–214 Ω/□, 2.0×10⁻³ and 1.0×10⁻² K; at 600–690 Ω/□, 0.06–0.7 K. "Monotonically" therefore describes the trend, not each film. No T0 uncertainties are given (P-3), and the fit window is uncertain (C-06). As an empirical correlation between a fit parameter and R□ the claim holds. What T0 means is judged in C-04 and C-11. Both quantities come from the same R(T) curves: a film with higher resistance and a stronger upturn yields both larger R□ and larger slope.

**Literature.** Not needed for the correlation.

**Alternatives.** Not relevant to the existence of the correlation.

**Standard practice.** T0 uncertainties and a stated window (P-3, P-10).

**Strongest reading.** The fitted T0 rises with R□ by about four decades, with up to about 5× scatter at fixed R□.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-10: T0 range ∼10⁻⁵ to ∼10⁻¹ K

**Claim (verbatim).** "Across the dataset, T0 varies by nearly four orders of magnitude, from ∼ 10−5 to ∼ 10−1 K" (Sec. III, p. 5)

**Internal evidence.** Digitized Fig. 7 runs from 5.6×10⁻⁵ to 0.68 K, about four decades, as stated. But both stated endpoints are low: the data run from about 10⁻⁴·³ to about 10⁻⁰·² K (P-15).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Quote the plotted range.

**Strongest reading.** T0 spans about four decades, from about 6×10⁻⁵ to about 0.7 K.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** the tabulated T0 values

### C-11: Larger T0 means shorter localization length, i.e. disorder-driven localization

**Claim (verbatim).** "Within the Mott VRH framework, larger values of T0 correspond to reduced localization lengths, making the scaling with R□ consistent with disorder-driven l1 ocalization." (Sec. III, p. 5)

**Internal evidence.** Within Mott theory T0 = 18/(kB N(EF) ξ³) [C-001], so larger T0 does mean smaller ξ at fixed density of states. But the framework does not apply to these films (C-04). With T0 ≤ 0.7 K and a metallic density of states, the implied ξ would exceed the 200 nm thickness, the 20–35 nm column widths and the hopping length itself (R_hop/ξ < 0.25). That is the opposite of localization.

**Literature.** The relation T0 ∝ 1/(N(EF)ξ³) and the criterion R_hop/ξ > 1 [C-001].

**Alternatives.** A larger fitted "T0" from a steeper weak-localization or granular-metal upturn in more resistive films [C-002].

**Standard practice.** Compute ξ from T0 and an estimated N(EF), and check it against the sample dimensions (P-23).

**Strongest reading.** More resistive films show steeper low-T upturns.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 7; C-001; C-002
- **Would settle it:** ξ and N(EF) estimated from T0, compared with the film and column dimensions

### C-12: Superconducting samples fall on the same trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films" (Sec. III, p. 5)

**Internal evidence.** Fig. 7 marks power density and p(N2) but not which films are superconducting. The reader cannot see whether superconducting films follow the trend. The Fig. 8 set (superconducting films) does not match Fig. 7 (see E-01: 11 squares at 3.29 W/cm² against 5 in Fig. 7; T0 ≈ 0.1 K triangles in Fig. 8, none in Fig. 7) (P-17).

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** Mark the superconducting films in Fig. 7.

**Strongest reading.** Not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Fig. 8
- **Would settle it:** Fig. 7 with superconducting films marked, and a list showing the same films in Figs. 7 and 8

### C-13: A common disorder-controlled electronic landscape

**Claim (verbatim).** "indicating that superconductivity emerges from a common disorder-controlled electronic landscape rather than from a distinct transport regime." (Sec. III, p. 5)

**Internal evidence.** It depends on C-12 (not shown) and on reading T0 as localization (C-04, contradicted). The phrase "common disorder-controlled electronic landscape" is too vague to test as written. It would become testable if stated as, for example, "superconducting and non-superconducting films share the same T0–R□ relation within uncertainty".

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** As for C-12.

**Strongest reading.** None beyond C-09.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-12, C-04
- **Basis:** paper: Fig. 7
- **Would settle it:** the marked Fig. 7 and a fitted comparison of the two subsets

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (C-11, C-13, E-02, E-04, E-07, F-03); C-09 (E-01, E-07); C-01, C-02 (F-01, F-02)
- Registry changes made in this phase: none
