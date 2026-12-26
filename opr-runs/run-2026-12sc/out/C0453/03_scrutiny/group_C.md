# Phase 3: Group C, Transport characterisation

### C-01: Critical current

**Check.** Fig. 3a shows voltage jumps at ±690-700 µA at 1.45 K. The jumps are abrupt, so this is a switching current that may include self-heating (dissipation at the jump ≈ 0.7 mA × 14 mV ≈ 10 µW).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Read directly from the V-I curve.

### C-02: Comparison of I_c with interfacial systems

**Claim (verbatim).** "which is comparable to some known interfacial superconducting systems24" (p. 6)

**Internal evidence.** 700 µA across a 10 µm strip is 70 A/m.

**Literature.** Ref. 24 shows LaTiO3/SrTiO3 I-V curves with critical currents of a few µA on a millimetre-size sample (model I_c0 = 5 µA), far below this; its NbN film data reach about 1 mA but NbN is not an interfacial system [C-005].

**Alternatives.** Other interface systems may match; the cited one does not.

**Standard practice.** Cite a system with comparable current per width.

**Strongest reading.** Other interfacial systems may carry such currents; the cited source does not show one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 6
- **Would settle it:** A source with an interface critical current per width near 70 A/m.
- **Summary:** The cited interface sample carries microamperes; it gives no support for the comparison.

### C-03: Power law with exponent 3

**Claim (verbatim).** "we observe distinct power-law behaviour of the form 𝑉~𝐼 𝛼 where 𝛼 ≃ 3 over a range of currents" (p. 7; Fig. 3b)

**Internal evidence.** The slope-3 dashed lines end near 0.05 mV. At 1.75-1.95 K the traces follow them above the noise over roughly 0.008-0.05 mV, well under a decade in current; at the coldest temperatures they are mostly noise bands at the bottom of the log axis. The same slope is drawn at every temperature from 1.45 to 1.95 K, and no fitted α(T) with errors is given.

**Literature.** For a BKT transition α(T) = 1 + πJ_s(T)/T: it equals 3 at T_BKT and rises further on cooling, as in the NbN data of ref. 24 (up to about 7) [C-005].

**Alternatives.** Self-heating, a distribution of weak links, or rectified noise all give curved V-I on a log plot; ref. 24 shows inhomogeneity producing non-BKT nonlinearity [C-005].

**Standard practice.** Delta-mode data with a stated noise floor, fitted α(T) (P-9).

**Strongest reading.** Just below 2 K (about 1.75-1.95 K) there are short V-I segments close to cubic, followed by a jump at high current; an exponent near 3 is not established at the colder temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-005
- **Would settle it:** α(T) fitted over at least a decade of voltage above the noise.
- **Summary:** Near-cubic segments are visible only over short windows just below 2 K; no exponent is fitted.

### C-04: BKT features

**Claim (verbatim).** "At low temperatures the LiPS state shows features characteristic of a Berezinski-Kosterlitz-Thouless topological transition" (Abstract; pp. 6-7)

**Internal evidence.** The evidence is near-cubic segments below T_c(1) (C-03) and α = 1 above. The paper notes the abrupt jump near I_c and calls the transition anomalous. The drawn exponent does not evolve through 3 with temperature, and no Halperin-Nelson analysis of ρ(T) is made.

**Literature.** The universal signature is a jump of α from 1 to 3 followed by further growth on cooling [C-005]. Size check (reviewer's calculation): the sheet resistance is 2.2×10⁻⁸ Ω m / 15 nm = 1.47 Ω. The Beasley-Mooij-Orlando relation, used in dirty-limit BKT analysis [C-015], here in its recalled form T_c/T_BKT − 1 ≈ 0.17 R/(4.12 kΩ), gives 6×10⁻⁵: about 0.1 mK at 2 K. This assumes the whole film carries the condensate; a separate interface layer with kΩ sheet resistance would widen the window, but none is shown.

**Alternatives.** Inhomogeneity, self-heating, series segments with different T_c: none excluded.

**Standard practice.** α(T), the resistance fit above T_BKT, and stiffness consistency (P-9).

**Strongest reading.** The V-I curves are nonlinear with jumps below about 2 K and linear at low current just above it. That is not specific to BKT.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-005
- **Would settle it:** Temperature-resolved α(T) crossing 3 at one temperature and rising below it, above the noise floor.
- **Summary:** Cubic-like segments and ohmic response above 2 K do not establish a BKT transition.

### C-05: Linear V-I above T_c(1)

**Check.** The offset curves in the inset are linear over tens of µA around zero and follow the dashed guides. It shows ohmic residual resistance, which does not by itself indicate BKT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b inset
- **Summary:** Linear low-current segments are visible.

### C-06: A second state above about 2 K

**Claim (verbatim).** "but another distinct state appears at temperatures above ~2 K" (Abstract)

**Internal evidence.** Two-step ρ(T) (Fig. 1i inset, 3d inset) and different field scales below 2 K for the one-pulse and trained states (Fig. 3c) show two components with different T_c.

**Literature.** —

**Alternatives.** Two regions in series or parallel with different T_c, which is what 'two states that coexist' amounts to.

**Standard practice.** —

**Strongest reading.** The claim as written, 'state' meaning a second transition component.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i inset; Fig. 3c,d
- **Summary:** A two-component transition is visible.

### C-07: Quantum phase disorder

**Claim (verbatim).** "which shows clear signatures of quantum phase disorder" (Abstract)

**Internal evidence.** Offered: S-shaped ρ(T), a plateau below ~3 K and Arrhenius-to-flat behaviour. The paper's own stiffness estimates (20 and 69 meV; 22 meV after C-12) exceed k_B×5 K = 0.43 meV by about fifty times or more, which puts phase fluctuations far from controlling the transition. The plateau ends abruptly at 2 K in zero field (Fig. 3d), which a series segment turning superconducting explains directly. p. 7 concedes external noise gives similar flat resistance.

**Literature.** Flat resistance from external noise is documented (ref. 28) [C-017]. Ref. 27 reads its own flat resistance as vortex tunnelling but notes other interpretations [C-010].

**Alternatives.** Inhomogeneity (percolating puddles, as the paper's own effective-medium model), noise, self-heating: not excluded.

**Standard practice.** Filtered measurement leads and a probe of phase coherence (P-5).

**Strongest reading.** The higher-temperature component gives a broad, tailed resistive transition consistent with inhomogeneity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 3d,e
- **Would settle it:** Filtered-line transport and a local gap map distinguishing puddles from phase-fluctuating pairs.
- **Summary:** Nothing shown distinguishes quantum phase disorder from inhomogeneity or noise.

### C-08: Upper critical field and coherence length of SC1

**Check.** The blue curve regains ρ_N near 0.1-0.12 T at 1.5 K, and √(Φ0/2πH_c2) = 52 nm agrees with the stated 50 nm. It is a value at 1.5 K (T/T_c ≈ 0.8), not zero temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Matches the figure and the arithmetic.

### C-09: Critical field of SC2

**Claim (verbatim).** "the observed saturation field of ~3 T implies a much shorter coherence length of 𝜉 (2) <10 nm" (p. 7; Fig. 3c)

**Internal evidence.** ρ(B) reaches half ρ_N near 0.25 T, about 90% near 1.5 T and saturates near 3 T; 3 T gives 10.5 nm, not below 10 nm. The paper says H_c2 cannot be determined accurately.

**Literature.** —

**Alternatives.** The saturation field reflects the strongest minority regions.

**Standard practice.** A stated criterion (P-2).

**Strongest reading.** Some part of the sample stays superconducting up to about 3 T, giving a minimum length of order 10 nm in those regions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** H_c2(T) with a fixed criterion.
- **Summary:** Order of magnitude holds for the strongest regions only.

### C-10: Arrhenius to flat crossover

**Claim (verbatim).** "A plot of log(𝜌) vs. 1/T (Fig. 3e)) in the SC2 state shows a crossover from temperature-dependent Arrhenius-like behaviour of 𝜌 at high temperatures to T-independent resistivity at low temperatures where the activation energy is field-dependent." (p. 7; Fig. 3d,e)

**Internal evidence.** Both features are visible in 3e. The 3d main panel agrees with 3e (at 4 K about 0.01-0.02×10⁻⁸ Ω m at 0 T). The 3d inset reads about ten times higher than both (≈0.05×10⁻⁸ between 2 and 3 K against ≈0.0045×10⁻⁸ in 3e; ≈0.2 at 4 K for 0 T), which points to a mislabelled inset axis. The inset is not the evidence for this claim.

**Literature.** —

**Alternatives.** For the flat tail itself, external noise (C-07); the claim describes the shape, not the cause.

**Standard practice.** Consistent axes across panels and inset (P-6).

**Strongest reading.** The claim as written. The inset axis of Fig. 3d should be checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d main panel; Fig. 3e
- **Would settle it:** The numerical ρ(T,B) data behind the panels and the inset.
- **Summary:** Fig. 3e shows the crossover and agrees with the 3d main panel; the 3d inset reads tenfold higher.

### C-11: Collective-creep fit

**Claim (verbatim).** "gives 𝑈0 = 1.38 ± 0.1 𝑚𝑒𝑉, and 𝐻𝑐2 = 1 ± 0.2 T, consistent with Fig. 3c." (p. 7; Fig. 3e inset)

**Internal evidence.** The inset has four points (≈75, 35, 5, 0 K) and the slope reproduces U0 ≈ 16 K = 1.4 meV. But Fig. 3c and p. 7 give a saturation field of about 3 T for SC2, not 1 T. The text calls the plot U against 1/T; it is against B.

**Literature.** —

**Alternatives.** The 3 T figure may be the strongest regions and 1 T a typical value; the paper does not say so and calls them consistent.

**Standard practice.** Uncertainties per point (P-2).

**Strongest reading.** A logarithmic U(B) with U0 ≈ 1.4 meV and a field intercept near 1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Fig. 3e inset; p. 7
- **Would settle it:** State which H_c2 is meant for SC2.
- **Summary:** Fit reproduced; its 1 T does not match the 3 T quoted from Fig. 3c.

### C-12: Stiffness from the creep barrier

**Claim (verbatim).** "we can roughly estimate the energy scale associated with the 2D zero-temperature superfluid stiffness to be Θ(0) ≈ 69 ± 5 𝑚𝑒𝑉" (p. 7)

**Internal evidence.** The text writes U0 = Φ0²t/256π³λ² and Θ = Φ0²d/16π²λ² = 16πU0. Reviewer's calculation: the two-dimensional stiffness in Gaussian units is J = ħ²c²d/16πe²λ² [C-005], and Φ0 = hc/2e gives J = Φ0²d/16π³λ². Then J = 16U0 = 22 meV. The stated expression is larger by π.

**Literature.** The same definition is used in the paper's ref. 30 [C-015] and in ref. 24 [C-005]. The paper's U0 expression is taken as given (ref. 29 not opened).

**Alternatives.** A different stiffness convention would be a pure number, but none gives the π that separates the two expressions; with π³ the result also matches the current-based 20 meV.

**Standard practice.** Recompute.

**Strongest reading.** Θ(0) ≈ 22 meV from the same U0, subject to the model's assumptions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-015; C-005; paper: p. 7
- **Would settle it:** A derivation of the Θ expression.
- **Summary:** A factor of π: 16U0 = 22 meV, not 69 meV.

### C-13: Stiffness from the critical current

**Check.** 3√3 ħ ξ j_c / 4e with ξ = 50 nm and j_c = 70 A/m gives 19 meV; the depairing relation is of the form used by ref. 31 [C-012]. A switching current is at most the depairing current, so this is an order-of-magnitude lower-side estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-012
- **Summary:** Arithmetic reproduces; rough estimate as presented.

### C-14: Stiffness and gap explain the S shape

**Claim (verbatim).** "Such discrepancies are usually observed in superconductors with a moderate amount of disorder32, and are consistent with the S-shaped resistance curve below" (p. 8)

**Internal evidence.** Stiffness far above the gap (20 meV against 0.3 meV) means pairing, not phase ordering, limits T_c. It neither predicts nor explains a broad S-shaped transition; spatial variation of T_c does, as the effective-medium discussion says.

**Literature.** Ref. 32 was not opened.

**Alternatives.** Inhomogeneity alone.

**Standard practice.** A model linking the two (P-5).

**Strongest reading.** The estimates say phase stiffness is large; the S shape points to inhomogeneity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8
- **Would settle it:** A quantitative prediction of the line shape from the stiffness.
- **Summary:** Large stiffness does not account for a broad transition.

### C-15: Vortex pinning and creep in two dimensions

**Claim (verbatim).** "In the presence of a magnetic field we observe behaviour characteristic of vortex pinning and creep consistent with the 2-dimensional (2D) nature of the phase coherent system." (Abstract; p. 7)

**Internal evidence.** Field-activated resistance with a barrier falling roughly as ln B is shown (3e inset, four points). No angle dependence or thickness test is made, so two-dimensionality is taken from the geometry. The flat tail is not shown to be vortex tunnelling.

**Literature.** Ref. 27 reports activated-to-flat resistance in a disordered film and reads it as vortex quantum tunnelling, while noting other readings [C-010].

**Alternatives.** Field suppression of weak links in an inhomogeneous network; noise for the tail.

**Standard practice.** Angle-dependent field data and more fields (P-9).

**Strongest reading.** The resistance is thermally activated in a field, with a barrier that falls roughly as ln B, as expected for vortex creep in a thin film. Two dimensions rest on the film geometry and the ln B form, not on an angle test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; C-010
- **Would settle it:** Field-angle dependence and ρ(T) at many fields with consistent axes.
- **Summary:** Creep-like field dependence shown; 2D character and tunnelling not tested.

### C-16: Full coherence ascertained

**Claim (verbatim).** "Full coherence is ascertained with conventional 4-probe resistance, critical magnetic field (Hc2), voltage-current characteristics and critical current measurements." (p. 2)

**Internal evidence.** These are all transport. They establish a zero-resistance path, which one filament can provide. V-I and H_c2 data are for the ~2 K component and a state with onset ~5 K, not the 8.5 K state. No Meissner, gap or interference measurement is shown.

**Literature.** —

**Alternatives.** Filamentary superconductivity.

**Standard practice.** One thermodynamic or spectroscopic probe (P-13); normal for a claim of a new phase.

**Strongest reading.** A continuous superconducting path exists below about 2 K; up to about 4 K trained states keep a small residual resistance (p. 4; Fig. 3d).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 3
- **Would settle it:** Susceptibility or tunnelling on an exposed area.
- **Summary:** Transport shows zero-resistance paths, not the extent of coherence.

## Group C summary

- Verdicts: 6 Supported, 5 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
