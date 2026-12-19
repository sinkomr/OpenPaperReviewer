# Group B: The observation: half-unit-cell modulation and zero lines of gJ

### B-01: gJ vanishes on atoms, large at bond midpoints

**Check.** Fig. 1G (T = 150 mK, Is = 4 nA, Vs = 5 mV) shows the zero-bias Josephson peak ≈ 1.4 ± 0.1 µS at the midpoint of a nearest-neighbour Fe-Fe bond and ≈ 0 ± 0.05 µS on Fe, Te/Se top and Te/Se bottom sites. Fig. S4B (99 mK, 14 mV, 80 nA) repeats this at a different setpoint: midpoint ≈ 170 ± 15 nS, the three atom sites ≈ 0 ± 15 nS. The pattern is shown for one set of four spectra in each figure (no counts).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly shown at two setpoints; single representative spectra.

### B-02: Half-unit-cell periodic modulation

**Claim (verbatim).** "the Josephson tunneling spectra show clear periodic modulations with a period of aTe/Se/2." (p. 5)

**Internal evidence.** Fig. 2D: nine maxima in ≈ 4.5 aTe/Se (read from p. 5, ± 0.1 aTe/Se), maxima ≈ 1.2-1.45 µS, minima ≈ 0.1 µS. Fig. 2E: the Fourier peak is at q = 2 (units 2π/aTe/Se) with intensity ≈ 9 against ≈ 2 at q = 1 and ≈ 1.7 at q = 3, i.e. the 2Q peak is ≈ 4.5 times the Q peak. The 2D map (Fig. 3B, D) has its dominant peaks at 2Qa, 2Qb; fig. S5D gives aFe periodicity along x (maxima 0.33-0.62 µS, minima ≈ 0.02 µS); fig. S8 gives the same for FeSe/STO. The period a/2 = 0.19 nm is consistent with aTe/Se ≈ 0.38 nm (a = 0.38 nm, from aFe ≈ 0.27 nm × √2 = 0.38 nm). Different datasets are different data (different temperatures, setpoints, tips; checked against the captions).

**Literature.** Not reported before in SJTM (F-04).

**Alternatives.** Height effect (C-02), conductance effect (C-01), higher harmonic (C-04): each is addressed in Group C. A line cut of ten periods is robust against counting noise.

**Standard practice.** Line cut plus 2D map plus FT is the usual demonstration (P-18, P-20, P-23). The peak heights vary by about 30 % from period to period in Fig. 2D (first maxima ≈ 1.4 and ≈ 0.95 µS), and no uncertainty on gJ is given.

**Strongest reading.** gJ is periodically modulated with period aTe/Se/2 along the line shown and with 2Q dominant in the 2D map.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2D, E; Fig. 3B, D; figs. S5, S8
- **Summary:** Line cut, map and FT all show the 2Q periodicity.

### B-03: Period aFe along x

**Check.** Fig. S5D (T = 151 mK, Is = 6 nA): four periods, maxima ≈ 0.33-0.62 µS (variation of a factor ≈ 2), minima ≈ 0.02 ± 0.02 µS, at the Fe sites per the overlay. Consistent with the symmetric pattern (the line runs along x through Fe and bond midpoints).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in fig. S5D; four periods only.

### B-04: Dominant 2Q wavevectors, not Q

**Check.** Fig. 3C shows peaks at Qa, Qb in the topography; Fig. 3D shows peaks at 2Qa, 2Qb in gJ, with weaker additional peaks. The same is shown in fig. S6 (insets) and fig. S7C, D. "Dominant" is read by eye from greyscale FTs; no peak heights are given for the 2D maps. The Q peaks are visibly absent or very weak in Fig. 3D, which is the point that matters for C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in three datasets; "dominant" is qualitative.

### B-05: Josephson tunneling almost vanishes along the diagonal lines

**Claim (verbatim).** "The Josephson tunneling almost vanishes along the lines connecting next-nearest-neighbor Fe atoms under an s-wave superconducting tip." (Abstract)

**Internal evidence.** Fig. 3B (read from a 300 dpi crop): the gJ map (scale 0 to 0.5 µS) is near zero along a connected network of lines through all atom positions along both diagonals, with maxima (dark) on a square lattice of period ≈ 0.19 nm at the bond midpoints; the overlay shows md through the lines. Fig. 2D (cut crossing the perpendicular diagonal lines): minima ≈ 0.1 µS against maxima ≈ 1.3 µS, i.e. gJ ≈ 8 % of the maximum; since gJ ∝ Ic², Ic at the minima is ≈ 0.28 of its maximum (sqrt of 0.08 = 0.28). After subtracting the constant g0 = 0.064 µS (fig. S18B), gJ − g0 ≈ 0.02 ± 0.03 µS at the minima against ≈ 1.3 µS, i.e. ≲ 4 % in gJ and ≲ 0.2 in Ic. Figs. S6B and S7B repeat the pattern with a different setpoint and a different tip, with lower contrast (scales 0.2 and 0.8 µS) and noisier maps. A sampling check: for Ic = 2a11[cos(kx x) − cos(ky y)] with k = 2π/aFe, a point displaced by a coordinate shift δ from the diagonal (x = s + δ, y = s − δ) has Ic = −4a11 sin(ks) sin(kδ), against a maximum |Ic| = 4a11, so |Ic|/|Ic,max| ≤ sin(kδ). With the pixel pitch of 0.035 nm (816 pixels/nm², p. 7), a perpendicular offset of half a pixel, d = 0.0175 nm, gives δ = d/√2 = 0.0124 nm and kδ = 2π × 0.0124 nm / 0.267 nm = 0.29, so |Ic|/|Ic,max| ≤ sin(0.29) = 0.29 and gJ/gJ,max ≤ 0.08. A residual of about 8 % in gJ, the size of the raw minima in Fig. 2D, is therefore what sampling alone leaves at a half-pixel offset (order of magnitude; tip-size smoothing and drift ignored).

**Literature.** The expected existence of such zero lines on the mirror plane for a σd-odd state is the content of C-001 (BSCCO: "Ic(r) vanishes along the Cu-Cu directions, changes sign under four-fold rotation").

**Alternatives.** Tip structure, setpoint dependence of the junction conductance, higher harmonic: Group C. A tip that is not symmetric about md would displace the zero lines from the mirror plane; the zero lines sit on md in all three maps.

**Standard practice.** Quantitative contrast of the zero lines against noise, a count of areas and tips showing the pattern, and a statement of how representative maps were chosen are not given (P-7, P-20, P-21). The maps are shown at three conditions, which is more than a single image.

**Strongest reading.** In three maps (two tips, two setpoints) and in line cuts, gJ along the diagonal lines through atoms is suppressed to ≲ 10 % of its maximum (Ic ≲ 0.3 of its maximum; ≲ 0.2 after subtracting the constant background), as is expected for a σd-odd Ic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; Fig. 2D; figs. S6B, S7B, S18B; C-001
- **Summary:** Zero-line network seen in three maps and line cuts with ≲ 10 % residual gJ; no counts or contrast statistics are given.

### B-06: Zero lines are intrinsic to the superconducting state

**Claim (verbatim).** "Such lines of zeroes in the Josephson tunneling signal are also observed under different setup conditions (fig. S6) and using a different microscopic superconducting tip (fig. S7), which demonstrate that they are intrinsic properties of the high-Tc superconducting state in the 1-UC Fe(Te,Se)/STO." (p. 6)

**Internal evidence.** Fig. S6: Vs = 14 mV, Is = 80 nA, T = 99 mK; fig. S7: a different tip at Vs = 5 mV, Is = 6 nA, T = 145 mK. Both show the 2Q pattern; the amplitude differs by a factor of ≈ 4-8 between datasets (scales 0.2 µS and 0.8 µS versus 0.5 µS at 2 nA), which is expected from the tip-dependent junction conductance (C-011: Ic ∝ GN; gJ ∝ GN²). The pattern does not appear in g(r, V) at |V| ≥ 0.2 mV (fig. S17), in bulk Fe(Te,Se), Pb/Si(111) (Fig. 5F, G), with the same type of tip. No temperature dependence of the pattern is shown (a Pb-coated tip is superconducting only below ≈ 7 K, and the Josephson signal requires both electrodes superconducting, so a direct test above Tc of the film is not possible with this tip).

**Literature.** None needed.

**Alternatives.** (i) An artefact of the Pb-coated tip's apex: two tips and four other samples with tips made "using the same recipe" (p. 22) show different patterns on the other samples, which a tip-intrinsic periodic artefact would not allow. (ii) Set-up: see C-01 to C-04. (iii) Same sample, same lab: the replicates share the film (the number of films is not stated).

**Standard practice.** Replication on a second film and a statement of how many tips were used (P-20, P-22).

**Strongest reading.** The zero-line pattern is reproduced with a different tip and a different setpoint on the film, and is absent on other samples measured with the same type of tip, so it is a property of the film-tip junction and not of one tip or one setpoint. "intrinsic properties of the high-Tc superconducting state" in the sense that it exists only where a Josephson signal exists is accepted; a second film is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: figs. S6, S7, S17, Fig. 5F, G
- **Summary:** Replicated across setpoint and tip and absent on controls; film and growth replicates not stated.

### B-07: Minima extremely close to zero after background subtraction

**Check.** Fig. S18A shows the I-V curves with a linear background of slope g0 ≈ 0.064 µS (red line); S18B shows gJ − g0 with minima ≈ 0.02 ± 0.03 µS (read at 100 dpi). The g0 is one value taken from a linear fit, applied to every point, and its uncertainty is not given. Changing g0 within a plausible ±0.02 µS changes the minima between 0 and 0.06 µS, still ≤ 5 % of the maximum (P-9, P-11). Fig. 2D's raw minima are ≈ 0.1 µS, so the subtraction matters at the 5 % level only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A single constant background removes most of the residual; the choice is disclosed and not critical.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06 (Groups C, D, F)
- Registry changes made in this phase: none
