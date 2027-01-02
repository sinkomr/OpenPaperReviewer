# Group E: Chiral-anomaly interpretation

### E-01: Magnetic scattering unlikely

**Check.** PdTe is a superconductor with a large Meissner fraction in [42] [C-001]; no magnetic order is reported in the sources opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** PdTe has no reported magnetic order.

### E-02: High-field linear PHE from chiral anomaly

**Claim (verbatim).** "This again can be attributed to the chiral anomaly for the case of high fields and lies outside the scope of this calculation [31]." (Sec. II, p. 7)

**Internal evidence.** Fig. 4b lies on a straight line from 8 to 14 T without saturating. The paper's own model does not cover this regime and no anomaly expression is fitted there.

**Literature.** Burkov gives Delta rho = (1/sigma)x^2/(1+x^2), x = Lc/La proportional to B: quadratic at weak field, approaching a constant at strong field [C-010]. Between the two it is nearly linear. Fitting this form to the Fig. 4b points (x = B/17 T, prefactor 0.94 µΩcm) follows them from 4 to 14 T to within about 0.01 µΩcm, missing only the 2 T point. Sonika et al. read a linear amplitude as this intermediate coupling [C-013].

**Alternatives.** Orbital anisotropic MR with rho_perp - rho_par growing with B, which Fig. 5b shows directly.

**Standard practice.** Fit the proposed law and test it where it differs from alternatives (P-15).

**Strongest reading.** The field dependence is compatible with the anomaly crossover of [31]; compatibility does not show that the anomaly produces it, and [31] predicts saturation, not a lasting linear law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5b; C-010; C-013
- **Would settle it:** Higher fields that show saturation, or an Lc from an independent measurement, with the orbital part separated.
- **Summary:** The linear segment is compatible with an anomaly crossover but does not identify it; nothing separates it from orbital anisotropy.

### E-03: Decrease with intervalley scattering implies anomaly

**Claim (verbatim).** "This suggests that the observed planar Hall resistivity originates from the chiral anomaly." (Sec. II, p. 7; Fig. 8a)

**Internal evidence.** The premise is that the modelled rho_xy shrinks as alpha grows. Intervalley strength is not varied or measured in the experiment.

**Literature.** [25] finds the anomaly PHE in this model positive for any intervalley strength [C-007].

**Alternatives.** Orbital anisotropy.

**Standard practice.** A measured dependence that separates the mechanisms (P-16).

**Strongest reading.** In the two-node model the planar Hall signal weakens with intervalley scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a; C-007
- **Would settle it:** PHE versus disorder, compared with the model.
- **Summary:** A property of the model under changed parameters says nothing about the origin of the measured signal.

### E-04: Chiral anomaly dominates the PHE

**Claim (verbatim).** "the chiral anomaly plays the dominant role in governing PHE in PdTe" (Abstract; conclusions)

**Internal evidence.** The signatures offered are the sin phi cos phi shape, a B^2 to B amplitude and a parametric plot. The shape follows for any conductor whose resistivity differs between B parallel and perpendicular to I. Fig. 5b shows rho_perp rising strongly with B while rho_par also rises: the anisotropy comes from rho_perp growing, and the paper itself reads this as orbital MR. There is no negative longitudinal MR or angular narrowing, and the amplitude has not saturated by 14 T. The amplitude can be fitted by the anomaly crossover form (E-02), and the paper's model allows positive longitudinal MR, so an anomaly part on an orbital background is compatible with the data; no control separates it.

**Literature.** Anomaly theory expects rho_perp constant, rho_par falling and the amplitude saturating at high field [C-010]. A PHE from in-plane orbital MR, with a shock-wave parametric plot, is reported for NiTe2 [C-011]; concentric orbits are the anomaly case and lop-sided ones the orbital case in Na3Bi, GdPtBi and Bi [C-012].

**Alternatives.** Anisotropic orbital MR of a multiband metal: not excluded, and supported by Figs. 5b and 6. Current jetting and contact effects: not tested.

**Standard practice.** Field and angle dependence of the anomaly part after separating orbital MR, thickness or Fermi-level dependence, or an anomaly-specific probe (P-3, P-16).

**Strongest reading.** PdTe shows an in-plane anisotropic MR and the accompanying planar Hall signal; an anomaly contribution is neither shown nor excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 5b, 6; C-010; C-011; C-012
- **Would settle it:** An experiment in which the anomaly part and the orbital part respond differently, for example PHE and AMR versus Fermi level or disorder, with a quantitative orbital-only calculation for PdTe's bands.
- **Summary:** The AMR anisotropy comes from rho_perp rising, which the paper reads as orbital MR; nothing isolates an anomaly part or shows it dominates.

### E-05: Shock wave can be associated with anomaly

**Claim (verbatim).** "We found that the shock-wave pattern arises due to anisotropy of the Fermi-surface caused by OMM and conclude that it can be associated with the chiral anomaly." (Sec. II, p. 8; Fig. 7c,d)

**Internal evidence.** Fig. 7d varies rho_xx by 5e-4 over 0 to 1 T; Fig. 6 by tens of percent over 4 to 14 T. The Lorentz force is neglected, so the model cannot compare the OMM route with orbital MR.

**Literature.** A lop-sided pattern is the expected signature of orbital anisotropy [C-011, C-012]. Sonika et al. argue for an anomaly reading in PdTe2 [C-013].

**Alternatives.** rho_perp rising with B from orbital MR, visible in Fig. 5b.

**Standard practice.** Include the orbital term and match magnitudes (P-18).

**Strongest reading.** A shock-wave shape does not by itself rule out an anomaly contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7c,d; C-011; C-012
- **Would settle it:** A calculation with both OMM and Lorentz force for PdTe parameters.
- **Summary:** The model shows one possible route at a scale of 1e-4; it leaves out orbital motion, the usual cause.

### E-06: Formalism captures the PHE

**Claim (verbatim).** "as effectively captured by our theoretical formalism." (Abstract; Sec. II, p. 6; Figs. 7, 8)

**Internal evidence.** The model reproduces sin-cos angular forms and a B^2 rise. It covers 0 to 1 T against data at 2 to 14 T, is shown in normalised units, does not give the linear regime, and states no parameters. Fig. 8b's rho' is positive at gamma = 45° (phi = 45°) where Fig. 4a is negative; rho' is not defined, so this may be a sign convention.

**Literature.** sin-cos and B^2 forms are shared by orbital anisotropy [C-011].

**Alternatives.** Any anisotropic-MR model reproduces the same shapes.

**Standard practice.** Overlay with parameters (P-18).

**Strongest reading.** The model gives the generic angular shape and a weak-field quadratic rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 6, 8
- **Would settle it:** Model curves in µΩcm over the measured fields with stated parameters.
- **Summary:** Only generic shapes are reproduced, in normalised units and at fields below those measured.

### E-07: Concentric circles without OMM

**Check.** Fig. 7c shows concentric loops and Fig. 7d displaced loops. Parameters are not given, so this is confirmed only as shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c,d
- **Summary:** Fig. 7c and 7d show this change; the calculation was not repeated.

### E-08: Model reproduces cos-squared AMR

**Claim (verbatim).** "Using our formalism, we obtain the observed cos2 ϕ dependence of the in-plane longitudinal resistivity as shown in Fig. 7(b)" (Sec. II, p. 6; Fig. 7b)

**Internal evidence.** Fig. 7b labels rho_xx(B)/rho_xx(0), yet every curve peaks at exactly 1 and dips at B parallel to I. Read as labelled, longitudinal MR is negative, against Fig. 3 and against Fig. 7d, where rho rises with B at all angles. Presumably each curve is divided by its own maximum.

**Literature.** A cos^2 form is generic.

**Alternatives.** Mislabelled normalisation.

**Standard practice.** State normalisation and alpha (P-7).

**Strongest reading.** The model gives a cos^2 angular form with rho_par below rho_perp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b,d
- **Would settle it:** Replot with the stated normalisation.
- **Summary:** The shape is reproduced, but the panel normalisation does not match its label and its other parameters are unstated.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
