# Group C: Microwave loss

### C-01: Qi falls with temperature as quasiparticles grow

**Claim (verbatim).** "As the temperature increases, Qi decreases, consistent with an increasing quasiparticle population and the associated increase in microwave surface resistance" (Sec. IV, Fig. 4b)

**Internal evidence.** Qi falls from 3.50×10^4 (2.2 K) to 5.5×10^3 (7.8 K). With Δ0 = 2.2 meV (Δ/kB = 25.5 K) and the paper's model (Qother = 2.8×10^4, A ≈ 1.4×10^-3 to 1.8×10^-3, matching either the paper's dashed curve or a least-squares fit), the quasiparticle term grows by 5×10^-6 to 6×10^-6 from 2.2 to 4 K; the measured 1/Qi grows by 2.0×10^-5. So a quarter to a third is accounted for there.

**Literature.** Activated quasiparticle loss at higher T is standard; the sources in the reference list were not re-read for this block.

**Alternatives.** A second temperature-dependent channel (subgap states, inhomogeneous or suppressed gap at edges, substrate or varnish loss, coupling to the set-up). Nothing separates them.

**Standard practice.** Fit with an independently fixed gap and show residuals (P-14).

**Strongest reading.** The fall at the higher temperatures is compatible with quasiparticles; the fall between 2 and 5 K needs something else or a smaller effective gap. An effective activation near 14 K fits all points to 6 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eq. 6, Sec. III gap
- **Would settle it:** Measure Qi(T) to below 2 K and at several powers, and fit with the gap fixed from L(T).
- **Summary:** With the gap fitted from L(T), thermal quasiparticles explain only part of the fall in Qi below about 5 K.

### C-02: Low-temperature loss limit lies below 2 K

**Claim (verbatim).** "In the low temperature range of our experiments, the expected Qi saturation is not observed, suggesting that the low-temperature loss limit is well below T = 2 K for these devices." (Sec. IV)

**Internal evidence.** Qi still rises steeply at the lowest points (D1, Fig. 4b; D1–D3, Fig. 8).

**Literature.** Not needed.

**Alternatives.** A saturation just below 2 K is equally possible; 'well below' is not measured.

**Standard practice.** Data below 2 K.

**Strongest reading.** No saturation down to 2 K, so the limit is at a lower temperature. The wording is hedged. It is at odds with the fitted Qother (C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Summary:** Qi is still rising as T falls to 2 K in D1 to D3.

### C-03: Fitted residual loss Qother

**Claim (verbatim).** "The fit to the experimental data shown in Fig. 4(b) has two free parameters, Qother and A, and yields Qother = 2.8 × 104 ." (Sec. IV, Fig. 4b)

**Internal evidence.** In Eq. 6, 1/Qi ≥ 1/Qother, so Qi ≤ Qother at all T. The five lowest-temperature points of Fig. 4b (2.2–3.0 K: 3.50, 3.32, 3.15, 2.99, 2.83 ×10^4) exceed 2.8×10^4, as does Table I's 3.66×10^4 for D1.

**Literature.** Not needed.

**Alternatives.** A digitisation error is excluded: the excess is up to 25 % and is visible on the plot.

**Standard practice.** Report residuals and uncertainties (P-14).

**Defence.** The paper calls Eq. 6 phenomenological and lets other channels contribute (Sec. IV). Neither the abstract nor Sec. VI quotes Qother, and the Qi values the conclusions use are measured ones (Table I, Fig. 8). The number needs correction; what the poor fit does to the quasiparticle reading is judged in C-01 and C-04.

**Strongest reading.** 2.8×10^4 is the output of a fit that does not describe the low-temperature data; it is not a residual-loss value for D1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Eq. 6, Table I
- **Would settle it:** Refit and show residuals, or extend to below 2 K and read the saturation value.
- **Summary:** Measured Qi reaches 3.5×10^4, above the ceiling 2.8×10^4 that Eq. 6 with this Qother allows.

### C-04: Model captures the high-temperature degradation

**Claim (verbatim).** "One can see that the model captures the high-temperature degradation of Qi well, although the observed loss may additionally include contributions from dielectrics, radiation, and residual background [30, 34]." (Sec. IV, Fig. 4b)

**Internal evidence.** The paper's own dashed curve, read from the vector drawing, against its points: curve/data − 1 is −19 % at 2.2 K, +21 % near 5 K, −19 % at 7.8 K; 18 of 29 points are off by more than 10 %. Refitting A with Qother = 2.8×10^4 and Δ0 = 2.2 meV does no better (up to about 27 %). The dashed curve's shape differs from the data: it is flat below 3.5 K and steeper above 6 K.

**Literature.** Not needed.

**Alternatives.** As C-01.

**Standard practice.** P-14.

**Strongest reading.** The model gives the right order of magnitude of Qi between 5 and 8 K; it does not reproduce the temperature dependence. The paper's mention of other loss channels treats them as additions to a fit that already assigns them to the temperature-independent Qother.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Eq. 6
- **Would settle it:** As C-01.
- **Summary:** The plotted fit crosses the data near 3 and 6.4 K and is off by up to 21 per cent.

### C-05: Qi flat then falling in field

**Check.** Figs. 4a and 8: all six designs show a plateau to roughly 250–400 mT and then a fall by about a factor of 15–25 at 750 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All six designs show a plateau followed by a fall of more than a decade.

### C-06: BQ threshold not critical

**Claim (verbatim).** "The exact criterion chosen is not critical to this analysis; it is a convenient threshold for the field scale that tracks the onset of measurable microwave loss due to vortex entry." (Sec. IV)

**Internal evidence.** Asserted in the paper. Recomputed here from digitised Fig. 8 with a linear low-field baseline, BQ at 95/90/80 % (mT): D1 296/323/339; D2 337/385/403; D3 367/393/414; D4 235/290/305; D5 366/400/422; D6 286/295/314.

**Literature.** Not needed.

**Alternatives.** Baseline choice: a flat mean instead of a linear baseline changes D4 (290 to 237 mT) but not the other ordering.

**Standard practice.** Show the sensitivity (P-6).

**Strongest reading.** The trend with width survives the threshold; absolute BQ values move by up to about 70 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Summary:** Re-applying 95, 90 and 80 per cent thresholds to Fig. 8 keeps the ordering by width.

### C-07: Field loss is from vortices

**Claim (verbatim).** "The reduction in Qi above BQ is attributed to vortex-associated microwave loss, arising from residual perpendicular components of the applied field due to small angular misalignment." (Sec. IV)

**Internal evidence.** Sharp onset, lower onset for wider tracks. No angle sweep, no hysteresis branch, no imaging.

**Literature.** Roitman et al. (abstract) show narrow strips delay vortex losses [C-005]; Stan et al. (abstract) show a width-dependent expulsion field [C-006].

**Alternatives.** Depairing by the parallel field (smooth, not a sharp onset); vortices in bond pads; magnetic parts of the mount. The first is disfavoured by the onset shape.

**Standard practice.** Rotate the field and record hysteresis (P-15).

**Strongest reading.** Vortex loss is the likely cause; its link to misalignment is an inference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5b; C-005; C-006
- **Would settle it:** Sweep the field angle at fixed |B| and show that the onset scales with |B| sin θ.
- **Summary:** Vortex loss fits the threshold and width trend, but the perpendicular component is neither measured nor varied.

### C-08: Q stays above 1000

**Check.** Minimum digitised Qi over Fig. 8 field panels is about 1.5–2.4×10^3; temperature panels stay above 5×10^3. Temperature and field were not varied together.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All plotted Qi exceed about 1.5×10^3 up to 7.8 K and 750 mT.

### C-09: Qi well above readout requirements

**Claim (verbatim).** "internal quality factors well above the values required for typical externally coupled readout circuits" (Sec. VI)

**Internal evidence.** No required value is given. Zero-field Qi is 3–4×10^4; at 750 mT it is 1.5–2.4×10^3.

**Literature.** Vigneau et al. [C-007] quote loaded quality factors from about 400 to 966 for gate-sensing resonators and about 2000 for on-chip ones.

**Alternatives.** Not applicable. These Qi are also of a floating spiral over a feedline, not of an assembled, bonded tank circuit.

**Standard practice.** State the required Q and the loaded circuit's measured Q.

**Strongest reading.** At low field and 2 K, Qi is well above typical loaded Q values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-007
- **Would settle it:** Measure Q of a bonded reflectometry tank using these spirals at the target field and temperature.
- **Summary:** Holds at low field; at 750 mT Qi of 1.5 to 2.4×10^3 is comparable with reported loaded Q values of hundreds to about 2000.

### C-10: Origin of quality-factor reductions identified

**Claim (verbatim).** "directly identify the origin of resonance shifts and reductions in quality factor" (Abstract)

This block judges the quality-factor half of the abstract sentence; the frequency half is B-11.

**Internal evidence.** Temperature: Eq. 6 does not describe Fig. 4b (C-03, C-04). Field: vortex loss inferred from onset and width trend (C-07). The two-set-up combination that the sentence credits measures L, not loss.

**Literature.** Both mechanisms are well known.

**Alternatives.** As C-01 and C-07.

**Standard practice.** A variable that switches the mechanism: field angle, temperature below 2 K, power (P-5).

**Strongest reading.** Loss rises with T and, above an onset, with B; the causes are plausibly quasiparticles (in part) and vortices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Sec. IV
- **Would settle it:** Field-angle sweep and Qi(T) below 2 K with a fixed-gap fit.
- **Summary:** The loss mechanisms are inferred from trends; the temperature model fails and no measurement isolates either mechanism.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07
- Registry changes made in this phase: none
