# Group C: Correlation strength and theory

### C-01: DFT+U reproduces the valence band better than DFT

**Claim (verbatim).** "The overall valence band shape is better reproduced by the simulated spectrum of DFT+U (= 3 eV)" (abstract)

**Internal evidence.** Fig. 1(b): DFT puts weight rising to EF and a peak near 1.35 eV; DFT+U moves the near-EF weight down and gives structures near 0.6, 0.2 and 1.6 eV, closer to B, A and C. E is about 0.3 eV off in all curves.

**Literature.** Not applicable.

**Alternatives.** A non-zero gap or a rigid chemical-potential offset would also move DFT weight away from EF; not examined.

**Standard practice.** A stated fit metric (P-15).

**Strongest reading.** DFT+U with a finite U matches the near-EF shape better than DFT. Whether 3 is better than 2 is judged under C-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The improvement over DFT is visible.

### C-02: An experimental value of U

**Claim (verbatim).** "giving the experimental value of the electron correlation U." (p.7)

**Internal evidence.** The estimate, "3 ±1 eV" (p.4), is a visual comparison. Reading Fig. 1(b) (±0.05 eV): peak and shoulder sit at 0.46/0.16 eV (U = 2), 0.58/0.2 (U = 3), 0.74/0.35 (U = 4); the data are at 0.51/0.22. Against the 75 eV curve's maximum, U = 2 fits B about as well as U = 3; against the paper's own dotted guide for B (about 0.55 eV) U = 3 fits better. C does not discriminate. The peak moves about (0.74 − 0.46)/2 = 0.14 eV per eV of U, so a 0.1 eV uncertainty in aligning the calculated Fermi level with that of a non-metallic sample corresponds to about 0.7 eV in U. The magnetic state used in the calculation is not stated, and the calculation does not give the non-metallic state.

**What the paper already states.** "3 ±1 eV" (p.4) and "estimation" (abstract). The summary drops both qualifiers, and U = 3 eV is then carried into C-03.

**Literature.** Ref. [22] chose U = 3.5 eV for La3Ni2O7 by matching a band position [C-003].

**Alternatives.** Energy offset, magnetic or charge order, or self-energy effects beyond DFT+U producing the same shift: not excluded.

**Standard practice.** A quantitative fit, stated alignment and magnetic state, range of U from the fit (P-2, P-15).

**Strongest reading.** Within this DFT+U scheme, an effective U of roughly 2–3 eV places the near-EF features better than U = 0 or 4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), p.4
- **Would settle it:** fit of simulated to measured spectra with U and an energy offset free, in non-spin-polarised and magnetic calculations.
- **Summary:** A model-dependent estimate of about 2–3 eV, not a measured value.

### C-03: Supports the U used to predict superconductivity

**Claim (verbatim).** "This supports the use of U = 3 eV of theoretical studies which predicted superconductivity of Sr3252 [9]." (p.5)

**Internal evidence.** Rests on two numbers both being 3 eV.

**Literature.** In ref. [9] U = 3 eV is the intraorbital Coulomb parameter (with J = 0.3 eV) of a Ni 3d Hubbard model built on a DFT band structure without +U and solved with FLEX, with the real part of the self-energy subtracted to keep the DFT bands [C-002]. The value here is the effective U of a static DFT+U (Dudarev) calculation. They are different quantities in different models. Ref. [9] also repeats its calculation with cRPA interaction parameters (its Appendix D) with a similar result; that supports the robustness of its prediction, not a link to the DFT+U value.

**Alternatives.** Numerical coincidence.

**Standard practice.** Compare U only within one scheme, or show the mapping.

**Strongest reading.** The two studies use numbers of similar size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: p.3, p.5
- **Would settle it:** a FLEX or equivalent calculation whose spectral function is compared with these spectra.
- **Summary:** The U in [9] is not the U estimated here.

### C-04: Valence band explained by the theory that predicts superconductivity

**Claim (verbatim).** "The observed overall valence band structures are reasonably well explained by the theoretical valence band structures that predict a metallic ground state and high-Tc superconductivity [9]." (p.6)

**Internal evidence.** The paper's p.4 finds that DFT without U "could not explain the experimental spectral shape near EF".

**Literature.** The bands of [9] are PBEsol without U [C-002]; the better match in this paper uses DFT+U.

**Alternatives.** Not applicable.

**What the paper already states.** The sentence says "overall"; p.4 says DFT fails near EF, and p.6 goes on: "In contrast, Sr3252 is experimentally non-metallic", and examines the near-EF region. A reader is told of the limit, so the finding is a caveat.

**Standard practice.** Name which calculation is meant.

**Strongest reading.** The order and rough grouping of valence-band states are as calculated; the near-EF shape needs a U that the cited band structure does not include.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 1(b); C-002
- **Would settle it:** overlay the band DOS of [9] itself on the data.
- **Summary:** Holds for the gross structure, not for the near-EF region where the prediction lives.

### C-05: Data support near-half filling of 3z2-r2

**Claim (verbatim).** "good correspondence between the experimental spectrum and the calculation supports the estimation of larger electron occupation (close to half filled) of Ni 3d3z2-r2 in Sr3252 than in La327" (p.5)

**Internal evidence.** No occupancy is computed here or extracted from data; no La3Ni2O7 calculation or spectrum is compared quantitatively.

**Literature.** Ref. [9] computes that the 3z2-r2 filling is closer to half in Sr3252 and that the increase helps superconductivity [C-002]; that is a theoretical result.

**Possible reply.** The shoulder assigned to 3z2-r2 lies deeper than in La3Ni2O7, the direction expected for a fuller orbital. Its depth also depends on U and correlation (C-02), and the La3Ni2O7 value is a momentum-resolved band position, so it does not fix a filling.

**Alternatives.** A spectrum of similar shape is compatible with a range of occupancies.

**Standard practice.** Report occupancies from the calculation used, with their sensitivity to U, and say what in the data constrains them.

**Strongest reading.** The data do not conflict with the occupancy of [9].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; C-002
- **Would settle it:** an observable tied to occupancy, for example polarisation-dependent x-ray absorption.
- **Summary:** Spectral resemblance does not test an orbital occupancy.

### C-06: Why 3z2-r2 is deeper than in La3Ni2O7

**Claim (verbatim).** "The deeper binding energy of the Ni 3d3z2-r2 orbital in Sr3252 than in La327 is due to combined effects of difference in the splitting energy of Ni 3d3z2-r2 bonding and antibonding bands, the energy separation between Ni 3d3z2-r2 and 3dx2-y2 levels, and the d electron number." (p.5)

**Internal evidence.** Asserted; no La3Ni2O7 calculation is shown and no contribution is sized. The La3Ni2O7 value of about 50 meV has no citation.

**Literature.** Ref. [22] reports about 50 meV for a flat band near the zone corner by ARPES [C-003], a momentum-resolved quantity, not an angle-integrated shoulder. Ref. [9] gives level offsets [C-002].

**Alternatives.** Stronger correlation shift or a gap in Sr3252.

**Standard practice.** Side-by-side calculations with each effect separated.

**Strongest reading.** The feature assigned to 3z2-r2 is deeper than the La3Ni2O7 flat band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-003
- **Would settle it:** the same calculation for both compounds, angle-integrated.
- **Summary:** The causes are listed, not shown.

### C-07: Shift consistent with electron doping

**Claim (verbatim).** "The shift of the dominant Ni 3d band to EF in Sr3252 (Ni3+) as compared to La327 (Ni2.5+) is consistent with the electron doping in Sr3252 as is expected from the formal valence of Ni." (p.6)

**Internal evidence.** Ni3+ is d7 and Ni2.5+ is d7.5: Sr3252 has fewer d electrons per Ni. A band moving toward EF is what removing electrons (hole doping) does in a rigid-band picture.

**Literature.** Ref. [9]: "the number of d electrons for Sr3Ni2O5Cl2 is less than that for La3Ni2O7" [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The shift is in the direction expected for hole doping relative to La3Ni2O7.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6 formal valences; C-002
- **Would settle it:** replace "electron doping" by "hole doping".
- **Summary:** Ni3+ relative to Ni2.5+ is hole doping.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
