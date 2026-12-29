# Phase 3, group B: insulating behaviour and nonlinear transport

### B-01: interlayer insulating upturn under field

**Claim (verbatim).** "Under a magnetic field, ZrTe5 becomes insulating along the interlayer direction below ~20 K" (Abstract; Fig. 1d)

**Internal evidence.** Fig. 1d shows resistance rising on cooling at fixed fields, onset near 15 to 20 K, growing with field and saturating at the lowest temperatures. Fig. 2d shows the same in activation form. The resistance stays finite (tens of ohms or less at 9 T).

**Literature.** Field-induced insulating behaviour in low-density ZrTe5 is known in plane [C-002]; in the related HfTe5 the interlayer resistance is also insulating at low temperature [C-003].

**Alternatives.** These concern the cause (claims B-03, C-04), not the observation.

**Standard practice.** Raw curves at several fields are shown (P-10). One crystal in the main text.

**Strongest reading.** As written, with "insulating" meaning a negative temperature coefficient that saturates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d
- **Summary:** The upturn is plainly shown in raw data.

### B-02: no upturn in plane

**Claim (verbatim).** "this behavior is absent in the in-plane resistivity" (p. 4)

**Internal evidence.** Fig. 1e shows saturating in-plane curves without the steep upturn. It is a different crystal from the interlayer one, as the figure labels show.

**Literature.** Sample-to-sample differences in this material are large [C-006], and some flux-grown crystals do show an in-plane field-induced transition [C-002].

**Alternatives.** Crystal-to-crystal variation could contribute to the contrast.

**Standard practice.** Both directions on crystals of one batch is acceptable; the same crystal would be better.

**Strongest reading.** The in-plane sample shown has no such upturn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1e; C-002
- **Summary:** True of the data shown; different crystals.

### B-03: sudden appearance indicates electronic instability

**Claim (verbatim).** "The sudden appearance of an insulating phase along the interlayer direction indicates the onset of field-induced electronic instability" (p. 4)

**Internal evidence.** The curves in Fig. 1d and the Arrhenius plot in Fig. 2d bend smoothly; no kink, hysteresis or critical temperature is shown. Fig. S2, cited for more detail, was not available.

**Literature.** A field-induced insulating upturn in low-density ZrTe5 is explained by magnetic freeze-out of carriers onto impurities [C-002]; a thermodynamic study found no instability and notes that transport alone cannot identify a density wave [C-008].

**Alternatives.** Magnetic freeze-out; a field-dependent band gap with thermally activated carriers; both give a smooth upturn. The paper addresses neither.

**Standard practice.** A phase transition is normally shown by a thermodynamic or spectroscopic signature, or at least a sharp transport anomaly (P-12, P-25, P-27).

**Strongest reading.** A field-enhanced, smooth crossover to activated interlayer conduction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 2d; C-002; C-008
- **Would settle it:** Hall or carrier-density data on the same crystal through the upturn, to test freeze-out.
- **Summary:** A smooth upturn has ordinary explanations that are not excluded.

### B-04: differential resistance depends on T, bias and field

**Check.** Figs. 2a to 2c show this directly. A consistency check of the colour maps against Fig. 2f at 3 mA agreed within about 0.01 in the resistance ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a-c, 2f
- **Summary:** Shown directly.

### B-05: Joule heating cross-checks

**Claim (verbatim).** "The nonlinear transport was performed with careful cross-checks to address current-induced Joule heating issues" (p. 4)

**Internal evidence.** The checks are in Fig. S3 and SI Section II, not available. The reviewer made an independent test: if dV/dI depended only on the temperature set by uniform heating of the sample, with one thermal conductance to the bath, then R(T) from Fig. 2d and the power read from Fig. 2a should give the same temperature rise at the same power at every field. They do not: at 20 µW the implied temperature is about 2.4 K at 9 T and 3.9 K at 3 T (bath 2 K). This calculation uses values digitised from the figures and treats dV/dI as the resistance, so it is approximate.

**Literature.** In HfTe5, threshold-like nonlinearity has been read as a sliding density wave at lower fields and as possible impurity-pinned freeze-out at high fields [C-004].

**Alternatives.** The test disfavours only the simplest heating model. Hot electrons, field-dependent cooling and current crowding are not excluded. The 60 T data use 0.2 mA, comparable to the low-field onset current in Fig. 2a.

**Standard practice.** Pulsed current-voltage curves or on-chip thermometry, and an estimate of power.

**Strongest reading.** Not judgeable as to the SI checks.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Figs. 2a, 2d
- **Would settle it:** Pulsed current-voltage curves with varying duty cycle, or the SI data.
- **Summary:** The checks are not supplied; a rough independent test does not favour simple uniform heating.

### B-06: no in-plane nonlinearity

**Check.** Evidence is in Fig. S4, not available. Note that a flat in-plane R(T) would give no heating nonlinearity either, so this control would not by itself exclude heating.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The SI figure with power and current density matched to the interlayer runs.
- **Summary:** Evidence is in supplementary material not supplied.

### B-07: V-shaped, field-dependent onset

**Check.** Fig. 2a shows the V-shaped 90% contour, so the onset bias under that definition depends on field. It is a smooth crossover, so the value depends on the chosen 90% level and is not a sharp threshold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Shown, with the threshold set by definition.

### B-08: gap and threshold field coincide

**Claim (verbatim).** "We extract the thermal activation gaps from the interlayer R(T) curves and plot them alongside the threshold electric fields, as shown in Figs. 2d and 2e. The two quantities exhibit coincident field dependence." (p. 5)

**Internal evidence.** Fig. 2e shows both rising with field on two independent axes. The ratio of onset field to gap, read from the figure, is about 0.21, 0.33, 0.51, 0.62 and 0.68 (V/cm per meV) from 1 to 9 T: a factor of three, so they are not proportional; the visual overlap comes from the axis scaling. The gaps require R proportional to exp(gap/2kT), which the paper does not state: the 9 T slope of 15.4 K in Fig. 2d gives 2.66 meV with the factor two. Arrhenius windows are narrow. Error bars in Fig. 2e are barely visible and their origin is not stated.

**Literature.** For a sliding or depinning mechanism no simple proportionality to the gap is established.

**Alternatives.** Any quantity that rises with field would track the gap qualitatively, including heating power thresholds.

**Standard practice.** Plot one against the other, state the fit window and what the errors include (P-3, P-4).

**Strongest reading.** Both increase monotonically with field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2d, 2e
- **Would settle it:** Onset field against gap on a single plot, with uncertainties that include the fit window.
- **Summary:** Both rise with field, but their ratio changes by about three.

### B-09: critical temperature matches insulating onset

**Claim (verbatim).** "a critical temperature … that coincides with the onset temperature of the interlayer insulating phase, further supporting the connection between nonlinear transport and the insulating phase." (p. 5)

**Internal evidence.** Fig. 2f shows the nonlinearity fading smoothly towards 15 K, which is also the highest temperature plotted.

**Literature.** Not applicable.

**Alternatives.** Nonlinearity from any cause that relies on a steep R(T), heating included, must vanish where R(T) flattens.

**Standard practice.** Data above the claimed critical temperature.

**Strongest reading.** Nonlinearity and upturn occur in the same temperature range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 2f
- **Would settle it:** Differential resistance at several temperatures above 15 K.
- **Summary:** Same range, but no sharp critical temperature, and the coincidence is not diagnostic.

## Group B summary

Verdicts: Supported 4, Partially Supported 2, Unsupported 1, Cannot Evaluate 2. B-01 is used by C, F; B-03 by F-02. No registry changes.
