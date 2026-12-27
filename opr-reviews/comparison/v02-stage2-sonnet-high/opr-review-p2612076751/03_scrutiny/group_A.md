# Group A: Samples and thermodynamic properties

Figure values below were read from the PDF at 400 dpi, with the reading uncertainty stated.

### A-01: Bi-flux growth

**Check.** The growth route, the charge ratio and the temperature profile are described (p. 2); a Bi-flux synthesis of this kind is routine for half-Heuslers. Phase purity is shown only by one Laue pattern (Fig. S1(b)) and EDS; no powder x-ray pattern or lattice parameter is given, and Bi-flux inclusions are not discussed. These are notes: the claim is only that the crystals were grown this way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Growth procedure stated in full; consistent with the crystals shown in Fig. S1(d).

### A-02: composition close to nominal

**Check.** Fig. S1(c) shows an EDS spectrum with Dy, Pt and Sb lines and no distinct Bi line; the quoted composition 31.3:35:33.7 is 2.0 at.% low in Dy, 1.7 high in Pt and 0.4 high in Sb relative to 33.3 each. EDS quantification typically carries an uncertainty of order 1-2 at.% for these elements, which the paper does not state. "Close to nominal" holds at that precision; it cannot distinguish a few per cent of Dy vacancies or Pt antisites, which matter for carrier density at the 10^18 cm^-3 level (of order 10^-4 per formula unit: about 1.4 x 10^22 formula units per cm^3 for a cubic cell of roughly 6.6 Angstrom, an assumed lattice parameter because the paper gives none).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within EDS accuracy; no uncertainty given, and EDS cannot test the defect level that sets the carrier density.

### A-03: antiferromagnet ordering at 2.2 K

**Claim (verbatim).** "a half-Heusler antiferromagnet that orders at 2.2 K" (Abstract; Fig. 1)

**Internal evidence.** Three independent thermodynamic signatures in one crystal: a maximum in chi(T) near 2.3 K (+-0.1 K, Fig. 1(a)); a lambda-type heat-capacity peak of about 12.5 J mol^-1 K^-1 whose top lies near 2.0 K (+-0.1 K, Fig. 1(d) inset); suppression of that peak with field and of the anomaly above about 3 T (inset); a negative Curie-Weiss temperature (A-04) and a metamagnetic anomaly at 0.8 T (A-05). The chi(T) data are shown only from 2 K, so only the maximum and two points below it are visible.

**Literature.** Rare-earth half-Heuslers of this type commonly order antiferromagnetically at a few kelvin; no reference is needed for the plausibility.

**Alternatives.** A ferromagnetic or spin-glass transition would not give a lambda anomaly that is suppressed by field together with a chi cusp and a metamagnetic step. No neutron or resonant scattering is offered, so the propagation vector is unknown; the claim does not need it.

**Standard practice.** Chi, C and field dependence on one crystal are the usual evidence (P-12). The spread of T_N between probes (2.0 to 2.3 K) is within what the definition of T_N (peak or onset) explains, but the definition is not stated (P-15).

**Strongest reading.** The crystal orders antiferromagnetically at T_N = 2.2 +- 0.2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), 1(d)
- **Summary:** chi cusp, lambda anomaly and field suppression agree on an AFM transition at about 2.2 K.

### A-04: Curie-Weiss parameters

**Claim (verbatim).** "yielding an eﬀective magnetic moment µeﬀ = 10.41 µB and a Curie-Weiss temperature θP = −14 K." (p. 2; Fig. 1(b))

**Internal evidence.** The molar Curie constant for mu_eff = 10.41 mu_B is C = 0.12505 x 10.41^2 = 13.55 emu K mol^-1, so chi = C/(T + 14 K) and 1/chi(300 K) = 23.2 emu^-1 mol Oe. The red fit line in Fig. 1(b) ends at 1/chi(300 K) = 26.5 +- 0.5 and has an intercept at T = 0 of about 1.0 +- 0.3. The plotted slope is (26.5 - 1.0)/300 = 0.085 emu^-1 mol Oe K^-1, giving C = 11.8 (+-0.3) and mu_eff = sqrt(8C) = 9.7 +- 0.2 mu_B, with theta_P about -12 K. The quoted and plotted values differ by 14% in C, well outside the reading uncertainty. The intercept is consistent (14/13.55 = 1.03). No uncertainty is quoted for either parameter.

**Literature.** none needed.

**Alternatives.** A unit or molar-mass slip in the plotted axis, a different fit range from the stated 100-300 K, or a typographical error in the text. The paper does not say which.

**Standard practice.** A Curie-Weiss fit is reported with its range and an uncertainty (P-3, P-16); here the line and the numbers do not agree.

**Strongest reading.** The data follow a Curie-Weiss law above about 100 K with an antiferromagnetic theta_P of order -12 to -14 K and an effective moment close to, but by the plot about 7% below, the Dy3+ free-ion value; the value 10.41 mu_B is not reproduced by the plotted line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); p. 2
- **Would settle it:** the fit parameters and fit range from the raw chi(T) file, with their uncertainties.
- **Summary:** Plotted 1/chi line implies mu_eff of about 9.7 mu_B, not 10.41; the sign and size of theta_P and the Curie-Weiss form stand.

### A-05: metamagnetic transition at 0.8 T

**Check.** The inset of Fig. 1(c) shows a broad maximum in dM/dB at 0.8 T (+-0.1 T) at 2 K, labelled "weak anomaly" in the text, which is a fair description. It matches the field at which the low-field MR peak occurs (about 1 T, Fig. 2) and the field at which the Hall slope changes sign (inset of Fig. 2(d)), which the paper does not point out.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** dM/dB shows a broad peak near 0.8 T in Fig. 1(c).

### A-06: M(7 T) and the crystal field

**Claim (verbatim).** "the magnetization gradually approaches saturation, reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+ , indicating a strong inﬂuence of CEF on the magnetic ground state." (p. 3)

**Internal evidence.** M(7 T, 2 K) = 5.7 +- 0.1 mu_B (Fig. 1(c)); the curve is still rising by about 0.1-0.2 mu_B per tesla at 7 T and has not saturated. The reduction relative to the free-ion saturation moment of about 10 mu_B (g J) is therefore partly incomplete saturation at 2 K and 7 T.

**Literature.** none needed.

**Alternatives.** Incomplete saturation; an antiferromagnetic residue below about 3 T; crystal-field reduction (the paper's reading). No crystal-field level scheme is fitted to chi, C or M.

**Standard practice.** A crystal-field statement is normally backed by a fit or a spectroscopic level scheme; here none is shown, and the Schottky hump (A-08) is only qualitative.

**Strongest reading.** The 2 K magnetization at 7 T is 5.7 mu_B and remains well below 10 mu_B; a crystal-field contribution is plausible but not separated from incomplete saturation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** M(B) to higher field, or a crystal-field fit to chi(T), M(B) and C(T).
- **Summary:** Moment is reduced and not saturated at 7 T; attributing the reduction to the crystal field is plausible but not shown.

### A-07: lambda anomaly confirms bulk ordering

**Check.** A 12.5 J mol^-1 K^-1 peak in C(T) (Fig. 1(d) inset) is a bulk effect by construction, since the heat capacity is a volume property; the shape and field suppression agree with A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Heat-capacity anomaly is bulk by nature.

### A-08: Schottky anomaly near 8 K

**Check.** Fig. 1(d) shows a shoulder or hump of about 5-6 J mol^-1 K^-1 at 8-10 K on a phonon background that is not subtracted. A Schottky term from crystal-field levels is the usual origin in Dy compounds, and ref. [6] is cited for similar behaviour, but no lattice-subtracted magnetic entropy, level scheme or fit is shown. "Can be attributed" is hedged; the attribution is reasonable and untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged, plausible attribution of a broad hump; not quantified.

### A-09: field suppression of order above about 3 T

**Check.** Fig. 1(d) inset shows curves at 0, 1, 2, 3 and 5 T: the peak shrinks and moves down with field, the 3 T curve has only a broad bump near 2.2 K, and the 5 T curve has none. No 4 T curve is shown, so "above approximately 3 T" brackets 3-5 T. This is the only direct evidence for the field at which the antiferromagnetic state ends, which the abstract's "crossover from the antiferromagnetic to the spin-polarized regime" relies on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** AFM anomaly gone by 5 T and strongly reduced at 3 T; the end field is bracketed to 3-5 T.

## Group A summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (F-03), A-09 (F-01)
- Registry changes made in this phase: none
