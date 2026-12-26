# Phase 3: Group D, Origin of the frequency upturn

### D-01: Upturn from dilute moments or bound states

**Claim (verbatim).** "We show that the low temperature ∆fr/fr is consistent with a paramagnetic response from dilute magnetic moments or Andreev bound states in the YBCO film [14, 16]" (Sec. VI, p. 5; Abstract)

**Internal evidence.** The fit supports an additive term of the form Eq. 6 (C-04). Neither named mechanism is shown: see D-02 (moments, excluded by magnitude) and D-03 (bound states, no physical bound-state expression tested).

**Literature.** Prozorov and Giannetta give both mechanisms and how to tell them apart: a 1/T form, crystal orientation and suppression by a dc field [C-002].

**Alternatives.** Other sources of a low-temperature reactive term: moments in the CeO2 layer, GE varnish or surface damage; a low-temperature change of the film's superfluid density from etched edges; none tested.

**Standard practice.** Field, orientation or thickness dependence (P-18); none is measured. The paper itself says the two mechanisms are not distinguished.

**Strongest reading.** The frequency upturn has the form of an additional Curie-Weiss-like reduction of kinetic inductance with temperature; its origin is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1, Eq. 6; C-002
- **Would settle it:** ∆fr/fr(T) under a small dc field and on a non-YBCO reference resonator in the same package.
- **Summary:** An extra paramagnetic-shaped term fits, but the fitted size excludes dilute moments and the bound-state form is not tested.

### D-02: Localized magnetic moments

**Claim (verbatim).** "regard the paramagnetic fit as phenomenologically consistent with contributions from either localized magnetic moments" (Sec. III, p. 4)

**Internal evidence.** With µr = 1 + c/(T+θ), c/θ ≈ 0.08 to 0.14 is the susceptibility at T = 0. Curie law (SI): c = n µ0 µeff²/(3kB), µeff = 1.73 µB, so c = n × 7.8×10⁻³⁰ K m³. For c = 0.86 K (chip 1) n = 1.1×10²⁹ m⁻³, or 19 moments per 174 Å³ unit cell that has 3 Cu sites; c = 0.56 K (chip 2) gives 12; the range over Table A1 is about 10 to 34. A 1 % moment fraction per planar Cu gives c ≈ 10⁻³ K, several hundred times too small.

**Literature.** λ_eff = √µ λ is the established relation [C-002]; Li and Zn moments are of the dilute, substitutional kind [C-010].

**Alternatives.** An error in the stated µr convention or units in Table A1 would change the number. The conclusion holds even if c were ten times smaller.

**Standard practice.** Convert the fitted Curie constant to a moment density (P-17). The paper does not.

**Strongest reading.** The data do not support moments as the cause at the fitted magnitude. The Curie-Weiss shape is only a fitting form.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1, Eq. 6; C-002
- **Would settle it:** State the moment density implied by c; if the convention differs from Eq. 6, give it.
- **Summary:** The fitted c ≈ 0.45 to 1.5 K needs of order 10 to 30 spin-1/2 moments per unit cell, which is not physical.

### D-03: Andreev bound states

**Claim (verbatim).** "We therefore do not introduce a separate Andreev bound state fit and instead regard the paramagnetic fit as phenomenologically consistent with contributions from either localized magnetic moments or surface Andreev bound states." (Sec. III, p. 4)

**Internal evidence.** The paper gives 1/T for the clean limit, says broadening or splitting cuts the divergence off (Sec. III, p. 4), and fits only 1/(T+θ), with θ = 5.3 to 10.8 K. Reviewer refit (representative data to 10 K, y0 − K/(T+Γ) − bT²): rms 0.029×10⁻³ at Γ = 1 K, but 0.0082 at Γ = 8 K and 0.006 to 0.007 at Γ = 10 to 30 K, against 0.0081 for the paper's curve. So a cut-off 1/T term fits if the cut-off is several kelvin. This simple cut-off is not the Barash model.

**Literature.** Barash et al. give the broadened bound-state result, with anomalies flattened by broadening [C-003].

**Alternatives.** Whether a broadening of this size occurs in these films, and whether the Barash form then matches, is not tested.

**Standard practice.** Fit the broadened bound-state expression, or vary field or edge orientation (P-18).

**Strongest reading.** The data do not exclude a strongly broadened bound-state term; they do not identify one. The paper says it cannot distinguish the origins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table A1, Fig. 3(b); C-002; C-003
- **Would settle it:** A fit with the Barash broadened form, and a dc-field sweep.
- **Summary:** A cut-off 1/T term can fit if broadened by several kelvin, but no bound-state expression or broadening scale is tested; the paper says the origins are not distinguished.

### D-04: Thin-film limit removes µr

**Check.** √µr λ coth(d√µr/λ) → √µr λ · λ/(d√µr) = λ²/d. The measured films have d/λ ≈ 0.9 to 1.3, so they are not in this limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 6
- **Summary:** √µ λ coth(d√µ/λ) tends to λ²/d for d ≪ λ.

### D-05: Drive too weak to suppress bound states

**Claim (verbatim).** "the microwave drive used in the present measurements is many orders of magnitude weaker than the power scale reported to suppress the Andreev bound state response [14, 35]." (Sec. V, p. 5)

**Internal evidence.** Drive −130 to −80 dBm (location in the line not stated).

**Literature.** Prozorov and Giannetta describe suppression by a dc magnetic field [C-002]. Zhuravel et al. 2018 image the response with rf input of −36 to −6 dBm on a different structure and report a signal that grows with power at low drive; no suppression threshold was found in it [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Cite a field scale or estimate the rf field at the film edge.

**Strongest reading.** The absence of power dependence here does not exclude a bound-state contribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-005
- **Would settle it:** An estimate of the edge rf field compared with the field scale for suppression.
- **Summary:** The drive is indeed weak, but the cited works give no microwave power at which the bound-state response is suppressed.

### D-06: Li and Zn induce moments

**Check.** The abstracts of Bobroff et al. 1999 and 2001 report these induced moments [C-010, C-015].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010; C-015
- **Summary:** Established NMR result, confirmed from the abstracts of two cited works.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
