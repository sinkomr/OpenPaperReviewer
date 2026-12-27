# Group C: Gate dependence and fixed wave-vector analysis

### C-01: linear shift of the effective CNP

**Check.** Fig. 2b shows a straight minimum line; its slope, about 0.28 V/V, agrees with the quoted 29 %. No uncertainty is given (P-2). The same group reports 16 % for this device type at an electron-doped working point, from Isw [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The linear shift is plain in the map.

### C-02: global kF shift modulates the FP resonances

**Claim (verbatim).** "A global shift of the Fermi wave vector modulates the FP resonances of the cavity" (abstract)

**Internal evidence.** Fig. 2c shows Fabry-Pérot stripes that move with both VBG and Vtip, and Fig. 2d, plotted against kF,eff, keeps a family of near-vertical stripes: these follow the average density shift.

**Literature.** Gate-tuned FP fringes of this kind are established [C-007].

**Alternatives.** A change of cavity length alone would not follow the CNP slope.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b-d
- **Summary:** Resonances move with the tip-induced average density.

### C-03: crossings along lines of constant effective chemical potential

**Check.** In Fig. 2d a second, tilted family of stripes crosses the near-vertical ones, and maxima turn into minima with Vtip. This is visible in the background-subtracted data; the raw map (Fig. S3a) is too coarse to check it (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two stripe families are visible in Fig. 2d.

### C-04: cavity length 460 ± 25 nm, essentially unchanged with Vtip

**Claim (verbatim).** "obtain Lc = 460 ± 25 nm. This value shows little to no variation as Vtip is changed over a wide range of 20 V" (p.6)

**Internal evidence.** Read at 600 dpi, the three spectra shown in Fig. 2f peak near 450 nm (+10 V), 500 nm (0 V) and 540 nm (-10 V), each ± 20 nm (mean about 497 nm). Two of the three lie outside 460 ± 25 nm and the trend is monotonic. No plot of Lc against Vtip and no origin of the ± 25 nm is given. Peaks are about 200 nm wide. Against this, the near-vertical stripes of Fig. 2d between about -110 and -90 µm⁻¹ move by no more than about 5 µm⁻¹ over 20 V (read from the figure), so a uniform change of Lc larger than about 25 nm is not indicated: the spread of the FFT peaks is probably a resolution effect.

**Literature.** Not needed.

**Alternatives.** Resolution scatter could produce this; it could also be a real change.

**Standard practice.** Lc(Vtip) for all rows with the fit uncertainty (P-2, P-11).

**Strongest reading.** Lc is near 0.5 µm and, from the stripes of Fig. 2d, changes by no more than a few per cent; the quoted value and uncertainty do not match the spectra shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Lc(Vtip) for every row, with uncertainties and the FFT settings.
- **Summary:** The shown spectra peak at 450-540 nm, not 460 ± 25; little variation is supported by the stripes.

### C-05: cavity-length change ruled out

**Claim (verbatim).** "This observation rules out the renormalization of Lc as an explanation for the tip-induced modulation of the conductance at fixed kF,eff ." (p.6)

**Internal evidence.** Calculation. The fringes repeat every π/Lc in kF. A change δLc shifts the phase by kF δLc, so turning a maximum into a minimum needs δLc = π/(2 kF) ≈ 14 nm at kF = 115 µm⁻¹, and a full period 27 nm. The window spans ∆kF ≈ 56 µm⁻¹, so the Fourier resolution in Lc is about π/∆kF ≈ 56 nm: the FFT test that the sentence relies on cannot see such changes. Fig. 2d does better. The tilted stripes move by roughly 15-20 µm⁻¹ over several volts; a single cavity length producing that would have to change by some 70-80 nm and would tilt the near-vertical stripes by a similar amount, which is not seen (they stay within about 5 µm⁻¹).

**Literature.** Not needed.

**Alternatives.** A change of Lc of up to about 25 nm, or one that depends on density or on position along the junction, remains possible.

**Standard practice.** A phase-sensitive fit of each row (P-11).

**Strongest reading.** A single, uniform change of cavity length is not the explanation of the tilted stripes. This follows from Fig. 2d, not from the Fourier spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d-f
- **Would settle it:** a row-by-row fit of amplitude, Lc and phase against Vtip.
- **Summary:** The FFT test is too coarse; the stripes of Fig. 2d still argue against a uniform length change.

### C-06: only remaining interpretation is tip action on ballistic interference

**Claim (verbatim).** "The only remaining interpretation is an action of the tip on the coherent FP interference of ballistic trajectories within the cavity." (p.6)

**Internal evidence.** It follows that the tip affects the interference. The elimination is of one hypothesis only, and that one is not closed (C-05).

**Literature.** Not needed.

**Alternatives.** Contact-region doping changed by the tip, which the same group's earlier model includes [C-004], or a second interference region. A position-dependent gating along the 3 µm width is itself a tip action on the interference and falls within the claim.

**Standard practice.** Test each (P-4).

**Strongest reading.** The fringes at fixed kF,eff are a tip-induced change of the interference condition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; C-004
- **Would settle it:** a comparison of the listed mechanisms with Fig. 2d.
- **Summary:** Tip action is shown; exclusivity of the interpretation is not.

### C-07: local perturbation gives oscillations at fixed kF

**Claim (verbatim).** "a local perturbation produces additional oscillations that persist at fixed Fermi wave vector as the tip bias is varied." (abstract)

**Internal evidence.** Vertical cuts of Fig. 2d oscillate with Vtip, and Fig. 2c shows crossings that a single global gate cannot produce (p.6, with refs. [21], [22]). A uniform change of cavity length does not account for them (C-05). An error in the single lever arm used for kF,eff would tilt all stripes alike, whereas near-vertical and tilted families coexist.

**Literature.** Not needed.

**Alternatives.** Non-uniform gating by the tip, including of the contact regions, is itself a local perturbation, so it does not compete with the claim as written. Which local mechanism it is belongs to D-05.

**Standard practice.** Show how the pattern changes with the assumed lever arm (P-5).

**Strongest reading.** As written: the sentence asserts a local origin, not the lensing model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b-d
- **Would settle it:** a two-dimensional prediction of Fig. 2d from an independently fixed tip potential (for the mechanism, D-05).
- **Summary:** Crossing stripes at fixed kF,eff require a spatially non-uniform action of the tip.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
