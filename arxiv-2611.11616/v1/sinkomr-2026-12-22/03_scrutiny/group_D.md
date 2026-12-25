# Group D: Gate dependence

### D-01: Resistance ridge reflects gap

**Claim (verbatim).** "This elevated resistance along the CNP line directly reflects the positioning of the Fermi energy within the tunable, field-induced bandgap" (§4 p.9; Fig. 3a)

**Internal evidence.** The ridge brightens with |D|, the usual signature of gap opening in dual-gated BLG.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Resistance rises along neutrality with |D| as expected.

### D-02: Lorentzian THz response against D

**Claim (verbatim).** "the localized THz photoresponse is captured by a sharp Lorentzian profile (black dashed line) centered at this inversion-symmetric point, whereas the macroscopic DC conductance exhibits a broader Gaussian distribution" (§4 p.9; Fig. 3b)

**Internal evidence.** Seven photocurrent points, only two at negative D; the fit is plausible but its shape is not discriminated from others. DC data span only about −0.06 to 0.10 V/nm. The DC axis reads 50–92 "ms" (mS), which disagrees with the kΩ-scale resistance of Fig. 3a; µS would fit.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The THz signal falls faster with |D| than the DC conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Fit statistics, more negative-D points and corrected units.
- **Summary:** Peaked at D=0 and narrower than DC conductance; line shapes and symmetry are weakly tested, and units are wrong.

### D-03: Response up to a 15 meV gap

**Claim (verbatim).** "clear spectral signatures remain trackable up to the highest displacement field of D = −128.36 mV nm−1 , corresponding to an induced bandgap of ∆ ≈ 15 meV" (§4 p.9; Fig. 3c)

**Internal evidence.** The −128 trace is weak but clearly above zero: a low-frequency bump (Fig. 3c) and a structured I(τ) − Irec of order ±20 pA (inset). No structure above about 1.2 THz is visible at the plotted scale. The linear right axis of Fig. 3a (about 8.4 mV/nm per meV) extrapolates to about 15 meV at 128 mV/nm, although the map and caption stop near 10 meV.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-9, P-16.

**Strongest reading.** A weak, mainly low-frequency response persists at the largest D used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3c
- **Would settle it:** Log-scale spectra with noise floor and one consistent D–Δ calibration.
- **Summary:** A weak low-frequency response remains at 128 mV/nm; high-frequency signatures there are not visible.

### D-04: Line shape invariant across bandgap

**Claim (verbatim).** "the characteristic lineshape of the high-order spectrum remains fundamentally invariant across the entire bandgap sweep (i.e., M = 0, 1, . . . , 6)" (§4 p.10; Fig. 3c)

**Internal evidence.** No normalized comparison is shown. The D = 0 and −16 traces have clear bumps near 1.7 and 2.6 THz, −47 weaker ones, −70 barely one and −128 none above 1.2 THz; the low-frequency peak also moves (≈0.3–0.7 THz). Only five D values are shown, not M = 0…6.

**Literature.** No outside source needed.

**Alternatives.** The common minima near 1.15 and 2.2 THz may be a fixed instrumental response, which would mimic invariance.

**Standard practice.** P-6, P-10.

**Strongest reading.** Some minima recur at all D where signal exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Spectra normalized to their integrals with uncertainties.
- **Summary:** Peak positions and relative weights change, and high-frequency structure disappears at large D.

### D-05: Doping shifts the zero-crossing

**Claim (verbatim).** "We observe a pronounced, high-field shift in the zero-crossing threshold with increased electron doping, where the onset of the phase flip migrates from E/Emax ≈ 0.25 up to ≈ 0.48" (§4 p.11; Fig. 3d)

**Internal evidence.** For the doped state the ratio is already −0.4 at 0.39, so its first sign change (the onset) lies below 0.39; no doped point exists between 0 and 0.39. The value 0.48 is its second sign change (negative to positive, between 0.445 and 0.505). The matching crossing for light doping is near 0.39–0.40, not 0.25. The dashed guides are drawn where there are no points. The doped point at 0.39 (−0.4±0.5) is itself consistent with zero. The two settings also differ strongly in D: by the paper's formula, the marker positions in Fig. 3a give D ≈ 36 mV/nm for the lightly doped state and ≈ 104 mV/nm for the heavily doped one (n = (δDtg + δDbg) check: the positions reproduce the stated n to within about 20%), against the text's "only a slightly different bandgap setting".

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-10, P-11: two dopings, with "slightly different bandgap setting".

**Strongest reading.** The return to positive ratio moves from about 0.40 to about 0.48 between the two settings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Doped-state points between 0.05 and 0.39, and more doping levels at fixed Δ.
- **Summary:** Figure compares the first crossing of one doping with the second of the other.

### D-06: Shift caused by Pauli blocking

**Claim (verbatim).** "This trend is a direct consequence of Pauli blocking; as injected electrons fill the lower states of the conduction band, the phase space available for low-energy transitions is restricted" (§4 p.11)

**Internal evidence.** Two dopings, a bandgap that also differs, and no gate-dependent simulation in the main text. Doping also changes screening, heat capacity, resistance and contact behaviour. Fig. 3a places the heavily doped state at about three times the D of the lightly doped one (see D-05), so doping and gap change together.

**Literature.** Gate dependence of THz nonlinearity in graphene has been explained by carrier heat capacity [C-003].

**Alternatives.** Electronic heat capacity, screening of the field, series resistance: not excluded.

**Standard practice.** P-5, P-16.

**Strongest reading.** Doping changes the field dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Several dopings at fixed Δ and temperature, with simulations.
- **Summary:** Doping and D change together in Fig. 3a, so Pauli blocking is not isolated.

### D-07: Larger D removes zero-crossing

**Claim (verbatim).** "increasing the displacement field to D = −47.0 mV nm−1 (∆ ≈ 6.0 meV, blue circles in Fig. 3e) completely quenches this zero-crossing behavior across the entire field range used" (§4 p.11; Fig. 3e)

**Internal evidence.** All eight blue points lie between about 1.0 and 1.9 with none negative up to 0.65. Sampling in 0.3–0.4 is coarse (0.315, 0.405), so a narrow dip could be missed, and it is one device and one scan.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** No sign change is seen in the sampled points.

### D-08: D and gap values

**Claim (verbatim).** "At a moderate displacement field of D = −39.8 mV nm−1 (∆ ≈ 3.5 meV, red diamonds in Fig. 3e)" (§4 p.11; with §4 pp.9, Fig. 3a)

**Internal evidence.** With the paper's definition D = (δDtg − δDbg)/2 (§4 p.9), the marker positions in Fig. 3a give D ≈ +36 mV/nm for the red diamond (text −39.8: sign opposite, size about 10% lower) and +49 for the blue circle (text −47.0). Δ ≈ 3.5 and 6 meV agree with the right axis read at the marker heights, but the same linear axis gives about 4.7 meV at 39.8 mV/nm, and the two quoted pairs are not proportional (Δ rises 1.7× for D rising 1.2×).

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-9, P-16.

**Strongest reading.** The two settings have gaps of a few meV, the second somewhat larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; §4 pp.9, 11
- **Would settle it:** A single calibration table of D, Δ and n for every setting.
- **Summary:** Gap values match the marker heights, but D values differ from the markers in sign and somewhat in size.

### D-09: Gate switch

**Claim (verbatim).** "This stark suppression highlights how opening an electrostatic bandgap penalizes the non-perturbative current generation, providing a gate switch to enable or disable lightwave current acceleration and phase flips" (§4 p.11)

**Internal evidence.** Two gate settings show one with and one without sign change. That this is lightwave acceleration being switched is not shown, and the paper elsewhere says the high-order profile survives much larger gaps. The heavily doped state, at D ≈ 104 mV/nm by the Fig. 3a marker, still shows a sign change (Fig. 3d).

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** Gate setting decides whether the ratio changes sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** Intermediate D values and a second device.
- **Summary:** A gate-dependent sign change is shown; switching of lightwave acceleration is not.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
