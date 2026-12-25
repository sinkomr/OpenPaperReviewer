# Phase 3: Group C, Spectra and exciton calculations

### C-01: ~1 Å spatial resolution of EELS

**Claim (verbatim).** "Spectra are acquired from similar regions as in Fig 2 with a spectral resolution of ~10-15 meV and spatial resolution of approximately 1 Å" (p. 6)

**Internal evidence.** No measurement of spatial resolution is shown. The energy resolutions (11 and 14 meV, Fig. 3) are consistent with the stated range.

**Literature.** The paper's ref. 22 states for the same system that low-loss delocalization limits resolution to about 1 nm [C-001]. A review gives L50 ≈ 0.5 λ/θ_E^(3/4) and bmax = v/ω [C-003].

**Headline flag.** Not headline: the title says (sub)nanoscale, which a resolution near 1 nm would still meet; the 1 Å figure is a methods statement.

**Order of magnitude** (beam voltage not stated; E = 1.7 eV). θ_E = E/(γ m v²). At 60 kV: λ = 4.87 pm, γmv² = 113.5 keV, θ_E = 1.50e-5 rad, θ_E^(3/4) = 2.41e-4, L50 = 0.5 × 4.87 pm / 2.41e-4 = 10 nm. At 100 kV: λ = 3.70 pm, γmv² = 184 keV, θ_E = 9.3e-6, L50 = 11 nm. This is the dipole estimate without the collection-angle term, which the same review adds in quadrature; it is a half-signal diameter with a much sharper centre, and off-axis collection can do better, towards the 1 nm of [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-24: collection angle and a delocalization estimate are needed and absent.

**Strongest reading.** The probe may be about 1 Å; the spectroscopic resolution is of order 1 nm or worse, compared with site spacings of about 4–6 nm.

**Defence (Phase 7).** At about 1 nm the three sites, about 4.5 nm apart at 0° (Fig. 4a inset) and about 3.3 nm at 2.3° (Fig. 4b), can still be compared, so correcting the figure leaves the conclusions standing. The open worry about site contrast is carried by D-02 and D-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; paper: Fig. 3 caption
- **Would settle it:** Beam voltage, convergence and collection angles, and a measured edge or point-spread profile at 1.7 eV.
- **Summary:** 1 Å may be the probe size; loss-signal delocalization at 1.7 eV is at least about 1 nm.

### C-02: Monolayer exciton energies

**Check.** Fig. 3a agrees for WSe2. The WS2 A marker sits at 2.05 eV and B at 2.44 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Correct the text value.
- **Summary:** Fig. 3a puts the WS2 A peak near 2.05 eV, not 2.1 eV.

### C-03: Heterostructure A exciton redshift

**Check.** Fig. 3a: WSe2 1.67 against 1.70 eV; WS2 1.98–2.01 against 2.05 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Visible for both layers.

### C-04: Three peaks in all three methods

**Claim (verbatim).** "In all three methods, A1s is split into three peaks according to GW-BSE (Fig 3b), optical reflectance (Fig 3c) and EELS (Fig 3d) measurements." (p. 8)

**Internal evidence.** At 0° all three methods show I, II and III. At 2.3°: Fig. 3b has peaks near 1.657 and 1.82 eV only, with no feature where peak II would be; Fig. 3d shows I and a weak III, and the arrow for II points at a featureless slope; Fig. 3c has a small II bump. Fig. 4b likewise shows only peaks I and III.

**Alternatives.** A dark or very weak II may exist in the BSE eigenstates; the figure does not show it.

**Strongest reading.** Three peaks in all methods at 0°; at 2.3° three in the reflectance and EELS fits (the EELS II not visible by eye) and two in GW-BSE.

**Defence (Phase 7).** Fig. 3e plots deconvolved EELS peaks II and III at 2.3°, and Fig. 3c shows a weak II, so both experiments report three peaks. Only the calculation shows two, and two resonances still make the paper's point that extra peaks need not mean localization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** Oscillator strengths of the 2.3° BSE states and the EELS fit with residuals.
- **Summary:** Holds at 0° and in the experimental fits at 2.3°; the 2.3° GW-BSE spectrum shows two peaks, not three.

### C-05: Peak ratio larger at 0°

**Check.** Fig. 3e: reflectance 0.44 against 0.25 with non-overlapping ranges; EELS 0.72 against 0.28; GW-BSE 0.40 against 0.16.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** All three methods give a higher ratio at 0°.

### C-06: GW-BSE and reflectance differ by ~0.02 eV

**Claim (verbatim).** "there are subtle differences (~0.02 eV) in the peak positions and peak (II+III)/I ratio (Fig 3e) between GW-BSE and optical reflectance" (p. 8)

**Internal evidence.** Read from Fig. 3b,c at 0° (±5 meV): I 1.657 against 1.666; II 1.715 against 1.727; III 1.795 against 1.756 eV, about 40 meV. At 2.3° III is ≈1.82 (BSE) against ≈1.77 eV. Fig. 3e plots GW-BSE only in the ratio panel. Ratios differ by 0.04 (0°) and 0.09 (2.3°).

**Strongest reading.** Peaks I and II agree to about 10 meV; III to about 50 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** A table of peak energies per method.
- **Summary:** Peak III differs by about 40 meV, and a ratio difference cannot be in eV.

### C-07: EELS and reflectance differ by ~5 meV

**Claim (verbatim).** "Similar subtle differences (~ 5meV) (Fig 3c, d) are also observed between EELS and optical reflectance due to temperature differences" (p. 8)

**Internal evidence.** Fig. 3e diamonds against optical means: III at 0° 1.771 against 1.757 eV; II at 2.3° 1.712 against 1.729 eV; I agrees to about 5 meV. The EELS ratio at 0° (0.72) lies well outside the optical range (0.39–0.51). The temperature explanation is not tested.

**Strongest reading.** Peak I agrees; II, III and the 0° ratio differ more than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Temperature-matched spectra, or one fit model applied to both.
- **Summary:** Fig. 3e shows 14–18 meV differences and a 0° ratio of 0.72 against 0.44.

### C-08: Broadening is instrumental only

**Claim (verbatim).** "these are primarily due to the spectrometer limitations and not any sample heterogeneities or electron beam damage (Fig S13)" (p. 8)

**Internal evidence.** The stated EELS resolution (11–14 meV) is narrower than the peak widths seen in Fig. 3d, and the 0° WS2 line is broad with two components (Fig. 3f), so the main text does not by itself show that the broadening is instrumental.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8 (Fig. S13 not supplied)
- **Would settle it:** Fig. S13 and repeated spectra with dose.
- **Summary:** Damage and heterogeneity tests are in the unavailable supplement.

### C-09: WS2 redshift from 2% strain

**Claim (verbatim).** "We observe an additional large redshift of ~60 meV in the broad WS2 A1s exciton peak in EELS of the reconstructed heterostructure (Fig 3f), attributed to approximately 2% extrinsic tensile strain" (p. 8)

**Internal evidence.** Against the 2.3° peak (2.01 eV) the 0° maximum (1.98 eV) is shifted 30 meV and the shoulder (1.94 eV) 70 meV.

**Literature.** Uniaxial gauge factor of monolayer WS2 A exciton: −44 ± 2 meV/% [C-004], so 2 % uniaxial gives about 90 meV. Biaxial tuning is larger (2.3 times uniaxial in MoS2 [C-007]), giving of order 200 meV. The observed 30–70 meV corresponds to about 0.3–1.6 %.

**Alternatives.** Twist angle, reconstruction and dielectric environment also differ between the two samples.

**Strongest reading.** A redshift consistent in sign with tensile strain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-004
- **Would settle it:** WS2 spectra from strained and unstrained regions of the same 0° sample.
- **Summary:** A redshift is seen; its size depends on which feature is read, and strain is not isolated.

### C-10: All three WSe2 peaks maximal at AA (theory)

**Claim (verbatim).** "we computationally observe that all three peaks in WSe2 (Fig 3b) have maximum amplitude at the AA sites (Fig 4a)" (p. 10)

**Internal evidence.** Fig. 4a shows peak I concentrated at AA. II and III are plotted together: hole at AA gives the largest density (≈1300), hole at BSe/W ≈600 near the neighbouring site. Peak III alone is not shown.

**Literature.** Ref. 13 (preprint read) reports for peak III negligible electron density with the hole at AA and maximum density at AA for the hole at BSe/W [C-002].

**Alternatives.** A sum of II and III can be dominated by II.

**Strongest reading.** Peak I, and the II+III sum, are largest for a hole at AA.

**Defence (Phase 7).** Ref. 13's supplement also puts the peak III electron density maximum at AA (with the hole at BSe/W), so 'maximum amplitude at the AA sites' can be read as agreeing with it. The conflict is with the hole-at-AA wording of the following paragraph. No conclusion on p. 11–12 depends on the character of peak III.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-002
- **Would settle it:** Fig. 4a with peaks II and III separated, compared with ref. 13.
- **Summary:** Peak III is not shown separately; ref. 13 finds it charge-transfer like, with negligible electron density when the hole is at AA.

### C-11: Agreement with previous calculations

**Claim (verbatim).** "This is in good agreement with previous calculations and experimental findings13,22." (p. 10)

**Literature.** The sentence directly follows the statement that peak I is localized with the hole at AA (p. 10). [C-001] and [C-002] both support that. [C-002] disagrees on peak III, which the paper treats in the next sentence and which is judged under C-10.

**Alternatives.** The published Nature version may differ from the preprint read here.

**Strongest reading.** Agreement for peak I, which is what "This" refers to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Summary:** Refs. 13 and 22 support AA localization of peak I, the statement this sentence follows.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05
- Registry changes made in this phase: none
