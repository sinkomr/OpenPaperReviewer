# Group A: Sample, spectroscopy and imported physics

### A-01: Gap, Fermi energy and CdGM spacing

**Check.** Wang et al. give E_F = 4.4 meV and Δ_sc = 1.8 meV [C-001]. Recomputed: Δ²/E_F = 1.8²/4.4 = 0.74 meV (half-odd levels start at 0.37 meV), consistent with "hundreds of μeV".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Values match an opened source and the arithmetic reproduces.

### A-02: Trivial zero states at excess Fe

**Check.** Wang et al. 2021 find zero-energy states on some deposited Fe adatoms with no spin signature and read them as not Majorana [C-005]. Yin et al., the other reference, report a robust zero-energy state at interstitial Fe and say they find no natural explanation; they do not call it trivial [C-004]. The robustness is from [C-004], the trivial reading from [C-005], on adatoms rather than excess lattice Fe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Cite the two results separately, saying what each concluded.
- **Summary:** One cited source supports robustness but not a trivial origin; the other supports a trivial reading for deposited adatoms.

### A-03: Impurities shifting CdGM levels in a TSC

**Claim (verbatim).** "impurity in TSC can shift CdGM levels arbitrarily close to zero energy, leading to apparent ZBPs that mimic MZM signature[17]." (p. 3)

**Internal evidence.** Asserted with one citation.

**Literature.** de Mendonça et al. is a model calculation of a non-topological s-wave superconductor: electrostatic inhomogeneity pushes trivial CdGM states arbitrarily close to zero "in non-topological systems where no MZM is present" [C-007].

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** The system studied should be stated (P-5).

**Strongest reading.** Model calculations show the mechanism in a trivial s-wave superconductor; its operation in trivial regions of a TSC is a plausible extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Say that the cited result is for a trivial s-wave model, or cite a calculation with a topological surface state.
- **Summary:** The cited model is a non-topological s-wave system, not a topological superconductor.

### A-04: Earlier studies used line or point spectroscopy

**Check.** Machida et al. did spectroscopic-imaging STM and then fitted spectra taken at vortex centres [C-002], so "point" describes the spectra but not the imaging. Reference [18] (Chiu et al.) is a tight-binding simulation compared with experiment, not an STM study [C-008].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-002; C-008
- **Would settle it:** Cite only experimental studies and mention spectroscopic imaging.
- **Summary:** One cited work is a simulation, and the imaging done in another is not mentioned.

### A-05: Energy resolution

**Claim (verbatim).** "We achieved high energy resolution (Supplementary Information 1) to distinguish the expected CdGM levels and ZBPs[9] at a base temperature of 40 mK." (p. 4)

**Internal evidence.** No resolution figure is in the main text. Thermal broadening 3.5 k_B T at 40 mK is 3.5 × 86.2 μeV/K × 0.040 K = 12 μeV, a floor that assumes electron temperature equals the 40 mK base temperature. The fitted central component in Fig. 3b has a full width near 400 μeV (±50), comparable to the 370 μeV first half-odd level.

**Literature.** Machida et al. quote about 20 μeV at 85 mK and show what that takes [C-002]; Wang et al. reported 0.23 meV resolution on this material [C-001].

**Alternatives.** Broad fitted peaks can be intrinsic lifetime width, unresolved levels, or lock-in modulation and electron temperature; the main text does not separate them.

**Standard practice.** Resolution is normally measured and quoted in the main text with the modulation amplitude (P-8). Supplementary Information 1 was not available.

**Strongest reading.** The instrument base temperature is 40 mK; the achieved resolution cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3b
- **Would settle it:** The measured resolution, modulation amplitude and electron temperature.
- **Summary:** The resolution figure is only in supplementary material that could not be opened.

### A-06: Clean surface

**Claim (verbatim).** "Figure 1a displays a large scale STM topography with its fast Fourier transform, confirming the absence of excess Fe adatoms and domain boundaries." (p. 4)

**Internal evidence.** Fig. 1a shows a uniform topograph with no obvious adatoms or line defects. It is 64 × 64 nm2 by the caption; the spectroscopy field is 80 × 80 nm2 (Fig. 3a), so Fig. 1a is not shown to be that field. Its "15 nm" bar implies a width near 56 nm.

**Literature.** Not applicable.

**Alternatives.** An adatom or boundary in the spectroscopy field but outside the topograph would not appear.

**Standard practice.** Show the topograph acquired with the grid (P-6).

**Strongest reading.** The topographed area shows no excess Fe adatoms or domain boundaries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 3a
- **Would settle it:** The topograph of the 80 nm grid field.
- **Summary:** The topograph shown is smaller than the spectroscopy field and is not shown to be it.

### A-07: Size of the atomic-resolution image

**Claim (verbatim).** "High-resolution STM image (10 × 10 nm2, Vb = 20 mV, It = 200 pA) from the same sample." (Fig. 1b caption)

**Internal evidence.** The panel bar reads "5 nm" and is 56.5 px of a 293 px image, implying a width of 26 nm. The atomic period from a 2D Fourier transform is 11.35 px; with a ≈ 0.38 nm the width is 9.8 nm. The caption, which is the claim judged, is right; the bar is wrong by about a factor of 2.6 and is reported as a presentation error.

**Literature.** The lattice constant used is this review's value, consistent with the Bragg circles of the Fig. 1a inset (2.6 nm^-1).

**Alternatives.** A 26 nm image would need a lattice period near 1.0 nm, which is not the chalcogen lattice.

**Standard practice.** Scale bars must agree with the caption (P-6).

**Strongest reading.** The image is about 10 nm wide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The stated size fits the atomic lattice; the panel's 5 nm scale bar is wrong.

### A-08: ZBP at the core of vortex 1

**Check.** Fig. 1c shows a peak at 0 mV in several spectra near the middle of the line. It is one line cut; splitting below the visible line width cannot be excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** The stacked spectra show the zero-bias peak.

### A-09: Near-zero features in vortex 2

**Check.** Fig. 1d shows peaks between about −0.3 and 0 mV and weaker structure at positive bias near the core. The wording "near-zero-energy features" matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** The stacked spectra show near-zero structure.

### A-10: Subsurface defects giving near-zero states at zero field

**Claim (verbatim).** "Variations in subgap conductance can arise from subsurface defects[13, 15], which produce near-zero-energy states even without magnetic field." (p. 5)

**Internal evidence.** Asserted with citations.

**Literature.** Mesaros et al. attribute in-gap filling along one-dimensional defects to debris below the surface [C-006]; that is a nearly constant in-gap density of states rather than a discrete near-zero state. Wang et al. 2021 study Fe atoms deposited on the surface, not subsurface defects [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Each citation should match the defect type named (P-5).

**Strongest reading.** Buried debris can fill the gap at zero field in Fe(Se,Te).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-005
- **Would settle it:** A citation reporting discrete near-zero states from subsurface defects.
- **Summary:** One source supports gap filling by buried debris; the other concerns surface adatoms.

## Group A summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
