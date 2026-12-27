# Group B: Magnetotransport observations

### B-01: Current reversal removes thermal contributions

**Check.** Taking the difference of voltages for ±I (DC reversal, 105 µA, with a settling delay; SI-1) removes signals even in current, such as Joule-heating-driven spin Seebeck and anomalous Nernst voltages, and keeps the linear-response MR. This is standard practice and the description is adequate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard ±I difference method, adequately described; removes thermoelectric voltages even in current.

### B-02: CoO/Pt as a "pure spin-current system"

**Claim (verbatim).** "As a reference, we first investigate the SMR in the pure spin-current system CoO(5 nm)/Pt(2 nm)" (p. 6)

**Internal evidence.** Asserted. No measurement separates spin from orbital contributions in CoO/Pt. The paper's own background citations ([12], [13], titled "...orbital Hall effect in 4d and 5d transition metals" and "Giant Orbital Hall Effect in Transition Metals") concern large orbital Hall effects in metals such as Pt.

**Literature.** Salemi & Oppeneer [C-005] (paper ref. [7]) "predict a rather small OHC in sp metals, but a much larger OHC in d-band metals", Pt among them, and show that the OHC stays finite without SOC. Ref. [21] [C-008] itself states that Pt "generates spin current via the spin Hall effect mechanism", the same assumption, not a test of it.

**Alternatives.** An orbital current from Pt reaching CoO directly (tCu = 0) or across a thin Cu layer would contribute to what the paper calls the "Pt-related spin contribution", so the spin/orbital separation by layer (D-01) would not be a separation by angular-momentum type.

**Standard practice.** Labelling Pt as a spin source is conventional in SMR work, and the small CoO/Pt hysteretic MR (≈ 0.002 % at 200 K in [C-008]) shows that whatever Pt generates couples weakly to CoO. A direct test (e.g. a Pt-thickness series, or a heavy metal with a different OHC/SHC ratio) is what P-23 asks for.

**Strongest reading.** CoO/Pt is a conventional SMR reference whose MR coupling to CoO is weak; that it carries only spin current is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; paper: refs. [12], [13]; C-005
- **Would settle it:** a Pt-thickness dependence at fixed tCu, or replacing Pt by a heavy metal with a different orbital-to-spin Hall ratio.
- **Summary:** "Pure spin-current" is assumed; theory the paper cites predicts sizable orbital Hall currents in Pt.

### B-03: CoO/Pt signal consistent with earlier measurements

**Check.** Fig. 2(b) shows a ≈ ±10 mΩ sinusoid with maximum near 45° and small hysteretic deviations near 90° and 270°, the same shape and phase as CoO/Pt at 200 K and 11 T in Ref. [21], Fig. S4(a) [C-008] (sinusoid ≈ ±0.005 %, max near 45°). The sign attribution of the hysteretic part to "negative SMR" follows [29, 33] (not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-008
- **Summary:** Fig. 2(b) matches the shape and phase of CoO/Pt angular scans at 200 K, 11 T in Ref. [21].

### B-04: Sinusoidal background not tied to the Néel vector

**Check.** Ref. [21] (arXiv version) [C-008] separates the two components and states that "the sinusoidal signal likely arises as an artifact due to MR contributions from the Cu layer and is not of magnetic origin", and its Fig. S6 tracks the sinusoid with field. That supports this sentence. It also bears directly on D-02, D-05 and B-05: in the authors' earlier work the sinusoid was assigned to the Cu layer itself, not to CoO.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** Ref. [21] states the sinusoid is likely a non-magnetic artefact from the Cu layer; the citation supports the sentence.

### B-05: Sign reversal of the transverse sinusoid with tCu

**Claim (verbatim).** "For the transverse component (Figs. 2(c) and (d)), the sinusoidal signal reverses sign as tCu increases: at tCu = 0 nm, Rxy exhibits a maximum when H ∥ [110] (α = 45◦ ); at tCu = 3 nm, the sinusoidal component nearly vanishes ... and at tCu = 6 nm, a minimum replaces the initial maximum at the same angle." (p. 6)

**Internal evidence.** Fig. 2(b–d) and Fig. S1(a,d,g) show exactly this: maximum ≈ +10 mΩ at 45° for 0 nm; a flat, hysteresis-dominated trace for 3 nm; a minimum ≈ −10 mΩ at 45° for 6 nm. Fig. S1(h) (25 nm) has the same phase as 6 nm. The 6 nm trace has unequal minima (−10 at 45°, −6 at 225°), indicating an additional odd-in-angle component that is not discussed, but the sign change of the even sin2α part is unambiguous. Geometry check: the in-plane rotation with α measured from jc gives ρxy ∝ sin2α for any uniaxial MR (SMR, OMR, or ordinary/anisotropic MR of the metal), so the symmetry is allowed for all candidate mechanisms. Fig. 2(b–d) and S1(a,d,g) are evidently the same traces; they are the same samples, so this is expected.

**Literature.** Not needed for the observation.

**Alternatives.** None for the observation; the interpretation is in Group D.

**Standard practice.** One device per thickness (P-17); the sign change spans 0 → 6 nm over several samples, so a single-sample artefact is unlikely to produce it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b–d); paper: Fig. S1
- **Summary:** Fig. 2 and S1 clearly show the sin2α component changing sign between 0 and 6 nm Cu, near-zero at 3 nm.

### B-06: Monotonic evolution of the sinusoid, zero near 3 nm

**Claim (verbatim).** "the positive sinusoidal amplitude decreases monotonically with increasing tCu , vanishes near tCu ≈ 3 nm, and transitions to a progressively stronger negative amplitude for tCu > 3 nm." (p. 6)

**Internal evidence.** Fig. 3 (read at 300 dpi, ±0.1 × 10⁻³): sinusoid +0.1, +0.1, +0.05, ≈ 0.0, −0.3, −7.1, −5.25 for 0, 1, 2, 3, 4, 6, 25 nm. "Decreases monotonically" holds within reading error for 0–6 nm; "progressively stronger negative" holds from 3 to 6 nm but not to 25 nm (−5.25 is weaker than −7.1). The 5 nm sample, whose trace is in Fig. S1(f), is missing from Fig. 3 without explanation (P-18). The text elsewhere places the zero at "2 − 3 nm" (p. 8), a minor inconsistency. In raw traces (Fig. S1(b,c)) the 1–2 nm samples are dominated by large hysteretic switching (±45, ±31 mΩ), so the sinusoid there is a small residual whose extraction depends on the separation procedure (not described; P-7, P-9).

**Literature.** Not needed.

**Alternatives.** Extraction artefacts from separating a small sinusoid from a large hysteresis (P-9).

**Standard practice.** Report all measured thicknesses and the extraction procedure.

**Strongest reading.** The sinusoid is small and positive for 0–2 nm, near zero at 3 nm, small negative at 4 nm and large negative at 6 and 25 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. S1(f)
- **Would settle it:** the 5 nm point and the fitted amplitudes with uncertainties for all eight samples.
- **Summary:** Trend holds 0–6 nm, but 25 nm is weaker than 6 nm and the 5 nm sample is omitted from Fig. 3.

### B-07: Hysteretic component reverses sign and grows with tCu

**Check.** Raw traces show the hysteretic switching sign at 1 nm opposite to the small feature at 0 nm (Fig. S1(a,b)); in absolute terms its size falls with tCu (≈ ±45, ±31, ±24, ±16 mΩ at 1–4 nm, smaller at 6 and 25 nm), while the normalised amplitude in Fig. 3 rises (0.35, 0.45, 0.9, 1.0, 2.55 × 10⁻³ at 1–6 nm; 1.9 at 25 nm). The claim as worded ("amplitude ... increases") is true of the normalised quantity in Fig. 3, and holds up to 6 nm. The decrease from 6 to 25 nm is not mentioned here but is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; paper: Fig. 3
- **Summary:** Sign reversal on inserting Cu and growth of the normalised hysteretic amplitude up to 6 nm are visible in Figs. S1 and 3.

### B-08: Amplitude extraction behind Fig. 3

**Claim (verbatim).** "we extracted the amplitudes of both the hysteretic and sinusoidal components as a function of Cu interlayer thickness from the transverse Rxy measurements." (p. 8)

**Internal evidence.** The procedure and the R̄xx values are not given (P-2, P-7). Two internal checks:

1. *Implied R̄xx.* Dividing the raw amplitudes of Fig. S1 by the Fig. 3 ratios gives the R̄xx each point implies (with the hysteresis amplitude taken as the half-step, the definition that reproduces the paper's own 3 nm sheet resistance): 1 nm 129 Ω, 2 nm 69 Ω, 3 nm 27 Ω, 4 nm 16 Ω — close to the parallel-resistor values from the paper's FS inputs (96, 48, 27, 17 Ω; calculation in this review). At 6 nm the hysteresis (half-step ≈ 8 mΩ) implies ≈ 3 Ω and the sinusoid implies ≈ 3 Ω if A is the full swing of the "A × sin²" fit (≈ 21 mΩ) or ≈ 1.5 Ω if A is the half-swing, against 9 Ω expected (7.6 Ω with the paper's measured Cu(6) and Pt(2) calibration resistivities). At 25 nm the values imply ≈ 0.7–0.9 Ω (A as full swing) against ≈ 1.1 Ω, which is consistent.
2. *Ratio test (corrected in Phase 7).* Both components of one trace share R̄xx. At 6 nm, Fig. 3 gives sinusoid/hysteresis = 7.1/2.55 ≈ 2.8. Taking A as the full peak-to-peak swing, which is what A means in the legend's "A × sin²" and in the sin² fit of Ref. [21] S5, the raw trace gives ≈ 21 mΩ / 8 mΩ ≈ 2.6, which agrees with Fig. 3; the earlier figure of 0.65–1.4 took A as the half-swing. The ratio therefore does not by itself show an inconsistency.

So the 6 nm point, the one the "OMR-dominated" comparison with CoO/Cu* rests on, implies an R̄xx about 2.5–3× lower than the paper's own resistances give, and lower than its neighbours by the same factor relative to the model; with R̄xx ≈ 8–9 Ω its hysteretic ratio would be ≈ 1 × 10⁻³, no larger than at 4 nm. The 25 nm point and the 1–4 nm points are consistent with the traces. The 5 nm sample is omitted (P-18). Error bars are smaller than the symbols and reflect repeat readings of one device, not sample-to-sample variation (P-19).

**Literature.** Ref. [21] [C-008], Supplementary S5, describes the method used there (branch shift for the hysteresis, sin2 fit for the sinusoid); the present paper does not say it used the same.

**Alternatives.** A different R̄xx (e.g. measured over a different length), a different amplitude definition at 6/25 nm, or a different device for the Fig. 3 points than for Fig. S1 could each explain it; none is stated.

**Standard practice.** State the fitting function, the separation step and R̄xx for every sample (P-7, P-14).

**Strongest reading.** Fig. 3 reproduces the raw traces for 1–4 nm and 25 nm with a consistent R̄xx; the 6 nm values imply an R̄xx about 2.5–3× below the paper's own resistances and are not reproducible from what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. S1(g,h); paper: Fig. 2(d); paper: SI-3
- **Would settle it:** the measured R̄xx for each sample and the fitted amplitudes (with the fitting procedure) for the traces in Fig. S1.
- **Summary:** Extraction and R̄xx not stated; the 6 nm values imply R̄xx ≈ 3 Ω against 7.6–9 Ω from the paper's resistances; other thicknesses are consistent.

### B-09: Systematic changes in longitudinal and transverse components

**Claim (verbatim).** "Angular-dependent magnetoresistance measurements on samples with varying Cu interlayer thickness reveal systematic changes in both longitudinal and transverse resistance components" (Abstract)

**Internal evidence.** Every angular dataset shown is Rxy (Figs. 2, 3, S1). No Rxx(α) is shown or described; Rxx enters only as the normaliser R̄xx, whose values are not given. The transverse part is established (B-05–B-07).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** An abstract claim should map to shown data (P-12).

**Strongest reading.** Systematic changes in the transverse component.

- **Headline:** no (no conclusion of the paper uses the longitudinal component; registry note)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, S1
- **Would settle it:** show Rxx(α) for the thickness series.
- **Summary:** Only transverse Rxy data are shown; the longitudinal part of the abstract statement has no data.

### B-10: 6 nm and 25 nm show very similar amplitude and functional dependence

**Check.** Functional form: Fig. S1(g,h) have the same phase and shape (sin2α minimum at 45°, hysteretic jumps near the hard axes). Amplitude: raw amplitudes differ ≈ 5× (≈ ±11 vs ≈ ±2 mΩ); normalised values in Fig. 3 are similar (−7.1 vs −5.25 × 10⁻³ sinusoid; 2.55 vs 1.9 × 10⁻³ hysteresis), i.e. ≈ 25 % lower at 25 nm. The claim holds for the normalised amplitudes as plotted, subject to the unresolved normalisation (B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(g,h); paper: Fig. 3
- **Summary:** Same functional form; normalised amplitudes in Fig. 3 within ≈25 %, though raw amplitudes differ ≈5×.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-05, B-08, B-10
- Registry changes made in this phase: none
