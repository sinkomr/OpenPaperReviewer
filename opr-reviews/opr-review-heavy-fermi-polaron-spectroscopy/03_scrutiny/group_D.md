# Group D: Ejection peak deviations and the molaron interpretation

Passages re-read: Sec. IV (p. 5), Fig. 5 (rendered at 220 dpi), App. D (pp. 8–9), Fig. 10, Fig. 8, Sec. VI; Refs. [6], [32], [33].

Values read from the Fig. 5 inset (E_exp − E_FDA, in E_F) for 1/(k_F a) = −1.02, −0.71, −0.54, −0.33, −0.11, −0.03, +0.10, +0.20, +0.32, +0.41, +0.54, +0.69, +0.96: about +0.03, +0.04, +0.05, +0.05, +0.05, +0.06, +0.02, +0.04, −0.07, −0.11, −0.12, −0.12, −0.15. The mass-gap T=0 crossing (dashed line) is at about +0.15. From Fig. 10a: Chevy−FDA (T=0.2) runs from about −0.015 at −1 to −0.12 at +1 with no jump; MG−FDA (T=0) rises from 0 to about +0.055 at +0.1, drops to about −0.03 at the crossing, and falls to about −0.09 at +1.

### D-01: Systematic sign-changing deviation of ejection peaks from FDA

**Claim (verbatim).** "While for attractive interactions, the measured peak lies slightly above the energy of the FDA prediction, for repulsive interactions, it lies below." (Sec. IV, p. 5)

**Internal evidence.** The inset of Fig. 5 shows the pattern described across 13 interaction strengths: positive deviations of +0.03 to +0.06 E_F for 1/(k_F a) ≤ +0.20 and negative ones of −0.07 to −0.15 E_F for ≥ +0.32. The same skewed-Gaussian fit is applied to data and theory, so line-shape bias partly cancels. As shown under C-07, a common error in E_F moves the theory in one direction at all interactions and cannot produce a sign change, so the pattern is not an E_F artefact. However, the fitted peak positions carry no uncertainties (P-20, P-30), the number of shots per spectrum is not given (P-16), and the robustness to extraction method is asserted but not shown (D-04).

**Literature.** Not applicable (new observation).

**Alternatives.** (i) Uncertainty in 1/(k_F a) (±0.04–0.07) shifts points horizontally; on the steep repulsive side, Δx=0.05 corresponds to ≈0.1 E_F in E_FDA, comparable to the deviations. This is an independent error per point and would add scatter rather than a common offset, but a systematic error in the resonance position or field would shift all points the same way in x, producing deviations of the sign of the slope everywhere, i.e. one sign. (ii) Equilibration incomplete on the repulsive side (B-02). (iii) Interaction-dependent saturation (Fig. 8 shows the +0.54 and +0.96 data below the common curve, B-04); saturation flattens peaks and could shift the fitted maximum of an asymmetric line. None of these is tested.

**Standard practice.** P-17, P-30: a deviation offered as a finding needs uncertainties on each fitted peak.

**Strongest reading.** As written: the ejection peaks deviate from the static FDA systematically, positive on the attractive side and negative on the repulsive side, by up to ~0.15 E_F; the size of the deviations relative to fit uncertainty is not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset, Fig. 10a

### D-02: The sharp change lies close to the predicted crossing

**Claim (verbatim).** "The sharp change in this difference appears close to the predicted polaron-to-molaron crossing calculated by the mass-gap theory at zero temperature (dashed gray line) [33]." (Sec. IV, p. 5)

**Internal evidence.** The sign change occurs between 1/(k_F a) = +0.20 (≈+0.04) and +0.32 (≈−0.07), about 0.05–0.17 beyond the T=0 mass-gap crossing at ≈+0.15. The point at +0.10 (≈+0.02) is lower than its neighbours, so the change could also be read as starting at +0.10. "Sharp" rests on one step between adjacent points without uncertainties. The crossing value is computed in this paper (Fig. 10b) with a T=0 theory, while the data are at T=0.19 T_F; the paper's own App. D says the polaron–dimer splitting stays below 0.05 E_F, smaller than k_B T ≈ 0.19 E_F, so "both states are expected to be thermally populated for all interaction strengths" (D-08). Under those conditions a ground-state crossing would not produce a sharp change in a thermal average; Ref. [6] (C-003) found exactly this kind of thermal smoothing in an equal-mass gas at T ≈ 0.2 T_F.

**Literature.** [33] provides the mass-gap FDA method; the crossing location is not stated there (C-005). [6] (C-003): at T ≈ 0.2 T_F the polaron–molecule transition is smooth owing to thermal occupation.

**Alternatives.** A change of sign could equally arise where the FDA curve steepens (the bound-state-dominated regime), where any horizontal miscalibration or interaction-dependent saturation is amplified.

**Standard practice.** P-17, P-20: location of a feature needs uncertainties on both axes.

**Strongest reading.** The deviation changes sign between 1/(k_F a) ≈ +0.1 and +0.3, within about 0.1–0.15 of the T=0 mass-gap crossing; whether the change is sharp, and whether a T=0 crossing is the relevant comparison at T=0.19 T_F, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset, Fig. 10, App. D (thermal-population statement); C-003
- **Would settle it:** Peak-position uncertainties plus a denser interaction scan between +0.0 and +0.4, compared with a finite-temperature mass-gap calculation (Ref. [34] exists).

### D-03: The deviation may signal the polaron–molaron crossover

**Claim (verbatim).** "The observed deviation may therefore signal that the polaron–molaron crossover can be resolved under our experimental conditions." (Sec. IV, p. 5; Abstract: "might indicate the polaron-to-molaron crossover")

**Internal evidence.** The argument is: FDA cannot distinguish polaron from molaron; the deviation from FDA changes sign near where a T=0 finite-mass theory predicts the crossing; a T=0 mass-gap calculation that includes the dressed dimer reproduces a similar step (Fig. 10a, D-06). Against it, within the paper: (1) the comparison theory is at T=0 while App. D states both states are thermally populated at all interactions (D-08), which would smooth any crossing; (2) Fig. 10a shows that the finite-T Chevy ansatz, which has finite mass but only the bare dimer, already accounts for a large part of the negative deviation on the repulsive side (≈−0.08 to −0.12 vs data −0.11 to −0.15) without a crossover, so mobility alone, not the crossover, explains much of the repulsive-side signal; (3) on the attractive side neither Chevy (−0.015 to −0.03) nor mass-gap (0 to +0.05) reproduces the data's +0.03 to +0.06 at the most negative 1/(k_F a); (4) the deviations carry no uncertainties (D-01).

**Literature.** [6] (C-003) observed a smooth polaron–molecule transition in an equal-mass gas at T ≈ 0.2 T_F and attributes the smoothness to thermal occupation. [32] (C-004) shows the crossing is tied to an in-gap state in the T=0 mass-gap model.

**Alternatives.** Finite-mass (recoil) effects without a crossover (point 2); incomplete equilibration or interaction-dependent saturation on the repulsive side (B-02, B-04); systematic horizontal calibration error. None is excluded by a measurement.

**Standard practice.** P-9: an interpretation offered over ordinary alternatives needs a test whose outcome differs between them, such as a finite-T mass-gap calculation, or the temperature dependence of the step.

**Strongest reading.** The ejection peaks deviate from the static-impurity FDA in a way that points to finite-impurity-mass physics, and a T=0 mass-gap calculation including the dressed dimer reproduces the deviation's shape qualitatively. That the deviation reflects the polaron–molaron crossover in particular is a possibility the data do not single out.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 10a, App. D; C-003
- **Would settle it:** A finite-temperature mass-gap (or other dimer-inclusive) calculation at T=0.19 T_F compared with peak positions carrying uncertainties, and the same analysis at a second temperature.

### D-04: Extraction method does not affect the systematic behaviour

**Claim (verbatim).** "The numerical differences between extraction routines are small and, importantly, do not affect the systematic behavior." (App. D, p. 8)

**Internal evidence.** Three methods (skewed Gaussian, exponentially modified Gaussian, direct maximum) are named; only the skewed-Gaussian results are shown. "Small" is not quantified.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-15, P-28: robustness to processing choices is shown, not asserted.

**Strongest reading.** The authors report having checked; the reader cannot.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D
- **Would settle it:** The Fig. 5 inset repeated for all three extraction methods.

### D-05: Chevy slightly better on the repulsive side, no sharp change

**Check.** Fig. 10a shows Chevy−FDA (T=0.2) reaching about −0.08 to −0.12 E_F for 1/(k_F a) ≥ +0.4, closer to the data than FDA, and varying smoothly through the crossing region. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Mass-gap (T=0) agrees well across the full range, including the sharp change

**Claim (verbatim).** "Overall, we find good agreement across the full interaction range, including the sharp change near unitarity." (App. D, p. 9)

**Internal evidence.** Fig. 10a compares MG(T=0)−FDA(T=0) with Exp−FDA(T=0.2). The shape is similar: a rise toward +0.05 then a drop near +0.15 and a negative trend. Quantitatively, the differences are comparable to the signal: at 1/(k_F a)=−1 the data are at ≈+0.03 vs MG ≈0; at +0.4 to +0.7 the data are at ≈−0.11 to −0.12 vs MG ≈−0.04 to −0.07; the data step (≈0.11 E_F) lies at +0.2 to +0.3, the MG step (≈0.085 E_F) at +0.15. The comparison subtracts a T=0 FDA from a T=0 MG, and a T=0.2 FDA from data, assuming that temperature effects cancel in the difference; this is not shown, and the paper's own thermal-population statement (D-08) argues against a sharp feature surviving at T=0.19 T_F.

**Literature.** [32] (C-004) and [33] (C-005) define the method at T=0; neither gives finite-T results. Ref. [34] extends the mass gap to finite T but is not used.

**Alternatives.** As for D-03.

**Standard practice.** P-33: theory and experiment compared at the same temperature.

**Strongest reading.** The T=0 mass-gap theory reproduces the qualitative shape of the deviation; quantitative agreement is not shown and the temperature mismatch is not addressed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a, App. D
- **Would settle it:** The same comparison with a mass-gap calculation at T = 0.19 T_F.

### D-07: An accurate dimer description is essential even at M/m=22 and finite T

**Claim (verbatim).** "Moreover, it points out that especially for the ejection spectra, an accurate description of the dimer state is essential for reproducing the measurements, even for a mass ratio of 22 at finite temperature." (App. D, p. 9)

**Internal evidence.** The evidence is that the T=0 mass-gap theory, which contains the dressed dimer, shows a step, while the finite-T Chevy ansatz with only the bare dimer does not. No calculation at the experimental temperature contains the dressed dimer, so "at finite temperature" is not tested. No calculation isolates the dimer's contribution (for example, the mass-gap theory with and without the in-gap/dimer configuration). The measurement is "reproduced" only qualitatively (D-06).

**Literature.** [6] (C-003) shows dimer populations matter in equal-mass gases at 0.2 T_F, but does not address M/m=22.

**Alternatives.** Finite-mass recoil without a dressed-dimer description already explains much of the repulsive-side deviation (Chevy, D-05).

**Standard practice.** P-9, P-33.

**Strongest reading.** A T=0 theory with the dressed dimer resembles the data better than finite-T theories without it; whether the dimer description is essential at the experimental temperature is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a, App. D
- **Would settle it:** A finite-temperature calculation with and without the dressed-dimer channel, compared with the measured peak positions.

### D-08: Polaron–dimer splitting below 0.05 E_F; both thermally populated

**Check.** Fig. 10b (inset) shows E_d − E_p between about +0.04 and −0.05 E_F over −1 ≤ 1/(k_F a) ≤ +1 in the T=0 mass-gap model, below k_B T ≈ 0.19 E_F at T/T_F=0.19. The thermal-population inference follows. (A Boltzmann factor for a 0.05 E_F splitting at 0.19 E_F is e^(−0.26) ≈ 0.77, recomputed, ignoring degeneracy and statistics.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: Conclusion: deviations might indicate the crossover, a sign of remaining mobility

**Claim (verbatim).** "These deviations might indicate the polaron-to-molaron crossover as already observed for equal mass systems [6], which is a sign of the remaining mobility of the impurity." (Sec. VI, p. 7)

**Internal evidence.** The crossover part rests on D-03. The mobility part is better supported: both finite-mass theories (Chevy at T=0.2, mass-gap at T=0) depart from the static FDA in the direction of the data on the repulsive side (Fig. 10a). [6] (C-003) did observe a smooth polaron–molecule transition in an equal-mass gas.

**Literature.** C-003 supports "as already observed for equal mass systems".

**Alternatives.** As for D-03.

**Standard practice.** P-11: conclusion statements should carry the same qualifications as the body.

**Strongest reading.** The deviations from the static FDA are consistent with finite impurity mobility; their attribution to the polaron–molaron crossover is not established (D-03).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Sec. VI, Fig. 10a; C-003
- **Would settle it:** As for D-03.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (C-07), D-08 (E-10), D-03 (D-09)
- Registry changes made in this phase: none
