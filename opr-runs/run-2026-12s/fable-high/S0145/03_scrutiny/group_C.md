# Group C: Magnetometry: magnetization, anisotropy constant and magnetostriction

Passages re-read for this group: abstract; p. 1 (introduction); p. 3; Fig. 4 cropped at 400 dpi; Fig. 2; SM sections S2, S7, S8; SM Table S1; SM Figs. S5, S6, S8; references [24], [25], [26], [47], [48] (see `04_references/`).

Constants used: µ0 = 4π × 10^-7 T m/A; µB = 9.274 × 10^-24 A m^2.

### C-01: Positive magnetostriction

**Claim (verbatim).** "While the films exhibit a conventional positive magnetostriction coefficient, consistent with standard in-plane easy-axis rotation under stress" (abstract)

**Internal evidence.** With the magnetoelastic energy E = (3/2) λ σ sin²θ printed on p. 3, a positive product λσ puts the easy axis along the stress. Figs. 2 and 3 show the easy axis along the stress axis under tension (σ > 0) and across it under compression (B-01), so λ > 0. The sign rests on the MOKE data and does not depend on Fig. 4(c), whose analysis fails (C-06).

**Literature.** The same sign, by the same argument, is reported for Co2FeAl on Kapton: "This positive value means that a uniaxial tensile stress along the x axis will make easier this axis" [C-001].

**Alternatives.** None: the sign follows from the direction of the induced easy axis.

**Standard practice.** Met for the sign (P-13).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; p. 3; C-001
- **Summary:** Tension makes the stress axis easy and compression makes it hard, which fixes the sign of the magnetostriction as positive.

### C-02: Ms rises under compression and falls under tension

**Claim (verbatim).** "their saturation magnetization increases under compressive strain and decreases under tensile strain" (abstract; Fig. 4(a))

**Internal evidence.** Fig. 4(a), in 10^5 A/m (read, ±0.05): 10.2 at 0 %; tensile 10.2, 9.45, 8.0 and compressive 10.05, 10.4, 11.65 at 0.03, 0.12, 0.25 %. That is −21.6 % and +14.2 % at 0.25 %, −7.4 % and +2.0 % at 0.12 %, and 0 % and −1.5 % at 0.03 %. No error bars or repeats; loops are shown for three of the seven points (SM Fig. S8).

SM Table S1 states that all SQUID data are from films deposited on convex or concave molds and then flattened. Each point of Fig. 4(a) is therefore a separate film, grown on a mold of a different radius (5 to 42 mm by the SM strain formula).

Size. The logarithmic slope at 0.25 % is d ln Ms/dε ≈ −0.216/0.0025 ≈ −86 (tension) and −57 (compression). In the paper's own calculation the moment within a magnetic state changes by at most 6 % over 4 % strain (Fig. 5b, 1.48 to 1.40 µB), a slope of about 1.4.

Absolute value. With the EDXS composition (47.1 at.% Co+Fe) and the atomic volume of the model cell (5.69³/16 = 11.5 Å³), Ms = 10.2 × 10^5 A/m is 10.2 × 10^5 × 11.5 × 10^-30 / 9.274 × 10^-24 = 1.27 µB per atom, or 2.69 µB per Co or Fe atom (3.07 for the −0.25 % film). The paper's calculations give 1.67 µB per Co or Fe atom for Co2FeAl and at most 1.57 for the Al-rich model. A stoichiometric Co2FeAl film measures 820 emu/cm³, that is 8.2 × 10^5 A/m [C-001]. A film with twice the Al content showing a larger Ms than Co2FeAl points to an error in the volume or the composition used, and the volume is what can differ from film to film.

**Literature.** SQUID response changes by several per cent with sample size, shape and orientation, and background subtraction adds errors of that order [C-006]. The paper's reference [47] measures one film on blocks of different radii [C-001].

**Alternatives.** (1) Different thickness or composition of films grown on differently curved molds. (2) Damage or oxidation on flattening, which would lower Ms in the films flattened into tension. (3) Geometry and background errors of a few per cent, enough for the 0.03 % and 0.12 % points. (4) A real strain effect. No measurement in the paper separates these (P-8).

**Standard practice.** The same film measured at each strain (P-24); otherwise thickness and area per film, repeats and uncertainties (P-16, P-19, P-22, P-23), and a control film of another composition made the same way (P-7). The claim needs one of the first two.

**Strongest reading.** Among seven separately deposited films, those flattened from convex molds at 0.12 % and 0.25 % nominal strain have higher Ms, and those from concave molds lower Ms, than the flat-deposited film. That strain causes the difference is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); SM Table S1; SM Figs. S5, S8; Table I, Fig. 5; C-001; C-006
- **Would settle it:** Ms of one flat-deposited film measured flat, bent to each curvature of both signs, and flat again, so that the film volume is fixed.
- **Summary:** Each Ms point is a different film grown on a different mold, with no uncertainties or repeats; the films differ in Ms, but strain is not shown to be the cause.

### C-03: Opposite to the behaviour commonly reported in Heusler alloys

**Claim (verbatim).** "which is opposite to the behavior commonly reported in Heusler alloys" (p. 1; references [24–26])

**Internal evidence.** The paper's own calculation for Co2FeAl gives a total moment of 5.000 µB at every compressive strain to −5 % and 5.0215 µB at +5 % (Fig. 5a): no decrease under compression, and +0.4 % at twenty times the largest experimental strain. On that calculation the conventional change of Ms at 0.25 % strain is not measurable, so a change of either sign would be unusual.

**Literature.** [24] is a DFT study of Co2FeAl under uniform strain of ±1 to ±6 %: "µCo and µFe were decreased for negative strains ... the total magnetic moment slightly increases for the positive strains" [C-003]. It supports the sign of the conventional trend for one compound, in a calculation. [25] concerns the anomalous Nernst effect of Co/Pt multilayers [C-004, abstract only]; [26] is a review of flexible spintronic sensors that does not mention Heusler alloys and discusses anisotropy and magnetostriction, not the size of Ms [C-005]. Neither reports a strain dependence of Ms in a Heusler alloy. The paper's reference [47] analyses a Co2FeAl film at stresses up to 1.15 GPa with one value of Ms [C-001]. The sentence on p. 1 that most studies of flexible Heusler films preserve the conventional behaviour has no citation.

**Alternatives.** Not applicable to a statement about the literature.

**Standard practice.** A comparison with what is "commonly reported" needs reports of the same quantity in the same kind of sample: measured Ms against bending strain in Heusler films. None is cited.

**Strongest reading.** The sign of the Ms differences is opposite to the calculated moment trend for Co2FeAl under uniform strain in [24]. "Commonly reported" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 1; Fig. 5(a); C-003; C-004; C-005; C-001
- **Would settle it:** measurements of Ms against bending strain on a stoichiometric Co2FeAl film made and measured the same way, or citations of such measurements.
- **Summary:** One of the three references, a calculation for Co2FeAl, supports the conventional sign; the other two do not concern Heusler magnetization, and no measurement is cited.

### C-04: The conventional band picture

**Claim (verbatim).** "compressive strain broadens the d bands and reduces local magnetic moments, whereas tensile strain narrows the bands and enhances exchange splitting, leading to increased magnetization" (p. 1; references [24–26])

**Internal evidence.** None; the statement is taken from the literature.

**Literature.** [24] says this for Co2FeAl under uniform strain: "The resulting smaller volume of the unit cell results in broader bands", with Co and Fe moments falling under negative strain and the total rising slightly under positive strain [C-003]. [25] and [26] do not address it [C-004, C-005]. The paper's own Co2FeAl calculation has the same sign for the site moments (Table I).

**Alternatives.** Not applicable.

**Standard practice.** The picture applies to a change of volume. A bending strain changes the volume by less than the strain itself, so the size of the conventional effect at 0.25 % is small; the paper does not say so.

**Strongest reading.** The claim as written, as a qualitative picture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Table I
- **Summary:** Reference [24] states this picture for Co2FeAl and the paper's own Co2FeAl calculation agrees in sign; the other two references cited do not address it.

### C-05: Ku quantifies the strain-dependent anisotropy

**Claim (verbatim).** "The strain-dependent anisotropy is quantified through the uniaxial anisotropy constant Ku , extracted from the hard-axis saturation field." (p. 3; Fig. 4(b))

**Internal evidence.** SM S7 and S8 give Ku = µ0 Hs Ms/2 "estimated from the SQUID data", with Hs the hard-axis saturation field. In the SQUID data (SM Fig. S8) the in-plane loops are square, so the hard axis is the film normal.

Fig. 4(b) gives Ku = 0.88, 0.505 and 0.96 × 10^6 J/m³ at 0, +0.25 and −0.25 %. With Ms from Fig. 4(a), µ0Hs = 2Ku/Ms = 1.73, 1.26 and 1.65 T. The demagnetising field µ0Ms is 1.28, 1.01 and 1.46 T, and the shape-anisotropy energy µ0Ms²/2 is 0.65, 0.40 and 0.85 × 10^6 J/m³. The plotted Ku has the size of the shape anisotropy and follows Ms.

The strain-induced anisotropy is in-plane. Its hard-axis loops are in Fig. 2 and SM Fig. S6, with saturation fields of about 8 mT (0 %), 30 mT (+0.12 %) and 58 mT (+0.25 %, extrapolated). The same formula then gives 0.5 × 0.008 T × 10.2 × 10^5 A/m = 4 × 10^3 J/m³, 1.4 × 10^4 J/m³ and 2.3 × 10^4 J/m³. These are 20 to 200 times smaller than Fig. 4(b) and rise with strain; the plotted Ku falls with tension.

**Literature.** Reference [47] works with the in-plane anisotropy field [C-001].

**Alternatives.** An in-plane anisotropy of 10^6 J/m³ needs in-plane saturation fields above 1 T; Fig. 2 excludes it.

**Standard practice.** State the axis of Hs; separate shape from strain-induced anisotropy (P-9, P-25).

**Strongest reading.** Fig. 4(b) shows the out-of-plane saturation energy of seven films, not the anisotropy that strain induces.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a, b); Fig. 2(c); SM S7, S8; SM Figs. S6, S8
- **Would settle it:** Ku from in-plane hard-axis loops of the strained film at each strain, with the axis of Hs stated.
- **Summary:** The plotted Ku, near 10^6 J/m³, matches the out-of-plane shape anisotropy; the in-plane loops give a strain-induced anisotropy 20 to 200 times smaller with the opposite trend.

### C-06: λ = 4.8 × 10^-6 from Ku against stress

**Claim (verbatim).** "Within the magnetoelastic framework, Ku ∝ λσ, yielding a positive magnetostriction coefficient for the film. The extracted value λ = 4.8 × 10−6" (p. 3; Fig. 4(c))

**Internal evidence.** Fig. 4(c) plots Ku = 0.71, 0.65, 0.50 × 10^6 J/m³ at 0.03, 0.12, 0.25 % tension, with a fitted line of negative slope. SM S8 gives Ku = (3/2) λ σ and σ = E_f ε/(1−ν²) with E_f = 234 GPa and ν = 0.3. Then Δσ = 234 GPa × 0.0022/0.91 = 566 MPa and ΔKu = −0.21 × 10^6 J/m³, so λ = (2/3) ΔKu/Δσ = −2.5 × 10^-4: negative, and 52 times the stated magnitude. The stated value would need Δσ = 0.21 × 10^6/(1.5 × 4.8 × 10^-6) = 29 GPa. The stress axis has no unit; read in units of 10 MPa its points (6.5, 26, 54) lie 16 % below the SM-formula stresses (77, 309, 643 MPa) and give λ ≈ −2.9 × 10^-4. A zero-stress anisotropy across the stress axis could account for the sign of the slope, not for its size.

The quantity fitted is not the strain-induced anisotropy (C-05).

From the in-plane loops and the paper's formulae, the anisotropy rises from 4 × 10^3 J/m³ (0 %) to 1.4 × 10^4 J/m³ at +0.12 % (309 MPa) and 2.3 to 3.0 × 10^4 J/m³ at +0.25 % (643 MPa), so λ = 2ΔK/(3σ) ≈ +2 to +2.6 × 10^-5, with saturation fields read to about ±25 %.

**Literature.** [47] obtains 14 × 10^-6 for Co2FeAl from the in-plane resonance field against stress [C-001].

**Alternatives.** None recovers the stated value from the plotted data.

**Standard practice.** In-plane anisotropy field against stress, units on axes, an uncertainty on λ (P-4, P-5, P-19, P-25).

**Strongest reading.** λ is positive (C-01) and, from the MOKE loops, of order 10^-5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4(c); p. 3; SM S2, S8; Fig. 2; SM Fig. S6
- **Would settle it:** λ re-derived from the in-plane anisotropy field of one film against applied stress, with its uncertainty.
- **Summary:** With the supplement's own formula the plotted slope gives λ ≈ −2.5 × 10^-4, not +4.8 × 10^-6, and the fitted Ku is not the strain-induced anisotropy.

### C-07: λ consistent with previous reports

**Claim (verbatim).** "is consistent with previous reports and supports the straininduced anisotropy switching discussed above" (p. 3; references [47, 48])

**Internal evidence.** The value compared is 4.8 × 10^-6 (C-06), given without uncertainty.

**Literature.** [47] reports "λCFA = 14 × 10−6" for a stoichiometric 20 nm Co2FeAl film [C-001]. [48] is a first-principles study that takes its experimental Co2FeAl value from [47] [C-002]. The stated value is 2.9 times smaller than the one experimental report cited, for a film of different composition. The sign and the order of magnitude agree. The SM also calls E_f = 234 GPa "consistent with reported values" from these references; [47] gives 243 GPa [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A statement of consistency needs uncertainties on both values (P-19).

**Strongest reading.** The sign agrees with [47]. The estimate from the in-plane loops in C-06, about 2 × 10^-5, is closer to [47] than the stated value is.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** C-001; C-002; paper: p. 3
- **Would settle it:** a re-derived λ with an uncertainty, compared with 14 × 10^-6.
- **Summary:** The cited experimental value is 14 × 10^-6, about three times the stated one; agreement is in sign and order of magnitude only, and the stated value itself does not stand.

### C-08: Reversible tuning by bending

**Claim (verbatim).** "Mechanical bending enables reversible tuning of magnetic anisotropy, coercivity, and saturation magnetization." (p. 6)

**Internal evidence.** Bending changes the anisotropy and the coercive field (Figs. 2, 3; SM Fig. S6; B-01, B-02). The SM describes the MOKE sample as deposited flat and then fixed on molds of both curvatures, measured "at both the flat as well as bend states", with domain images "from the same sample location"; an anisotropy that follows the sign of the strain on one film is indirect evidence that it is not permanent. The order of the states is not given, no loop is shown after the strain is released, and there is no cycling. SM S2 says the deformations are "within the elastic limit of the substrate, ensuring reversible strain"; that is a statement about the substrate, not a magnetic measurement. For Ms, the SQUID films were strained by deposition on a mold and flattening (SM Table S1), so Ms was never measured on a film while it was bent, and a film whose strain is fixed at fabrication cannot show reversibility.

**Literature.** None cited for it.

**Alternatives.** Irreversible changes (film damage, relaxation of the glue or substrate) are not excluded by any data.

**Standard practice.** Loops flat, bent, and flat again, and repeated cycles (P-14, P-24). The claim needs this.

**Strongest reading.** Bending changes the in-plane anisotropy and the coercivity, and on the MOKE sample the anisotropy follows the sign of the strain. A return to the flat-state loop is not shown for any quantity, and tuning of Ms by bending was not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p. 6; Figs. 2–4; SM S2, SM Table S1
- **Would settle it:** MOKE loops and Ms of one film measured flat, bent and flat again over several cycles.
- **Summary:** Bending changes anisotropy and coercivity, but no release or cycling data are shown, and Ms was measured only on films whose strain was fixed at fabrication.

### C-09: The inversion indicates a modified magnetoelastic response

**Claim (verbatim).** "This inversion indicates a fundamentally modified magnetoelastic response in the Al-rich regime." (p. 3)

**Internal evidence.** The only evidence is Fig. 4(a). The claim needs the Ms differences to be a strain effect (C-02), the conventional baseline to be established (C-03), and the difference from that baseline to be due to the Al content. The paper has no film of another composition made and measured the same way (P-7), so the role of the Al content is not tested. The quantity that measures magnetoelastic response directly, the magnetostriction, is positive and by the paper's own account conventional (C-01).

**Literature.** See C-03.

**Alternatives.** The film-to-film alternatives of C-02. Nothing excludes them.

**Standard practice.** A comparison film and a single-film strain measurement (P-7, P-8, P-12).

**Strongest reading.** Films made on convex and concave molds differ in Ms. That this reflects a modified response of the Al-rich material is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-03
- **Basis:** paper: p. 3; Fig. 4(a); SM Table S1
- **Would settle it:** the single-film Ms measurement of C-02 on this film and on a stoichiometric Co2FeAl film.
- **Summary:** The interpretation rests on Ms differences between separate films and has no comparison film of another composition.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (E-02, E-03, F-01, F-02); C-03 (F-01)
- Registry changes made in this phase: none
