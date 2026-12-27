# Group C: Inverse modelling and the latent defect state

### C-01: regimes imply a latent defect state

**Claim (verbatim).** "The emergent switching regimes identified in Section II A suggest that the observed device variability is governed by an underlying low dimensional latent defect state structure." (Section II B, p. 8)

**Internal evidence.** The step goes from "the I–V curves fall into classes" to "a low-dimensional latent defect state governs them". Nothing between them tests it: the only evidence is that the classes exist. Several other low-dimensional factors would also order the classes: sweep amplitude and step time (the data mix U_sweep 1–1.8 V and t_measure 0.1–1 s), oxide thickness (field at fixed voltage), Cu coverage and morphology, contact barrier heights. The companion paper needs nine or more quantities that vary together per class (C-001, Table 2) to reproduce the shapes, which is a defect landscape with many dimensions in the model.

**Literature.** C-001 (Fig. 1) lists defects, ionic and electronic processes and external factors as factors in oxide switching; a defect factor is a standard hypothesis and not shown by this analysis.

**Alternatives.** The factors above. The sensitivity analysis (Fig. 9) finds weak marginal effects of sweep and protocol variables, which is some evidence against pure protocol effects, but marginal effects do not exclude interactions.

**Standard practice.** P-8, P-30.

**Strongest reading.** A defect-based latent state is a plausible way to order the regimes; it is a hypothesis here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 8–9; C-001
- **Would settle it:** an independent measurement of a defect-related quantity (for example vacancy-related optical or EPR signal, or composition) on devices of different regimes.
- **Summary:** That the classes exist does not show that a defect-density coordinate governs them; this is the premise of the inverse step.

### C-02: effective defect states "retrieved" by reconstructing the I–V curves

**Claim (verbatim).** "each switching regime is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics." (Section II B, p. 9)

**Internal evidence.** The Methods (p. 25) defer the model details to the companion paper (C-001). There, each regime has a parameter set (Table 2) that is described as "representative, physically motivated" and "informed by prior device-level studies", and the vacancy densities "were chosen to represent capacitive-type devices in the 10²⁵ m⁻³ range, memristive behavior in the optimal 10²⁶ m⁻³ range, and more resistive-type switching at higher densities approaching 10²⁷ m⁻³", citing the present paper's wafer trend as the reason. That is an assignment, not a retrieval: no inversion algorithm, search, objective, uncertainty or test of uniqueness is given in either paper. Each parameter set varies at least nine quantities together (oxygen-vacancy density, Cu defect density, Cu layer thickness, distance to the top electrode, two Schottky barriers, conductivity, permittivity and the Poole–Frenkel prefactor; Tables S3 and S4 add more), all of which rise or fall monotonically from the capacitive to the resistive regime, so the vacancy density is one of several co-varying handles. Table 2 and Table S3 differ for the abrupt regime (9×10²⁶ and 8×10²⁶ m⁻³). The simulated curves are compared with min–max normalized curves only (A-05), which discards the absolute current.

**Literature.** Parameter identifiability from data is the standard requirement for calling parameters "retrieved" (C-010, abstract: structural non-identifiabilities show as functionally related parameters).

**Alternatives.** Other parameter sets, for example with a different mix of barrier height and permittivity at a different vacancy density, would likely reproduce normalized shapes; none is tried.

**Standard practice.** P-5, P-29, P-30.

**Strongest reading.** For each regime, a one-dimensional model has a hand-assigned parameter set whose output resembles the normalized experimental shape; the vacancy density in it is one of at least nine tuned quantities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, p. 25; C-001; C-010
- **Would settle it:** a fit with the other parameters fixed or constrained independently, with a profile likelihood of the vacancy density.
- **Summary:** The defect states are assigned by hand in the companion paper with many co-varying parameters; "retrieved" overstates it.

### C-03: Cu and vacancy densities share a "defect state trajectory"

**Claim (verbatim).** "Figure 6 a) reveals a correlation between Cu density nCu and oxygen vacancy density nVO across the seven regimes, indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory." (Section II B, p. 9)

**Internal evidence.** The seven points in Fig. 6a are the n_VO and n_Cu entries of the companion paper's Table 2 (3×10²⁵ … 6×10²⁷ and 8×10²⁵ … 5×10²⁶ m⁻³). Four of the seven n_Cu values are equal (0.50 nm⁻³) and the companion paper states this as a choice: "This represents the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching, after which the transition across regimes is mainly governed by the increasing oxygen-vacancy density." (C-001, Section 8). Both quantities are inputs that the authors set, so their joint ordering follows from how the parameter sets were designed and is not a measured relation. The "saturating exponential" is then a three-parameter function through three points off the plateau and four on it. The rise of n_Cu from the capacitive to the gradual sets is informed in the companion paper by its reading of [31] (dispersed Cu right after deposition, pancakes after annealing; C-001, Section 8), which is a time and temperature effect and not a function of n_VO; the plateau is its stated assumption.

**Literature.** C-001 as above; no measurement of n_Cu or n_VO is reported in either paper.

**Alternatives.** The correlation is by design; the plateau is an assumption.

**Standard practice.** P-12, P-20, P-29.

**Strongest reading.** In the parameter sets chosen for the seven regimes, n_Cu rises with n_VO and then is held constant.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p. 9, Fig. 6a; C-001
- **Would settle it:** independent measurements of Cu and vacancy-related quantities on devices of different regimes.
- **Summary:** Both variables are assigned parameters, and the plateau is an assumption, so their relation is not a finding.

### C-04: Eq. (1) coefficients

**Claim (verbatim).** "With a relative error of 2.53 %, the coefficients were determined to equal n_Cu^max = 0.50 nm⁻³, k = 32.7 nm³ and n_VO^min = 0.02 nm⁻³." (Section II B, p. 9)

**Internal evidence.** Recomputing Eq. (1) with the printed coefficients at the plotted points of Fig. 6a (read at 300 dpi: n_VO ≈ 0.029, 0.05 and 0.08 nm⁻³, ±10 %) gives n_Cu = 0.127, 0.313 and 0.430 nm⁻³ against plotted 0.08, 0.30 and 0.40. The first differs by about 60 %. With the exact values of the companion's Table 2 (n_VO = 0.03, 0.05, 0.08 nm⁻³; n_Cu = 0.08, 0.30, 0.40 nm⁻³) the printed coefficients give 0.139, 0.313 and 0.430 (74 %, 4 %, 7 % off) and a mean relative deviation over all seven points of 12 %, not 2.53 %. The plotted curve crosses n_Cu = 0 at n_VO ≈ 0.023 nm⁻³, not 0.02; with 0.0228 the three values become 0.092, 0.295 and 0.423, which sit within 15 %, 2 % and 6 % of the plotted points. So the coefficients are rounded too coarsely (n_VO^min to one digit) to reproduce the curve, and the quoted 2.53 % cannot be recomputed from the printed values; the definition of the error is not given. The fit has three free parameters, four points on the plateau that fix n_Cu^max, and three points off it. Eq. (1) is negative for n_VO < n_VO^min, and the curve is drawn into negative n_Cu.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-17.

**Strongest reading.** A saturating exponential with these approximate coefficients passes near the seven assigned points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 6a (p. 9–10)
- **Would settle it:** the coefficients with uncertainties at more digits and the definition of the relative error.
- **Summary:** The printed coefficients do not reproduce the plotted curve at the lowest point, and the error cannot be recomputed.

### C-05: oxygen-vacancy density as an effective latent descriptor

**Claim (verbatim).** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology." (Abstract, p. 2; Section III, p. 17)

**Internal evidence.** The coordinate is the n_VO of the seven parameter sets. (i) It is not identified by inverse modelling: the Methods call the step "deriving physically plausible parameter sets that reproduce the different experimentally observed switching responses" (p. 25), and the values were chosen by the authors with reference to the wafer trend (C-001, Section 8), each in a set where eight or more other quantities were tuned alongside. (ii) The paper says the model "intentionally represents the internal material state through effective defect-state coordinates only, without explicitly incorporating … atomistic network topology, or mechanical and structural descriptors" and that the quantities are "effective latent descriptors … rather than direct physical concentrations" (pp. 25–26). So no disorder or topology variable enters the descriptor; the MD defect densities (Fig. 8) belong to a different, ion-bombarded system and are not mapped onto the seven values (D-08); nothing measured on these devices relates to disorder, composition or topology. (iii) The descriptor "compresses the combined influence" of three things, so it can be anything monotone along the regime sequence; any co-varying parameter (barrier height, conductivity, permittivity, Poole–Frenkel prefactor) orders the regimes equally well. A keyword search of C-001 finds no run in which n_VO alone is varied. (iv) The two papers cite each other for the numbers: the companion takes its vacancy range from the trend reported here (its v1 lists this paper as "Manuscript in preparation"), and this paper takes n_VO from the companion. Scale check: SiO₁.₇ at 22 Si per nm³ is O-deficient by about 6.6 nm⁻³, and the MD counts only 0.3–0.5 nm⁻³ as V_O there, so the labels refer to different things.

**Literature.** C-001 (parameter sets chosen, vacancy ranges "chosen to represent"); C-010 (identifiability needs profile or equivalent analysis); the paper's [41] (C-019, abstract only) discusses the limits of the "oxygen vacancy" defect model in amorphous oxides (alumina), in line with the paper's caution that the coordinate is not an isolated vacancy density.

**Alternatives.** An ordering parameter that tracks conductivity (any of the co-varying parameters); sample-to-sample thickness or Cu morphology differences.

**Standard practice.** P-8, P-12, P-13, P-29, P-30: a latent-variable claim needs an identifiability analysis and an independent measurement of the variable.

**Strongest reading (the authors' reply, Phase 7).** The paper itself calls the quantities "effective latent descriptors … rather than direct physical concentrations" (p. 26); in the one-dimensional model of C-001 the seven regimes are reproduced by sets ordered by n_VO (C-001 Fig. 10, Table 2), so n_VO serves as an effective ordering coordinate of the regimes. That narrower statement is established. Not established: that it was identified from the data, that it is unique among the nine co-varying parameters, or that it captures disorder or topology.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, C-02
- **Basis:** paper: p. 9, pp. 25–26, Fig. 6a, Fig. 8; C-001; C-010
- **Would settle it:** an identifiability analysis of the vacancy density with the other parameters free, together with a measurement of a defect-related quantity on devices of known regime.
- **Summary:** Only a model-level ordering coordinate labelled n_VO is established: a chosen parameter, one of at least nine that co-vary, not identified and not linked to disorder or topology.

### C-06: coupling to the electrical response

**Claim (verbatim).** "This latent descriptor is strongly coupled to … electrical response, linking otherwise hidden material properties to observable device characteristics." (Abstract, p. 2)

**Internal evidence.** The coupling is that the parameter set with a higher n_VO gives a more conductive I–V shape (Fig. 4c, Fig. 6a; C-001, Fig. 10). This is a property of the model: n_VO was assigned to regimes in order of conductivity, and a model parameter that is ordered by the response has a coupling to the response. Nothing links n_VO to a hidden material property, since it is not measured (C-05).

**Literature.** C-001 (the regimes shift upward in current from capacitive to resistive with the parameter sets).

**Alternatives.** The coupling is by design.

**Standard practice.** P-12, P-13, P-29.

**Strongest reading.** In the one-dimensional model, the parameter sets that reproduce the more conductive regimes have higher vacancy densities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-05
- **Basis:** paper: Fig. 4c, Fig. 6a; C-001
- **Would settle it:** the same as C-05: a measured quantity independent of the model.
- **Summary:** The ordering exists inside the model by construction; "hidden material properties" are not tied to the devices.

### C-07: coupling to Cu redistribution

**Claim (verbatim).** "This latent descriptor is strongly coupled to both Cu redistribution …" (Abstract, p. 2; Section II B, p. 9)

**Internal evidence.** The paper reports no measurement of Cu (no TEM, depth profile or composition) for the devices of the dataset. "Cu redistribution" appears in the paper only as the model parameter n_Cu (Fig. 6a, Eq. 1) and in the citation of the companion work [31], whose abstract describes the thermal evolution of embedded Cu into pancake-like nanoparticles by in situ TEM (C-002, abstract) in a TiN//Cu//TiN device; a time and temperature effect, not a function of a vacancy density. The same abstract describes, separately, a bias-driven oxygen-vacancy redistribution that lowers interfacial barriers and recruits Cu-pancake pathways into a parallel conduction ensemble in operation (C-002). That couples vacancy motion to conduction through existing pancakes in analog devices; it does not describe Cu redistribution as a function of a vacancy density that differs between regimes or wafer positions. The relation in Fig. 6a is between two assigned parameters, with the plateau set by assumption (C-03; C-001). The word "redistribution" would need a change of Cu with n_VO that is measured.

**Literature.** C-002 supports Cu pancake formation in these devices at abstract level and links vacancy redistribution to pathway recruitment in operation, not to Cu redistribution across regimes. C-001 states that n_Cu "increases from 8×10²⁵ m⁻³ in the capacitive regime to 5×10²⁶ m⁻³ in the gradual switching regime and is then kept constant".

**Alternatives.** Thermal history (3 days to 3 months of degradation time, which the sensitivity analysis finds weak: Fig. 9); the companion paper's own picture that "predominantly capacitive-like characteristics immediately after room-temperature deposition" turn memristive upon Cu pancake formation (C-001, Section 8), which is a time effect, not a wafer-position effect.

**Standard practice.** P-8, P-12, P-13, P-30.

**Strongest reading.** In the parameter sets used for the model, the Cu density parameter rises with the vacancy density parameter and then is held constant. The authors' reply (Phase 7) is that "Cu redistribution" is a model-level effective quantity (pp. 25–26) and that its rise from the capacitive to the gradual regime follows the Cu-pancake formation seen in [31]. That does not rescue the claim: the model-level relation is one between two inputs with no model output that depends on it, the plateau covers four of seven points, and the direction of the Cu trend comes from time and temperature, not from n_VO. No narrower form with evidential content stands (unlike C-05 and C-06, where model outputs depend on the parameter).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 6a, p. 9, pp. 25–26; C-001; C-002
- **Would settle it:** a measurement of Cu distribution (for example cross-sectional TEM or EDX) on devices from the centre and the edge of the wafer.
- **Summary:** No Cu quantity is measured in the paper; the relation is between two assigned model parameters.

### C-08: the reconstructed landscape and wafer position

**Claim (verbatim).** "The reconstructed ensemble averaged oxygen vacancy landscapes reveal wafer position as the dominant determinant of defect state evolution across all investigated process conditions." (Section II B, p. 10)

**Internal evidence.** ⟨n_VO⟩(r, t, P) in Fig. 6b is a weighted mean of the seven values of Fig. 6a with the yields of Fig. 5 as weights, so it holds no information beyond Fig. 5 and the seven assigned values. It shows a strong dependence on r because Fig. 5 does (B-07). The text calls ⟨n_VO⟩ an "expected value" and an "ensemble averaged defect state expectation value", which is an arithmetic mean. I recomputed it from the readings of Fig. 5 and Fig. 6a (125 W, 50 s): at r = 0 an arithmetic mean gives ≈ 0.8 nm⁻³ and a geometric mean ≈ 0.12 nm⁻³; at r = 50 mm ≈ 2.5 and ≈ 1.1 nm⁻³. Fig. 6b shows ≈ 0.1 and ≈ 1 nm⁻³. The plotted quantity is therefore a geometric mean (an average of log n_VO), which is a different statistic from the one described and changes values by up to a factor of seven. For 200 W, 50 s at r = 50 mm: arithmetic ≈ 1.8, geometric ≈ 0.56, plot ≈ 0.3–0.5.

**Literature.** None.

**Alternatives.** The radial dependence of the landscape is the radial dependence of the yields.

**Standard practice.** P-19: a derived panel is not independent evidence.

**Strongest reading.** Fig. 6b re-expresses the radial dependence of the regime yields as a mean of assigned values; wafer position dominates because it dominates the yields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 5, Fig. 6a,b, p. 10 (my recomputation from readings, ±2 points on yields and ±10 % on n_VO)
- **Would settle it:** the definition of ⟨n_VO⟩ stated and an uncertainty on it.
- **Summary:** Fig. 6b adds no independent information and its averaging is geometric where the text implies arithmetic.

### C-09: power dependence of the onset

**Check.** Fig. 6b, read at 300 dpi: at 125 W (50 s) ⟨n_VO⟩ ≈ 0.1 nm⁻³ at the centre rising from r ≈ 20 mm to ≈ 1 nm⁻³ at 50 mm; at 200 W ≈ 0.1 nm⁻³ at the centre with the rise starting near 30–35 mm to ≈ 0.3–0.5 nm⁻³. The statement matches the plot. It inherits the smoothing and absent uncertainty of B-09 and the averaging convention of C-08; both powers are represented by few wafers (Fig. S2 shows three at 125 W and two at 200 W among its six).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The text matches Fig. 6b; the plotted quantity derives from the yields.

### C-10: deposition time and the edge

**Check.** Fig. 6b: at 125 W the edge value falls from ≈ 1 nm⁻³ at 50 s to ≈ 0.5 nm⁻³ at 100 s; at 200 W from ≈ 0.4 to ≈ 0.3 nm⁻³; little change at the centre. The text matches. The same caveats as C-09 apply.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The text matches Fig. 6b.

### C-11: agreement with the switching-type distribution and previous work

**Claim (verbatim).** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices, where the oxygen-vacancy density is known to strongly influence the transition between regimes [33, 34]." (Section II B, p. 11)

**Internal evidence.** The agreement with the switching-type distribution is by construction (C-08). [33] is on TiN/HfO₂/Pt devices and its abstract describes bias-driven interfacial-to-filamentary transitions with two defect-migration models; it does not state a vacancy-density dependence (C-004). [34] is on ZnO/ZnO₁₋ₓ; the title is about oxygen deficiency and the companion paper describes it as a transition "depending on the oxide-layer thickness and oxygen-vacancy concentration" (C-005; C-001); the full text was not reached.

**Literature.** C-004 (abstract only), C-005 (metadata, second-hand description in C-001).

**Alternatives.** Not needed.

**Standard practice.** Citations should be applied within the system of the cited work.

**Strongest reading.** Other oxide systems show regime changes that depend on bias, thickness and oxygen deficiency; the trend here is consistent with the yields because it is computed from them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** C-08
- **Basis:** C-004; C-005; C-001
- **Would settle it:** the full text of [33] and [34], with the passages on vacancy density.
- **Summary:** Consistency with the yields is circular and the two cited works are other oxides, read at abstract or record level only.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (C-01 Unsupported, C-02 Partially Supported, C-03 Unsupported, C-04 Partially Supported, C-05 Partially Supported after the Phase 7 defence pass, C-06 Partially Supported, C-07 Unsupported, C-08 Partially Supported, C-09 Supported, C-10 Supported, C-11 Partially Supported.)
- Claims that other groups depend on: C-02, C-03, C-05, C-07, C-08
- Registry changes made in this phase: none
