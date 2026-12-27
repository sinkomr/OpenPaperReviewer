# Group E: Zero-temperature energy and conclusions

### E-01: ∆E0 = 138 meV per (8×2) cell

**Claim (verbatim).** "Evaluating the thermodynamic balance between internal energy and entropy at Tc = 125 K yields a zero-temperature energy difference of ∆E0 = 138 meV/(8×2)" (Abstract)

**Internal evidence.** The arithmetic holds: ∆E0 = Tc∆Svib − ∆Uth − TcSconf = 203.9 − 51.0 − 14.9 = 137.9 meV. The value rests on choices the data do not fix:

- Eq. (5) counts two modes per atom and only the 16 In atoms. With three modes per atom in a 3D Debye model and the same ΘD, the same balance gives 204 meV.
- ΘD is extracted with the 3D Debye displacement formula (Eq. 4) and then used as a 2D cut-off (P-17).
- Sconf is set to its stated ceiling; with Sconf = 0 the result is 153 meV.
- Tc anywhere in the hysteresis window, 120 to 130 K, gives 130 to 146 meV.
- Substrate vibrations and electronic entropy are left out.

Zero-point check (P-19). The paper writes ∆E0 = ∆EPES + ∆UZP but gives no ∆UZP. In its own model UZP = (2/3)·2N·kBΘD/2 = (2/3)NkBΘD, so ∆UZP = (2/3)(16)(0.08617 meV/K)(86 − 159 K) = −67 meV. The measured ∆E0 then implies ∆EPES = 138 + 67 = 205 meV, 2.1 times the quoted DFT 96 meV. Put the other way, 96 meV predicts ∆E0 = 29 meV. Across the quoted ΘD extremes the implied ∆EPES runs from about 131 to 282 meV, so 96 meV stays outside it. The paper does not discuss this.

**Literature.** The four functionals computed in one study give −104 to +160 meV per (8×2) cell [C-001], another HSE+vdW study gives 132 meV [C-002], and earlier values listed in [C-001] extend to +400 meV. The implied 205 meV lies inside that spread, so no one value can test the result.

**Alternatives.** The 138 meV could reflect the model's mode counting and the effective ΘD values as much as the surface's energetics.

**Standard practice.** An independent check (calorimetry, or computed phonon free energies for both phases) and a model-uncertainty budget (P-4, P-11).

**Strongest reading.** Given a 2D Debye model of 16 In atoms, ΘD = 159 and 86 K, Tc = 125 K and Sconf = kB ln 4, the balance requires ∆E0 = 138 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 4, 5, p.4; C-001
- **Would settle it:** phonon densities of states for both phases, computed or measured, put through the same balance, with ∆UZP stated
- **Summary:** A model-conditional number; model choices move it by tens of meV and its zero-point term doubles the DFT mismatch.

### E-02: Comparison with DFT needs zero-point energies

**Check.** Correct by the paper's own definition ∆E0 = ∆EPES + ∆UZP. The size of the term, about −67 meV in the paper's model, is not given (see E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True by definition.

### E-03: Range from Debye-temperature uncertainties

**Check.** Taking the extreme pairs (172, 75 K) and (146, 97 K) gives 192.9 and 86.4 meV, as quoted. This is the range from ΘD alone; model, Tc and Sconf terms are outside it (E-01), and it inherits the undocumented ±13 and ±11 K (C-01, C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduced for the stated source of error.

### E-04: A diffraction-based route to the three contributions

**Claim (verbatim).** "Here, we establish a diffraction-based route to determine them for the prototypical Si(111)–In atomic-wire system." (Abstract)

**Internal evidence.** Diffraction supplies two effective ΘD and Tc. Uth, Svib and ∆E0 then come from an assumed model. The route is not validated against a case with a known answer or an independent measurement on this system (P-11). Its outputs are sensitive to mode counting (E-01).

**Literature.** No independent value of these quantities was found in the sources opened.

**Alternatives.** Not applicable.

**Standard practice.** Validation on a reference system or against calculated phonon spectra.

**Strongest reading.** A recipe that turns Debye–Waller Debye temperatures into model estimates of the thermodynamic terms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4–5
- **Would settle it:** one validation of the route against independently known ∆S or ∆E
- **Summary:** It gives model estimates; it is not validated as a determination.

### E-05: Softer HT phase stabilises it by entropy

**Claim (verbatim).** "The softer vibrational spectrum of the high-temperature phase yields the entropy gain that stabilizes this phase above the critical temperature Tc ." (Abstract)

**Internal evidence.** ΘD(4×1) < ΘD(8×2) on both branches (C-03), so any harmonic model gives the (4×1) phase more vibrational entropy. An estimate of the neglected electronic term, T·S ≈ (π²/3)kB²T²D(EF) with an assumed D(EF) of 8 states/eV per (8×2) cell, is about 3 meV against T∆Svib ≈ 204 meV.

**Literature.** The cited calculation [28] was not opened [C-006]; the claim does not depend on it here.

**Alternatives.** Disorder entropy of a fluctuating (4×1) phase would add to the same side.

**Standard practice.** A phonon calculation would confirm the size.

**Strongest reading.** As written, at the level of sign and leading mechanism.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** The ordering of ΘD implies the entropy gain.

### E-06: Direct access to hidden parameters

**Claim (verbatim).** "thus providing direct access to hidden thermodynamic parameters of a first-order surface phase transition" (Abstract)

**Internal evidence.** ∆E0 is not measured directly. It is inferred from two effective ΘD, a 2D Debye model, a chosen Tc and a chosen Sconf (E-01). The barrier Eb, named as hidden in the introduction, is not obtained.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** "Direct" is used where the quantity follows from the data without a model.

**Strongest reading.** Indirect, model-dependent access to ∆E0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p.4
- **Would settle it:** as for E-01
- **Summary:** The access is indirect and model-dependent.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
