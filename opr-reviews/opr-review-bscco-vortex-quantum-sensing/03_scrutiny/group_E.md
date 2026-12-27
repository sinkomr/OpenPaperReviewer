# Group E: Noise near Tc

Re-read before judging: Sec. V (pp. 3-4); Fig. 4 and caption (p. 11, viewed at 200 and 400 dpi); Methods IX, XII, XIII; Tables I-IV; Ext. Data Figs. 12, 15 (viewed).

### E-01: Excess noise at vortices matches hopping plus jitter

**Check.** Fig. 4b inset (viewed at 400 dpi): ΔΓ1 rises from ~5 to ~30 Hz between 75 and 92 K with a smooth model curve labelled "Hop + Jitter" through the points. At 0.5 G the jitter Γ1 tail is zero by construction (Methods X), so the curve is effectively the hopping term. The agreement is shown; the curve's parameters come from the joint fit to other data, which makes this a modest consistency check.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Near-Tc peak is a distinct, delocalized channel

**Claim (verbatim).** "We note that Γ1 ≫ ΔΓ1 , which suggests that the noise peak near the critical temperature represents a noise channel distinct from the two noise sources discussed above." (Sec. V, p. 3)

**Internal evidence.** Fig. 4b: Γ1 peaks at ≈0.5 kHz near 94 K; the inset shows ΔΓ1 only from 75 to ~92 K, where it is ≤30 Hz. At those temperatures Γ1 itself is only ~10-30 Hz (main panel), so Γ1 ≫ ΔΓ1 does not hold where both are shown. At the peak (93-96 K) ΔΓ1 is not plotted. The vortex and far regions are defined from a 70 K map (Fig. 4a); near Tc the field-induced vortices may move, so the regions may not stay valid at the peak temperature. The comparison that the claim needs (Γ1 far vs Γ1 vortex at 93-96 K) is not shown.

**Literature.** [C-005] reports, at low temperature, that T1 "does not change appreciably across the vortex" in BSCCO; that is a different regime and neither supports nor contradicts a near-Tc comparison.

**Alternatives.** If the sparse field-induced vortices (density set by ~0.5 G; Fig. 4a) became mobile near Tc, their noise would also appear spatially uniform on average, so delocalization alone does not separate a new channel from mobile vortices. The paper's stronger argument is quantitative: Table IV shows that field-induced vortices alone give a 0.5 G peak "3-6 times too low" (E-05).

**Standard practice.** A spatial argument should show the region-resolved rates at the temperatures in question, with the region masks re-derived or justified there (P-43).

**Strongest reading.** At 0.5 G the noise excess at vortex sites below 92 K is small (≤30 Hz) compared with the ~500 Hz peak that appears at 93-95 K; together with E-05 this favours a channel not tied to the field-induced vortices. Direct evidence that the peak itself is spatially uniform is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b and inset; Fig. 4 caption; Table IV
- **Would settle it:** Plot Γ1 in the vortex and far regions separately through 92-97 K, with the vortex positions re-imaged near Tc.

### E-03: Peak shift and amplitude vs field

**Claim (verbatim).** "The amplitude of the excess noise peak decreases slightly with field, and the peak lies just below 𝑇𝑐 at zero field and shifts downward by ∼10 K in a 129 G field." (Sec. V, p. 4)

**Internal evidence.** Fig. 4c: peak at ≈94 K at 0.5 G (Tc = 95.4 K, "just below"); at 129 G the fitted curve peaks at ≈87 K and the scattered data at 84-87 K, a shift of ≈7-9 K (Ext. Data Fig. 12b model: ≈93.5 to ≈84.5 K). Read from the offsets, the peak heights are ≈0.5, 0.55, 0.55, 0.65, 0.6 and 0.6 kHz from 0.5 to 129 G: no clear decrease within the scatter. Γ1′ is the data minus fitted hopping and jitter terms, which at 129 G make up about half of Γ1 (Fig. 3d), so the amplitude trend depends on the subtraction (P-14, P-16).

**Literature.** [C-005] reports for a BSCCO thin film that the total Γ1 peak "shifted towards lower temperatures" in field and that its magnitude is consistent with "a linear dependence on the field strength". The total Γ1 peak here also grows with field (Fig. 3d); only after subtraction is it field-independent. The paper does not discuss this.

**Strongest reading.** The subtracted peak moves down by about 7-9 K between 0.5 and 129 G and does not grow with field; a slight decrease is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 3d; Ext. Data Fig. 12b; C-005
- **Would settle it:** Peak heights and positions of Γ1′ with uncertainties that include the uncertainty of the subtracted hopping term.

### E-04: Alternatives ruled out; supercurrent fluctuations from free vortices

**Claim (verbatim).** "We rule out models that are inconsistent with our empirical observations [33, Table III], and find our data is consistent with a model of supercurrent fluctuations induced by free vortices." (Sec. V, p. 4)

**Internal evidence.** The supercurrent model fits Γ1′ at all six fields (Fig. 4c) and the 0.5 G peak (Ext. Data Fig. 15). Table III dismisses eight alternatives with one-line reasons ("Too small", "Wrong peak shape", "Many orders of magnitude too small") and ticks; no calculation or fit of any alternative is shown, except the M1/M2 variants of the paper's own model (Table IV). Observation (1) in Table III (peak shift) and (2) (amplitude not scaling with field) are properties of Γ1′, i.e. after subtracting the fitted hopping term (E-03).

**Literature.** [C-006] (opened) does predict that independent vortex diffusion gives noise ∝ nv ∝ H in the dilute limit and that a field enhances pairing-fluctuation noise near Tc, as Table III states. [C-005] interprets a field-growing Γ1 peak in BSCCO as a liquid of mobile vortices; here the total peak also grows with field (Fig. 3d), and the exclusion of "independent vortex diffusion" (Table III) rests on assigning that growth to hopping. Neither alternative is fitted to these data.

**Alternatives.** A vortex-liquid diffusion term plus critical (non-Gaussian) fluctuations at zero field, as in [C-005], is not tested quantitatively.

**Standard practice.** Excluding competing mechanisms normally requires fitting them to the same data with comparable freedom, or showing a calculation that fails (P-9, P-38, P-48).

**Strongest reading.** A free-vortex supercurrent-decay model, combined with the paper's hopping subtraction, describes the near-Tc Γ1 at all fields; the alternatives are argued against, not tested, and one of them (vortex-liquid noise growing with field) is excluded only through the subtraction.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III; Fig. 4c; Fig. 3d; Ext. Data Fig. 15; C-005; C-006
- **Would settle it:** Fit the total Γ1 near Tc with a vortex-liquid diffusion term (∝ B) plus zero-field critical fluctuations, with the same number of free parameters, and compare with the paper's decomposition.

### E-05: Field-induced vortices alone fail at 0.5 G

**Check.** Table IV: joint objective J = 231.7 (paper's model, 22 parameters) vs 355.7 (M1, 19) and 308.9 (M2, 21); Γ1 χ² at 0.5 G is 7 vs 144 and 94. Ext. Data Fig. 15 (viewed) shows M1 and M2 giving a 0.5 G peak 3-6 times too low and 1-2 K too high, while matching from 13 G up. Within the family tested the claim holds; the extra free-vortex term adds 1-3 parameters and reduces J substantially.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: BKT thermal vortices as a possible source at low field

**Check.** Offered explicitly as "one possible model", with the paper stating that "our experiments cannot quantitatively distinguish among them" (Sec. V). Treating a 500 nm BSCCO flake as quasi-2D for vortex unbinding has support in bulk BSCCO: [C-002] reports "the characteristic 2D-xy behavior" below TKT in a single crystal and [C-003] finds the "2DKT theory gives a broadly accurate description" of bulk crystals. The hedged claim is supported; its quantitative product is judged in E-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: TBKT = 91.4 K; TBKT/Tc = 0.96 consistent with literature

**Claim (verbatim).** "Adding this term to the fit for the full field-dependent dataset yields 𝑇BKT = 91.4 ± 0.5 K. The ratio 𝑇BKT /𝑇𝑐 = 0.96 (𝑇𝑐 = 95.4 K) is consistent with values measured in transport and magnetization experiments [49–51]." (Sec. V, p. 4)

**Internal evidence.** Recomputed: 91.4/95.39 = 0.958; with the end-of-screening Tc(0 G) = 96.75 K, 0.945. TBKT is a fitted parameter of a model the paper itself calls one candidate among several (E-06), so ±0.5 K is a statistical error conditional on that model. TBKT sits 2.7 K below Tm0 = 94.06 K, where the hopping model's λ(T) diverges (Methods VII), while the supercurrent model uses a bare stiffness vanishing only at TMF = 114 K (Methods IX); the two parts of the fit use different stiffness temperature scales.

**Literature.** [C-002] (bulk crystal): TKT ≈ 89.5 K, Tc ≈ 91.21 K, ratio 0.981, Tc − TKT ≈ 1.7 K. [C-003] (bulk crystal): TKT = 84 K, Tc = 86 K, ratio 0.977, "Tc − TKT ∼ 2K". [C-004] (thin films; abstract only): reports BKT behaviour but no ratio in the abstract. The paper's Tc − TBKT ≈ 4.0 K is about twice the bulk values; the ratios differ by ≈2%, i.e. ≈2 K, several times the quoted ±0.5 K.

**Alternatives.** Different Tc definitions (screening midpoint here, magnetization crossing in [C-002]) and thermometry offsets (A-03) could account for a few kelvin.

**Standard practice.** A comparison should state the difference against the combined uncertainty and the definitions used (P-52); model dependence of TBKT should be shown (P-39).

**Strongest reading.** Within the BKT-augmented model the fit gives TBKT ≈ 91.4 K, about 4 K below the screening midpoint; this is the same order as, but lower than, bulk BSCCO values (TKT/Tc ≈ 0.98).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Tables I, II; Methods VII, IX; C-002; C-003
- **Would settle it:** Report TBKT from alternative zero-field models (e.g., Gaussian or critical fluctuations) to show model dependence, and compare Tc − TBKT with the literature using a common Tc definition.

### E-08: Field-independent collapse shows the crossing mechanism

**Claim (verbatim).** "The shape of the renormalized data is independent of the applied field, showing that the temperature at which the peak appears results from the characteristic frequency associated with the supercurrent decay intersecting with the NV sensing band." (Sec. V, p. 4)

**Internal evidence.** Fig. 4e plots Γ1′/A(T) against y = 1/(τSC ω), where A(T) and τSC are both obtained from the fit to the same Γ1′, and the reference curve y/(1+y²) is the model's own functional form. A good joint fit with shared parameters will collapse by construction; the collapse checks that one parameter set serves all fields, but it cannot independently show the cause of the peak position (P-32).

**Alternatives.** Any model with a field-dependent rate crossing ω and a fitted amplitude would collapse in its own variables.

**Strongest reading.** One set of supercurrent-model parameters describes the peak at all six fields.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; Methods IX
- **Would settle it:** Change ω independently of B (e.g., measure Γ1 on both ms = ±1 transitions, or with a tilted bias field) and show the peak temperature moves as y = 1 predicts.

### E-09: Peak amplitude set by the bare superfluid stiffness

**Claim (verbatim).** "When 1/𝜏SC crosses the NV center transition frequency, we observe a peak in Γ1 whose amplitude is given by the bare superfluid stiffness." (Sec. V, p. 4)

**Internal evidence.** In the model, A(T) ∝ kBT/(μ0λ²ω) with a bare stiffness falling linearly to zero at TMF (Eqs. S23-S24); ABKT = 1.02 kHz and TMF = 114 ± 11 K are free fit parameters (Table II). No independent stiffness or penetration-depth measurement is compared. The hopping part of the same fit uses λ(T) = λ0/√(1 − (T/Tm0)⁴), which diverges at 94.06 K, below the temperature of the 0.5 G peak (≈94 K) and far below TMF; the paper does not reconcile the two.

**Strongest reading.** The model attributes the amplitude to the bare stiffness; the data fix two free amplitude parameters but do not test that attribution.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods VII, IX; Table II
- **Would settle it:** Compare the fitted 1/λ²(T) from ABKT, TMF and the geometry factor K with an independent penetration-depth measurement on BSCCO, and use one λ(T) throughout the joint model.

### E-10: Analogy with THz conductivity of underdoped BSCCO

**Check.** [C-012] (full text) measured high-frequency conductivity of underdoped BSCCO films and reports that "Just above Tc, we find that τ reflects the motion of thermally generated topological defects in the phase, or vortices", with a thermally activated free-vortex density. The citation supports the analogy as worded ("similar", "can arise").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-07 (F-07, G-01)
- Registry changes made in this phase: none
