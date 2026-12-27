# Group C: magnons and lineshape

### C-01: magnon plume

**Check.** Fig. 3d shows dispersive intensity between about 1 and 2.5 A^-1. A single-magnon feature near 33 meV is reported by RIXS (C-008) and linear spin-wave exchange constants by powder neutron scattering (C-007).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the figure and independent reports.

### C-02: one-magnon DOS

**Check.** Fig. 3e shows peaks at about 12 and 31 meV and an end near 45 meV (±2). How phonons were separated from the powder signal is in the supplement. The 31 meV peak agrees with C-008.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read correctly from Fig. 3e.

### C-03: excellent agreement of the convolution

**Claim (verbatim).** "we have calculated this convolution and find excellent agreement with the measured spectra (orange dashed curve in Fig. 3c)." (p.10)

**Internal evidence.** The dashed curve follows the PL from about -70 meV upward. Below that it fails: the second PL maximum at about -120 meV (height about 0.9) is absent from the model (about 0.45 and falling), and at -150 meV the data are about 0.5 and the model about 0.15 (±0.03). The integrated misfit is a large fraction of the band (about 30% of the area under the data, from traced pixels). Fabry-Perot fringes modulate the data on a finer scale (tens of meV) and do not explain a missing broad wing. The curve is not compared with Delta-alpha or the mirrored data.

**Literature.** No outside source was verified for the procedure. In this review's judgement, unchecked against a source, sideband lineshapes carry momentum-dependent matrix elements that a bare DOS convolution omits.

**Alternatives.** Four or more magnons, or phonon replicas, could fill the wing; none was computed.

**Standard practice.** State the fitted parameters and residual (P-5).

**Strongest reading.** The paper says features beyond its calculation may come from higher-order magnons (p.10), yet still calls the agreement excellent. The model reproduces the upper-energy side of the PL after choosing the reference energy, a 57 meV bandwidth and unstated weights.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, p.10
- **Would settle it:** the residual with all parameters and their origin listed.
- **Summary:** The model misses the low-energy half of the PL band.

### C-04: shifts and shapes match magnon scale and DOS

**Claim (verbatim).** "whose energy shifts and spectral shapes match the magnon energy scale and density of states measured independently by inelastic neutron scattering." (Abstract)

**Internal evidence.** Shift about 100 meV against a 31 meV magnon peak and a three-magnon DOS peaked near 71 meV: three-magnon energies are of the right order. The three-magnon DOS is calculated, not measured. The shift itself is referred to the constructed 1.56 eV (B-05); the emission centre measured from the bright exciton is 280 meV. Shape: C-03.

**Literature.** Multi-magnon sidebands exist in Mn2+ antiferromagnets (C-001).

**Alternatives.** Any 50 to 150 meV Stokes shift of a broad band can be fitted by choosing the zero of energy.

**Standard practice.** Fix the zero independently (P-12).

**Strongest reading.** The band's width and offset are compatible in order of magnitude with multi-magnon processes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,e; C-001
- **Would settle it:** a model with an independently measured exciton energy and predicted one- to n-magnon weights.
- **Summary:** Energy scale is compatible; the shape match is partial and the zero of energy is chosen.

### C-05: three-magnon range

**Check.** Three magnons of up to 45 meV give at most 135 meV, consistent with the curve ending near 130 meV. The spin Hamiltonian parameters are not in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the one-magnon bandwidth.

### C-06: extra features are higher-order magnons

**Claim (verbatim).** "The additional features at energies beyond our calculation likely reflect higher-order magnon processes not included here." (p.10)

**Internal evidence.** Nothing is calculated or measured for it.

**Literature.** High-order sidebands are reported elsewhere (C-001), with regular spacing that is not demonstrated here; the fine structure in the PL is attributed by the paper to interference.

**Alternatives.** Phonon replicas, a second emitter.

**Standard practice.** Compute the next order (P-4).

**Strongest reading.** A possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** a five-magnon calculation or the progression itself.
- **Summary:** Asserted without evidence.

### C-07: beyond phonon energies

**Check.** The phonon data are only in the supplement. A single phonon near 100 meV would be unusually high for this kind of compound, but that is recollection, and multiphonon processes are a separate question.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9
- **Would settle it:** the phonon DOS figures.
- **Summary:** Evidence not supplied.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
