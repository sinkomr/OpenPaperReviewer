# Scrutiny, group E: Coherent phonons

### E-01: Oscillation observed

**Claim (verbatim).** "We measure phonon oscillations in our transient XUV absorption spectra at the Re O2 edge (Fig. 2a)." (p.10; Abstract)

**Internal evidence.** Digitizing Fig. 4a (27 points, 0.07-1.89 ps), a least-squares sine plus offset is best at 1.84 THz, amplitude 1.0e-4, R^2 = 0.56; the pre-pump points scatter by about 0.65e-4 (6 points). Phonon origin is inferred; no other spectral window or repeat is shown.

**Literature.** Coherent phonons of this crystal have been reported by optical reflectance [C-009].

**Alternatives.** Source or delay-stage fluctuations; fluctuations of this size appear before time zero.

**Standard practice.** Show repeats and a significance level (P-27). Checklist: P-6, P-19, P-20, P-27.

**Strongest reading.** A quasi-periodic modulation of the 45.9-46.3 eV intensity is visible in one data set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Independent scans, and the same analysis on a signal-free window.
- **Summary:** One trace shows a modulation near 1.8 THz with about 3.5 cycles and no noise or repeat test.

### E-02: 270 fs period

**Claim (verbatim).** "The kinetic profile and a fit curve display a time-dependent modulation of intensity with a periodicity of 270 fs (3.6 THz) (Fig. 4a)." (p.10, Fig. 4 caption)

**Internal evidence.** Crests of the dashed fit: 0.05, 0.60, 1.18, 1.72 ps (±0.03), spacing 0.56 ps. Data troughs: 0.35, ~0.9, 1.54 ps. Fit of digitized data: 1.84 THz (R^2 0.56) against R^2 0.04 at 3.6 THz. A DFT of the digitized points peaks at 1.6-2.0 THz (bin 0.53 THz). Fig. 4b stars 3.6 THz, which the plotted trace does not contain at that strength.

**Literature.** None needed.

**Alternatives.** Trough-to-crest time (about 0.27 ps) may have been taken as the period; Fig. 4b may come from different data. Neither can be decided from the paper.

**Standard practice.** Fit parameters with uncertainties and a matching FFT (P-3). Checklist: P-16, P-17, P-27.

**Strongest reading.** The period in Fig. 4a is about 0.55 ps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Release the trace and the FFT input and procedure.
- **Summary:** The plotted data and the plotted fit curve both repeat every ~0.55 ps (1.8 THz), twice the stated period.

### E-03: Cluster-twist assignment

**Claim (verbatim).** "The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic clusters in an Re6Se8Cl2 layer, primarily driven by the displacement of the corner Se atoms" (p.10; conclusion p.11)

**Internal evidence.** The assignment uses only the frequency. No phonon calculation or polarization test is given. The period it names (270 fs) is not in Fig. 4a (E-02). p.10 puts the 2D modes at 1.69-5.25 THz (unchecked, E-06), a range that includes 1.8 THz.

**Literature.** Shih and Berkelbach's DFT finds that the three lowest optical phonons are all cluster-twisting modes; their Fig. 2 places these at about 1.6-2.5 THz at Γ (read from the plot) [C-004]. None is at 3.6 THz, and 1.8 THz is compatible. Li et al. quote a strongly coupled twisting mode at 10.8 meV (2.6 THz) [C-001]. The paper's ref. 18 was reached only by abstract [C-009].

**Alternatives.** An acoustic mode (calculated below about 1.8 THz [C-004]), or noise. The 0.53 THz resolution width cannot separate neighbouring modes.

**Standard practice.** Match to a measured or computed mode at the measured frequency (P-7). Checklist: P-7, P-16.

**Strongest reading.** Narrower statement established: the plotted oscillation, at about 1.8 THz (not 3.6 THz), is compatible in frequency with a calculated cluster-twisting mode. This makes twisting a candidate, not an identification; the corner-Se displacement is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p.10; C-004; C-001
- **Would settle it:** A longer delay scan resolving the frequency, compared with the excited-state phonon spectrum.
- **Summary:** The stated 3.6 THz match is not in the data; 1.8 THz is compatible with calculated twisting modes, but frequency alone does not identify the mode.

### E-04: Cosine phase implies DECP

**Claim (verbatim).** "The oscillation has a cosine character at t0 that suggests the mechanism of this oscillation is due to displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS)." (p.10)

**Internal evidence.** With 70 fs steps and ~1.8 THz, a 70 fs time-zero error is 45 degrees of phase. A fit of the digitized data gives a phase of about -65 degrees relative to cos(2πft), neither clean cosine nor sine.

**Literature.** DECP predicts a cos phase from pulse arrival and A1 symmetry only [C-007]. Stevens et al. describe displacive excitation as a limit of the Raman description [C-008].

**Alternatives.** ISRS with resonance gives intermediate phases.

**Standard practice.** Independent time-zero and fitted phase (P-28). Checklist: P-5, P-28.

**Strongest reading.** The data do not exclude a displacive mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-007; C-008
- **Would settle it:** Cross-correlation time zero and fitted phase with error.
- **Summary:** Time zero and time resolution are not determined, and no phase with uncertainty is given.

### E-05: Hole-mediated displacive excitation

**Claim (verbatim).** "We observe phonon oscillations driven by hole-mediated displacive excitations." (Abstract; p.10)

**Internal evidence.** p.10 states the oscillation "is only present in the positive absorption signal" but shows one trace only. Fig. 2d (44-45 eV, also positive) shows no comparable analysis. Presence in a hole-assigned window shows where the lattice motion is read out, not what launches it.

**Literature.** Adelman et al. report phonons coupled to hot holes and electrons in Te [C-012]; that is another material.

**Alternatives.** Lattice motion launched by total photoexcitation, electrons, or heating modulates whichever window is most sensitive.

**Standard practice.** Traces from all windows and a control (P-6). Checklist: P-6, P-7, P-13.

**Strongest reading.** The modulation is reported in one positive-signal window.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.10; Fig. 4a
- **Would settle it:** Oscillation amplitude in all windows with noise floor, and pump-photon-energy or polarization dependence.
- **Summary:** No data from other spectral windows or any other test supports that holes drive the motion.

### E-06: Mode range from literature

**Claim (verbatim).** "These two-dimensional phonon modes, fall within the frequency range of 1.69–5.25 THz and can be linked to the electronic modulation of free charge carriers." (p.10)

**Internal evidence.** No number in the paper derives this range.

**Literature.** Lee et al. identify 2D twisting modes [C-009]; full text not reached.

**Alternatives.** None.

**Standard practice.** Quote a location in the source. Checklist: P-16.

**Strongest reading.** Low-frequency 2D twisting modes exist in this crystal.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Check the frequency table of ref. 18.
- **Summary:** Only the abstract of the source was reached and it gives no frequencies.

### E-07: Energy transfer between clusters

**Claim (verbatim).** "displacively excites coherent cluster twisting phonons, which facilitate energy transfer towards adjacent interclusters within 2D metal layers." (p.11)

**Internal evidence.** Appears first in the discussion, with no figure.

**Literature.** None.

**Alternatives.** Phonon excitation need not transport energy between clusters within 2 ps.

**Standard practice.** A transport measurement. Checklist: P-13.

**Strongest reading.** Lattice modes are coupled to photoexcitation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.11
- **Would settle it:** Spatially or mode-resolved energy flow data.
- **Summary:** No measurement or calculation of energy transfer between clusters is presented.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
