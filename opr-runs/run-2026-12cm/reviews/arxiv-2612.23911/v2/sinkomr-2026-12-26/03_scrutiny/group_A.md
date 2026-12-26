# Phase 3: Group A, Samples and measurement

### A-01: Lattice constant from the peak centre

**Check.** For FeRh(002), Qz = 4π/c, so the formula is correct. The centre of mass gives a mean over unresolved AFM and FM regions, which the text states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** For the (002) reflection c = 4π/Qz, as stated.

### A-02: Laterally homogeneous excitation

**Check.** Area ratio 980000/63000 = 15.6. A Gaussian of 1400 × 700 µm FWHM is still 94 % and 97 % of peak at the half-maximum edges of the x-ray spot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** Area ratio is 15.6 and the probed region sees nearly uniform fluence.

### A-03: Equilibrium transition temperatures

**Check.** The inflections of the grey heating branches in Fig. 2 lie within a few kelvin of the stated values. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Grey heating branches in Fig. 2 agree with the values to a few kelvin.

### A-04: Laser-on transition temperatures

**Check.** Blue lines in Fig. 2 have midpoints near 355 K (a,b) and 384 K (c,d). (368+341)/2 = 354.5 K and (396+372)/2 = 384 K, consistent with a closed loop. A laser-on heating and cooling pair, which would show the closing directly, is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Blue data follow sigmoids at about 355 and 384 K, the middle of each hysteresis loop.

### A-05: Heating branch as the laser threshold

**Claim (verbatim).** "Since each pump pulse heats the film from this state, the heating branch Ttr serves as the equilibrium threshold for the laser-induced transition." (p. 2)

**Internal evidence.** The paper shows that the laser-on state before excitation transforms at 355 K (bare) and 384 K, while the threshold used after excitation is the slow heating branch, 368 K and 396 K. The differences, 13 K and 12 K, are comparable to the inferred ∆Ttr of 10–18 K.

**Alternatives.** A film prepared in the closed-loop state may nucleate at a threshold between 355 and 368 K on heating. Using 355 K would raise the required ∆Ttr by about 13 K. Nucleation on a 10–100 ps timescale may also need more superheating than the slow scan, which would lower the pressure share.

**Standard practice.** For a hysteretic first-order transition the reference should be measured under the same thermal history (P-28).

**Strongest reading.** The authors can reply that a region still AFM before the pulse switches at its own heating-side threshold, so the heating branch is the natural first estimate (p. 2), and that the 355/384 K reference would only enlarge the required shift. The narrower statement holds: a reasonable first estimate, not measured for single-pulse heating from the laser-on state to the accuracy (about 13 K) that the size of ∆Ttr requires.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** A laser-off and laser-on minor-loop measurement (small temperature steps from the 104 kHz steady state) that locates the threshold for heating from that state, and ∆Ttr re-evaluated with it.
- **Summary:** A reasonable first estimate, argued in one sentence but not measured; the alternative reference differs by about as much as the effect.

### A-06: Nucleation timescales and saturation

**Claim (verbatim).** "It rises on the 8 ps and 50 ps nucleation timescales of the non-equilibrium and near-equilibrium pathways" (p. 2)

**Internal evidence.** Fig. 1(d) shows a rise over some hundred picoseconds. In Fig. 1(c) the excess is essentially complete at the first point after zero, so the 8 ps value rests on the citations, given 17 ps resolution.

**Literature.** Ref [37], read as arXiv:2310.18289v5, reports an 8 ps nucleation timescale [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Fig. 1 and the cited pathway work agree with fast and slow rises; 8 ps is below this setup's resolution.

### A-07: Sample structure

**Claim (verbatim).** "12 nm-thick FeRh(001) films sputtered onto MgO(001) [34], one of them capped with an optically opaque, 31 nm-thick Pt(111) layer." (p. 2)

**Internal evidence.** No structural characterisation of the cap is shown.

**Literature.** Ref [37], cited for these samples, describes a 30.8 nm Pt(001) cap (arXiv v5 read; publisher page not reachable) [C-001].

**Alternatives.** A typographical error in one of the two papers.

**Standard practice.** P-16.

**Strongest reading.** Two FeRh films on MgO(001), one with about 31 nm of Pt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001
- **Would settle it:** The authors stating the Pt orientation from their θ–2θ data.
- **Summary:** Thicknesses agree with ref [37], which gives the Pt cap as (001), not (111).

### A-08: Figure 2 as the lattice-constant record

**Claim (verbatim).** "Figure 2 shows the lattice constant before excitation (blue) and after completed nucleation (green) versus the base temperature T" (p. 2)

**Internal evidence.** Bare, 10 mJ/cm², 290 K, 50 ps: Fig. 2(b) reads 3.0231 Å, Fig. 1(c) 3.0207 Å (difference 2.4 mÅ; reading uncertainty 0.3 mÅ), while the values before time zero agree. Capped, 370 K: before excitation Fig. 2(d) reads 2.9967 Å and Fig. 1(d) about 2.995 Å. The offsets are as large as the thermal expansion of the capped film (about 2 mÅ).

**Literature.** No external source bears on this.

**Alternatives.** Different beamtimes, sample positions or an angle offset between delay scans and temperature scans; none is stated.

**Standard practice.** Delay scans and temperature scans of one quantity should agree where they overlap (P-16).

**Strongest reading.** Each figure is internally consistent in its step sizes; absolute values differ between them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); Fig. 2(b,d)
- **Would settle it:** The authors giving the run conditions of Fig. 1 and Fig. 2 and explaining the offset, with the raw d(T, t) files.
- **Summary:** Fig. 2 and Fig. 1 differ by about 2 mÅ at matching temperature and delay.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
