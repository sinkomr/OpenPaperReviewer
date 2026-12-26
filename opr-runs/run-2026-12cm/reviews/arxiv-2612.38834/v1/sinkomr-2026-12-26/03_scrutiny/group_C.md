# Group C: specific heat

### C-01: no sharp anomaly

**Check.** Figs. 2(a,b) show no sharp peak. The lowest temperature is given as 100 mK (abstract), 125 mK (p.4) and 0.15 K (p.4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** No sharp heat-capacity anomaly is seen.

### C-02: broad maximum near 25 K

**Check.** Fig. 2(a) shows overlapping curves at 0, 30, 50 and 90 kOe with a broad maximum at about 25-30 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** A broad maximum with little field dependence is shown.

### C-03: maximum indicates frustration, not a Schottky effect

**Claim (verbatim).** "indicating frustrated nature of magnetic exchange interactions, rather than paramagnetic impurity-driven two-level Schottky effect" (p.4)

**Internal evidence.** A field-independent maximum at 25 K does argue against a Zeeman-split two-level impurity term. It does not argue against a crystal-field Schottky anomaly, which is also field independent on this scale.

**Literature.** Pr3+ at a low-symmetry A site has singlet crystal-field levels [C-001]; an excited level of order 18 K is found in another Pr3+ compound [C-005].

**Alternatives.** Pr3+ crystal-field Schottky anomaly; residual phonon term from the Debye-Einstein subtraction. Neither is excluded.

**Standard practice.** A non-magnetic lattice reference, preferably LaSrMgIrO6 (P-3).

**Strongest reading.** The maximum is not a dilute paramagnetic-impurity Schottky term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-001; C-005
- **Would settle it:** Cp of a La analogue and inelastic neutron scattering of the Pr crystal-field levels.
- **Summary:** The ordinary Pr3+ crystal-field Schottky anomaly is not considered.

### C-04: linear plus quadratic Cm from 2 to 10 K

**Claim (verbatim).** "all the Cm − T data, in the 2 to 10 K region, exhibit a linear plus quadratic T -dependence" (p.4)

**Internal evidence.** The upper inset of Fig. 2(a) shows fits to 0, 30, 50, 90 kOe data that follow the form up to about 9-10 K, without parameters. Fig. 2(b), which should agree with it between 3 and 4 K, does not at high field: at 3.7 K it shows about 0.57 (70 kOe) and 0.60 (90 kOe) J/mol K against 0.32 at 0 Oe, while the inset of Fig. 2(a) has all fields, 90 kOe included, between about 0.34 and 0.44 at 4 K.

**Literature.** No outside source is needed.

**Alternatives.** A crystal-field tail and the phonon subtraction can produce the same curvature. The two panels may use different measurements or subtractions; the paper does not say.

**Standard practice.** Fit parameters with uncertainties and a consistent data set (P-2, P-6).

**Strongest reading.** A two-term polynomial describes the data shown in the inset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b)
- **Would settle it:** The raw Cp(T,H) from both cryostat runs overlaid, with the subtraction and parameters.
- **Summary:** The form fits the inset data, but Figs. 2(a) and 2(b) disagree by almost a factor of two at 90 kOe where they overlap.

### C-05: gapless spinons from the T-linear term

**Claim (verbatim).** "our low-T magnetic specific heat data display a combined linear and quadratic temperature-dependence, indicating gapless spinon excitations" (Abstract; p.4; Conclusion)

**Internal evidence.** The evidence is a nonzero γ in a two-term fit over 2-10 K, below a 25 K crystal-field-scale maximum, and in a four-term fit at 0.15-4 K, where the form includes both γT and DT(−log T). With those two terms γ depends on the temperature unit chosen inside the logarithm (log(T/T0) shifts γ by D log T0), so its value has no meaning by itself. No γ value is quoted. The T-linear term is also insulating-state heat capacity in a sample with a random A site.

**Literature.** Disordered magnets give T-linear or power-law heat capacity without spinons [C-003].

**Alternatives.** Pr/Sr disorder giving a distribution of level splittings; crystal-field tail; 141Pr nuclear and hyperfine-enhanced terms at the lowest T [C-005]; phonon-subtraction error. None is excluded.

**Standard practice.** Separation of nuclear and crystal-field terms, a lattice reference, parameters with uncertainties (P-9, P-3).

**Strongest reading.** Cm is finite and roughly linear-plus-quadratic at a few kelvin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-003
- **Would settle it:** Cp with a La/Sr lattice reference and nuclear term removed, and a probe of excitations such as inelastic neutron scattering or thermal conductivity.
- **Summary:** A fitted linear term at 2-10 K in a disordered Pr3+ compound does not identify gapless spinons.

### C-06: possible Dirac QSL with linear dispersion

**Claim (verbatim).** "possible Dirac QSL ansatz with linear spinon dispersion" (Abstract; p.4)

**Internal evidence.** The T² coefficient comes from the same fits as C-05. The paper also uses γT as the sign of a spinon Fermi surface (p.4), a different state from a Dirac one, and does not reconcile them. The Ir lattice is three-dimensional (distorted fcc) and the paper itself calls the system a three-dimensional double perovskite.

**Literature.** For linear (Dirac-point) dispersion, C ∝ T^d in d dimensions: T² in two dimensions, as in the triangular-lattice case [C-007], and T³ in three. A T² law in 3D would need line nodes or decoupled 2D layers, neither argued.

**Alternatives.** The same ordinary explanations as C-05.

**Standard practice.** Dimensionality check and a field dependence consistent with Dirac nodes (P-9).

**Strongest reading.** Cm has a curvature that a T² term can parametrize.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.4 and Conclusion; C-007
- **Would settle it:** A theory for a specific spinon ansatz on this lattice predicting C(T,H), tested against the data.
- **Summary:** A T² term does not indicate point-node Dirac spinons on a three-dimensional lattice, where they would give T³.

### C-07: low entropy release shows persistent fluctuations

**Claim (verbatim).** "The release of magnetic entropy is only ∼ 32.6% of the maximum (see lower inset of Fig. 2(a) and discussion in SM), corroborating persistent spin-fluctuations" (p.4)

**Internal evidence.** The lower inset of Fig. 2(a) saturates near 33% by 75 K. The maximum used is not stated in the main text; integrating Fig. 2(a) roughly gives about 5 J/mol K, about 0.3 R ln 9, so Pr J = 4 appears to be the reference.

**Literature.** Pr3+ crystal-field multiplets generally extend well above 75 K; [C-006] resolves levels at 12 and 36 meV.

**Alternatives.** The missing entropy is in crystal-field levels not yet populated, and in the subtraction.

**Standard practice.** A stated reference entropy and crystal-field scheme (P-9).

**Severity.** The conclusion this sentence corroborates, persistent fluctuations, rests on LF-µSR (p.5) and stands without it.

**Strongest reading.** About a third of the reference entropy is released by 75 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-006
- **Would settle it:** The Pr crystal-field level scheme.
- **Summary:** Entropy not released by 75 K is expected from high-lying crystal-field levels and does not show spin fluctuations.

### C-08: logarithmic Cm/T and quantum criticality

**Claim (verbatim).** "The negative logarithmic temperature-dependence of Cm /T with merely field-dependent coefficient indicate the emergence of quantum criticality in this material" (p.4)

**Internal evidence.** A negative logarithm in Cm/T would, on its own, make Cm/T fall as T rises. Read from Fig. 2(b) at 0 Oe, Cm/T is 0.085, 0.079, 0.077, 0.081, 0.087 J/mol K² at 1, 1.5, 2, 3, 3.7 K (±5%). Removing a δT^-2 term (δ ≈ 0.011 from the 0.2 K point) gives about 0.074, 0.076, 0.076, 0.081, 0.087: flat then rising, not falling. The 70 and 90 kOe curves also rise at the top of the range. Below 1 K the upturn is the δT^-2 term. Coefficients D are not quoted.

**Literature.** No outside source is needed.

**Alternatives.** A flexible four-term fit can return a logarithmic term that compensates the other terms.

**Standard practice.** Parameters, uncertainties and a plot of Cm/T with the nuclear term removed (P-2, P-4).

**Authors' best reply.** The logarithm is one term of the fit on p.4; a positive αT term can hide its fall, and the curve's upward curvature allows this. The data therefore do not exclude such a term, but neither show it: no D value is given.

**Strongest reading.** The four-term expression fits the data; a logarithmic part is not separately visible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Cm/T minus the δ/T³ term plotted against log T with fitted D for each field.
- **Summary:** No negative logarithm is visible: zero-field Cm/T is flat or rising above 1 K, and the log term is one unquantified part of a four-term fit.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
