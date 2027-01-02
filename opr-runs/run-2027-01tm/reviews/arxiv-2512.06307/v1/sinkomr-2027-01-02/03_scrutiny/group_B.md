# Phase 3: Group B, Structure and thermal behaviour

### B-01: As-deposited films are amorphous

**Check.** The TEM and HAADF images show no lattice fringes, their FFTs show diffuse rings, and GIXRD has no peaks. XRD alone says little for a few-nanometre film, but the microscopy agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** TEM, HAADF, FFT and GIXRD agree that the as-deposited films show no crystalline order.

### B-02: Inset described as selected-area electron diffraction

**Claim (verbatim).** "further confirmed by the corresponding selected-area electron diffraction (SAED) pattern displaying diffuse rings" (p. 4, Fig. 1B inset)

**Internal evidence.** The inset is framed like the small dashed box drawn on the TaP layer and looks like its Fourier transform. A selected-area aperture normally covers far more than a ~3 nm layer.

**Literature.** It may be a nano-beam diffraction pattern; the methods describe none.

**Alternatives.** P-10.

**Standard practice.** The inset shows diffuse rings from the marked region.

**Strongest reading.** State whether it is an FFT or a diffraction pattern.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 1B
- **Would settle it:** State whether it is an FFT or a diffraction pattern.
- **Summary:** The inset appears to be an FFT of the boxed region, not SAED.

### B-03: XRD: (110) peak at 600 °C

**Claim (verbatim).** "X-ray diffraction (XRD) patterns of 2.3 nm TaP films show no discernible diffraction peaks up to 500 °C, indicating an amorphous structure, while a weak (110) reflection appears at 600 °C" (p. 6, Fig. 3A)

**Internal evidence.** No peaks are visible up to 500 °C. At 600 °C I see no peak near 2θ ≈ 38°, where (110) of TaP with a = 3.32 Å falls for Cu Kα (d = 2.35 Å; θ = arcsin(1.541/4.69) = 19.2°). Broad humps near 55° and 80° appear at 400 and 600 °C. No peak is marked.

**Literature.** The humps could be noise, substrate or short-range order.

**Alternatives.** P-10: a claimed reflection should be marked, with a fit or a smoothed trace.

**Standard practice.** No sharp reflections appear at any anneal temperature.

**Strongest reading.** The 600 °C trace replotted around 38° with longer counting and the peak marked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A
- **Would settle it:** The 600 °C trace replotted around 38° with longer counting and the peak marked.
- **Summary:** No reflection can be seen near 38° in the 600 °C trace, where (110) would fall, and none is marked.

### B-04: Nanocrystallization at 600 °C

**Check.** The annealed image shows lattice fringes in the boxed region, absent as deposited. The printed FFT of that region shows no clear discrete spots at this resolution, and the stated inverse FFTs and 3.35 Å spacing are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Local lattice fringes appear after the 600 °C anneal; the stated inverse FFTs and spacing are not shown.

### B-05: No interfacial reaction

**Claim (verbatim).** "reveal no interfacial reaction or interdiffusion at the TaP/SiO2 boundary" (p. 6, Fig. 3B)

**Internal evidence.** The HAADF images show no new layer at the boundary. No EDS line scan of the annealed film is shown, and Fig. 1D (as-deposited) has broad Ta, O and Si tails.

**Literature.** Mixing over 1 nm would not be obvious in Z-contrast at this resolution.

**Alternatives.** Interdiffusion is normally tested with compositional line profiles.

**Standard practice.** No visible reaction layer forms after 600 °C.

**Strongest reading.** EDS or EELS line profiles before and after annealing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3B, 1D
- **Would settle it:** EDS or EELS line profiles before and after annealing.
- **Summary:** Images show no new layer; composition profiles are missing.

### B-06: Thermal stability to 600 °C

**Claim (verbatim).** "These results confirm the simultaneous structural and electrical stability of ALD TaP under back-end-of-the-line compatible thermal budgets." (p. 7; abstract ("thermal stability up to 600 °C"))

**Internal evidence.** Fig. 3C shows resistivity falling from about 690 to 240 µΩ·cm after 10 min at 300 °C, a factor of 2.9, then staying near 230–240 µΩ·cm to 600 °C. Fig. 3B shows partial crystallization at 600 °C. Anneal ambient and replicates are not given.

**Literature.** The drop may be densification, loss of hydrogen or ligand residue, crystallization, or a change in the Si substrate that enters the subtraction (C-01).

**Alternatives.** No separate-substrate anneal control is reported.

**Standard practice.** After a first anneal at 300 °C, the inferred resistivity does not change further in 10 min steps to 600 °C.

**Strongest reading.** Annealed bare-Si controls, and longer anneals with stated ambient.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, 3C
- **Would settle it:** Annealed bare-Si controls, and longer anneals with stated ambient.
- **Summary:** Resistivity changes about threefold on the first 300 °C anneal and the film partly crystallizes at 600 °C; only the 300–600 °C plateau is stable.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
