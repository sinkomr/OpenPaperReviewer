# Group C: Hall analysis

### C-01: nonlinear Hall resistivity

**Claim (verbatim).** "The Hall resistivity shown in Fig. 2(c), displays a pronounced nonlinearity at low temperatures, indicative of multiband transport." (Sec. III B, p. 5, Fig. 2c)

**Internal evidence.** Fig. 2c shows only weak curvature. The 2 K and 10 K curves appear to be interchanged relative to Figs. 2d–f. Calculation: ρxx(5 T) = ρ0(T)(1 + MR) ≈ 1.25 (2 K) and 1.96 µΩ cm (10 K). With the Fig. 2c labels, tanθ = |ρxy|/ρxx = 0.248/1.25 = 0.20 (2 K) and 0.198/1.96 = 0.10 (10 K), against 0.152 and 0.127 in Fig. 2d. With the labels swapped, 0.16 and 0.127, which agrees with Fig. 2d and with σxy in Fig. 2f.

**Literature.** Nonlinear Hall in SNO/STO is reported [C-003, C-004].

**Alternatives.** Multiband conduction is the ordinary reading; a film plus substrate in parallel gives the same.

**Standard practice.** P-9. Antisymmetrisation is not described.

**Strongest reading.** ρxy is weakly nonlinear and tanθ strongly field dependent, consistent with more than one channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b–f
- **Would settle it:** Corrected legends and the raw symmetric and antisymmetric parts.
- **Summary:** Curvature is weak, and the panel labels disagree with the other panels.

### C-02: carrier densities and mobilities

**Claim (verbatim).** "At 2 K, SL5 exhibits carrier concentrations (ne and nh ∼ 1021 cm−3) and mobilities (µe and µh ∼ 104 cm2 V−1 s−1)" (Sec. III B, pp. 5-6, Fig. 2e,f)

**Internal evidence.** The two-band fit misses the data: at ±5 T the fitted σxx is ≈ 0.3×10⁸ S/m against ≈ 0.75×10⁸ measured at 2 K; at zero field 8.1 against 9.35; fitted σxy peaks at 7.5 against 6.4 (10⁷ S/m) and is ≈ 0.4 against 1.2 at 5 T. An anomalous Hall term cannot account for the misfit in σxx. Only orders of magnitude are quoted in the text; Fig. S4 is not available.

**Literature.** Comparable n ~ 10²¹ cm⁻³ is reported for SNO/STO [C-004]; that does not validate this fit.

**Alternatives.** A third channel, substrate conduction with a depth profile, or intrinsically linear MR that a two-band Drude model cannot produce.

**Standard practice.** P-13: a model should reproduce σxx and σxy before its parameters are quoted, with uncertainties (P-2).

**Strongest reading.** The order of magnitude of the mobility is suggested by the zero-field-to-half-maximum width (B of order 1 T, µ of order 1 m²/Vs); the densities are not established.

**Reply considered.** The paper states a "noticeable deviation" (p. 6) and quotes only orders of magnitude. It attributes the deviation to an anomalous Hall term, which does not act on σxx, and goes on to use n and µ (pp. 2, 4, 5), so the caveat does not lower the severity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2e,f
- **Would settle it:** A fit that describes both tensor components, for example three channels or a mobility spectrum, with uncertainties.
- **Summary:** The fit that yields n and µ does not describe the data.

### C-03: the two-band formula used

**Claim (verbatim).** "we simulated the Hall resistivity at 2 K using a standard two-band model." (Sec. III B, p. 6)

**Internal evidence.** Standard result (calculation from Eqs. 3–4 by inverting σ): ρxy = (B/e)·[(n_h µ_h² − n_e µ_e²) + (n_h − n_e) µ_e² µ_h² B²] / [(n_h µ_h + n_e µ_e)² + (n_h − n_e)² µ_e² µ_h² B²]. The printed formula has (µ_e² n_h − µ_h² n_e), which pairs each density with the other carrier's mobility, and (µ_e µ_h)H² in place of (µ_e µ_h)² H², so the two numerator terms have different units. The factor e also multiplies only part of the denominator.

**Literature.** Textbook two-carrier result (recall).

**Alternatives.** A typesetting error is possible; no code or parameters are given to tell.

**Standard practice.** P-9, P-1.

**Strongest reading.** A two-band simulation was made; the formula printed is not it.

**Reply considered.** Eqs. (2)–(4) (p. 5) state the standard two-carrier conductivity correctly, so the intended model is clear and correcting the printed line changes no conclusion by itself. Whether the simulation used the printed form cannot be told; its output is judged under C-05.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Eqs. (3)–(4)
- **Would settle it:** The simulation code and parameter values.
- **Summary:** The printed expression is dimensionally inconsistent.

### C-04: zero-field dip in derivative

**Check.** Fig. 3a,c shows a narrow dip at zero field (about 0.25 T wide at half depth) at all temperatures from 2 to 50 K. No differentiation, smoothing or antisymmetrisation procedure is given, the traces are normalised, and structures near −0.9 and −1.2 T have little or no mirror image, although dρxy/dH of an antisymmetrised signal is even in H (P-6). The claim as an observation of the plotted curves holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The dip is in the plotted curves; its origin is judged in C-06.

### C-05: simulation reproduces the structure

**Claim (verbatim).** "These simulations reflects the characteristic dip–peak-dip structure observed experimentally in the derivative of the Hall resistivity" (Sec. III B, pp. 6-7, Fig. 3d,f)

**Internal evidence.** Fig. 3c–f: the data dip is ≈ 0.25 T wide, the "with AHE" model dip ≈ 1.8 T; the data d³ central peak is ≈ 0.15 T wide, the model ≈ 1 T. The model curves have no y-axis values, and A and H0 are not given. The text cites Fig. 4(f) for Fig. 3(f).

**Literature.** None needed.

**Alternatives.** A narrow dip can come from a field-step or interpolation artefact near zero field, or magnet remanence; none is tested.

**Standard practice.** P-6: a model should be compared on the same axes with fitted parameters.

**Reply considered.** The sentence claims the dip–peak–dip structure, not its width, and Fig. 3(f) does show that sign sequence (p. 6). The claim therefore holds in that qualitative form only.

**Strongest reading.** Adding a tanh term produces a dip and side lobes of the same sign pattern, with a width several times too large.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c–f
- **Would settle it:** Fit ρxy itself with a two-band plus tanh term and show residuals.
- **Summary:** The model gives the dip–peak–dip sign pattern, but features about seven times wider than measured.

### C-06: anomalous Hall from LFO proximity

**Claim (verbatim).** "we observe a signature of anomalous Hall contribution, likely arising from proximity effect induced by LFO layers at the interface" (Abstract; p. 7)

**Internal evidence.** No loop, hysteresis or saturation in ρxy is shown. The evidence is the derivative dip, which the model reproduces only in sign pattern, not in width (C-05), whose width does not change from 2 to 50 K while the carrier response changes by more than an order of magnitude (Fig. 2b). The paper's own calculated AHC is "quite small" (E-06). The M–H data of Fig. S5 are not supplied, and the paper says LFO's own order makes disentangling hard.

**Literature.** Derivative analysis for AHE is cited to [82, 83], not checked here.

**Alternatives.** Instrument or processing artefact at zero field; a second high-mobility channel with low density (strained SNO/STO is reported to have such a carrier [C-003]). Neither is excluded. No bare-SNO Hall derivative is shown as a control.

**Standard practice.** P-4, P-5, P-6.

**Strongest reading.** There is a zero-field feature in the differentiated Hall data whose origin is not identified.

**Reply considered.** The paper hedges ("likely"), notes the disentangling problem (p. 7) and cites M–H hysteresis (Fig. S5, unavailable). Magnetism in the stack would not show that the zero-field dip is a Hall effect of SrNbO3, and the abstract and summary still report the signature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a–f, p. 7; p. 10 AHC
- **Would settle it:** The same derivative analysis, identical processing, on bare SNO on STO and on a non-magnetic underlayer.
- **Summary:** A derivative dip whose width the model does not reproduce does not identify an anomalous Hall effect.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: C-01 set to not headline (covered by D-06)
