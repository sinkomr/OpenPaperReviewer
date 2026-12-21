# Group C: Reverse-engineered defect-state landscape

Reviewer's check used throughout this group. The paper states how the map of Fig. 6b is made: "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions, an ensemble averaged defect state expectation value is obtained for each process condition" (p. 9-10). It does not state the kind of mean. The check below confirms the construction and identifies the mean. The seven points of Fig. 6a were read from the panel at 300 dpi (+/- 2 %): n_VO = 0.030, 0.050, 0.079, 0.30, 0.79, 3.0, 6.0 nm^-3 and n_Cu = 0.08, 0.30, 0.40, 0.50, 0.50, 0.50, 0.50 nm^-3, from capacitive to resistive. The class yields Y_i were read from Fig. 5 and the map from Fig. 6b at eight radii for four conditions (32 points). The yield-weighted mean of log n_VO, exp(Σ Y_i ln n_VO,i), reproduces Fig. 6b at all 32 points within one contour bin: for 125 W/50 s it gives 0.12, 0.21, 0.47 and 1.09 nm^-3 at r = 0, 20, 30 and 50 mm against 0.11-0.14, 0.17-0.21, 0.40-0.48 and 0.91-1.11 read from the map. The arithmetic mean Σ Y_i n_VO,i gives 0.79, 1.31, 1.92 and 2.56 nm^-3, far outside the map's values.

### C-01: Vacancy density identified by inverse modelling as a latent descriptor

**Claim (verbatim).** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology" (Abstract, p. 2; Sec. II B p. 9; Sec. III p. 17; Sec. V B p. 25-26)

**Internal evidence.** The paper describes the step in one sentence: each regime "is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics" (p. 9). Sec. V B (p. 25) refers to "physically plausible parameter sets" and sends the reader to Ref. [32] for everything else. No objective function, fitting procedure, parameter uncertainty or uniqueness test appears. The seven n_VO values in Fig. 6a are round numbers (0.03, 0.05, 0.08, 0.3, 0.8, 3, 6 nm^-3). The agreement offered is Fig. 4c (A-04). The paper itself says the variables "should therefore be interpreted as effective latent descriptors of the internal transport environment rather than direct physical concentrations" (p. 26). For the second half of the claim, the only passage is Sec. III (p. 17), which states that the coordinate "compresses the combined influence of intrinsic defects, structural disorder, and network compliance"; no analysis relates the seven values to any measure of disorder or topology.

**Literature.** Ref. [32] was read in full [C-001]. Its Table 2 lists the same values (abrupt switching is 9e26 m^-3 in its Table 2 and 8e26 m^-3 in its Table S3; Fig. 6a uses 0.8 nm^-3). It describes each curve as "one representative simulation obtained using a physically plausible parameter set", and states: "the values used for the device simulations were chosen to represent capacitive-type devices in the 10^25 m^-3 range", memristive behaviour near 10^26 and resistive behaviour approaching 10^27, giving as the reason the radial increase of vacancy density reported by the paper under review (its Ref. [34]). Nine quantities differ between the seven sets, including background conductivity over three decades and the Poole-Frenkel prefactor over four. So the values were chosen, not estimated, and chosen with reference to the result that this paper derives from them. The abstract of Ref. [41] supports the general point that oxygen deficiency in amorphous oxides is not only vacancy-like [C-007]; it does not connect this model's parameter to disorder.

**Alternatives.** The seven classes are ordered by how conducting they are. Any model input that rises monotonically along that order would serve equally as "the" descriptor: the background conductivity or the Poole-Frenkel prefactor in the same parameter sets do. Nothing shown singles out vacancy density.

**Standard practice.** Inverse modelling means estimating parameters from data with a stated objective, uncertainties and an identifiability check (P-26), usually backed by an independent measurement (P-12). None is present; the claim needs the first.

**Strongest reading.** In a device model with seven hand-chosen parameter sets, vacancy density is one of nine inputs that rise from the capacitive to the resistive class; it can be used as an ordinal label for the classes. That narrower statement stands. That it was identified by inverse modelling, or that it captures structural disorder and defect topology, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B p. 9; Sec. V B p. 25-26; Fig. 6a; C-001
- **Would settle it:** A fit of the model to absolute I-V curves with a stated objective and profile-likelihood intervals for n_VO, and an independent measurement of defect density on centre and edge devices.
- **Summary:** The vacancy values are hand-chosen inputs co-varied with eight other parameters; they order the classes but were not identified by inversion or linked to disorder.

### C-02: Cu and vacancy density on a shared trajectory

**Claim (verbatim).** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory." (Sec. II B, p. 9; said of the correlation between n_Cu and n_VO in Fig. 6a)

**Internal evidence.** Fig. 6a has seven points. Four of them have n_Cu = 0.50 nm^-3 exactly while n_VO runs from 0.3 to 6 nm^-3; three lie on a rising branch. The paper does not say how n_Cu was obtained.

**Literature.** Ref. [32] states it [C-001]: "This assumption is reflected in the parameter sets in Table 2, where NdCu increases from 8 × 10^25 m^-3 in the capacitive regime to 5 × 10^26 m^-3 in the gradual switching regime and is then kept constant", representing "the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching". The shape of Fig. 6a, a rise followed by a plateau, is therefore an assumption built into the inputs.

**Alternatives.** The correlation is what any two inputs raised together by the modeller would show. No alternative parameter sets (for example constant n_Cu throughout, or n_Cu rising throughout) were tested for whether they reproduce the curves equally well.

**Standard practice.** A relation between two inferred quantities is evidence only if each was inferred independently (P-22, P-26).

**Strongest reading.** In the chosen parameter sets n_Cu was raised with n_VO for three classes and held fixed for four.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-001
- **Would settle it:** Independent estimation of n_Cu and n_VO per class with intervals, or a measurement of dissolved Cu against position on the wafer.
- **Summary:** The Cu-vacancy relation is a pattern in hand-chosen model inputs, whose plateau the source of the values states to be an assumption.

### C-03: Saturated-exponential fit, Eq. (1)

**Claim (verbatim).** "This relationship is well approximated by a saturated exponential dependence ... 2.53 %, the coefficients were determined to equal" (Sec. II B, p. 9; coefficients 0.50 nm^-3, 32.7 nm^3 and 0.02 nm^-3)

**Internal evidence.** Recomputed from the seven points read off Fig. 6a. With the printed coefficients, Eq. (1) gives n_Cu = 0.139, 0.313 and 0.430 nm^-3 at n_VO = 0.03, 0.05 and 0.08, against plotted values 0.08, 0.30 and 0.40: errors of 74 %, 4 % and 7 %, a mean of 12 % over the seven points. The plotted curve crosses zero at n_VO = 0.024 +/- 0.001 nm^-3, not 0.02; with n_VO^min = 0.025 the mean error is 2.4 %, close to the stated 2.53 %. So the printed 0.02 is a rounding that does not reproduce the curve or the error. The definition of "relative error" is not given. Four of the seven points lie on the plateau and fix n_Cu^max; the other three points determine the remaining two parameters, leaving one degree of freedom.

**Literature.** None.

**Alternatives.** Any saturating function with two shape parameters passes within a few per cent of three points and a plateau.

**Standard practice.** Fit parameters with uncertainties and enough digits to reproduce the curve (P-3, P-16).

**Strongest reading.** A saturating exponential passes through the seven chosen points; the functional form is not tested by them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1) p. 9; Fig. 6a
- **Would settle it:** The coefficient n_VO^min to three significant digits and the definition of the error.
- **Summary:** The curve fits the points, but the printed coefficients give a 12 % mean error, not 2.53 %, and three points constrain two parameters.

### C-04: Descriptor "strongly coupled" to Cu redistribution and electrical response

**Claim (verbatim).** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics." (Abstract, p. 2; Sec. III p. 17; Sec. IV p. 18)

**Internal evidence.** Coupling to Cu redistribution: the only evidence is Fig. 6a and Eq. (1). The paper contains no measurement of Cu distribution in any device of this study, by position, power, time or class. Coupling to electrical response: the descriptor was assigned to each response class, one value per class (C-01), and the map of Fig. 6b is computed from the class yields (see the check at the head of this group). A quantity defined from the response classes is related to them by definition.

**Literature.** Ref. [32], the source of the values, states that the vacancy values "were chosen to represent" the classes and that the plateau of n_Cu is an "assumption" [C-001]. Ref. [31]'s abstract reports Cu redistribution into pancake-like particles on heating, observed by in situ microscopy [C-003]; that establishes that Cu redistributes, not that its amount or state follows the vacancy coordinate. Ref. [45]'s abstract reports a broad distribution of Cu migration barriers in amorphous silica [C-014]; it is consistent with structure-dependent Cu transport and says nothing about this descriptor.

**Alternatives.** The ordinary explanation of Fig. 6a is that it plots two inputs the modeller varied together. Nothing in the paper excludes it, and the source of the values confirms it.

**Standard practice.** A coupling between a latent variable and two observables is normally shown by inferring the variable from one data set and predicting the others, or by an independent measurement (P-12, P-13, P-26). Here the electrical response is the only data, and it is used to define the variable.

**Strongest reading.** The device model reproduces the normalized curve shapes of the seven classes with parameter sets in which the vacancy input rises from class to class and the Cu input rises and is then held fixed. This describes the inputs of a model. It is not a narrower form of the claim: no coupling was measured or inferred in either direction, so no part of the claimed coupling is established by the evidence. The authors could reply that the parameter sets are physically motivated by the microscopy of Ref. [31]; motivation makes the assumption reasonable, it does not turn the assumption into a finding. The claim may be true.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, C-02
- **Basis:** paper: Fig. 6a; Sec. II B p. 9; Sec. V B p. 25-26; C-001
- **Would settle it:** Measured Cu morphology or dissolved Cu content (for example cross-sectional microscopy with spectroscopy) on devices of known class from the wafer centre and edge, set against an independently inferred vacancy density.
- **Summary:** Both couplings are built in: the descriptor is assigned per response class, and its relation to Cu is an assumption of the cited model's inputs.

### C-05: Low central values and a nonlinear rise to the edge

**Claim (verbatim).** "In both power regimes, defect densities remain comparatively low and of similar magnitude within the wafer center ... Beyond this region, oxygen vacancy densities increase nonlinearly toward the wafer edge" (Sec. II B, p. 10-11)

**Internal evidence.** Read from Fig. 6b: at r = 0 all six conditions lie at 0.09-0.14 nm^-3; at 20 mm at 0.14-0.21; at 50 mm at 0.32-1.11 nm^-3. As a description of the plotted map the sentence is accurate. The check at the head of this group shows what the plotted quantity is: the yield-weighted mean of the logarithm of seven fixed values. The caption calls it "the expected value"; the ordinary (arithmetic) expected value would be 0.7-0.9 nm^-3 at the centre and 1.5-2.6 nm^-3 at the edge, a rise by a factor of 1.7-3.2 where the plotted quantity rises by 3-9 (P-16). The paper does not say which mean was used.

**Literature.** None.

**Alternatives.** Not applicable to a description of a constructed map.

**Standard practice.** The averaging rule should be stated (P-9); this is a clarification.

**Strongest reading.** The plotted map is low and similar across conditions inside about 20 mm and rises towards the edge: the claim as written, for the quantity plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Fig. 5; Fig. 6a
- **Summary:** The map does show similar low central values and an edge rise; it is a log-mean of seven class values weighted by the yields.

### C-06: Earlier and stronger edge rise at 125 W than at 200 W

**Claim (verbatim).** "the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W, where comparable amplification is shifted to larger radii (approximately 35 mm)" (Sec. II B, p. 11)

**Internal evidence.** Read from Fig. 6b and recomputed from Fig. 5. Edge values (r = 50 mm) at 50, 75, 100 s: 125 W: 1.09, 0.89, 0.62 nm^-3; 200 W: 0.56, 0.47, 0.37 nm^-3. So 125 W ends about 1.7-1.9 times higher: supported. The onset radii are not resolved: at 50 s the map has doubled from its central value by about 20 mm at 125 W and by about 28 mm at 200 W, and the 200 W map rises smoothly from the centre with no feature at 35 mm. The contrast depends on the averaging rule: with the arithmetic mean the edge values are 2.6 against 1.8 nm^-3 (a factor 1.5). No uncertainty is given, and the number of wafers per condition is unknown (P-3, P-19).

**Literature.** None.

**Alternatives.** Wafer-to-wafer differences at fixed setting (B-02), with few wafers per power.

**Standard practice.** As for B-05 (P-20).

**Strongest reading.** The constructed map is about 1.5-1.9 times higher at the edge at 125 W than at 200 W.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; Fig. 5
- **Would settle it:** Radial profiles of the map for each power with wafer-bootstrap bands.
- **Summary:** The 125 W map does end about 1.7-1.9 times higher at the edge; the quoted onset radii are not resolved and no uncertainty is given.

### C-07: Radial trend "consistent with" the observed switching types

**Claim (verbatim).** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices, where the oxygen-vacancy density is known to strongly influence the transition between regimes" (Sec. II B, p. 11)

**Internal evidence.** The paper says that the map is obtained by weighting the class values with the observed class yields (p. 9-10), and the check at the head of this group confirms it: Fig. 6b is reproduced from the Fig. 5 yields and seven constants at every point sampled. The "radial defect-density trend" and "the observed distribution of switching types" are therefore the same data in two encodings. The first half of the sentence is true as written, but only by construction: the agreement is an identity and tests nothing (P-18). The following sentences of the paper (low values "correlate with an increased occurrence of capacitive-like and leakage-like functionalities") restate the same identity, since those classes were given the lowest values. The paper nevertheless goes on to treat the map as a separate physical result (C-04, F-04).

**Literature.** Ref. [33]'s abstract describes HfO2 devices in which transitions between interfacial and filamentary switching are "voltage‐driven" and repeatable in one device [C-004], that is at fixed composition; it does not show vacancy density controlling the transition. Ref. [34] could be confirmed only as a record; its title concerns ZnO memristors and "the effects of oxygen deficiency and thickness" [C-005]. The two references are for other oxides and, as far as they could be read, give at most indirect support.

**Alternatives.** Not applicable: there is no independent observation to explain.

**Standard practice.** Consistency is evidence only between independently obtained quantities (P-12).

**Strongest reading.** The map agrees with the yields because it is computed from them, as the paper's own description of the construction says. That narrower statement stands. The agreement is not independent evidence for a defect-density trend, and the agreement with earlier studies could be checked only against one abstract and one record, for other oxides.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Sec. II B p. 9-10; Fig. 5; Fig. 6a; Fig. 6b; C-004
- **Would settle it:** Class yields predicted for wafers left out when the model parameters were set, or a vacancy-sensitive measurement along the wafer radius.
- **Summary:** The map is computed from the yields, as the paper states, so the agreement holds by construction and is not independent evidence; the two cited studies concern other oxides.

### C-08: Deposition time as suppressing edge defect accumulation

**Claim (verbatim).** "Increasing deposition time primarily acts as a secondary modulation mechanism, exerting limited influence in central wafer regions but progressively suppressing defect accumulation at the wafer’s edge, particularly under low power conditions." (Sec. II B, p. 11)

**Internal evidence.** The pattern is in Fig. 6b (edge values at 125 W: 1.09, 0.89, 0.62 nm^-3 for 50, 75, 100 s). Its reading as defect suppression rests on the class-to-density assignment of C-01. Deposition time was varied, in the paper's words, "to explore the influence of different SiOx thicknesses" (p. 20): a film deposited for 100 s is about twice as thick as one deposited for 50 s. The class parameter sets were made for one thickness.

**Literature.** Ref. [32], read in full, simulates a fixed oxide thickness of 9.2 nm and reports from its own parametric study that changing thickness from 12.2 nm to 6.2 nm changes the response, thinner films tending to localized, filament-like conduction and thicker ones to "capacitive/interface-type" behaviour [C-001]. The abstract of Ref. [30], on the same stack, concludes: "The findings highlight the importance of SiOx and Cu thickness in determining switching behavior" [C-002].

**Alternatives.** A thicker film at unchanged defect density: lower field at the same sweep voltage, hence fewer resistive and more capacitive curves, the direction observed (B-04, B-05). Nothing separates this from a change in defect density.

**Standard practice.** Thickness measured per condition and used as a model input (P-8); the claim needs it.

**Strongest reading.** Longer deposition lowers the constructed map at the edge; whether defects or thickness shift the classes is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Sec. V A p. 20; Fig. 6b; C-001; C-002
- **Would settle it:** Device simulations at the measured thickness for each deposition time with defect parameters held fixed, compared with the observed class shifts.
- **Summary:** Deposition time changes film thickness, which the companion model says changes the response; the paper reads the shift as defect suppression without separating the two.

### C-09: "Defect-enabled but self-limiting redistribution process"

**Claim (verbatim).** "The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process" (Sec. III, p. 17)

**Internal evidence.** The coupling is Eq. (1) fitted to Fig. 6a. It is not observed: C-02 shows that the plateau is an assumption of the model inputs. The mechanism is proposed without any further evidence.

**Literature.** As for C-02 [C-001]. Ref. [45]'s abstract concerns Cu clusters and migration barriers in amorphous silica [C-014] and makes the mechanism plausible in general terms only.

**Alternatives.** No physical process is needed to explain a curve drawn through chosen inputs.

**Standard practice.** As for C-04.

**Strongest reading.** A hypothesis for future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 6a; Sec. III p. 17; C-001
- **Would settle it:** Measured Cu uptake against an independent defect measure across the wafer.
- **Summary:** The saturating relation it interprets is an assumption of the model inputs, so no redistribution process is evidenced.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Changed in Phase 7: C-07 from Unsupported to Partially Supported (see `07_verification.md`)
- Claims that other groups depend on: C-01 (E-03, F-01, F-02), C-05 (F-04), C-06 (F-08), C-07 (F-01)
- Registry changes made in this phase: none
