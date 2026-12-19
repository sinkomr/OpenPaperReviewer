# Group C: Magnetoresistance and Hall effect

### C-01: −78% non-saturating negative MR at 25 K and 120 kOe

**Claim (verbatim).** "We observed a giant non-saturating negative magnetoresistance of −78% at 25 K with an applied magnetic field 120 kOe." (p. 5)

**Internal evidence.** Fig. 4a, read from the 300 dpi crop: MR(120 kOe, 25 K) = −78 ± 2%, and the same −78% is stated in the text and the abstract (12 T). The curve is close to linear at high field: from ≈ −65% at 100 kOe to −78% at 120 kOe, a slope of ≈ 0.64 % per kOe against a mean of 0.65 % per kOe over the full range, so it does not saturate. In the paper's definition (Eq. 3) MR = ρ(H)/ρ(0) − 1, so −78% means ρ(120 kOe) = 0.22 ρ(0); the same change in the other convention used for giant effects, [R(0) − R(B)]/R(B), is 355% [C-001]. The 5, 50, 75, 100 K curves and the 150 and 200 K insets are consistent with a smooth temperature dependence (−53, −23, −16, −9, −2.0, −0.6%). MR is a ratio, so geometry factors cancel; it is one crystal, one run, with no uncertainty and no current dependence stated. The measurement is transverse (current ⟂ field, H//c).

**Literature.** Zhang et al. report −14.3% (9 T, 2 K) for pristine Cr2Se3 and >16000% (CMR convention, which is −99.4% in the paper's convention at 14 T, 2 K) for a Ti-doped crystal of the same host [C-001], so −78% is large but not exceptional for this host.

**Alternatives.** Current jetting and contact artefacts, which cannot be assessed without geometry; a thermometer lag (sweeps at fixed T are not described).

**Strongest reading.** The crystal shows a negative MR of −78 ± 2% at 25 K and 120 kOe (H//c, current ⟂ field) that has not saturated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the figure shows −78 ± 2% at 25 K and 120 kOe with no saturation

### C-02: Temperature dependence of the MR above 25 K

**Check.** Fig. 4a and its inset: −23% (50 K), −16% (75 K), −9% (100 K), −2.0 ± 0.1% (150 K), −0.6% (200 K); monotonic decrease with temperature above 25 K, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the MR falls monotonically from −23% at 50 K to −0.6% at 200 K

### C-03: The smaller MR at 5 K is due to higher resistivity

**Internal evidence.** The text says the −53% at 5 K (against −78% at 25 K) is "due to the higher resistivity of the crystal compared to 25 K". MR is a ratio to ρ(0). From Fig. 5a, ρ(5 K)/ρ(3 K) is ≈ 1.0 and ρ(25 K)/ρ(3 K) ≈ 0.96 (read ± 0.02), so ρ(0) at 5 K is only ≈ 3-6% above that at 25 K. A difference of that size in ρ(0) cannot account for a change of MR from −78 to −53% (i.e. of ρ(H)/ρ(0) from 0.22 to 0.47), and the statement is not tied to any model or measurement.

**Alternatives.** A field-dependent magnetic state at 5 K (the metamagnetic-like feature near 20 kOe in M(H) at 4 K for H//c, Fig. 2e, is the obvious candidate to test), a change in the competing positive component of Eq. 4, domain effects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 5a, p. 5
- **Would settle it:** MR and M(H) measured on the same crystal at 5, 15, 25, 35 K, with ρ(H, T) at fixed field.
- **Summary:** the 3-6% difference in ρ(0) between 5 and 25 K cannot explain −53% versus −78%

### C-04: Fit of the MR with the Khosla-Fischer form

**Internal evidence.** The curves in Fig. 4a follow the data closely from 5 to 100 K, except at 50 K, which is shown with an H^(2/3) law instead. Eq. 4 has four free parameters (a, b, c, d) for each temperature, and none of the fitted values, their uncertainties or any residuals is given; so the physical constants of Eqs. 5-6 (J, S, ρ_F) are never extracted and no check of consistency with the temperature dependence (b ∝ 1/T) is possible. The text says the fit range is 5-100 K excluding 50 K, while the caption says "Above 100 K, the data are well described by the model ... except at 50 K" (the inset curves at ≥ 150 K are −H^2 laws): the caption and the text disagree on the range.

**Literature.** The source of the form was derived for degenerate CdS with 10^17-10^19 cm^-3 carriers, reports a quantitative disagreement with the s-d calculation and offers the expression as semi-empirical [C-006]; the paper's sample has ≈ 10^22 cm^-3 holes (C-08, Fig. 4b) in a different regime.

**Alternatives.** Any smooth monotonic curve with an upward-curving positive term can be fitted by four parameters; the fit does not discriminate the s-d mechanism from others.

**Strongest reading.** The MR curves can be described by a four-parameter empirical form; the physical content of the parameters is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a and caption, p. 5; C-006
- **Would settle it:** the fitted values with uncertainties versus T, and a test of b ∝ 1/T.
- **Summary:** good descriptive fits with no parameters reported; the model is outside its derived regime

### C-05: WL, chiral anomaly and Kondo screening are ruled out

**Internal evidence.** Weak localization: the argument is that its negative MR "typically saturates at a lower magnetic field at low temperatures". An order-of-magnitude check supports the conclusion without it: the sheet conductance of a crystal 0.1 mm thick at 1 µΩ cm is 10^4 S (10 S even at 1 mΩ cm), against e²/h = 3.9 × 10^-5 S, so a WL correction of a few e²/h is below 10^-4 of the conductance even for a resistivity 1000 times larger than stated, far below −78%. Kondo: the argument is magnitude ("much stronger than that typically seen in Kondo systems") with no data. Chiral anomaly: "The absence of any detectable change in the MR with the current applied parallel to the magnetic field" is stated, but no data are shown, and the main measurement is transverse. The chiral anomaly in a topological metal is also not expected for a non-collinear antiferromagnet whose calculated bands (Fig. 6a) have no Weyl crossing at E_F.

**Strongest reading.** Weak localization is excluded by magnitude; Kondo screening and the chiral anomaly are argued against, with the decisive data not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 (no figure for the parallel-current measurement)
- **Would settle it:** MR for current ∥ field and ⟂ field on the same crystal, shown, and the temperature dependence of ρ at fixed field.
- **Summary:** weak localization is excluded by size; the other two are argued without shown data

### C-06: The MR shows strong coupling between charge transport and the magnetic state

**Claim (verbatim).** "A large, non-saturating negative magnetoresistance reaching approximately -78% at 25 K and 12 T further demonstrates strong coupling between charge transport and the magnetic state." (Abstract)

**Internal evidence.** The MR is small (−2.0% and −0.6%) and quadratic in H at 150-200 K (Fig. 4a inset), grows to −9% at 100 K and −23% at 50 K, and reaches −78% below T_N, where the magnetic order is established. A negative MR of this size has no ordinary-orbital origin: the classical orbital MR of a metal is positive, and the weak-localization size is negligible (C-05). The change tracks the temperature at which magnetic correlations develop (Fig. 2d, B-03), so the coupling of the resistivity to the magnetic state is the natural reading. It is not tested by relating MR to the magnetization (M(H) at 25 K is not measured; Zhang et al. test the scaling MR ∝ (M/M_s)² [C-001]).

**Literature.** For antiferromagnetic metals the s-d theory cited by the paper predicts positive MR below T_N [C-009]; the observed sign and size below T_N are not those of that model, as the paper states ("a separate field-sensitive process", p. 7).

**Alternatives.** Field-induced change of carrier localisation unrelated to the order; field-dependent mobility in a multiband system; none is tested, but none is needed for a statement of coupling.

**Standard practice.** MR versus M scaling, MR for both field directions.

**Strongest reading.** A very large negative MR that grows as magnetic correlations develop, with a quadratic form where it is small, shows that the resistivity is strongly coupled to the magnetic state; the mechanism is not identified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the size, sign and temperature dependence of the MR indicate coupling to the magnetic state; mechanism untested

### C-07: Positive Hall slope at 150-200 K, holes as majority carriers

**Check.** Fig. 4b: ρxy is positive and linear at 150 and 200 K (0.45 and 0.31 µΩ cm at 120 kOe, read ± 0.01), antisymmetrised by Eq. 7. The sign of the slope indicates that the net Hall response is hole-like. A separation of an anomalous Hall term is not shown; at 150-200 K, in the paramagnetic state with a linear M(H) and ρ ≈ 1 µΩ cm, it is expected to be small compared with the ordinary term, so the sign is credible [C-013 for the standard decomposition]. "Predominantly hole-like" is a sign statement for the net response of a multiband metal. Compare C-08 for the carrier density and E-02 for the ARPES view (no band at E_F).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the Hall slope is positive and linear at 150 and 200 K

### C-08: Hole concentration 1.43 × 10^22 cm^-3 at 200 K

**Internal evidence.** From Fig. 4b at 200 K, ρxy(120 kOe) = 0.31 ± 0.01 µΩ cm and the curve is linear (0.155 at 60 kOe). For a single hole band n = B/(e ρxy) = 12 T/(1.602 × 10^-19 C × 3.1 × 10^-9 Ω m) = 2.4 × 10^28 m^-3 = 2.4 × 10^22 cm^-3 (± 4% from the reading). The quoted 1.43 × 10^22 cm^-3 would need ρxy(120 kOe) = 0.52 µΩ cm, which is 70% above the plotted value, and no reading of the figure gives it. (At 150 K the same calculation gives 1.7 × 10^22 cm^-3, so the quoted value does not belong to that curve either.) Both numbers equal 0.7-1.2 holes per Cr atom (Cr density from the stated cell: 12/612.8 Å^3 = 1.96 × 10^22 cm^-3), which is a metal-like density, while the ARPES spectra show no band at E_F (E-02) and DFT gives a semiconducting cAFM state (E-04); the paper acknowledges "unusually high electrical conductivity" in Sec. III F. The sample thickness t used in ρxy = (Vxy/I)t is not stated, and the value depends on it directly.

**Strongest reading.** The Hall slope at 200 K is linear and positive; a one-band density from the plotted curve is ≈ 2.4 × 10^22 cm^-3, not 1.43 × 10^22.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b (200 K curve), p. 5
- **Would settle it:** the thickness and geometry used, and the slope fitted with its uncertainty.
- **Summary:** the plotted 200 K slope gives ≈ 2.4 × 10^22 cm^-3, not 1.43 × 10^22

### C-09: Sublinear Hall resistivity at 100 K

**Check.** Fig. 4b at 100 K: ρxy = 0.31 at 20 kOe and 0.95 at 120 kOe µΩ cm (read ± 0.01), a ratio of 3.1 against 6 for a linear curve, so the curve is clearly sublinear, with the slope falling around 40 kOe as stated. The interpretation is offered with "possibly" and "consistent with". The curve is one temperature below T*; M(H) at 100 K is linear for H//c (Fig. 2e), so an anomalous term proportional to M would not curve it. No two-band fit is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ρxy at 100 K is sublinear; the two-band reading is offered only as a possibility

### C-10: Nonlinear Hall and the third harmonic suggest multichannel, inhomogeneous transport

**Claim (verbatim).** "the nonlinear Hall response below T*, together with an anomaly in the third-harmonic electrical signal, suggests the emergence of mobility-dependent multichannel and spatially inhomogeneous transport." (Abstract)

**Internal evidence.** The Hall nonlinearity is shown at a single temperature (100 K); 150 and 200 K are linear, so "below T*" rests on one curve (C-09). The third-harmonic signal is shown in arbitrary units over 25-275 K with a minimum near 135 K and steep rises below ≈ 90 K and above ≈ 175 K (Fig. 5a inset). The paper itself states that "the present measurement does not uniquely identify the origin of the nonlinear response, since contributions from Joule heating and contact-related nonlinearities cannot be excluded" (p. 6), and no current dependence, phase or excitation amplitude is given. The abstract omits that caveat.

**Literature.** In a conductor the temperature oscillation from Joule heating makes the resistance oscillate at 2ω, so a third-harmonic voltage appears that depends on the temperature coefficient of the resistance (the principle that a conductor with temperature-dependent resistance acts as heater and sensor is stated in [C-011], abstract level; the 2ω/3ω dependence on dρ/dT is the review's own reasoning); the minimum of V(3ω) near the flat ρ(T) minimum (125-215 K, where dρ/dT ≈ 0) and its rise on both sides is what that mechanism gives. The EuB6 study [55] combines its nonlinear transport with fluctuation spectroscopy [C-014]; nothing of that kind is reported here.

**Alternatives.** Joule heating (not excluded); contact nonlinearity (not excluded); a field-dependent single-band effect for the Hall curvature; anomalous Hall contributions (C-09 argues against).

**Standard practice.** Current dependence (V(3ω) ∝ I³ for heating), phase, and the comparison with the predicted thermal signal; Hall on a dense temperature grid with a two-band fit including ρxx and MR (P-24, P-25).

**Strongest reading.** The Hall resistivity is sublinear at 100 K and linear at 150-200 K, and the V(3ω) signal has a minimum near 135 K. Whether either reflects multichannel or inhomogeneous transport is not established; the paper says so in the text.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 6, Fig. 4b, Fig. 5a inset; C-011
- **Would settle it:** V(3ω) against current amplitude (I³ scaling) and its phase at several temperatures, with the thermal prediction from dρ/dT; a global two-band fit of ρxx(H), ρxy(H) at six or more temperatures.
- **Summary:** the data show a sublinear ρxy at one temperature and a 3ω minimum; the multichannel/inhomogeneous reading is not separated from heating

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-03 to C-06, G-03), C-09 (C-10)
- Registry changes made in this phase: none
