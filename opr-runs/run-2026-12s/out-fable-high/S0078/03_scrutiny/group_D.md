# Group D: Plasma simulation

Values "read" from Fig. 7 are from the panels rendered at 300 dpi: x +/- 0.02, flux +/- 0.03e18 m^-2 s^-1, energy +/- 0.5 eV.

### D-01: Simulated stoichiometry 1.7 at the centre falling to 1.25 at the edge

**Claim (verbatim).** "stoichiometry of 1.7, beyond which oxygen content decreases progressively toward the wafer edge to 1.25." (Sec. II C, p. 12; said of the central region up to 20 mm radius and the wafer edge)

**Internal evidence.** As a description of the simulation output the sentence is accurate: Fig. 7a reads x = 1.71-1.72 for r < 10 mm, 1.68 at 20 mm, 1.44 at 40 mm and 1.26 at 50 mm. The paper then uses these values as the film composition (Sec. III p. 16, Sec. IV p. 18). For that use: (1) no film composition is measured; (2) the simulation misses the measured deposition rate "by approximately one order of magnitude" (p. 13; D-03); (3) one condition was simulated, of unstated sputter power; (4) the experiments are called a "restricted poisoned-mode process window" in which oxygen fraction barely affects the device classes (p. 25; B-07), whereas the simulated film is far from fully oxidized, its composition set by the balance of Si and O arrival (p. 12). If that balance governed the class, a fivefold change of oxygen fraction should show; it does not. (5) The simulation domain ends at r = 5 cm, the wafer radius, at a grounded wall (Fig. S4; p. 27), where the steepest gradients sit.

**Literature.** Ref. [32] calls the films "sub-stoichiometric" without a value [C-001]. The plasma benchmark asks for results with "estimates of relevant errors" [C-013]; Fig. 7 has none. The reactive-sputtering benchmark was confirmed only as a record [C-016].

**Alternatives.** Films near-stoichiometric everywhere, as the poisoned-mode description suggests (F-03).

**Standard practice.** Validation of a simulated film property against a measurement (P-12, P-27, P-28); the claim, as used, needs it.

**Strongest reading.** One simulated condition predicts 1.7 at the centre falling to 1.25 at the edge of the domain; that the films have this composition is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; Sec. II C p. 13; Sec. V B p. 25; Fig. 9; Fig. S4; C-013
- **Would settle it:** Composition measured at the wafer centre and edge for a 125 W and a 200 W film.
- **Summary:** The simulation output is as described, but no film composition is measured, and the rate mismatch and the null oxygen dependence both question it.

### D-02: Simulated ion flux and energy profiles

**Check.** Fig. 7b reads 1.20e18 m^-2 s^-1 out to about 18 mm, then a roughly linear fall to 0.08e18 at 50 mm (7 % of the central value, so "to zero" is approximate). Fig. 7c reads 26.5 eV (0-10 mm), 28 eV (10-20 mm), then 25 eV falling to 16-17 eV at the edge, matching the text's 25-27 eV and 17 eV. The changes at r = 10 mm and r = 20 mm are abrupt steps within about 1 mm in both panels; the text attributes the rise to the potential structure, but so sharp a step is unexplained (P-17). No numerical convergence or error estimate is given (P-27).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The text describes Fig. 7b and 7c accurately; the profiles are simulation output with unexplained steps at 10 and 20 mm.

### D-03: Simulated stoichiometry said to be insensitive to the rate error

**Claim (verbatim).** "represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation." (Sec. II C, p. 13; said of the simulated Ar+ ion flux and SiOx stoichiometry)

**Internal evidence.** The paper discloses that the simulation underestimates the deposition rate about tenfold and attributes this "primarily" to an underestimated sputtering yield, that is to the Si flux. No sensitivity run supports insensitivity of the stoichiometry. The paper's description of the surface model points the other way: composition follows from "the competing mechanism of sputtered Si deposition and oxidation from impinging O atoms" with "stepwise oxidation" of surface sites on oxygen arrival and "reduction" on Si arrival (p. 12). In such a balance the steady-state composition depends on the ratio of oxygen to silicon arrival, so a factor-ten error in the Si flux enters that ratio at full size. It would leave x unchanged only if the oxygen arrival were wrong by the same factor, or the surface saturated at x = 2, which Fig. 7a excludes. For the Ar+ flux, which does not depend on the Si flux directly, the statement is reasonable.

**Literature.** None cited for the statement. The benchmark on simulation practice asks for "estimates of relevant errors" [C-013].

**Alternatives.** Not applicable.

**Standard practice.** A sensitivity run with the sputter yield scaled to the measured rate (P-4, P-27); the claim needs it.

**Strongest reading.** The ion flux is plausibly insensitive; for the stoichiometry no evidence is given and the model's own balance suggests sensitivity. The paper states the rate mismatch openly, but its conclusions go on to use the simulated composition as the growth condition, so the limitation is not contained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C p. 12-13; Fig. 7a
- **Would settle it:** The simulation repeated with the sputter yield rescaled to reproduce the measured deposition rate, reporting the change in x(r).
- **Summary:** Insensitivity of the simulated composition to a tenfold rate error is asserted; the model's own Si-O arrival balance implies the opposite.

### D-04: Ion-to-Si flux ratio near unity

**Check.** Reviewer's calculation: a Si flux equal to the simulated central ion flux, 1.2e18 m^-2 s^-1, divided by the Si atom density of SiO2 at 2.2 g cm^-3 (2.2e28 m^-3), is a growth rate of 0.055 nm/s, or 2.7-5.5 nm in 50-100 s. Ref. [32] gives the SiOx layers as about 2-6.5 nm thick, 4.6 nm in the reference device [C-001], so a ratio near one at the wafer centre is consistent with the film thickness (P-16). At the edge the simulated ion flux is 7 % of the central value, so the ratio there is lower unless the Si flux falls equally; either way it stays inside the range 0-1 covered by the MD. The measured growth rates themselves are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A flux ratio near one at the centre reproduces the few-nanometre film thickness reported for these devices in the companion paper.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (E-03, F-01, F-03, F-04)
- Registry changes made in this phase: none
