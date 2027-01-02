# 03 Scrutiny, group B: Sample, equilibrium spectra and probe matrix elements

### B-01: Linear pi-band dispersion at equilibrium

**Check.** Fig. 1d and Fig. S3a-c show the two branches. Spectral weight is depleted near the Dirac energy (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the intensity maps.

### B-02: Static dichroism signs

**Check.** The sign pattern is visible in Fig. 1d and in the unpumped-like Fig. 2a. The map has no colour-scale values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in the map; matches earlier static dichroism work.

### B-03: One modulated scan gives both dichroisms

**Check.** The instrument paper describes the modulation analysis [C-008]. It protects the XUV-helicity difference only; the σ+, σ− and s pump maps are still separate acquisitions (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Modulation within one scan removes drifts between XUV states, not between pump states.

### B-04: Gap-like depletion attributed to matrix elements

**Claim (verbatim).** "We therefore attribute this feature primarily to photoemission matrix-element effects, although a small gap below our experimental resolution cannot be ruled out." (Supplementary Information, p. 34)

**Internal evidence.** Fig. S3a and b show the depletion is stronger for p- than s-polarized XUV, so matrix elements affect it. The depletion does not vanish in the polarization-integrated map (Fig. S3c). That map is normalised row by row, which by construction fills in weight where a row is weak. The paper gives no energy resolution for this run and no gap fit, so 'small' and 'below our experimental resolution' cannot be checked.

The paper's own caveat (a small unresolved gap) would make this Minor by itself; it is Major because the conclusions then assign a topological phase, which needs that gap to be below a Floquet gap of a few meV (E-03).

**Literature.** Zhou et al. report a gap of about 0.26 eV at the Dirac point of monolayer graphene on SiC(0001), with E_D about 0.4 eV below E_F [C-003]; Wang et al. describe their epitaxial sample the same way and say it hinders identifying a light-induced gap [C-007]. That gap has been debated, and it was measured on 6H-SiC. The instrument paper quotes a best total resolution of 44 meV, measured cold [C-008].

**Alternatives.** A substrate sublattice gap; finite linewidth; mid-gap states; matrix-element suppression. Nothing in the paper separates these quantitatively.

**Standard practice.** An EDC analysis at k_D with a stated resolution, or a fit bounding the gap (P-12, P-16).

**Strongest reading.** Probe matrix elements strongly shape the intensity near the Dirac point; the size of any equilibrium gap is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; C-003
- **Would settle it:** A fit of equilibrium EDCs at k_D on this sample, with the measured resolution, giving a bound on the gap.
- **Summary:** Matrix elements contribute, but a substrate gap of the known size is not excluded and the resolution is not stated.

### B-05: Matrix-element model agrees with equilibrium spectra and dichroism

**Claim (verbatim).** "This model for matrix elements yields polarization-resolved equilibrium spectra in good agreement with the experiments (see Fig. S3), including the circular dichroism." (Methods, p. 20)

**Internal evidence.** The model sets the probe dielectric constant to 0.02+0.1i, scales p-polarized elements by 1/√2 and multiplies all intensity above E_D by 1/2. Each is chosen to match the data. Fig. S3d-f then reproduces the broad p/s difference, not the measured depletion in Fig. S3c. Fig. S3 contains intensity only; the dichroism comparison is Fig. 1d against Fig. 2d, where the measured signal above E_D extends to higher energy than the calculated one.

**Literature.** The first-principles matrix elements are cited to an unpublished work by some of the same group; not opened.

**Alternatives.** Agreement partly follows from the fitted factors.

**Standard practice.** State which features are fitted and show a dichroism comparison on a common scale (P-14).

**Strongest reading.** A calibrated model reproduces the main intensity and dichroism pattern qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 20; Fig. S3
- **Would settle it:** Measured and calculated CDAD cuts on one numerical scale, with the fitted factors varied.
- **Summary:** Qualitative agreement after three adjustments chosen to fit; Fig. S3 shows no dichroism.

### B-06: A 22 eV plasmon sets the probe-side dielectric constant

**Claim (verbatim).** "The most likely explanation is a bulk plasmon resonance, which has been observed in electron energyloss spectroscopy experiments 50 at ∼ 22 eV." (Methods, p. 20)

**Internal evidence.** The value ε = 0.02+0.1i is fixed to reproduce the p-polarized suppression; a free-electron estimate of the plasma energy is also given.

**Literature.** The cited work is a study of swelling in He-ion-irradiated 4H-SiC. Its record was found; its full text is on a host this run could not reach [C-014].

**Alternatives.** The suppression could be a property of the final states or the surface, not of the bulk SiC dielectric response.

**Standard practice.** Use tabulated optical constants of SiC at 21.6 eV (P-14).

**Strongest reading.** The paper offers a plausible but untested explanation for a fitted parameter.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-014
- **Would settle it:** The plasmon energy from the cited EELS paper, or tabulated SiC optical constants at 21.6 eV.
- **Summary:** The cited EELS paper could not be read.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
