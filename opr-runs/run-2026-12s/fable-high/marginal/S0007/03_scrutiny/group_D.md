# Group D: The WAL-like window, the crossover and the control

Passages re-read for this group: abstract; pp. 2, 4–6; Eqs. 8–18; Fig. 2e–h; Fig. S2; Fig. S3a; Fig. S5; Fig. S6; Table S3. Sources opened: [C-001], [C-002], [C-006] (the paper's refs. [6]/[7], [5], [47]).

A calculation used by several blocks. For B ≪ B_SF, ψ(1/2 + B_SF/B) → ln(B_SF/B), and the paper's MT expression, Eq. (14), becomes −G1·(e²/2π²ħ)·[ψ(1/2 + Bφ/B) − ln(Bφ/B)]. Since e²/(πh) = e²/(2π²ħ) and h/(8πe·lφ²) = ħ/(4e·D·τφ) = Bφ (the paper does not define Bφ; its formula source [C-002] defines it this way), this is the HLN expression, Eq. (9), with the same lφ and a prefactor of magnitude G1. Its sign is that of the data, negative; Eq. (9) as printed has the opposite sign (see D-05). From Eqs. (11)–(12), B_SF = 2kB·T·ln(T/Tc)/(π·e·D); at 82 K with ln(82/66.5) = 0.21 this is 9.4 T for D = 10⁻⁴ m²/s and larger for smaller D. The fits stop at 0.8 T, where the difference between the two expressions is below 1%. In the window where the HLN fit is made, the HLN curve and the MT part of the paper's own SF model are the same function of field.

### D-01: HLN describes ΔG(B) at 82–90 K

**Claim (verbatim).** "The ∆𝐺(𝐵) curves in the temperature range of 90–82 K are well described by the HLN model, as shown in Figs. 2(g) and 2(f), yielding excellent agreement with the experimental data." (p. 5)

**Internal evidence.** At 82 K and 90 K (the two temperatures shown) the black curves follow the points over ±0.8 T. Fig. S6b gives the residual at 82 K as within ±0.05 µS of a 2.65 µS signal, about 2%. The SI calls that residual "randomly distributed about zero"; it is not: it is exactly mirror-symmetric in B, with maxima at ±0.17 T and minima at ±0.55 T. The symmetry shows the data were symmetrized in field, which the methods do not mention, and the pattern shows a small systematic misfit. Neither changes the statement that a two-parameter HLN curve reproduces the data to about 2%. At 90 K the scatter of the points is a visible fraction of the 0.8 µS signal.

**Literature.** Not needed for the fit statement.

**Alternatives.** See D-04 for what the agreement means.

**Standard practice.** P-21, P-23: residuals are shown for one temperature, which is more than most fits in the paper receive.

**Strongest reading.** The claim as written, for the two temperatures shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two-parameter HLN curves match the data at 82 and 90 K to about 2%; the residual is structured and mirror-symmetric, not random.

### D-02: HLN fits better than a quadratic

**Check.** In Fig. 2f,g the −B² curve, fitted over the same ±0.8 T, lies above the data at intermediate fields and below it at the ends, while the HLN curve follows it; at 80 K (Fig. 2e) the two are close. The comparison is between a one-parameter and a two-parameter form (P-21), so "better" is expected, but the data are visibly sub-quadratic, which is the point made. It rules out a purely classical orbital term; it does not select among cusp-shaped forms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data at 82 and 90 K are visibly sub-quadratic; a quadratic term alone does not describe them.

### D-03: SF does not exist in the WAL window

**Claim (verbatim).** "In the narrow temperature window well above 𝑇𝑐 where SF does not exist" (Abstract)

**Internal evidence.** The paper defines the SF contribution in Eqs. (1)–(2) as the conductance in excess of the linear normal state 1/(R0 + A·T). For B08D that normal state is given in Fig. S3a: R0 = 193.89 Ω, A = 0.7606 Ω/K, fitted at 110–300 K. It predicts 256.3 Ω at 82 K and 262.3 Ω at 90 K. The measured values, read from Fig. 2h, are 234 ± 3 Ω and 255 ± 3 Ω. The excess conductance is therefore 1/234 − 1/256.3 = 0.37 mS (0.32–0.43) at 82 K and 1/255 − 1/262.3 = 0.11 mS (0.06–0.16) at 90 K: about ten and three times e²/h, and about 140 and 130 times the magnetoconductance amplitude at 0.8 T fitted with HLN at each temperature (2.65 µS and 0.82 µS). Fig. S3a shows the same thing by eye: the data leave the line below about 100 K. By the paper's own definition, SF is present throughout 80–90 K and is the largest correction there.

The second sample says the same. For B18 the paper states that "transport in the range 78–100 K is governed primarily by SF" and fits the MC with the SF model up to 100 K, T/Tc = 1.31 (Fig. S2b). The B08D window, 82–90 K, is T/Tc = 1.23–1.35. The paper thus places SF at the same reduced temperatures at which the abstract says it does not exist. Its own AL term, A_AL/ln(T/Tc), does not vanish at any temperature.

The only evidence offered for absence is that the red SF curve misses the data at 80 K (Fig. 2e). By the calculation at the head of this file, the MT part of that model with a free coefficient reproduces any HLN-shaped curve in this field range, so the miss reflects how the fit was constrained, not an absence of fluctuations.

**Literature.** [C-001] assigns a negative cusp at T/Tc < 2 to Maki–Thompson fluctuations: its size "cannot be simply attributed to the WAL effect", so "superconducting fluctuations must be contributing". Fluctuation magnetoconductance well above Tc is the expected case in the paper's own sources.

**Alternatives.** The departure from linearity could have a non-superconducting origin, since a line fitted at 110–300 K need not hold at 82–90 K. The paper does not propose one: it uses this line as G_normal in the SF fit of this same sample (SI p. 13), and Eq. (1) assigns whatever exceeds it to SF. If "does not exist" is read as "does not dominate the magnetoconductance", the statement becomes D-04 and is judged there.

**Standard practice.** P-10, P-14, P-18.

**Strongest reading.** None that keeps the premise: at 82–90 K the paper's own data and model give a non-zero SF term.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S3a legend with Fig. 2h; Eqs. 1–3; p. 3 and Fig. S2b (SF to T/Tc = 1.31 in B18)
- **Would settle it:** the excess conductance ΔG_SF(T) = 1/R − 1/(R0 + A·T) plotted through the window, for both samples.
- **Summary:** By the paper's own normal-state fit, B08D carries 0.1–0.4 mS of excess conductance at 82–90 K, and B18 is assigned to SF at the same T/Tc.

### D-04: A WAL regime where quantum interference dominates

**Claim (verbatim).** "Upon cooling below ∼ 90 K, the transport enters a WAL regime spanning approximately 80 K to 90 K. In this temperature range, the MC is well described by the HLN model, indicating that quantum interference effects dominate the low-field transport." (p. 6)

**Internal evidence.** Offered: HLN fits at two temperatures (D-01); α′ below unity (D-05); a quadratic that fits worse (D-02); a control without the feature (D-09). None separates weak antilocalization from the fluctuation contribution, and several features point away from interference.

1. Shape. The HLN curve is the low-field limit of the paper's own MT expression (calculation above). An HLN fit is an MT fit with α′ = G1.
2. Amplitude. α′ is 3.76, 0.85 and 0.15 at 80, 82 and 90 K: a factor of 25 in 10 K, continuous with the mS-scale cusp below. An interference prefactor counts channels and does not depend on temperature; a fluctuation amplitude falls as T leaves Tc.
3. Length. The fitted lφ is 21.9, 27.5 and 34.8 nm at 80, 82 and 90 K. A dephasing length shortens on warming; this one grows by 60%.
4. Dimension and units. lφ is at or below the 35 nm thickness, so the 2D formula is outside the paper's own condition, and ΔG is not a sheet conductance (C-02).
5. Background. The window carries a fluctuation excess conductance about 140 times the cusp (D-03).
6. Second sample. In B18 the same reduced temperatures are fitted with SF (D-11).

**Literature.** The paper's refs. [6]/[7] state: "The MT term has the same form as weak anti-localization in the strong spin-orbit limit but differs by a pre-factor" [C-001]. Its ref. [5]: "MT and WL contributions have similar magnetic field dependence but with opposite sign" [C-002], i.e. the sign of WAL. Its ref. [47]: "Separation of the various terms that contribute to MR is difficult" [C-006]. The introduction agrees: a cusp "is not by itself sufficient to establish a WAL origin". Both [C-001] and [C-002] separate the terms by fitting them together and tracking the coefficients; here each temperature is given to one model.

**Alternatives.** (i) The Maki–Thompson tail of the fluctuation regime: same function, amplitude falling with temperature, present only in superconducting films, as observed. (ii) Residual superconducting regions of a broadened transition. Neither is excluded (P-8, P-24).

**Standard practice.** For a tier-3 claim (P-12): a prefactor at the theoretical value and constant in temperature; lφ(T) falling as a power law; a spin–orbit field; in-plane-field or angle dependence; the cusp surviving where fluctuations are independently shown to be negligible.

**Strongest reading.** At 82 and 90 K a small negative magnetoconductance with an HLN-type field dependence is present in B08D (D-01). That it is weak antilocalization, and that interference dominates there, is not established. The paper hedges in places ("WAL-like", and HLN as "the functional form that describes it", p. 5); under that hedge the statement reduces to D-01. This sentence, the "WAL" band of Fig. 2h, the "WAL dominated regime" of SI p. 15 and Table S3 assert the mechanism without the hedge. The more economical reading, which the control supports, is the high-temperature tail of the fluctuation magnetoconductance; it strengthens the paper's main thesis and removes its secondary one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Eqs. 9, 11–14; Fig. 2e–g labels; Fig. S3a with Fig. 2h; Fig. S2; C-001; C-002
- **Would settle it:** one fit of AL + MT + HLN (the paper's Eq. 8) at every temperature with the geometry fixed, showing a temperature-independent HLN coefficient that survives when the MT term is included.
- **Summary:** HLN is the low-field form of the paper's own MT term; the amplitude falls 25-fold and lφ rises with temperature, so WAL is not distinguished from the fluctuation tail.

### D-05: α′ below unity is consistent with WAL

**Claim (verbatim).** "The extracted prefactor 𝛼′ remains below unity (0.85 at 82 K, 0.15 at 90 K) throughout this temperature range [Fig. 2(e)], consistent with transport dominated by weak antilocalization (WAL)." (p. 5)

**Internal evidence.** The two values are on the panels of Fig. 2f,g (the text cites Fig. 2e, which shows α′ = 3.76). "Below unity" is not a test of WAL. (i) The values differ from each other by a factor of 5.7 over 8 K. (ii) ΔG is the conductance of a bar of unstated length and width, so α′ is the true prefactor multiplied by an unknown geometric factor; whether it is above or below 1 depends on that factor. (iii) As printed, Eq. (9) is ΔG = +(α′e²/πh)[ψ(1/2 + x) − ln x] with x = Bφ/B; the bracket is positive for all x (0.76, 0.036 and 0.0004 at x = 0.1, 1, 10), so a positive α′ gives a positive magnetoconductance, the sign of weak localization. The data are negative. The sign convention of the equation and of the quoted α′ do not agree.

**Literature.** In the fitting formula of [C-001] the cusp term carries the coefficient (N + β_L)/2 in units of e²/(πh), N being the number of channels and β_L the Maki–Thompson strength: the two add in one term. In [C-002] the HLN coefficient "represents the number of channels participating into the conduction process". The channel number is fixed; only the fluctuation part depends on temperature.

**Alternatives.** α′ = G1 of the MT term (file header), which is expected to fall with temperature.

**Standard practice.** P-5, P-24, P-25.

**Strongest reading.** The amplitude of the HLN-shaped cusp, in units of e²/(πh) of the raw bar conductance, is 0.85 at 82 K and 0.15 at 90 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e–g labels; Eq. 9; Sec. 4.1; C-001; C-002
- **Would settle it:** α′ from the sheet conductance at several temperatures, shown to be constant at the value the HLN theory gives.
- **Summary:** A prefactor that changes 5.7-fold in 8 K, on a conductance of unknown geometry, with an equation of the opposite sign, is not a WAL criterion.

### D-06: HLN fails below 80 K

**Claim (verbatim).** "However, below 80 K, the HLN model fails to adequately describe the experimental MC. The fitted prefactor 𝛼′ exceeds unity, reaching unphysically large values, along with the drastic increase of the magnitude of ∆𝐺 from the 𝜇S scale to the mS scale." (p. 5)

**Internal evidence.** The growth of ΔG is shown: −0.82 µS at 90 K, −2.65 µS at 82 K, −6.7 µS at 80 K, −38 µS at 78 K, −3 mS at 72 K, −11.5 mS at 68 K (all at 0.8 T, read from Fig. 2). No HLN fit below 80 K is shown, and no α′ below 80 K is given. At 80 K itself (Fig. 2e) the HLN curve follows the data as well as at 82 K; what changes is that α′ = 3.76. So the "failure" is the size of the prefactor, not a misfit, and "below 80 K" has no figure behind it.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-18, P-22: show the fits the statement is about.

**Strongest reading.** The cusp grows from µS to mS on cooling through 80 K, and at 80 K an HLN fit needs a prefactor of 3.76.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b–g; p. 5; p. 6
- **Would settle it:** HLN fits, with α′ and residuals, at 78, 72 and 68 K.
- **Summary:** The growth of ΔG is shown; no HLN fit below 80 K is, and at 80 K the HLN curve still fits, with α′ = 3.76.

### D-07: SF and WAL coexist near 80 K

**Claim (verbatim).** "These observations suggest a narrow crossover region around 80 K, where SF and WAL coexist and contribute simultaneously to the observed MC." (p. 6)

**Internal evidence.** The observations are two, at one temperature and in one sample: the constrained SF curve misses the 80 K data, and the HLN fit there returns α′ = 3.76. The paper writes the sum of the two contributions as its Eq. (8) but never fits it; each curve is fitted with one model. Because the MT and HLN terms are the same function of field in this range (file header), a sum of the two cannot be decomposed from the field dependence alone; coexistence could only be shown through the temperature dependence of the coefficients with the geometry fixed. The sentence says "suggest", but Table S1 lists "Coexistence of superconducting fluctuation and WAL in BSCCO" as the first observation of this work, and Table S3 marks "Coexistence of SF and WAL: Yes" for B06C as well, for which no fit of any kind is shown.

**Literature.** [C-002] demonstrates a crossover by fitting AL, MT and WL together "with the coefficients for the latter two considered as free parameters" and following both coefficients with temperature.

**Alternatives.** One mechanism throughout, with an amplitude that falls continuously through 80 K (D-04).

**Standard practice.** P-8, P-22.

**Strongest reading.** At 80 K neither of the paper's two fits, as constrained, is satisfactory by its own criteria.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: p. 6; Fig. 2e; Eq. 8; Table S3; C-002
- **Would settle it:** the combined fit of Eq. (8) across 76–84 K with coefficients tracked against temperature.
- **Summary:** Coexistence is inferred from one temperature where a constrained fit misses; the combined model of Eq. 8 is never fitted.

### D-08: Spin–orbit origin of the WAL

**Claim (verbatim).** "The genesis of WAL may be attributed to spin orbit coupling arising from heavy Bi atoms and the broken inversion symmetry at the film surface and the film/SrTiO3 interface." (p. 5)

**Internal evidence.** No measurement bears on it: no spin–orbit field is extracted (the HLN form used has no B_SO term), and no thickness, substrate or capping dependence is shown. The paper's own control argues against strong spin–orbit scattering in this material system: the non-superconducting film, with the same elements on the same substrate, shows weak localization, not antilocalization, at 2 K (Fig. S5, SI p. 15).

**Literature.** None cited for it.

**Alternatives.** No WAL at all (D-04).

**Standard practice.** P-24: a fitted spin–orbit field, constant in temperature.

**Strongest reading.** A hedged conjecture ("may be attributed").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 5; Eq. 9; Fig. S5, SI p. 15
- **Would settle it:** an HLN fit with a spin–orbit field that is independent of temperature, and the same analysis on the control film.
- **Summary:** A conjecture with no supporting measurement; the control film of the same material shows weak localization, not antilocalization.

### D-09: The control shows no WAL-like feature

**Claim (verbatim).** "Measurements on non-superconducting control samples show no WAL-like features" (Abstract; p. 2; p. 5: "Non-superconducting control films show no such cusp")

**Internal evidence.** One control, B59g, is shown (Fig. S5; Table S3 lists one). Its magnetoresistance is shown at one temperature, 2 K, where R falls from 12 990 Ω to about 12 750 Ω between 0 and ±2 T: a positive magnetoconductance, which the SI assigns to weak localization. So at 2 K this film has a low-field feature of the opposite sign, not no feature; the main text's "no such cusp" is true only of the sign. No measurement of the control is shown between 80 and 110 K, where the feature in question occurs in the other films. The control also differs from them in more than superconductivity: 120 nm against 35–100 nm, a 3 h anneal at 830 °C, and a resistance of 2–13 kΩ with insulating temperature dependence against 7–270 Ω and metallic.

**Literature.** Not needed.

**Alternatives.** Not applicable to the observation.

**Standard practice.** P-6: a control measured under the conditions of the effect, matched in everything but the property tested; P-20: the number of controls.

**Strongest reading.** One non-superconducting, insulating film shows a positive, weak-localization-like magnetoconductance at 2 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5, SI p. 15; Table S2; Table S3
- **Would settle it:** ΔG(B) of the control at 80–110 K, on the scale of Fig. 2f,g.
- **Summary:** A single control, measured only at 2 K, shows a feature of opposite sign; nothing is shown at 80–110 K where the claim applies.

### D-10: WAL emerges only together with SF

**Claim (verbatim).** "indicating that the WAL over narrow temperature window, emerges only in conjunction with superconducting fluctuations" (Abstract)

**Internal evidence.** The inference needs the control to show that a film of this kind without superconductivity lacks the cusp at 80–110 K. The control was not measured there, and it differs in thickness, anneal and resistance by one to three orders of magnitude (D-09), so its lack of the feature cannot be assigned to the lack of superconductivity alone. The sentence is also in tension with the one before it in the abstract, which places the window "where SF does not exist": a feature cannot both require SF and occupy a window defined by their absence.

What the samples do show is an association. All three superconducting films show a negative cusp from the transition upward (Figs. 2, S2, S4); the one non-superconducting film does not show one at 2 K. A feature that appears only in superconducting films, grows continuously toward Tc and has the field dependence of the MT term is most simply a fluctuation effect. The data support "the cusp accompanies superconductivity"; they do not support calling it WAL.

**Literature.** [C-001] distinguishes fluctuations from other origins by an independent observable (susceptibility), not by a control film.

**Alternatives.** The cusp is the fluctuation term itself (D-04).

**Standard practice.** P-6, P-8.

**Strongest reading.** Among four films, the negative low-field cusp is found in the three that superconduct.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-09
- **Basis:** paper: Abstract; Fig. S5; Figs. 2, S2, S4; Tables S2, S3
- **Would settle it:** a control matched in thickness and resistance (for example the same film with superconductivity suppressed by de-oxygenation), measured at 80–110 K.
- **Summary:** The cusp accompanies superconductivity in three films of four; an unmatched control at 2 K cannot show it is WAL that needs fluctuations.

### D-11: A WAL window at 100–110 K in B18

**Claim (verbatim).** "Above 100 K, superconducting fluctuations are absent; however, a narrow crossover region between 100 and 110K still exhibits a low-field cusp in the MC, which is well described by the WAL model [Eq. (9) in the main text]." (SI p. 12)

**Internal evidence.** One HLN fit is shown, at 110 K (Fig. S2a): scattered points, a signal of 6.5 µS at 0.75 T, "α = 0.58", no lφ. The only other curve in the window, 105 K (Fig. S2f), has no fit, a sharp cusp, and an axis in mS running to −48. The zero-field conductance of B18 at 105 K is at most about 1/222 Ω = 4.5 mS (Fig. 1d ends at 100 K with R ≈ 222 Ω, still rising), and ΔG cannot be more negative than −G(0); a ΔG of −48 mS is not possible for this sample at this temperature. Either the unit or the temperature label of that panel is wrong. If the unit were µS the sequence would be −310 µS (100 K), −48 µS (105 K), −6.5 µS (110 K): a cusp falling smoothly through the "window", as for a single mechanism. "Fluctuations are absent above 100 K" is asserted; Fig. 1d shows R still curving at 100 K.

**Literature.** As for D-04 [C-001].

**Alternatives.** The fluctuation tail; or a minority phase with a higher Tc (A-01).

**Standard practice.** P-12, P-18.

**Strongest reading.** At 110 K a µS-scale cusp remains in B18 and a two-parameter HLN curve passes through its scatter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. S2a,f; SI p. 12; Fig. 1d
- **Would settle it:** corrected Fig. S2f, HLN and SF fits at 100, 105 and 110 K with residuals, and the excess conductance of B18 above 100 K.
- **Summary:** One noisy fitted curve at 110 K; the 105 K panel shows a ΔG ten times the sample's whole conductance, so its labels cannot be right.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (used by E-06, F-02), D-03
- Registry changes made in this phase: none
