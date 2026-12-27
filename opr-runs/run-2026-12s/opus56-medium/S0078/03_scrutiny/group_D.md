# Group D: Forward chain: plasma simulation

### D-01: Simulated composition profile

**Check.** Read from Fig. 7a: x = 1.72 at 5 mm, 1.67 at 20 mm, 1.46 at 40 mm, 1.27 ± 0.02 at 49.5 mm. The text matches the figure. This is one simulated condition (5 % O2, 0.5 Pa, 250 V); see D-02 and D-04 for what it says about the films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7a shows x falling from about 1.7 to about 1.27, as the text says, for the one simulated condition.

### D-02: Composition insensitive to the tenfold rate error

**Claim (verbatim).** "represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation" (Sec. II C, p. 13)

**Internal evidence.** The paper says the simulated deposition is about ten times too low, mainly because the sputter yield is underestimated. It also says how x is set: by the "competing mechanism of sputtered Si deposition and oxidation" from O and O2+ (p. 12), with Si impingement reducing s-SiO and s-SiO2. In that balance x depends on the ratio of oxygen flux to Si flux, ΓO/ΓSi. If ΓSi must be raised tenfold to match experiment and the oxygen supply stays the same, that ratio falls tenfold.

Size of the effect, for the oxygen-limited case where each arriving Si atom keeps the O atoms that reach it: x ≈ s·ΓO/ΓSi, so x ≈ 1.7 at the simulated ΓSi would become about 0.17 at ten times that flux. The real shift would be smaller, because surface saturation, a less poisoned target and gas consumption all respond. But the paper gives no estimate, and the direction and possible size are large. For the ion-to-Si ratio the authors do correct ΓSi with measured growth rates (p. 13); they do not carry the same correction into x.

The Ar+ flux depends less directly on the yield, so for that quantity the statement is reasonable.

**Literature.** Not needed; the paper's own balance is sufficient.

**Alternatives.** Not applicable.

**Standard practice.** Compare simulated x with one measured film composition, or rerun with the yield scaled to the measured rate (P-19).

**Strongest reading.** The Ar+ flux profile is fairly insensitive to the yield error. For x this is not shown, and the model's own balance suggests otherwise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C, pp. 12–13
- **Would settle it:** x(r) from a run in which the sputter yield is scaled to reproduce the measured deposition rate, or XPS/RBS composition at the centre and edge
- **Summary:** In the paper's own surface balance x depends on the ratio of oxygen to Si flux, so a tenfold error in the Si flux directly affects it; no test is given.

### D-03: Disclosed tenfold underestimate

**Check.** The discrepancy is stated openly with its likely causes and used to replace the simulated Si flux by a measured one. The measured rates themselves are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The tenfold shortfall in simulated deposition is disclosed, with likely causes; the measured rates are not listed.

### D-04: Radial variability caused by plasma-induced gradients

**Claim (verbatim).** "through plasma-induced gradients in … stoichiometry and the ion-to-deposited-particle ratio" (Sec. IV, p. 18; Sec. III, p. 16)

**Internal evidence.** The simulation gives a falling x and a falling Ar+ flux beyond about 20 mm (Fig. 7). The yields also start to change near there at 125 W. That is a correspondence between one simulation and an average over many process conditions. No film composition, thickness or ion flux was measured. The radial Si flux, needed for the ion-to-Si ratio profile, is not shown; only a value of "approximately unity" is given (p. 13).

**Literature.** For the same stack made by evaporation, ref. [30] shows that thickness gradients across a wafer change the behaviour, and names stoichiometry and edge effects as possible further contributors [C-002].

**Alternatives.** (1) *Film thickness.* With a 7 cm target distance and 4-inch wafers, the deposited thickness of SiOx and Cu is likely to fall towards the edge to some degree. Thinner oxide is more resistive-like and less capacitive, which is the observed radial trend. The time dependence agrees: longer deposition raises the capacitive share and lowers the resistive share at 125 W. The paper does not mention the thickness profile. (2) *Radial Cu dose*, by the same argument. (3) *Oxygen fraction.* If composition controlled the regime, the 5–25 % O2 range should matter; Fig. 9 shows almost no effect. The authors attribute this to the poisoned mode (p. 25), but in that mode the films should be near SiO2, which does not fit x = 1.25–1.7.

**Standard practice.** Ellipsometry or profilometry and composition across one wafer (P-8, P-19).

**Strongest reading.** One plasma simulation predicts radial gradients in x and ion flux that begin near where yields change at 125 W. They are candidate causes, alongside thickness and Cu dose.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7, 9; paper: Sec. II C, p. 13; C-002
- **Would settle it:** measured SiOx thickness, composition and Cu content against radius on one wafer, with regime yields compared at equal thickness
- **Summary:** One simulation predicts gradients in composition and ion flux, but nothing is measured on the films and the obvious rival, a radial thickness gradient, is not mentioned.

### D-05: Electrons are not the main cause of structural change

**Claim (verbatim).** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications" (Sec. II C, p. 13; SI p. S5)

**Internal evidence.** Fig. S5 puts all 25 eV into heat in one cell of a 6 nm film; it relaxes within 1–10 ps. As a bound on heating this is sound.

**Literature.** Refs. [35] and [36] describe non-thermal routes: trapped electrons weaken Si-O bonds and create vacancies [C-014, C-015]. The paper cites them and allows for aggregation.

**Alternatives.** Electronic defect creation is not covered by a heat calculation.

**Standard practice.** Treat the two routes separately.

**Strongest reading.** Electron heating is unlikely to matter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, SI p. S5; C-014; C-015
- **Would settle it:** an estimate of defect creation per incident electron at 10–26 eV
- **Summary:** The estimate rules out electron heating, not electronic defect creation, which the paper's own references describe.

### D-06: Power regulates the defect transition

**Claim (verbatim).** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification" (Sec. III, p. 16)

**Internal evidence.** The yields differ between 125 and 200 W (Fig. 5), and the calculated map follows (Fig. 6b). The physical statement, that power moves a defect transition, has no forward support: a single plasma condition was simulated (250 V; its power is not given) and MD used one ion energy, 35 eV. Deposition time is not in the forward chain either.

**Literature.** None cited for this point.

**Alternatives.** At equal time, higher power deposits a thicker film. More thickness means fewer resistive and more capacitive devices, which is the direction seen. Comparing 125 and 200 W at equal thickness instead of equal time would separate the two; the paper does not.

**Standard practice.** Simulate both powers; compare at matched thickness (P-8, P-19).

**Strongest reading.** Regime yields at the wafer edge depend on power at equal deposition time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6b, 7; paper: Sec. V C, pp. 27, 29
- **Would settle it:** yields compared at matched SiOx thickness, and plasma runs at both powers
- **Summary:** Yields do depend on power, but only one plasma condition was simulated, and higher power at equal time also means a thicker film.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04
- Registry changes made in this phase: none
