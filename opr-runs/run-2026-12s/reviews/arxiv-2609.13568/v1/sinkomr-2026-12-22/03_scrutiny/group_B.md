# Phase 3: Group B, Normal-state transport and hopping analysis

### B-01: Mott functional form preferred

**Claim (verbatim).** "The most extended linear regime is obtained for ln R versus T −1/4, while the T −1/2 and 1/T representations exhibit systematic curvature over the same interval." (Sec. III, p. 4-5; Fig. 5)

**Internal evidence.** Refit of the digitized blue curve: rms residual in ln R 0.0016 (T^-1/4), 0.0044 (T^-1/2), 0.0097 (1/T). The axes of Fig. 5 cover 5.0 to 49 K although caption and text say 15 to 50 K. This compares only these three forms; see B-02 for others.

**Literature.** Standard linearization.

**Alternatives.** ln T or a small power fits as well (B-02).

**Standard practice.** d ln σ/d ln T analysis (P-20).

**Strongest reading.** Among the three forms tried, T^-1/4 is closest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** On values digitized from Fig. 5 the T^-1/4 form fits better than T^-1/2 or 1/T, though over 5 to 49 K, not 15 to 50 K.

### B-02: 3D Mott VRH as the mechanism

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; Sec. III; Sec. IV)

**Internal evidence.** Mott 3D VRH is R = R0 exp[(T0/T)^1/4]. The mean hop is R_hop/ξ_loc = (3/8)(T0/T)^1/4 and the hop energy W/kT = (1/4)(T0/T)^1/4; the form is derived for R_hop/ξ_loc above 1 and W above kT [C-012]; R_hop above ξ_loc is the first of the two [C-001]. Fig. 7 gives T0 from 6e-5 to 0.7 K. Even the largest, at 5 K: (0.7/5)^0.25 = 0.61, so R_hop/ξ_loc = 0.23 and W/kT = 0.15. A typical T0 = 0.01 K at 30 K gives R_hop/ξ_loc = 0.05. R_hop/ξ_loc above 1 at 5 K needs T0 above 5×(8/3)^4 = 253 K. The Fig. 5 film changes resistance by 15% from 49 to 5 K (slope 0.48 K^1/4, T0 = 0.053 K). Even the steepest film in Fig. 1 (6 sccm, R/R90K about 1.6 at 5 K) implies only T0 of about 4 K if Mott's law held from 90 K, giving R_hop/ξ_loc about 0.35 at 5 K.

**Literature.** The conditions R_hop/ξ_loc above 1 and W/kT above 1 are the usual checks of a Mott fit [C-001; C-012]. The logarithmic derivative d ln σ/d ln T is a standard way to test flat σ(T) rather than a straight-line plot [C-002].

**Alternatives.** Digitized Fig. 5 data fit σ = a + b ln T (rms in ln R 0.0011) better than T^-1/4 (0.0016), and ln R linear in T^-0.1 better still (0.0008). A logarithmic dependence is known for weakly insulating granular metals [C-013]; a 3D √T correction alone fits worse (rms 0.006). Weak localization and interaction corrections are the ordinary candidates (field background). Nothing in the paper excludes them; no magnetoresistance above Tc is shown.

**Standard practice.** Report R_hop/ξ_loc and W/kT, and discriminate against quantum corrections (P-19, P-20).

**Strongest reading.** ln R is roughly linear in T^-1/4 over 5 to 50 K, as an empirical parametrization. That is not evidence of hopping, and the films in this range behave as weakly disordered metals.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Fig. 5; C-001; C-012; C-002; C-013
- **Would settle it:** R□(T) with magnetoresistance above Tc, analysed for weak-localization and interaction corrections, with R_hop/ξ_loc reported for any VRH fit.
- **Summary:** The paper's own T0 (below 1 K) gives hop lengths far shorter than the localization length at 5 to 50 K, so Mott hopping cannot be the mechanism.

### B-03: T0 rises with R□

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude." (Abstract; Sec. III; Fig. 7)

**Internal evidence.** Fig. 7 has 25 points from T0 about 6e-5 to 0.7 K, 4.1 decades. The trend is strong but scattered: near 210 Ω/sq T0 is about 2e-3 and 1e-2 K, and the five films at 600 to 760 Ω/sq span 0.06 to 0.7 K without ordering. The text quotes 1e-5 to 1e-1 K, which does not match the figure. No fit uncertainties. T0 is the fourth power of a slope, so four decades in T0 are one decade in slope.

**Literature.** Not a literature question.

**Alternatives.** A slope that grows with resistance is also expected from quantum corrections, whose relative size scales with R□.

**Standard practice.** Fit errors and window dependence (P-3, P-7).

**Strongest reading.** The slope of ln R against T^-1/4, an empirical measure of how fast R rises on cooling, increases with R□.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** T0 with uncertainties for two fit windows.
- **Summary:** The fitted T0 correlates strongly with R□ over four decades but not monotonically, and T0 is not a hopping temperature.

### B-04: Localization governs the normal state

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state." (Sec. IV; Sec. III, p. 5)

**Internal evidence.** The text argues that larger T0 means shorter localization length. With T0 below 1 K at fit temperatures of 5 to 50 K the Mott relation does not apply (B-02), so no localization length follows; none is calculated. A correlation of a transport slope with R□, both taken from the same R(T), does not identify a mechanism.

**Literature.** See [C-001], [C-012], [C-002].

**Alternatives.** Quantum corrections in a disordered metal, or boundary tunnelling between columns. Authors might reply that weak localization is also disorder-driven localization; but the stated confirmation is the T0 scaling, and no magnetoresistance separates weak localization from interaction effects.

**Standard practice.** Independent localization evidence: magnetoresistance, diverging resistance, extracted ξ_loc and density of states (P-9).

**Strongest reading.** Disorder, as measured by R□, goes with stronger upturns on cooling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 7; C-001; C-012
- **Would settle it:** Magnetoresistance and millikelvin R(T) distinguishing localization regimes.
- **Summary:** The inference needs T0 to be a hopping temperature, which the values themselves rule out.

### B-05: Superconducting films on the same trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films" (Sec. III, p. 5)

**Internal evidence.** Fig. 7 symbols encode power and colour p(N2); superconductivity is not marked, and no table links the points to Fig. 8.

**Literature.** Not a literature question.

**Alternatives.** None to weigh.

**Standard practice.** Mark the superconducting films (P-14).

**Strongest reading.** Cannot be checked from the figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Fig. 7 with superconducting films marked.
- **Summary:** Fig. 7 does not mark which films are superconducting.

### B-06: Deposition temperature and fit range

**Claim (verbatim).** "room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 K, while films deposited at 250 ◦ C deviate from VRH behavior below ∼ 8 K." (Sec. III, p. 5; Fig. 6)

**Internal evidence.** Large T^-1/4 is low temperature. Top panel: data and fit coincide for T^-1/4 about 0.5 to 0.755 (3 to 16 K) and separate at smaller values (hotter). Middle: coincide above about 0.57 (below 9 K), separate hotter. Bottom: the fit meets the smoothed data at the cold end only. So no panel shows good agreement down to 15 K with failure below 8 K. The top and middle panels join their lines near 15 and 8 K, so the stated numbers fit if read as upper limits: agreement up to, not down to. The panels are not labelled by deposition temperature, but the conclusion holds for any assignment. The lines follow these films only below about 16 and 9 K, largely or wholly outside the stated 15 to 50 K fit window.

**Literature.** Not a literature question.

**Alternatives.** A labelling or axis error in Fig. 6 would change the reading; nothing indicates one.

**Standard practice.** Labelled panels with the fit window marked (P-14).

**Strongest reading.** The T^-1/4 lines describe these three films at the low-temperature end of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Fig. 6 with deposition temperature, fit window and a temperature axis.
- **Summary:** In all three panels of Fig. 6 the fit follows the data at the cold end and departs toward high temperature, the reverse of the statement.

### B-07: Disorder falls with deposition temperature

**Claim (verbatim).** "As the deposition temperature is increased, the temperature range over which VRH provides a good description of the transport narrows." (Sec. III, p. 5; Fig. 6)

**Internal evidence.** Fig. 6 shows one film per panel without temperature labels, flow, power or R□. If the panels are ordered 25, 250, 500 °C from the top, the top one agrees over about 3 to 16 K and the middle one below about 9 K, but the bottom resistance changes by only a few per cent, so no range is meaningful.

**Literature.** Higher growth temperature raising ZrN quality is reported for MBE films [C-006].

**Alternatives.** Nitrogen content may differ between the three films.

**Standard practice.** A series at fixed flow and power (P-16).

**Strongest reading.** The film with the smallest resistance (presumably the hottest grown) is nearly temperature independent at low T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** A deposition-temperature series with all else fixed.
- **Summary:** Three unlabelled films, no sheet resistances and unknown growth conditions do not show a trend in temperature range.

### B-08: Prior growth studies

**Claim (verbatim).** "consistent with prior growth studies in which lower deposition temperatures lead to more insulating behavior under otherwise comparable conditions." (Sec. III, p. 5)

**Internal evidence.** Citation claim.

**Literature.** The abstract of [28] reports lower Tc and a metallic to dielectric optical transition as deposition temperature falls (MBE on GaN) [C-006]. The preprint of [29] describes PLD films in which nitrogen content is varied through pressure and substrate position; no deposition-temperature study was found in it [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Cite a sputtering temperature series.

**Strongest reading.** The trend is supported by [28] in MBE films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** The passage of [29] meant, if the published version differs.
- **Summary:** Ref. 28 reports metallic-to-dielectric optics with colder MBE growth; ref. 29, read as its preprint, varies nitrogen, not deposition temperature.

### B-09: High-temperature regimes

**Claim (verbatim).** "Between approximately 150 K 50 K, the films undergo a smooth crossover from disordered metallic transport to hopping–dominated conduction." (Sec. III, p. 4)

**Internal evidence.** Apart from Fig. 6, which is unlabelled, no data or model comparison above 50 K appear; the 150 to 250 K 'metallic-like' models are not named. The hopping side rests on B-02.

**Literature.** Not applicable.

**Alternatives.** A continuous logarithmic or power-law correction with no crossover.

**Standard practice.** Show R(T) to 300 K (P-8).

**Strongest reading.** Resistance varies smoothly with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** R(T) from 3 to 300 K for representative films.
- **Summary:** No R(T) above 5 K for identified films is shown with any high-temperature model, and the hopping end of the crossover fails.

### B-10: Low-temperature saturation or superconductivity

**Claim (verbatim).** "At the lowest temperatures (≲ 15 K), several samples exhibit either a saturation of resistance or a transition into a superconducting state" (Sec. III, p. 5)

**Internal evidence.** Fig. 1 shows saturation of the 6 sccm film below about 0.1 K and transitions near 3 K, both within 'below about 15 K'.

**Literature.** Common in disordered films.

**Alternatives.** Electron heating for the saturation.

**Standard practice.** Excitation-power check (P-5).

**Strongest reading.** Supported as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Summary:** Fig. 1 shows both behaviours, at temperatures well below 15 K.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
