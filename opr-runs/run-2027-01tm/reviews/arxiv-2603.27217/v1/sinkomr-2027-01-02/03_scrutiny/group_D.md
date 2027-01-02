# Phase 3: Group D, Zero-energy peak: observations

### D-01: zero-bias peak on all type IV

**Claim (verbatim).** "All of them consistently exhibit a sharp ZECP, confirming that this is a robust characteristic of defect IV." (Results C, p. 6; Abstract; Fig. 4(a),(b))

**Internal evidence.** Fig. 4(b) shows a zero-bias peak in all 11 spectra; the map of Fig. 4(a) shows the same dumbbell at many sites. How the 11 were chosen is not stated.

**Literature.** [1] reports a similar universal zero-bias state at interstitial Fe [C-001].

**Alternatives.** Set-point artefacts would not be site-specific.

**Standard practice.** Adequate.

**Strongest reading.** Type IV defects show a near-zero-bias peak.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a),(b)
- **Summary:** Eleven of eleven labelled defects show the peak, and the zero-bias map shows many more bright sites.

### D-02: 0.22 meV width

**Claim (verbatim).** "its full width at half maximum (FWHM) can be narrowed down to 0.22 meV. Such robust ZECP reminds of MZMs observed at interstitial Fe atoms in (FeTe,Se) superconductors, but possesses an even narrower FWHM than previous reports of ~ 0.3-0.6 meV [1,2,4,11]" (Results C, p. 6; Fig. 4(c))

**Internal evidence.** Fig. 4(g) 0 T widths are about 0.29 to 0.48 meV (mean about 0.37), so the 0.22 meV spectrum is not among the 11. Calculation: a 0.1 mV lock-in modulation broadens to √3 × V_pk = 0.17 meV (if 0.1 mV is peak) or 0.24 meV (if rms); thermal FWHM 3.53 kB T is 0.024 meV at 80 mK but 0.30 meV at the fitted Teff = 1.00 K, which would exceed 0.22 meV.

**Literature.** [1] quotes about 0.3 meV after removing thermal broadening, at about 1.5 K [C-001]; [11] quotes 0.44 meV [C-026].

**Alternatives.** The width is set by resolution, not by the state.

**Standard practice.** Resolution budget (P-3).

**Strongest reading.** The peak is narrow, at the resolution of the measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c),(g); Fig. 8(a); C-001; C-026
- **Would settle it:** State modulation convention, thermal resolution and fit function, and quote the distribution.
- **Summary:** 0.22 meV is the narrowest case and is comparable to the instrumental broadening; cross-study widths are not like-for-like.

### D-03: deconvolved off-zero peak and side peaks

**Claim (verbatim).** "Firstly, the contour of the so-called ZECP is not symmetric relative to EF, and the energy with the strongest peak intensity deviates from zero energy (red arrow); Secondly, a pair of new side peaks emerges around EF (blue arrows)." (Results C, p. 6; Fig. 4(d),(e))

**Internal evidence.** Read from the 300 dpi figure (±0.06 meV sharp peaks, ±0.15 meV broad), rechecked in Phase 7. Raw Fig. 4(d): outer peaks at -4.9 and +4.9 meV, labelled ±(Δtip+Δ1); sharp peaks at ∓1.19 meV (heights about 3.0 and 0.9) labelled ∓Δtip; side peaks at ∓1.53 meV. Deconvolved Fig. 4(e): outer peaks still at -4.9 and +4.8 meV, although removing a 1.37 meV tip gap should bring them to about ±3.5 meV (Fig. 3: 5.85 → 4.77; Fig. 8: 2.64 → 1.30). Fig. 4(e) agrees with the metallic-tip peaks near ±5.2 meV (Fig. 4(c)), so the bias axis or label of Fig. 4(d) may be at fault; either way the two panels disagree. The deconvolved maxima (about -0.54, -0.07, +0.48 meV) do not follow from the raw peaks. The raw intensity asymmetry and second sharp pair do not depend on deconvolution.

**Literature.** In [40] a sub-gap state ε appears at ±(Δtip+ε) with thermal copies at ±(Δtip−ε), and an isolated Majorana state gives symmetric peaks at ±Δtip [C-004].

**Alternatives.** With a 1.19 meV tip gap in this run: a zero-energy state and one at 0.35 meV. With 1.37 meV: one state at ±0.18 meV, its thermal copy oddly the taller (Boltzmann factor 0.12 at 1.00 K). The paper does not distinguish these.

**Standard practice.** State the tip gap for this spectrum and overlay a forward model (P-2, P-4).

**Strongest reading.** Narrower statement established: the raw Pb-tip spectrum is strongly asymmetric in intensity and has two sharp features per side, so it is not one symmetric zero-energy resonance. The energy of the strongest state, its offset from zero and the deconvolved side peaks are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d),(e); Fig. 8(a); C-004
- **Would settle it:** Overlay the forward convolution of Fig. 4(e) with the stated tip DOS on Fig. 4(d), and report the tip gap measured for that tip.
- **Summary:** Raw data show an asymmetric, multi-peak low-energy structure; the deconvolved off-zero energy and side peaks are not established because Fig. 4(e) disagrees with Fig. 4(d).

### D-04: field suppression

**Claim (verbatim).** "most of the ZECPs are only slightly suppressed at 2 T, but at 5 T, their intensities are strongly suppressed and their FWHMs broaden significantly" (Results C, p. 6; Fig. 4(f)-(h))

**Internal evidence.** Fig. 4(h), same defects, 0 T → 2 T (arb. units, ±0.1): 3.5 → 1.7, 3.4 → 1.2, 2.1 → 1.65, 2.45 → 1.65, ratios 0.49, 0.35, 0.79, 0.67. At 5 T the mean is about 0.95 against about 2.5 at 0 T. Fig. 4(g): 5 T widths about 0.63, 0.67, 1.1, 1.58 meV.

**Literature.** Not applicable.

**Alternatives.** Set-point or normalisation changes with field would rescale arbitrary-unit heights; the normalisation is not stated.

**Standard practice.** Four defects; adequate for a trend.

**Strongest reading.** The peak weakens from 0 to 5 T and broadens.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(g),(h)
- **Would settle it:** Quote the per-defect ratios with their scatter.
- **Summary:** The 5 T statement holds; at 2 T the plotted intensities already fall by about a quarter to two thirds.

### D-05: field response excludes MZM

**Claim (verbatim).** "This behavior also contradicts MZMs that are inert to magnetic field." (Results C, p. 6)

**Internal evidence.** In Fig. 4(f) the peak stays centred at zero (within about 0.1 meV) up to 5 T. For g = 2, gµBB = 2 × 0.0579 × 5 = 0.58 meV, so YSR branches would move ±0.29 meV. Two Lorentzians 0.58 meV apart, even of the mean 0 T width (0.37 meV), merge to no less than 0.96 meV (computed), so the 5 T widths of 0.63 and 0.67 meV exclude that splitting for two defects; widths of 1.1 and 1.58 meV could hide it. The paper does not discuss this.

**Literature.** Interstitial-Fe and adatom peaks in Fe(Te,Se) are unchanged to 8 T [C-001] [C-008]. YSR peaks split or shift in a field [C-009]; [C-009] used Fe atoms on Cu(111) with Nb tips.

**Alternatives.** Vortex-lattice changes, field-induced gap filling and tip or set-point changes can all suppress and broaden a peak; the 5 T spectra also change at gap energies.

**Standard practice.** Controls for these (P-5).

**Strongest reading.** The peak is field-sensitive in height and width but not in energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); C-001; C-008; C-009
- **Would settle it:** Field series with fixed tip and set-point, vortex positions shown, and a temperature series.
- **Summary:** Suppression counts against a robust Majorana mode, but no splitting or shift is resolved, and for two defects the widths exclude a g = 2 splitting expected of a spin-1/2 YSR state.

### D-06: splitting with transmission

**Claim (verbatim).** "With increasing GN, the ZECP gradually splits into two energy-symmetric branches that move away from EF (Figs. 5(a) and 5(b))" (Results C, p. 6-7; Fig. 5)

**Internal evidence.** Fig. 5(b): the central peak stays within about 0.1 meV of zero and resolves into two maxima near ±0.14 meV only in the top few curves. Fig. 5(a): the central peak drifts from about 0 to about -0.2 meV and merges into a broad structure with maxima near -0.3, -0.8 and +0.9 meV; shoulders near ±0.65 meV are present from the lowest curve.

**Literature.** Tip-dependent shifting of YSR states through zero is established [C-006] [C-007]; [7] reports reversible YSR to zero-bias-peak changes under tip approach [C-008].

**Alternatives.** An MZM coupled to another low-energy level, or a tip-induced change of the defect, can also move or split the peak.

**Standard practice.** Two defects (P-8).

**Strongest reading.** Both peaks change with tip approach; one shows a small symmetric splitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)-(d)
- **Would settle it:** Fits of peak energies against GN for more defects, with the topographic height change.
- **Summary:** Defect (b) splits symmetrically only at the highest conductances; defect (a) drifts to negative energy and fades without a symmetric pair.

### D-07: resembles impurity states

**Claim (verbatim).** "Such tunneling transmissivity-dependent evolution resembles the characteristic behavior of impurity-induced in-gap bound states, whose energies are initially nearly degenerate and shift away from each other with increasing coupling [48,50,51]." (Results C, p. 7)

**Internal evidence.** See D-06.

**Literature.** [48] finds dispersing YSR states that cross zero in space [C-005]; [50] and [51] track YSR pairs moving with junction transmission [C-006] [C-007].

**Alternatives.** Several independent sub-gap levels could give Fig. 5(a).

**Standard practice.** Not applicable.

**Strongest reading.** The behaviour of defect (b) is compatible with near-zero impurity states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Would settle it:** Model both defects as exchange-coupled impurities and fit the branch energies.
- **Summary:** The cited works show particle-hole-symmetric YSR pairs moving with tip distance, including through zero, which matches Fig. 5(b) better than Fig. 5(a).

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-06
- Registry changes made in this phase: none
