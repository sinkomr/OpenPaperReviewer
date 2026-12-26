# Group D: First-principles calculations and model

### D-01: Antiparallel Co–Fe moments in Al2CoFe at zero strain

**Check.** Table I gives Co −0.708 and Fe +1.887 µB at 0%. Fig. 5b gives a total of ≈ 1.99 µB/f.u. at 0%. Co + Fe = 1.18 µB, so Al and interstitial regions would have to carry +0.8 µB. At −1% the table gives Co + Fe = 3.64 against a total of ≈ 3.15 (so −0.5 µB elsewhere), and at +1% 1.59 against 1.48 (−0.1). A 0.8 µB positive contribution from two Al atoms is implausible, and its sign changes between neighbouring strains, so Table I and Fig. 5b are not mutually consistent at 0%, or the 0% state differs in how moments are counted. Separately, the 0% Fe moment (1.887) is far below both neighbours (2.73 at −1%, 2.49 at +1%); the 0% point looks like another self-consistent solution than the strained ones (see D-03). The paper also does not give the Co:Fe ratio of the film, and the model's Al fraction is 50%, not 52%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 5b, p. 4
- **Would settle it:** total energies and full moment decomposition (Co, Fe, Al, interstitial) at 0% for both magnetic solutions.
- **Summary:** a ferrimagnetic Co–Fe state is reported at 0%, but Table I and Fig. 5b totals disagree by ≈ 0.8 µB there

### D-02: Dynamical and thermodynamic stability of Al2CoFe

**Check.** Evidence is SM Fig. S3 only, not supplied. A negative formation energy and no imaginary modes would be ordinary evidence; whether they also hold for the strained cells that carry the argument is not said.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, SM Fig. S3 not supplied
- **Would settle it:** phonon dispersion and formation energy, including at ±1–5% strain.
- **Summary:** the evidence is in SM that was not supplied

### D-03: Inverted strain response of the Al2CoFe model

**Claim (verbatim).** "the Al2CoFe model displays an inverted strain response: compressive strain enhances the total magnetic moment, while tensile strain suppresses it [Fig. 5 (b)]." (p. 4)

**Internal evidence.** Fig. 5b: total 1.99 (0%), ≈ 3.15 (−1% to −5%, flat to the plotted precision), ≈ 1.48 (+1%) falling to ≈ 1.40 (+5%). The response is a step between 0% and ±1%, not a gradient. Within each branch the strain dependence is weak, and Table I shows that on the compressive side both site moments fall as compression increases (Co 0.908 → 0.861, Fe 2.729 → 2.665 from −1% to −5%), which is the conventional direction the paper's Introduction describes. So the "inversion" arises entirely from the difference between the 0% state (the ferrimagnetic solution) and the first strained points, at ±1%, which is four times the largest experimental strain. The sign flip of Co at 0% and the non-monotonic Co moment on the tensile side (−0.900, −0.601, −0.785, −0.911, −1.157) indicate competing self-consistent solutions; no total energies of the competing states are given, so it is not shown which is the ground state at each strain, nor that the 0% state is the right reference for the unstrained film. The strain type is also unclear: the Table I caption says "epitaxial", the text and Fig. 5 "uniaxial".

**Literature.** Not applicable beyond the textbook expectation cited in the paper.

**Alternatives.** Different magnetic solution at 0% (convergence into a metastable state); U dependence (D-04).

**Standard practice.** Compare total energies of the ferro- and ferrimagnetic solutions at each strain, with fixed-spin-moment scans (P-27).

**Strongest reading.** The calculation yields a larger moment for the cells at −1% to −5% than for the 0% cell and a smaller one for +1% to +5%, with a discontinuity at the reference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table I, Fig. 5b
- **Would settle it:** energy of both magnetic solutions at each strain, with dense strain steps between −1% and +1%.
- **Summary:** reported moments differ between 0% and ±1%, but as a step at the reference point and within each branch the compressive trend is conventional

### D-04: Robustness to the U parameters

**Check.** "any change in the U parameters around these values does not impact the results significantly" has no data, range or figure behind it (P-2), while the result involves a Co moment of −0.7 µB reversing sign. UCo = 3.5 eV and UFe = 4.5 eV are large for metallic Heusler systems and moments near instability are the quantities most sensitive to U.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** the Table I moments for U = 0, 2, 4 eV.
- **Summary:** asserted without any data

### D-05: Exchange splitting versus crystal-field competition

**Claim (verbatim).** "this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects" (abstract)

**Internal evidence.** No exchange or crystal-field splitting is computed or tabulated in the main text. The argument is a qualitative reading of PDOS features (Fig. S9, not supplied): sharper d features near EF in the Al-rich cell, broadening under compression. The Landau model (Eqs. 1–7) has coefficients "introduced only phenomenologically and … not fitted to the DFT data", and the text calls it "a minimal interpretive framework rather than a quantitative fit". It can give either sign of response by choice of the signs of αCo, αFe, J1, so it does not discriminate. No calculation separates exchange from crystal-field contributions (for example by varying one with the other held).

**Literature.** None specific.

**Alternatives.** Magnetovolume effects in a near-degenerate ferri/ferromagnetic system; Al–d hybridisation; simple moment-size changes with bond length.

**Standard practice.** A mechanism claim in DFT needs a decomposition (fixed-spin-moment energy curves, splittings vs strain) (P-13).

**Strongest reading.** The calculated moments of one ordered model respond strongly to strain near a ferri/ferromagnetic crossover; the attribution to exchange versus crystal field is a narrative reading of DOS plots.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: pp. 4–6, Eq. (2) ("not fitted")
- **Would settle it:** exchange and crystal-field splittings (or fixed-spin-moment energy curves) as functions of strain for the same cells.
- **Summary:** the mechanism is a qualitative DOS reading plus an unfitted Landau form; no splitting is computed

### D-06: DFT explains the measured Ms inversion

**Claim (verbatim).** "the strain-driven reconfiguration of the Co moment provides a microscopic explanation for the experimentally observed enhancement of magnetization under compression." (p. 4)

**Internal evidence.** Seven mismatches between model and experiment, from the paper's own numbers:
1. *Strain scale.* DFT changes the moment by 26–58% at ±1%; experiment is ≤ 0.25% strain. The DFT response is a step at the reference, the experiment a smooth, near-linear curve with a slope of 56–88 per unit strain against 26–58 in DFT (calculation, ±0.1×10^5 A/m reading error).
2. *Absolute magnetisation.* The model's 1.99 µB/f.u. is 0.40×10^6 A/m, against 1.02×10^6 A/m measured (C-01): a factor 2.5.
3. *Structure.* The model is an ordered crystal; the film is amorphous (p. 2, p. 4).
4. *Composition.* The model has Al 50 at.% and equal Co and Fe; the film's Co:Fe ratio is unreported.
5. *Sublattice moments.* No experiment measures them (no XMCD or neutron data); the "reconfiguration of Co and Fe moments" is purely computed.
6. *Strain type.* Experiment is uniaxial in-plane; the DFT strain type is unspecified.
7. *Control.* The stoichiometric Co2FeAl model's weak response is not matched by any measured stoichiometric film.
Also, as in D-03, the sign flip occurs between 0% and −1%, so the model does not predict a gradual change.

**Literature.** None specific.

**Alternatives.** The experimental Ms trend may arise from normalisation, sample or measurement effects (C-01); a mechanism cannot be tested against an observation that is itself uncertain.

**Standard practice.** A model should be compared at matched composition, structure and strain, and ideally with a measured sublattice-resolved quantity (P-13, P-14, P-15, P-27).

**Defence considered (Phase 7).** The paper says the models "do not represent the exact amorphous structure" but "capture the dominant local chemical rearrangements" (p. 4), calls the result "consistent with the experiment" (p. 4) and "consistent with a strain-induced reconfiguration" (abstract), not proven. In Fig. 5b and Table I the cell at −1% has a larger moment than the cell at +1% (≈ 3.15 against ≈ 1.48 µB/f.u.), the same sign as Fig. 4a at ±0.25%. A narrower form therefore stands: a sign-consistent model result. What fails is the word "explanation": no match in magnitude, strain scale, structure or composition, and no sublattice measurement. Under the rubric (a headline claim for which a narrower form stands is Major) severity is Major, not Critical.

**Strongest reading.** A DFT model of a different structure (ordered, 50% Al, 1–5% strain) shows a strain-sensitive Co–Fe moment configuration whose direction of change matches the sign of the measured Ms trend. That it explains the film is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, D-03
- **Basis:** paper: p. 2, p. 4, Table I, Fig. 4a, Fig. 5b
- **Would settle it:** XMCD or polarised-neutron measurement of the Co and Fe moments versus strain on the film, plus a DFT/DFT-like model matched to its composition and strain.
- **Summary:** model and film differ in structure, composition, strain scale (4–20×) and Ms (2.5×) and no sublattice moment is measured; only the sign of the compressive-minus-tensile difference matches

### D-07: Landau-basin picture

**Check.** Eqs. (1)–(7) are stated to be "phenomenological" with coefficients "not fitted"; the Hessian curvature that would show "a deep and stiff … minimum" versus "a soft … instability" is never evaluated from the DFT energies. The statement that the two compounds sit in different regions of parameter space is therefore a description chosen to fit the moments in Table I. The paper says this is "a minimal interpretive framework rather than a quantitative fit", a stated limitation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 ("not fitted to the DFT data", "rather than a quantitative fit")
- **Would settle it:** the Hessian from DFT energy-versus-moment curves for the two compounds.
- **Summary:** the Landau parameters are neither fitted nor computed

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06
- Registry changes made in this phase: none
