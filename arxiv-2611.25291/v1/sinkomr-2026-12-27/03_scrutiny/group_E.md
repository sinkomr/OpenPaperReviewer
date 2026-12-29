# Phase 3: Group E: High-field torque

### E-01: Strong high-field anomaly

**Claim (verbatim).** "we have observed clear hysteretic anomalies near µ0 HSF ≃ 17 T at 3 K" (Sec. IX, p. 16)

**Internal evidence.** Fig. 11(a) shows the feature at three temperatures; the derivative minima are at about 17.4, 14.0 and 12.0 T for 3.05, 3.71 and 4.20 K. Fig. 11(c) shows strong sweep-history dependence below about 20 T. At 3.05 K a second dip near 20.3 T is comparably strong and is set aside (p. 13).

**Literature.** Not needed.

**Alternatives.** Cantilever overload or a crystal shifting in grease could give history dependence; the collapse of all sweeps above 20 T and at zero field, and the movement with temperature, argue for a sample magnetic origin without proving it (P-12).

**Standard practice.** One crystal and one orientation are shown, not identified (P-10); raw voltage is shown, which is good (P-6).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11(a–c)
- **Summary:** A strong, hysteretic non-monotonic feature that moves with temperature is clearly present.

### E-02: Anomaly is the spin-flop

**Claim (verbatim).** "Torque measurements in fields up to 35 T applied almost normal to the layers observe a strong anomaly, which we attribute to proximity to the field-induced spin-flop transition predicted for the above Hamiltonian." (Abstract)

**Internal evidence.** The paper says "proximity" and states that the hysteresis goes beyond its model (p. 13). The field is within a few degrees of c* in ac*, where that model gives only a crossover. At 3.7 K the step is on the two upsweeps and absent on the two downsweeps; the upsweep branches differ from the downsweep branch below about 20 T (Fig. 11c). My finite-temperature mean field with Table II (`reviewer_model.py.txt`):

- H∥c* transition: 24 T at T = 0, 33 T at 0.66–0.81 T_N, 25 T at 0.91 T_N, against anomaly fields of 17.5, 14 and 12 T at 0.66, 0.81 and 0.91 (`spinflop`).
- Domain opposing H_a, tilt 0.2–5°: no abrupt switch below about 31 T at 0.66–0.81 T_N. At 5° its torque changes sign smoothly at 17.5, 15.5 and 11 T (`metastable`).
- Equilibrium torque keeps one sign to 45 T; the measured downsweep changes sign near 25 T.

**Literature.** A spin-flop field falling with temperature does occur, for example in CaCo2As2 [C-006]. A first-order spin-flop can persist at small tilt [C-003].

**Alternatives.** Reversal of pinned domains (the paper's own low-field mechanism, stronger on cooling), a first-order reorientation from terms outside the model, or a state outside the q = 0 basis. A spin-flop that erases domain memory would give a similar loop. No angle dependence of the anomaly is shown (P-5, P-13).

**Strongest reading.** A history-dependent field-induced change of magnetic state that may involve a spin reorientation.

**Defence.** The authors can reply that they claim proximity, not identification; that the model has a spin-flop for H∥c* and a smooth turnover at a few degrees of tilt; and that mean field near T_N is crude. This keeps the proposal open, so the finding is Major, not Critical, and confidence is Medium.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; reviewer calculation
- **Would settle it:** Anomaly field and hysteresis versus tilt angle (both sides of c*) in ac* and bc*, on downsweeps and upsweeps, at temperatures down to well below 3 K; or high-field magnetization or neutron diffraction.
- **Summary:** The anomaly is established; its link to the spin-flop is a proposal. Domain reversal is not excluded, and the model puts the 3 K transition near twice the observed field.

### E-03: Zero-temperature extrapolation

**Claim (verbatim).** "near the zero-temperature value obtained from one plausible extrapolation of the experimental phase boundary plotted in Fig. 11(d) (dash-dotted line), noting that other extrapolations could also be compatible" (Sec. VI A, p. 9)

**Internal evidence.** The dash-dotted curve runs from 17.5 T at 3 K to about 24.5 T at 0 K, a guide without a functional form. The model g values are tuned to it. The paper says other extrapolations are possible.

**Literature.** None.

**Alternatives.** Any curve flattening below 3 K near 19–20 T fits the same points.

**Standard practice.** Data at lower temperature, or a stated law with its uncertainty (P-2, P-11).

**Strongest reading.** H_SF(0), if this is a spin-flop, is above about 17.5 T. Agreement of the model with 24 T is by construction and is not evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11(d), Sec. VI A
- **Would settle it:** Field sweeps below 1 K.
- **Summary:** Three points between 3 and 4.2 K do not fix a zero-temperature field 7 T above the highest.

### E-04: Temperature-sweep crossover

**Claim (verbatim).** "We interpret this broad peak as the expected crossover from the low-temperature spin-flop to the high-temperature paramagnet." (Sec. VII, p. 13)

**Internal evidence.** Fig. 11(f,h) shows broad maxima at high field, moving from 4.7 K (5 T) to 5.4 K (15 T) to 4.4 K (30 T).

**Literature.** None.

**Alternatives.** A field-broadened paramagnetic response, or the temperature correction (A-03). The argument that no symmetry-breaking transition is expected follows from the DM model (D-02).

**Standard practice.** A thermodynamic probe would confirm a crossover (P-5).

**Strongest reading.** A broad field-dependent thermal crossover exists; the phase below it is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 11(e–h)
- **Would settle it:** Heat capacity in field.
- **Summary:** The broad maxima are observed; calling them a spin-flop to paramagnet crossover rests on E-02.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
