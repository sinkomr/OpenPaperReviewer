# Phase 3: Group B, Wave observations

### B-01: Debye-Waller dip

**Claim (verbatim).** "a transient global suppression and recovery of the image intensity is visible in Fig. 3c, stemming from laser-induced heating and the resulting Debye-Waller suppression of the surface reflection" (p. 4, Fig. 3c)

**Internal evidence.** Fig. 3c shows a drop of about 7 % with slow recovery.

**Literature.** Debye-Waller suppression is standard; refs. [37], [38] not opened (C-007, C-008). Data set 156D02 used 16.2 mJ/cm², about 12 mJ/cm² absorbed with R = 0.23, far above the 2.8 mJ/cm² absorbed threshold for the NC to I transition reported at 240 K with another wavelength [C-001].

**Alternatives.** A change of CDW phase also changes the specular reflectivity at a few eV; nothing in the paper separates it from Debye-Waller.

**Standard practice.** A fluence series or LEED during pumping would separate them (P-3, P-11).

**Strongest reading.** The intensity drops after pumping and recovers; heating is involved; the split between Debye-Waller and CDW change is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Suppl. Table 1; C-001
- **Would settle it:** Micro-LEED at the same fluences.
- **Summary:** CDW phase change is a second, untested contributor to the intensity dip.

### B-02: edge-launched fronts

**Check.** Fronts at two clearly different slopes are visible in Fig. 4a (data and inset).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Two speeds visible in the space-time map.

### B-03: wavelengths of 100 nm and below

**Claim (verbatim).** "These images resolve acoustic wavefronts with wavelengths of 100 nm and below, substantially below the diffraction limit of visible-light microscopy" (p. 4)

**Internal evidence.** The dominant modes in Fig. 4e have q of about 4-8 µm⁻¹ (125-250 nm). Weak weight reaches about 10-12 µm⁻¹ (80-100 nm). The 'smaller ripples' of Fig. 3d are not analysed.

**Literature.** None.

**Alternatives.** Fine ripples in single frames may be shot noise or static texture shifted by drift.

**Standard practice.** A spectrum showing a branch above 10 µm⁻¹ over noise would be needed.

**Strongest reading.** Wavefronts down to roughly 100 nm are resolved; 'below' is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, Fig. 3d
- **Would settle it:** A dispersion map showing a branch beyond 10 µm⁻¹ with a noise level.
- **Summary:** Spectral weight below 100 nm wavelength is weak and unanalysed.

### B-04: fast and slow modes

**Claim (verbatim).** "comprises repeatedly launched fast wavefronts (f = 18 GHz, v = 4.7 km s−1) together with a slower mode of higher amplitude at a frequency f ≈ 8 GHz" (p. 4, Fig. 4a,e)

**Internal evidence.** Fig. 4e shows branches near these values. 4.7 km/s is consistent with the in-plane plate speed √[(C11 − C13²/C33)/ρ] = 5.05 km/s. My guided-mode calculation for 70 nm TaS2 bonded to Si gives 18.3 GHz for the second mode at q = 4 µm⁻¹, matching 18 GHz.

**Literature.** Stiffness values match the source [C-002].

**Alternatives.** None needed for the raw values.

**Standard practice.** No uncertainties or fit procedure are stated (P-2).

**Strongest reading.** Fast and slow components near the quoted values are present.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,e; C-002
- **Summary:** Values agree with the plotted spectra and an independent mode calculation; no error bars.

### B-05: slow mode strongly dispersive

**Claim (verbatim).** "The latter wave is strongly dispersive, as shown by phase fronts that propagate notably faster than the envelope (phase velocity vph = 1.4 km s−1 compared with a group velocity vgr = 1.2 km s−1)" (p. 4)

**Internal evidence.** The two speeds differ by about 15 % with no uncertainty. My frame-based slant-stack gives 1.3 km/s with a range of 1.15-1.45, which spans both. In my bonded-plate calculation (C14 neglected) at q = 5.7 µm⁻¹ (= 8 GHz / 1.4 km/s) the lowest mode is at about 9.5 GHz, with vph ≈ 1.7 and vgr ≈ 0.9 km/s: the sign vph > vgr agrees, the values only roughly.

**Literature.** None.

**Alternatives.** Two overlapping wave packets or a source of finite duration could mimic different phase and envelope speeds.

**Standard practice.** A ridge fit of f(q) with errors would establish dispersion (P-2).

**Strongest reading.** The slow wave is probably dispersive with vph > vgr, as the bonded geometry predicts; 'strongly' and the two values are not established to this precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,e
- **Would settle it:** Fitted dispersion ridge with uncertainties.
- **Summary:** A 15 % velocity difference without uncertainties.

### B-06: picometre-amplitude waves

**Claim (verbatim).** "we image the thermoelastic generation and propagation of picometre-amplitude acoustic waves" (Abstract)

**Internal evidence.** No measured amplitude of any moving wave is given, in pm or otherwise, and no height noise floor. The only measured pm value is the static 35 pm ripple (A-05). The paper's own simulation (Fig. 4c, displacements ×100, 100 nm scale bar) shows surface features of roughly 100-300 pm (read by eye, about ±50 %). Independent estimate with the paper's parameters: static uniaxial expansion α(1−R)F/(ρCp) × (1−e^(−d/ξ)) = 11×10⁻⁶ K⁻¹ × 0.77 × 89 J/m² / 2.15×10⁶ J m⁻³K⁻¹ × 0.75 ≈ 2.6×10⁻¹⁰ m for free expansion; with the film held laterally (α3 + 2 C13 α1/C33 = 17.8×10⁻⁶ K⁻¹) it is about 4.3×10⁻¹⁰ m.

**Literature.** None cited for an amplitude.

**Alternatives.** A 20 % contrast modulation could come from smaller heights if reflectivity changes contributed; nothing quantifies that.

**Standard practice.** A sensitivity claim needs a measured amplitude with its noise (P-2, P-6).

**Reply considered.** Hundreds of pm can loosely be called picometre-scale, and the weak fast fronts may be well below 100 pm. The paper gives neither a measured height for any moving wave nor a noise floor (pp. 4-5; Ext. Data Fig. 1), so neither can be checked.

**Strongest reading.** Waves with model-implied amplitudes of order 100 pm (sub-nanometre) are imaged. Picometre-level sensitivity to motion is not shown; the static data show tens of pm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Suppl. Tables 1-2, p. S4
- **Would settle it:** Report the height amplitude of each mode from the forward model or focal-series retrieval, and the noise-equivalent height.
- **Summary:** The imaged waves are about 100 pm by the paper's own model; no pm sensitivity shown.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-06
- Registry changes made in this phase: none
