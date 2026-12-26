# Group F

### F-01: Single losses up, multiple down

**Claim (verbatim).** "Single-scattering losses are enhanced (single interband transition/surface plasmon in the region from 7 to 12 eV, single bulk plasmon around 16-18 eV), while multiple-scattering events are depleted" (§3.2.4)

**Internal evidence.** Fig. 5(i) shows Ge-disl higher in 7–20 eV and lower above ~24 eV. The plotted quantity is a single-scattering distribution after removal of multiple scattering, normalised to its integral: it contains no multiple-scattering events to deplete, and equal areas force a deficit somewhere. At 190 eV its maximum is at about 19.5 eV although the raw plasmon is at 17.3 eV, which suggests the subtraction distorts the shape at this energy.

**Literature.** Tougaard and Chorkendorff's method assumes a homogeneous solid and a particular relation between inelastic and transport mean free paths (C-009, abstract); the parameters used here are not given.

**Alternatives.** Over- or under-subtraction of background differing between the two spectra gives a tail difference.

**Standard practice.** State cross-section and parameters and show robustness (P-11, P-17).

**Strongest reading.** The subtracted curves differ in shape, with relatively more weight below 20 eV for Ge-disl.

**Severity.** §4 carries only the enhancements, which Figs. 3 and 4a show without this subtraction (E-03); the depletion statement can be dropped with those conclusions unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2.4, Fig. 5
- **Would settle it:** Publish QUASES parameters and repeat with varied ones.
- **Summary:** Relative single-loss shape differs; 'depletion of multiple scattering' cannot be read from it.

### F-02: Extra feature at 7–12 eV

**Claim (verbatim).** "The negative second derivative reveals an underlying feature in the Ge-disl. sample that is absent in Ge-ref and is particularly pronounced at EPE =190 eV." (§3.2.4)

**Internal evidence.** Fig. 5a(ii): both samples have one main peak near 6.6 eV. The Ge-ref peak is higher (3.2 against 2.3×10⁻³) and the Ge-disl one broader, extending to about 8 eV; inside 7–12 eV there is no separate Ge-disl peak. At 325 eV the difference is a slight shoulder near 8 eV. The difference near 7–8 eV (about 1×10⁻³) is not much larger than the point-to-point noise (about 0.7×10⁻³). The derivative follows Tougaard subtraction and a Savitzky–Golay filter whose stated effective resolution is 2 eV, and no error band is drawn.

**Literature.** Von Wienskowski and Froitzheim assign a 7.2 eV loss to Ge oxide formation and 9.2 eV to quasimolecular oxygen on Ge(111) (C-005, abstract).

**Alternatives.** The samples carry different amounts of O and C (A-03), so their oxide- or overlayer-related losses can differ; since Ge-ref has more oxygen, this explains an excess on Ge-disl less readily. Processing noise is another cause. Neither is excluded.

**Standard practice.** Show the feature in less processed data, with uncertainties, several filter widths and a clean surface (P-11, P-13).

**Strongest reading.** The line shape between about 6 and 9 eV differs between these two samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(ii); C-005
- **Would settle it:** Spectra of cleaned surfaces of both samples with error bands and filter variation.
- **Summary:** A line-shape difference near 7–8 eV is visible, but no resolved new feature, and oxide is not excluded.

### F-03: Fingerprints of dislocations

**Claim (verbatim).** "We can identify these enhancements as fingerprints of dislocations in the Ge-disl sample." (§3.2.4)

**Internal evidence.** The identification rests on the two-sample comparison only. A fingerprint must be shown to follow the defect and not the other differences; no dislocation-density series, localisation or replication is given, and the expected area fraction is tiny (B-05).

**Literature.** Nothing opened reports these features for dislocations in Ge; Fall's 6–12 eV changes are for diamond (C-004).

**Alternatives.** Those listed in B-05 and F-02.

**Standard practice.** Needs an on/off control and independent confirmation (P-6, P-8, P-9).

**Strongest reading.** The enhancements distinguish this epilayer sample from this bulk crystal in these runs.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: §2, §3.2.4; C-004
- **Would settle it:** Correlated ECCI/REELS, or a TDD series with identical preparation and mounting.
- **Summary:** Features were never tied to dislocations as opposed to the other differences.

### F-04: Diamond precedent

**Check.** Fall et al. report low-loss changes at 6–12 eV for grain-boundary dislocations in boron-doped CVD diamond, supported by calculations (C-004, abstract). The paper says ~5–10 eV. Diamond has a 5.5 eV gap, so shared crystal structure does not carry the energy window to Ge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2.4; C-004
- **Would settle it:** Calculated low-loss spectra for Ge dislocation cores.
- **Summary:** Source reports 6–12 eV in diamond; transfer to Ge is not argued.

### F-05: ELF of the dislocated layer

**Claim (verbatim).** "LV-REELS brings to evidence the peaks in the modified ELF of the dislocated Ge layer above 4 eV" (§4)

**Internal evidence.** No energy-loss function is extracted: there is no dielectric-response inversion, surface/bulk separation or comparison of values with optical data. Fig. 5 shows a Tougaard-subtracted single-scattering distribution and its second derivative, with peaks above 4 eV for both samples.

**Literature.** Yang et al. obtain Ge ELFs from REELS by a model-based reverse Monte Carlo inversion (C-011, abstract), a step absent here.

**Strongest reading.** Loss features above 4 eV, which reflect a mix of surface and bulk ELF, are displayed for the film. That they are modified by dislocations is judged in B-05.

**Severity.** §3.2.4 states what is plotted (a single-scattering probability), and no ELF value is used in any conclusion, so this is a correction of wording.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2.4, §4, Fig. 5; C-011
- **Would settle it:** Extract Im(−1/ε) with stated surface correction and compare with Ge optical data.
- **Summary:** Loss features above 4 eV are shown, but no energy-loss function was derived.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
