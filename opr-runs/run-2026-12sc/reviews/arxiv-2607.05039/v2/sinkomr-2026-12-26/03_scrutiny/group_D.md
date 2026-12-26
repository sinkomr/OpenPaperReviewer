# Group D: Non-linear transport and melting

### D-01: Negative differential resistance

**Check.** Fig. 2f and M5b show a current-driven rise in conduction with negative dV/dI near ±10 nA, gone at 3 K. M6 shows one example per regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Main text p. 4, Fig. 2f, M5
- **Summary:** Visible in several traces.

### D-02: Compelling evidence for CDW throughout regime II

**Claim (verbatim).** "Together, these findings provide compelling evidence for CDW order throughout region II." (Main text p. 4)

**Internal evidence.** The non-linearity is shown at one point of regime II in Fig. 2f/M5 (n = 0.55, D = 945 mV/nm, B = 2 T) one in Fig. M6b (n = 0.73) and one followed in field in Fig. S4c. Together with the re-entrant plateaus on the dense side this supports charge localization in parts of regime II. 'Throughout' is not shown: In Fig. 4b,c, at the centres of the superconducting and re-entrant pockets, dV∥/dI stays positive beyond its peaks.

**Literature.** Negative differential resistance occurs in a GaAs Wigner solid, where it was traced to an instability of the sample together with the external circuit [C-002]; it is a sign of threshold transport, not by itself of crystalline order.

**Alternatives.** Current-induced heating across a sharp resistance onset (D-04) and circuit astability [C-002] can give similar curves; the paper gives no circuit details.

**Standard practice.** A Wigner-solid identification usually adds a threshold study with a described circuit, noise or microwave resonance (P-13, P-7). Items: P-13, P-7, P-5.

**Strongest reading.** Parts of regime II show threshold-like non-linear transport and, at higher density, re-entrant plateaus, both consistent with electron-solid order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; paper: Fig. 4b,c; C-002
- **Would settle it:** Maps of zero-bias resistance and of the threshold across the whole of regime II, with the d.c. circuit described, and a pinning resonance.
- **Summary:** Solid-like transport is shown at selected points, not throughout the regime.

### D-03: Hysteresis as first-order melting

**Claim (verbatim).** "This hysteresis is characteristic of a first-order melting transition with superheating and supercooling, providing thermodynamic evidence for a crystalline phase" (Main text p. 4, Figs. 2g,h, 4e, S10)

**Internal evidence.** Warming curves are shifted to higher temperature than cooling curves by about 0.1–0.4 K (Figs. 2g,h, 4e). A sample that lags its thermometer gives the same sign. No ramp rate, thermometer position or waiting test is given. The control (Fig. S10) shows no loop like those in the regimes: at its slope (about 0.12 kΩ/K, noise about ±0.02 kΩ) a 0.4 K offset at 2–4 K would be visible, a 0.1 K one hardly. There the control traces even seem slightly offset in the sense a lag gives (read from the page image). It does not test lag below 1 K, where the loops are. Transport hysteresis is also not a thermodynamic measurement.

**Literature.** In first-order transitions studied elsewhere the measured hysteresis grows with sweep rate and has to be extrapolated to zero rate [C-014].

**Alternatives.** Sample–thermometer lag; slow charge or domain relaxation not tied to a crystal.

**Standard practice.** Rate dependence is the basic check (P-14). Items: P-14, P-4.

**Strongest reading.** Warming and cooling traces differ where the resistance changes sharply.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g,h; paper: Fig. S10; C-014
- **Would settle it:** Repeat Figs. 2g,h and 4e at ramp rates differing by at least a factor of ten, or point-by-point with long waits; show that the loop width stays finite.
- **Summary:** Thermal lag is not excluded: no sweep-rate test, and the control does not probe the temperatures where the loops occur.

### D-04: Joule heating ruled out

**Claim (verbatim).** "This rules out a simple Joule-heating effect as the origin of the nonlinear I–V response." (Main text p. 7)

**Internal evidence.** The argument is that thresholds range from 2–3 to 20–30 nA while melting stays above 0.5 K. Heating depends on dissipated power and thermal conductance, both of which vary with the resistance, so a varying current threshold does not exclude it. The onsets in Fig. 4e also lie below 0.5 K on cooling. An estimate by this review, T_e,max ≈ (√3/2π)eV/k_B ≈ 0.1 K for V = 30 µV with diffusion cooling into cold contacts, suggests heating to 0.5 K is unlikely if the probe voltage is the whole drop; the source–drain voltage is not given.

**Alternatives.** Electron heating with a power threshold.

**Strongest reading.** Heating is not an obvious explanation; it has not been excluded by the argument given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Main text p. 7
- **Would settle it:** Threshold dissipated power against bath temperature for each regime.
- **Summary:** The stated argument does not exclude heating, although an estimate makes it unlikely.

### D-05: Zener-type breakdown ruled out by temperature

**Claim (verbatim).** "the nonlinear I–V curve disappears above the thermal melting transition, establishing a direct connection between the two phenomena. This allows us to rule out alternative mechanisms for nonlinear transport, such as Schwinger-Landau-Zener breakdown" (Main text p. 7, Fig. M5)

**Internal evidence.** Fig. M5 shows the non-linearity vanishing near 0.5 K, which ties it to the low-temperature state. It does not by itself exclude interband or gap breakdown, since a correlation gap would also close with temperature.

**Alternatives.** Zener breakdown of an interaction-induced gap that closes on warming.

**Strongest reading.** The non-linearity belongs to the low-temperature phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Main text p. 7, Fig. M5
- **Would settle it:** Field-dependence of the breakdown current compared with a Zener form and a depinning form.
- **Summary:** Ties the non-linearity to the ordered state; does not exclude gap breakdown.

### D-06: Isotropic order, unlike stripes

**Claim (verbatim).** "This observation indicates that the CDW order in these regimes is predominantly isotropic, distinguishing it from stripe order." (Methods p. 19, Fig. S18)

**Internal evidence.** Fig. S18 is at B⊥ = 0, where the ratio Rmax/Rmin falls inside regimes I–III. Elsewhere the paper says the CDW in regime II is stabilized by a perpendicular field and absent in that sense at B = 0 (p. 20), and the superconductor studied is at finite B. Anisotropy at finite B is not shown.

**Literature.** Zero-field transport anisotropy in R6G is reported in [C-003].

**Alternatives.** Current-path averaging can reduce apparent anisotropy in a resistive state.

**Strongest reading.** At B = 0 the regimes are less anisotropic than their surroundings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 19, Fig. S18
- **Would settle it:** Anisotropy maps at B⊥ = 2 T.
- **Summary:** Shown at zero field only.

### D-07: Non-linearity universal across regimes I–III

**Claim (verbatim).** "It should be noted that the non-linear transport associated with CDW order is universally observed across regimes I–III." (Main text p. 7, Figs. M6, S7)

**Internal evidence.** M6 shows one (n, D) point per regime and S7 two points outside. A map over n exists only at D = 1005 mV/nm (Fig. 4a).

**Strongest reading.** Each regime has at least one non-linear point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Main text p. 7, Figs. M6, S7
- **Would settle it:** Maps of dV/dI against (n, D) at zero and finite bias.
- **Summary:** One example per regime does not show universality.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
