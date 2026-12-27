# Group C: Reverse chain: the latent defect state

### C-01: Correlation between Cu and vacancy density

**Claim (verbatim).** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory" (Sec. II B, p. 9, Fig. 6a)

**Internal evidence.** The points of Fig. 6a are not measurements. They are the densities "required by CIC device-level simulations" (Fig. 6 caption), one pair per regime. nCu is 0.08, 0.3, 0.4 nm⁻³ for the first three regimes and exactly 0.5 for the other four.

**Literature.** Ref. [32] gives the origin of these numbers (its Tables 2 and S3 list the values in m⁻³; for abrupt switching they differ, 9 and 8 × 10²⁶, and Fig. 6a shows about 0.8 nm⁻³). It says that nCu "increases from 8 × 10²⁵ m⁻³ in the capacitive regime to 5 × 10²⁶ m⁻³ in the gradual switching regime and is then kept constant for the subsequent abrupt switching and resistive regimes. This represents the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching" [C-001]. So both the rise and the plateau were put in by hand. The source motivates them by experiment: devices are mostly capacitive before heat treatment and memristive after Cu pancakes form. That ties Cu to heat treatment, not to vacancies.

**Alternatives.** The correlation is an input of the device model. That explanation is stated in the source and is sufficient.

**Standard practice.** An inferred relation between two parameters needs a fit in which both are free, with their joint uncertainty (P-17).

**Strongest reading.** The authors' chosen parameter sets have nCu rising with nVO and then constant. A shared trajectory in real films remains possible; these numbers are not evidence for it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 6a and caption
- **Would settle it:** measured Cu and vacancy profiles on devices of each regime, or a joint fit of nCu and nVO with posterior ranges
- **Summary:** The companion paper that supplies the seven points says the rise and plateau of Cu density are an assumption, so the correlation is an input, not a finding.

### C-02: Coefficients of Eq. (1)

**Claim (verbatim).** "With a relative error of … the coefficients were determined to equal" (Sec. II B, p. 9)

**Internal evidence.** Recomputed from the seven points: with nVO,min = 0.02 as printed, Eq. (1) gives 0.139 nm⁻³ at the capacitive point (nVO = 0.03), against 0.08 plotted, 74 % off, and a mean deviation of 12 %. With 0.0245 the mean deviation is 1.9 %. The printed value is rounded too far to reproduce the curve. Four of seven points lie on the plateau, so the other two parameters are fixed by three points.

**Literature.** Not needed.

**Alternatives.** Many saturating functions fit three points and a plateau equally well.

**Standard practice.** Give enough digits, and uncertainties (P-4).

**Strongest reading.** An exponential passes close to the seven chosen points, with nVO,min nearer 0.0245 nm⁻³.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1) and Fig. 6a
- **Would settle it:** coefficients to three significant figures with uncertainties
- **Summary:** The curve fits, but the rounded nVO,min = 0.02 misses the capacitive point by 74 %; three points determine two of the three coefficients.

### C-03: What average the vacancy map shows

**Claim (verbatim).** "ensemble averaged defect state expectation value is obtained for each process condition" (Sec. II B, p. 10, Fig. 6b)

**Internal evidence.** The text says the regime densities were weighted by the yields. That defines ⟨nVO⟩ = Σ Yi nVO,i. Using yields read from Fig. 5 and densities from Fig. 6a:

| Condition | Σ Yi ni (arithmetic) | exp(Σ Yi ln ni) (geometric) | Fig. 6b band (at 55 s) |
|---|---|---|---|
| 125 W, 50 s, centre | 0.80 | 0.12 | 0.11–0.14 |
| 125 W, 50 s, 49.5 mm | 2.57 | 1.09 | 0.91–1.11 |
| 200 W, 50 s, centre | 0.88 | 0.11 | 0.09–0.11 |
| 200 W, 50 s, 49.5 mm | 1.78 | 0.57 | 0.49–0.60 |

All in nm⁻³. Fig. 6b is the geometric mean. The paper does not say so. The difference matters: centre to edge, the density grows 3.2-fold (125 W) and 2.0-fold (200 W) with the arithmetic mean, against 9-fold and 5-fold in the map. In the centre, the arithmetic mean is set almost entirely by the 9 % of resistive devices (0.09 × 6 = 0.54 of 0.80).

**Literature.** Not needed.

**Alternatives.** Reading errors of 1–2 points in the yields change the arithmetic centre value by at most about 0.15 nm⁻³, far less than the gap.

**Standard practice.** State the average used (P-11). A geometric mean may be a sensible choice for a parameter spanning two decades, but it is not the ensemble-averaged density.

**Strongest reading.** Fig. 6b maps the yield-weighted mean of log nVO. The direction of the radial and power trends survives either average; their size does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6a, 6b; paper: Sec. II B, pp. 9–10
- **Would settle it:** the formula used for Fig. 6b, and the map redrawn with the arithmetic mean
- **Summary:** Fig. 6b matches a geometric, not the stated ensemble, average; the arithmetic mean gives a 2–3-fold radial rise instead of 5–9-fold.

### C-04: Consistency of the vacancy trend with switching types

**Claim (verbatim).** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices" (Sec. II B, p. 11)

**Internal evidence.** Fig. 6b is calculated from the switching-type distribution (Fig. 5) by assigning one density to each type. It must agree with that distribution; the agreement carries no information.

**Literature.** The circle also runs through ref. [32]. That paper cites the present one for "a nonlinear increase in oxygen-vacancy density from the wafer center toward the edge" and continues: "Accordingly, the values used for the device simulations were chosen to represent" capacitive devices in the 10²⁵ m⁻³ range, memristive ones at 10²⁶ and resistive ones towards 10²⁷ [C-001]. Each paper takes the density scale from the other. Ref. [33] reports voltage-driven transitions in HfO2; its abstract names defect migration models but no vacancy densities [C-007]. Ref. [34] compares ZnO films with and without added oxygen deficiency and does support an influence of vacancies, in another oxide [C-008].

**Alternatives.** Not needed: the first half is true by construction.

**Standard practice.** An independent measure of the vacancy density (P-7, P-9).

**Strongest reading.** Studies on other oxides show that vacancies influence the switching type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B, pp. 9–11; C-001; C-007; C-008
- **Would settle it:** a vacancy-sensitive measurement (for example EPR, XPS or cathodoluminescence) across a wafer
- **Summary:** The vacancy map is computed from the switching-type yields, so its consistency with them is automatic, and the density scale is shared circularly with ref. [32].

### C-05: Power dependence of the vacancy map

**Check.** Fig. 6b shows it: at 55 s and 49 mm, 0.91–1.11 nm⁻³ at 125 W against 0.49–0.60 at 200 W, and the 0.3 nm⁻³ level is reached near 25 mm against near 35 mm. The order holds with the arithmetic mean too (2.6 against 1.8 nm⁻³). This is a description of the map only; see C-03 and D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6b shows the earlier onset and higher edge values at 125 W, with either way of averaging.

### C-06: Vacancy density identified as the latent descriptor

**Claim (verbatim).** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology" (Abstract; Secs. II B, III)

**Internal evidence.** The inverse step is one simulated curve per regime, compared by eye and by a 17.1 % mean deviation on normalised curves. No search over parameters, no uniqueness test and no uncertainty on nVO is given. The descriptor is said to capture disorder and topology, but the model works "without explicitly incorporating detailed chemical composition, atomistic network topology, or mechanical and structural descriptors" (pp. 25–26). What the model does not contain, it cannot be shown to compress.

**Literature.** Ref. [32] shows what varies between the seven sets besides nVO (its Tables 2, S3 and S4): background conductivity from 3 × 10⁻⁶ to 4.1 × 10⁻³ S/m, the Poole–Frenkel prefactor from 2.4 × 10⁻⁶ to 8.4 × 10⁻², permittivity from 6 to 16.5, both barrier heights, the Cu layer thickness and the Cu position. It says the nVO values "were chosen to represent" each class, with reference to the present paper's results [C-001]. So nVO was not identified by inversion; it was assigned, and the present paper then reads it back.

**Alternatives.** (1) The conductivity and the prefactor, which change by 3.1 and 4.5 decades, order the regimes as well as nVO does. The paper points to ref. [32] for "defect-landscape dependent material properties" (p. 25), and there permittivity, conductivity and prefactor are indeed written as functions of the defect density (its Sec. S6). But those laws are assumed, their constants are set on the gradual regime, and the active trap fraction is raised tenfold and the prefactor "adjusted to reproduce the experimentally observed I-V levels" [C-001]. Their link to nVO is imposed, not found. (2) The effective oxide thickness orders them through leakage. Absolute current, the observable that would best constrain them, was removed by the normalisation.

**Standard practice.** For an inverse problem: free parameters stated, a misfit surface, and the range of nVO compatible with each class (P-17). At least one independent measurement of the state (P-9).

**Strongest reading.** The authors' seven parameter sets can be ordered by nVO, and the model reproduces the seven curve shapes with them. That is a labelling of the regimes. It does not show that nVO is the controlling variable or that it captures disorder and topology.

The paper's own caution that nVO is "effective", not a physical concentration (p. 26) nor "an isolated vacancy density alone" (p. 17), is noted. It weakens the physical meaning of the descriptor; it does not supply the missing identification.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Sec. V B, pp. 25–26; paper: Fig. 6a; C-001
- **Would settle it:** a fit with all device-model parameters free, on curves with absolute current, showing that nVO is constrained and orders the regimes better than any other parameter
- **Summary:** The vacancy values were chosen per regime along with other parameters tied to them by assumption, not inferred; the model contains no disorder or topology for the descriptor to capture.

### C-07: Coupling of the descriptor to Cu redistribution

**Claim (verbatim).** "This latent descriptor is strongly coupled to both Cu redistribution" (Abstract; Sec. III, p. 17)

**Internal evidence.** No Cu distribution is measured or simulated in this paper. The coupling is Eq. (1), drawn through seven chosen pairs. nCu is a static input of the device model, so no redistribution occurs in it. The Cu map in Fig. S3 is computed from Eq. (1) and is "technically redundant" (SI p. 3). For four of the seven regimes nCu is identical while nVO changes 20-fold (0.3 to 6 nm⁻³), so even within the model sets the two are uncoupled over most of the range that includes switching.

**Literature.** The source of the pairs calls the Cu trend an assumption [C-001]. Real Cu redistribution in this stack is documented in ref. [31], where it comes from "the controlled thermal evolution of embedded copper into laterally extended, pancake-like nanoparticles" [C-003]. Its abstract ties the morphology to heat treatment, not to vacancy density. Ref. [45] finds that Cu clusters in silica are favourable at any size, without a nucleation barrier, and that migration barriers vary with the local structure [C-006]. That makes an influence of the network on Cu plausible. It is not evidence for this relation.

**Alternatives.** (1) The relation is an assumption of the model: stated in the source. (2) Cu arrangement is set by Cu dose and thermal history, both of which varied.

**Standard practice.** Cu profiles (STEM-EDX, ToF-SIMS) on devices of different regimes or radii (P-7, P-9).

**Strongest reading.** Cu redistributes in this material system (shown elsewhere), and the authors assume its effective density rises with vacancy density. No coupling is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 6a; paper: SI p. 3; C-001; C-003
- **Would settle it:** Cu distribution measured on devices from the wafer centre and edge, on wafers with a known vacancy or composition gradient
- **Summary:** No Cu distribution is measured or simulated; the coupling is a curve through input values that the companion paper describes as an assumption.

### C-08: Coupling of the descriptor to the electrical response

**Claim (verbatim).** "and electrical response, linking otherwise hidden material properties to observable device characteristics" (Abstract; Secs. II B, III)

**Internal evidence.** Within the device model, changing the whole parameter set, nVO included, changes the curve from capacitive to resistive (Fig. 4c). The effect of nVO alone, at fixed other parameters, is not shown here.

**Literature.** Other work links oxygen deficiency to memristive behaviour in ZnO [C-008]. Ref. [32] varies the other parameters together with nVO [C-001].

**Alternatives.** As in C-06: conductivity, Poole–Frenkel prefactor (both tied to nVO by assumed laws), barrier heights or thickness.

**Standard practice.** One-at-a-time and joint sensitivity of the simulated curve (P-17).

**Strongest reading.** In the model, the sets with higher nVO (and higher conductivity, prefactor and permittivity) give more conductive curves. The link to hidden material properties of the real films is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, 6a; C-001; C-008
- **Would settle it:** simulated curves with only nVO changed across its range
- **Summary:** In the model, parameter sets with more vacancies give more conductive curves, but several other parameters change with them and no film property is measured.

### C-09: Self-limiting Cu uptake

**Claim (verbatim).** "suggests a defect-enabled but self-limiting redistribution process, in which increasing defect accessibility promotes copper incorporation" (Sec. III, p. 17)

**Internal evidence.** The saturation rests on four points set to the same value, 0.5 nm⁻³.

**Literature.** The plateau is an assumption of ref. [32] [C-001]. Ref. [45] gives a spread of migration barriers, 0.4 to 1.1 eV, which allows structure-dependent transport but says nothing about saturation [C-006].

**Alternatives.** The plateau was imposed. Physically, a sub-monolayer Cu supply also caps nCu, without any role for defects.

**Standard practice.** A mechanism should be tested against data that were not used to build it (P-8).

**Strongest reading.** A hypothesis compatible with the assumed parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 6a; C-001; C-006
- **Would settle it:** dissolved Cu measured against vacancy density at constant Cu dose, and against Cu dose at constant vacancy density
- **Summary:** The saturation interpreted as self-limiting uptake is four parameter values set equal by assumption.

### C-10: Cu transport depends on the local structure

**Check.** The abstract of ref. [45] reports a formation energy of 2.7 ± 2.4 eV and migration barriers of 0.4 to 1.1 eV across independent amorphous structures [C-006], which is what it is cited for. It treats stoichiometric SiO2, not SiOx.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited calculation reports broad distributions of Cu formation and migration energies set by the local amorphous structure.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
- Changed in Phase 7: C-01 from Contradicted to Unsupported
