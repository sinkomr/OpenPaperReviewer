# Scrutiny, group C: Model and film

### C-01: Competition of two electrokinetic effects

**Check.** The linear limit U ∝ (ζ_C - ζ_B) is established for a tightly fitting sphere [C-005] and reproduces the observed reversal. Which potential drives the change is judged in B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-005
- **Summary:** Sign change between two same-sign potentials follows from U ∝ ζ_C - ζ_B.

### C-02: The model rationalizes the findings

**Claim (verbatim).** "A model coupling hydrodynamic and electrostatic interactions at both the liquid/gas and liquid/channel interfaces rationalizes these findings." (Abstract)

**Internal evidence.** Fig. 2a: one fitted Δζ per concentration reproduces most of the voltage dependence. My implementation of Eqs. (3), (4), (6) reproduces Fig. S2 (0.01 cmc: peak 0.32 mm/s at 1.07 mm, Δζ = -4.6 mV) and the Fig. 4 curves to about 10% (the Fig. 4 peak is drawn near 0.35). Against the Fig. 4 data, measured/model is 0.6 at 1.1 mm, 1.6 at 4 mm and 3.5 at 11.9 mm (0.01 cmc), and 0.4 to 4.4 (0.1 cmc). Below 2a the disagreement is larger (D-06).

**Literature.** Takhistov et al. [C-001] already combined a matched Bretherton analysis with film conductivity.

**Alternatives.** Surface conduction (C-03), disjoining pressure (C-05) and buoyancy [C-008] are omitted.

**Standard practice.** A comparison with every data set, with residuals. (P-6, P-7)

**Strongest reading.** A lubrication model with fitted Δζ accounts for the reversal and the voltage sublinearity of bubbles near L_B = 1.35 mm, and qualitatively for a maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4; C-001
- **Would settle it:** Predict Fig. 4 with independently fixed Δζ, including surface conduction, and report residuals.
- **Summary:** It captures sign and voltage trend with a fitted Δζ, not the size dependence.

### C-03: Surface conductivity neglected

**Claim (verbatim).** "We omitted here effects of surface conductivity, which appear negligible when fitting our experimental data" (p. 3)

**Internal evidence.** No comparison is shown. Eq. (S12) writes the surface effect as an added resistance, summing the two surfaces; surface conduction is a parallel path and lowers the resistance. Calculation with the paper's own l_Du = σ/(eC): at 0.01 cmc (C = 0.082 mM), ζ = -130 mV, Grahame σ = 6.7 mC/m², l_Du = 850 nm. Two faces give 2 l_Du/h0 = 8 to 35 for h0 = 225 to 49 nm. A diffuse-layer estimate (Bikerman form) gives 1.26 µm for both faces; at 0.1 cmc about 0.4 µm.

**Literature.** Bocquet and Charlaix [C-003] define the Dukhin length with this role; Stein et al. [C-004] measured surface-charge-governed conduction at low salt. Takhistov et al. [C-001] identified film conductivity as a main mechanism for this very geometry.

**Alternatives.** A free Δζ per concentration can absorb the error at one bubble length, which is why the Fig. 2a fits can look good.

**Standard practice.** An explicit Dukhin estimate or a current measurement (P-9). (P-9)

**Strongest reading.** A fit without surface conduction can follow Fig. 2a; that does not show the effect is small. In my recalculation with 1.23 µm (0.01 cmc): U at 1.35 mm falls from 0.29 to 0.16 mm/s at fixed Δζ; refitting Fig. 4 changes Δζ from -4.5 to -8.2 mV (0.1 cmc: 3.6 to 4.9 mV) and lowers the rms residual from 0.077 to 0.042 mm/s. The voltage ratio U(1000)/U(100) moves from 4.6 to 5.2 after refitting (data about 4.8), so slightly less sublinear than the data. The long-bubble excess is reduced, not removed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-001; C-004; paper: Eq. S12, Fig. S4
- **Would settle it:** Include the parallel surface conductance in E3 and refit; or measure the current with and without a long bubble.
- **Summary:** The stated potentials and concentrations give surface conduction larger than film bulk conduction.

### C-04: Bretherton law for an immobile interface

**Check.** Rederived: γh''' = 6ηU(h - h0)/h³ gives h0 = 0.643 × 6^(2/3) a Ca^(2/3) = 2.13 a Ca^(2/3), consistent with the stress-free and rigid cases reviewed by Cantat [C-007]. Its applicability to these films is judged in C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. S37-S40; C-007
- **Summary:** The derivation gives 2.13 = 2^(2/3) × 1.34, the classical rigid-interface result.

### C-05: Film thickness in the experiments

**Claim (verbatim).** "and h0 accordingly ranges from about 30 to 1700 nm" (p. 3)

**Internal evidence.** Values come from Eq. (4) only. The thin-Debye-layer assumption needs h0 much larger than λ_D = 34 nm at 0.01 cmc and 11 nm at 0.1 cmc. My estimate of the static film held by double-layer repulsion (weak overlap, both faces at -130 mV, balanced against γ/a): h_eq ≈ 134 nm at 0.01 cmc and 70 nm at 0.1 cmc; 92 nm at 0.01 cmc if |ζ| is 50 mV. Disjoining pressure is not mentioned.

**Literature.** Buoyancy drains films from top to bottom in horizontal tubes [C-008, abstract]. Bo = ρga²/γ is 0.02 to 0.06 here, far above Ca^(2/3) ≈ 10^-4.

**Alternatives.** A thicker or non-axisymmetric film.

**Standard practice.** Interferometric film measurement, or an estimate of Π(h) and buoyancy. (P-10, P-11)

**Strongest reading.** h0 from Eq. (4) is a hydrodynamic estimate (p. 3). At the measured speeds of Figs. 2a and 4 it mostly exceeds about 110 nm and several λ_D, so only the thin end of the range, slow bubbles, is in question.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Secs. S3A, S3C5
- **Would settle it:** Measure the film thickness (interferometry), top and bottom, at rest and in motion.
- **Summary:** Films were not measured, and omitted forces would dominate the thinner ones.

### C-06: Fit of the voltage dependence

**Claim (verbatim).** "Eq. (6) follows the whole voltage dependence" (p. 4)

**Internal evidence.** Fig. 2a enlarged: 5 cmc at -300 V is about -1.35 against -1.1 mm/s on the curve; several 0.033 and 0.05 cmc points differ in sign from their curves. Fitted Δζ values are given only for 0.01 and 0.1 cmc (-4.6 and 2.4 mV, Sec. S3E).

**Literature.** None.

**Alternatives.** A free parameter per curve sets the scale; only the shape is tested.

**Standard practice.** Residuals and Δζ tabulated for every concentration. (P-2, P-5)

**Strongest reading.** With a fitted Δζ, Eq. (6) follows the shape of most curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Tabulate Δζ with uncertainties and show residuals.
- **Summary:** Good for most curves; 5 cmc deviates by up to about 20% and near-zero curves scatter.

### C-07: Origin of the sublinearity

**Claim (verbatim).** "Sublinearity arises from the sublinear dependence of the electric field E3 on the applied voltage, mediated by its relation to h0" (p. 4)

**Internal evidence.** Recomputed for 0.01 cmc, 1.35 mm: h0 grows from 225 to 622 nm between 100 and 1000 V and U rises 4.6 times for 10 times the voltage. Both E3 and Φ change.

**Literature.** None.

**Alternatives.** Surface conduction, Joule heating, electrode reactions; no current was recorded.

**Standard practice.** Current against voltage. (P-4, P-9)

**Strongest reading.** Within the model, film thickening with speed gives the sublinearity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3, 6
- **Would settle it:** Record the current during the voltage sweep.
- **Summary:** Φ also varies with h0, and surface conduction changes the voltage dependence.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
