# Group B: The anti-Stokes emission

### B-01: asPL up to 400 meV detuning

**Claim (verbatim).** "CdSe/CdS core/shell QDs embedded in plasmonic nanocavities display asPL for pump photons detuned up to 400 meV below the QD exciton." (Abstract; Fig. 2b,c)

**Internal evidence.** The exciton is at 634 nm (1.956 eV). Pumps at 795 and 800 nm are 1.560 and 1.550 eV, giving 0.396 and 0.406 eV detuning. Fig. 2b resolves a QD-line peak across most of 750–795 nm (the lowest trace shows none at this scale); Fig. 2c has averaged points at 795 and 800 nm. The emission band sits at the QD line, far from the pump.

**Literature.** Anti-Stokes emission from colloidal QDs is reported [C-001, C-003].

**Alternatives.** Pump leakage and Raman scattering cannot make a band fixed at about 640 nm as the pump moves. Au anti-Stokes continuum would not give a QD-shaped line.

**Standard practice.** Spectra against pump wavelength are the right test (P-18). A bare nanocavity without QDs would be a further control. (P-3, P-18)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 2b, 2c
- **Summary:** Emission at the QD line is measured for pumps from 750 to 800 nm.

### B-02: Shift at 785 nm

**Check.** 1239.84/639 − 1239.84/785 = 1.940 − 1.579 = 0.361 eV; ±5 nm gives ±0.015 eV. Fig. 1f shows the band near 640 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Summary:** The arithmetic follows from the two wavelengths.

### B-03: Large shifts are rare

**Claim (verbatim).** "Such large anti-Stokes shifts are rarely observed." (Abstract)

**Internal evidence.** The shift is 0.36–0.40 eV (B-01, B-02).

**Literature.** Ref. 28 reports a maximum energy gain above 310 meV and ref. 46 up to 220 meV (perovskite platelets) [C-003, C-004]. Both are below this paper's values. No full literature survey was made.

**Alternatives.** None relevant.

**Standard practice.** A short table of previous shifts would support it. (P-16)

**Strongest reading.** As written; the stronger p. 3 wording is judged in B-08.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** 360–400 meV is above the maxima found in the sources read.

### B-08: Comparison with 20–220 meV

**Claim (verbatim).** "This greatly exceeds the 20–220 meV shifts reported in previous upconversion studies." (p. 3, refs 28–30, 35, 44–47)

**Internal evidence.** The paper gives the range without per-reference values.

**Literature.** Ref. 28, among those cited, states the maximum up-conversion energy gain "can be larger than 310 meV", with an average gain above 90 meV [C-003]. The 220 meV figure matches ref. 46 [C-004].

**Alternatives.** The range may have been meant as typical or average shifts; the text does not say so.

**Standard practice.** Values attributed to a reference range should lie inside it (P-12). (P-12, P-16)

**Strongest reading.** The shift here exceeds the previous values read, by about 50 meV over ref. 28's maximum, not "greatly" over 220 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Restate the range from the cited works, quoting average and maximum gains separately.
- **Summary:** A cited study itself reports energy gains above 310 meV.

### B-04: High-energy tail

**Claim (verbatim).** "Emission extends to shifts above 800 meV in the high-energy tail" (p. 3; p. 5)

**Internal evidence.** 1.579 + 0.8 = 2.38 eV (521 nm). Fig. 1f is on a linear scale and shows nothing resolvable there.

**Literature.** None cited.

**Alternatives.** Au anti-Stokes light emission or background subtraction residue could produce a weak high-energy tail; SI S5 was not seen.

**Standard practice.** Log-scale spectrum with noise floor. (P-10, P-17)

**Strongest reading.** A weak tail may exist; its extent cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 1f
- **Would settle it:** A log-scale spectrum with its background, and a nanocavity without QDs.
- **Summary:** The main figure does not resolve signal at 2.4 eV.

### B-05: 9.5 % relative efficiency

**Claim (verbatim).** "an absorption-normalised ensemble comparison gives a relative asPL/sPL signal ratio of approximately 9.5% (SI Section S5)." (p. 3; p. 5)

**Internal evidence.** Raw per-power signals in Fig. 1f give asPL/sPL of about 38/(37×70) ≈ 1.5 %. Reaching 9.5 % needs an absorbance ratio A(520)/A(785) of about 6–7. The grey solution spectrum has a smooth non-zero floor out to about 900 nm, which looks like a baseline; an Urbach edge of 17–21 meV predicts absorption many orders weaker 360 meV below the exciton (exp(−360/17) ≈ 6×10⁻¹⁰). The text says "approximately 9.5%" on p. 3 and "> 9.5 %" on p. 5.

**Literature.** None cited.

**Alternatives.** If the floor is scattering or offset, the normalisation is undefined; cavity enhancement also differs between 520 and 785 nm.

**Standard practice.** An external or internal quantum yield with stated absorption and collection factors. (P-5, P-6, P-10)

**Strongest reading.** A measurable asPL signal about 1.5 % of the 520 nm signal per unit incident power (read from one NPoM).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 5; Fig. 1f
- **Would settle it:** The absorbance value used at 785 nm, how it was separated from the baseline, and the cavity enhancement at each pump.
- **Summary:** The normalisation is not shown, and absorption at 785 nm is very hard to measure.

### B-06: Only nanocavities show asPL

**Claim (verbatim).** "asPL is only detected from the NPoMs but not the bare QD monolayer on Au (SI Figure S1a). Together with previous observations … this establishes the strong enhancement provided by the nanocavity." (p. 3)

**Internal evidence.** The control is cited to SI Fig. S1a only. No enhancement factor or detection limit is given in the main text.

**Literature.** Weak colloidal-QD asPL elsewhere [C-003] was measured in other geometries and cannot set the enhancement here.

**Alternatives.** The bare film may be below the noise because of collection and excitation volume, which differ strongly between a film and a nanocavity.

**Standard practice.** A control with a stated detection limit (P-3). (P-3, P-7)

**Strongest reading.** If S1a shows what is stated, the nanocavity makes asPL detectable; the size of the enhancement is not given.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S1a with matched power, integration time and detection limit, giving a lower bound on the enhancement.
- **Summary:** The control that carries "nanocavity-enabled" is only in the supplement.

### B-07: Red shift of asPL

**Check.** Fig. 1f shows the 785 nm band red of the 520 nm band; the quoted centres are 639 ± 5 and 634 ± 2 nm, a 5 nm difference comparable to the 5 nm spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; p. 2–3
- **Summary:** The two bands are plotted and overlap with a red shift.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: B-08 split off from B-03 (rarity statement against numerical range)
