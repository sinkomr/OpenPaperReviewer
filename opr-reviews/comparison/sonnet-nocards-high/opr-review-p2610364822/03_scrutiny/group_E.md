# Group E: Critical-current oscillations and the interference model

### E-01: Ic(H) central maximum, tail and 24 Oe oscillations

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail and small oscillations of period ΔH≈24 Oe" (Abstract; Sec. III pp. 30-31; Sec. IV)

**Internal evidence.** The figure that carries this claim is cited as 'Ref. [XX]' (11 placeholders) and 'figure 26', and the PDF has only Figs. 1-18, so the Ic(H) curve, its error bars and its fit cannot be seen. The nearest evidence is the raw I-V sets. Fig. 16 (2 K, 40 fields 5-200 Oe) shows Ic falling monotonically with field with no visible non-monotonic structure at the figure's resolution. Fig. 17 (4 K, 1.9-20 Oe) shows curves that overlap, an onset near 0.04 A, whereas Fig. 18 (4 K, 0-16 Oe) shows onsets at 0.11-0.16 A and the text gives Ic(0) = 156 mA. The criterion is 1e-7 V against noise of about 3e-8 V (Fig. 18). The text calls the oscillations 'small' and 'very clearly observed' (p. 31); how small is not stated. No error bars, sweep direction, or repeat is described.

**Literature.** C-003: Ic is conventionally set by an electric-field criterion; a 1e-7 V criterion that is only a few times the noise in Fig. 18 makes the extracted Ic sensitive to that noise. The main reference [23] (AIP Conf. Proc. 58, 33) could not be opened; the abstract of its companion paper [23](c) (C-011) describes Josephson-coupled grain assemblies with 'peculiar quantum interference properties' but shows no Ic(H) curve.

**Alternatives.** Magnet remanence and field history (only a 0.21 Oe PPMS residual field is corrected); vortex entry, pinning and flux jumps in the grains; noise in the Ic extraction; heating of the Cu matrix at 0.1-0.8 A; contact or tap changes between runs (Figs. 17 and 18 disagree about Ic by a factor of four); demagnetization. None is excluded by a stated measurement.

**Standard practice.** Raw I-V and the Ic(H) extraction side by side, up and down sweeps, several temperatures and samples, error bars, a null case (P-9, P-10, P-22, P-23).

**Strongest reading.** Nothing about the oscillation itself can be established from the PDF; Fig. 16 shows Ic decreasing with field.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 31 ('Ref. [XX]', 'figure 26') -- figure absent; Figs. 16-18
- **Would settle it:** The Ic(H) curve with its raw I-V curves, sweep directions, repeat runs and the field-axis calibration.

### E-02: Oscillations are quantum interference between coupled grains

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract; Sec. III Eqs. 45-62; Sec. V)

**Internal evidence.** Even granting the oscillation, the paper's own numbers do not give its period. Eq. 48 sets zeta = 2.7 (R/lambda)(1/H1) = 0.065, whose sin(zeta H) has period 2 pi/zeta = 97 Oe (zeros every 48 Oe). The 24 Oe period needs zeta = 0.26-0.27 per Oe, which follows from R/lambda = 1.5 only with H1 = 15 Oe, the value 'value measured in the curve' on p. 31 from a curve not shown. With the paper's own Hc1J the result is 0.041 per Oe (99.93 Oe at 2 K) or about 1.1 per Oe (3.61 Oe, Fig. 11). R/lambda = 1.5 is itself an input from which lambda_j = 0.06 cm is derived (Eqs. 49-52), not a fit. For the comparison with data the exponent 1/2 of Eq. 45 is replaced by 2 'in greater amplitude' (Eq. 55), so the curve compared is not the model's. The model's sin(gamma)/gamma depends on the sample size R (1 mm), a Fraunhofer pattern of the sample as a whole, whereas Eqs. 57-62 read the period as the flux quantum through a grain-scale loop: two different mechanisms, one period. With the SEM statistics (diameter 2.2 um, edge spacing 1.2 um, C-002) a grain-scale loop of about 4-12 um² would give a period of 1.8-5.4 Oe, not 24 Oe. With grain sizes spanning 1-4 um the loop areas are broadly distributed, and a random array is expected to smear any period. The paper states in Sec. III that orientations are random.

**Literature.** Ref. [23] (Rosenblatt and co-workers) is the model source; the main proceedings paper could not be opened, and the abstract of [23](c) (C-011) says such grain assemblies 'possess peculiar quantum interference properties'. The cited titles (23d, 23e) concern interference and critical currents in random 3D assemblies, which means the interference mechanism in such systems is already part of the cited literature, but the paper does not say what that work predicts for the period. Ref. [44] was not checked.

**Alternatives.** Instrumental or protocol artefacts (E-01 alternatives); vortex dynamics in the grains or in the network; geometric resonances of the sample; reproducibility between I-V sets. No measurement separates them from interference, such as a period that scales with measured grain spacing across samples or a disappearance above Tc(J).

**Standard practice.** Period predicted before the fit, from independently measured geometry; a null sample; temperature and sample dependence of the period (P-6, P-7, P-27).

**Strongest reading.** The paper shows no result that distinguishes quantum interference from the ordinary field suppression of Ic.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Eqs. 48, 54-55 and p. 31 (H1 = 15 Oe; exponent 1/2 replaced by 2); Eqs. 57-62; C-002
- **Would settle it:** Ic(H) of several samples with independently measured grain geometry, predicting the period before the fit and showing it scales with that geometry.

### E-03: Flux gradients destroy phase coherence at higher fields

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract; Sec. IV)

**Internal evidence.** No measurement of phase is made, and the damping of the oscillation is in the missing figure. The claim also fixes the end of the oscillation at Hc2J = 199.25 Oe 'exactly', though that value is a feature read from an M(H) loop to 0.01 Oe (B-06). Fig. 16 shows that Ic falls with field over 5-200 Oe, which would also occur if vortices enter the network.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Ordinary field suppression of the weak links (Josephson-vortex entry); pinning; self-field; heating.

**Standard practice.** A mechanism claim is tested by a measurement sensitive to the proposed variable (P-7).

**Strongest reading.** Ic is suppressed as the field rises (Fig. 16); 'randomize the phase' is a model statement.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: no phase measurement; Fig. 16 shows monotone suppression
- **Would settle it:** Ic(H) beyond Hc2J with the I-V shape (n-value) tracked, and a model-independent test of phase coherence such as Shapiro steps in the network.

### E-04: Effective-medium theory describes magnetic and transport results

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current" (Abstract; Sec. V)

**Internal evidence.** The 'correlation' consists of using Hc1J = 99.93 Oe and Hc2J = 199.25 Oe from M(H) as the field where oscillations vanish, and H1 = 15 Oe from another M(H) for the period; there is no quantitative comparison of a model prediction with a measured transport quantity. Parameters are set by assumption (R/lambda = 1.5), by choice (H1 = 15 Oe; exponent 2) and are inconsistent with Eq. 48 (E-02). The sample dimension R = 1 mm enters but the grain geometry does not.

**Literature.** The main reference [23] could not be opened (the abstract of [23](c) is C-011); the paper itself says that the model was 'proposed by [23]' for low fields and currents.

**Alternatives.** A generic Fraunhofer-like decay of Ic with field fits any weak-link system; agreement with it is not specific to the proposed theory.

**Standard practice.** Parameters fixed independently of the fit, and stated agreement measures (P-27).

**Strongest reading.** Magnetization and transport are qualitatively consistent with a granular weak-link superconductor; a quantitative description is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Eqs. 45-55, p. 31 (parameter choices)
- **Would settle it:** A fit of Ic(H, T) with parameters fixed from M(H) and SEM data, with residuals.

### E-05: Evidence for a three-dimensional Josephson junction array

**Claim (verbatim).** "supporting a three-dimensional Josephson junction array in a Cu matrix" (Abstract; title)

**Internal evidence.** What is shown: two-step magnetization transitions (B-01), a field-sensitive Ic of order 10² A/cm² (C-06), and quantities read from M(H). What a junction array requires is not shown: well-defined coupled junctions with a lattice or at least known geometry (the grains vary 1-4 um in diameter and are not shown to be regularly spaced, A-03, A-05); junction critical currents; a transport signature such as Shapiro steps or Fraunhofer-type patterns with a period set by measured geometry (E-01, E-02). The authors state that the grains are 'not “perfect spheres”' and the junctions random.

**Literature.** Ref. [24] (C-004, abstract): in this composition range superconductivity arises from percolating Nb chains, with proximity coupling contributing little; this is a direct-contact network, not an array of Josephson junctions through Cu. Proximity-induced pairing in Cu next to Nb is documented (C-012, abstract), which also bears on the 'normal' matrix. A normal-metal coupling length at 4-7 K is expected to be a fraction of a micrometre, small against the 1.2 um edge spacing (recalled from de Gennes theory, not verified); this supports the percolation alternative.

**Alternatives.** Percolating Nb chains with direct superconductor-superconductor contacts and constrictions (C-004); a distribution of grain sizes and Nb contents (cocoon effect); a connected Nb skin around the sample carrying the current.

**Standard practice.** For a Josephson array: junction-level evidence (Shapiro steps, Fraunhofer period tied to geometry, temperature dependence of Ic of an SNS junction) and geometry of the network (P-6, P-7, P-11).

**Strongest reading.** The Nb-in-Cu composite shows granular superconductor behaviour with intergranular weak links; that these are Josephson junctions of an array is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Secs. II-III (no junction-level evidence); C-004; C-012
- **Would settle it:** Shapiro steps under microwave drive, and the period of Ic(H) versus independently measured grain spacing across samples.

### E-06: Agreement without any adjustment

**Claim (verbatim).** "we can relate the inductive and magnetotransport measurements to explain our results without any change or mathematical adjustment" (Sec. III, p. 30)

**Internal evidence.** On p. 31 H1 is set to 15 Oe 'value measured in the curve' (not shown), R/lambda = 1.5 is chosen, lambda_j is derived from it, the exponent 1/2 of Eq. 45 is replaced by 2 for the comparison, and the zeta of Eq. 48 (0.065) is not the value that gives 24 Oe. These are choices made in comparing model to data.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** Disclosure of which parameters were fixed and which adjusted (P-20).

**Strongest reading.** Some inputs come from the magnetization data, others are assumed or chosen at the fit.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III p. 31 (H1 = 15 Oe, R/lambda = 1.5, exponent 2 in Eq. 55)
- **Would settle it:** A list of every fitted or assumed parameter with its source.

### E-07: The fit follows the measurements

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." (Sec. III, p. 32)

**Internal evidence.** The curve compared is Eq. 55, with the exponent 2 instead of the model's 1/2, chosen to enlarge the oscillations; the goodness of fit is not quantified; the figure is not in the PDF.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** A residual plot and a parameter list (P-27).

**Strongest reading.** Nothing can be stated about the agreement.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Sec. III p. 32 ('Ref. [XX]', 'figure 26') -- figure absent
- **Would settle it:** The figure with data points, the fitted function and residuals.

### E-08: Period 24 Oe gives a junction diameter in agreement with SEM spacing

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (Sec. III, p. 33, Eqs. 57-62)

**Internal evidence.** The arithmetic is right: Phi0/24 Oe = 8.62e-9 cm², radius 0.524 um, diameter 1.047 um (the exponent in Eq. 61, 10^-5 m, should be 10^-6 m; the final value is correct). The comparison is between the diameter of a circle with area Phi0/DeltaH and a measured grain spacing: area of a flux-enclosing loop versus a distance. With the SEM statistics of the paper (D 2.2 um, edge spacing 1.2 um, centre spacing 3.4 um; C-002) the flux period would be of order 2-5 Oe. The 'agreement' is 13 % (1.047 against 1.20 um) with no uncertainty on either number. The Conclusion then lists 1.0475 um as the measured <D_m>, the same value (to four digits) as the quantity derived here, while Sec. II.I lists D_m > 2.2 um (A-03).

**Literature.** C-002.

**Alternatives.** A match of a derived length to a distance of the right order is easy to obtain for several geometric definitions.

**Standard practice.** An independent prediction with stated uncertainties and a defined geometric correspondence (P-3, P-4).

**Strongest reading.** Phi0/24 Oe is the area of a 0.86 um² loop; that it coincides with a grain-scale quantity is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, A-03
- **Basis:** paper: Eqs. 59-62 vs Sec. II.I and Sec. IV; recomputation; C-002
- **Would settle it:** A defined mapping from loop area to measured grain geometry, uncertainties on both, and the same test on a second sample.

### E-09: lambda_j and R/lambda_c typical of granular superconductors

**Claim (verbatim).** "value considered to be typical forgranular superconductors (mainly based on Nb grain)" (Sec. III, p. 31, Eqs. 49-52)

**Internal evidence.** R/lambda = 1.5 is an input, taken to produce the period; lambda_j = 0.1 cm/1.5 = 0.067 cm (printed 0.06 cm) follows from it. A Josephson penetration depth of 0.6-0.7 mm in a sample 2 mm wide is then called typical without any source.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** A cited range of lambda_j for comparable systems (P-4).

**Strongest reading.** lambda_j = 0.067 cm is derived from an assumed R/lambda; no comparison value is given.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 48-52 (input assumed, no source)
- **Would settle it:** A measured lambda_j or a cited range for similar samples.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01, E-07
- Registry changes made in this phase: none
