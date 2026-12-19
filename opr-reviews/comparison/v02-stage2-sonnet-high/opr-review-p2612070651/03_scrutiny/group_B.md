# Group B: Lattice (fundamental reflection) response

### B-01: no resolvable (0 0 9) shift in the first few picoseconds

**Check.** Fig. 2a (p. 13): Δq stays within about ±0.15e-3 Å^-1 of zero up to ~3 ps, inside the 1σ band of about ±0.3e-3 Å^-1; Supp. Fig. 4c (p. 47) shows the shift starting near 2-3 ps. The claim is a statement of resolution: a shift below about 0.3e-3 Å^-1, i.e. about 25% of the 15 ps maximum (-1.1e-3), would not be seen, so a small early c-axis response up to a quarter of the maximum is not excluded. As written ("no resolvable shift") it is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows no shift beyond the ±0.3e-3 Å^-1 band before ~3 ps; the band is a quarter of the later maximum.

### B-02: the (0 0 9) shift develops over ~15 ps

**Claim (verbatim).** "A clear shift develops only on the extended, tens-of-picosecond timescale, reaching its maximum displacement at approximately 15 ps before partially recovering" (p. 12)

**Internal evidence.** Fig. 2a and Supp. Fig. 4c (XFEL, 3.7 mJ cm^-2): Δq ≈ -1.1e-3 Å^-1 at ~15-16 ps, relaxing to about -0.75e-3 at 40-50 ps (readings ±0.1e-3), with a 1σ band of about ±0.2-0.3e-3. This is shown and consistent between the main figure, the supplement and the text. The shift starts at ~2-3 ps and takes ~13 ps to the minimum, so "develops over ~15 ps" is a fair description of this data set. No time constant or fit is given, so "~15 ps" is the position of the minimum, not a fitted rise time. The same figure's SR counterpart (Fig. 2d) shows a larger shift later (see B-07); the claim here is limited to the XFEL window of 50 ps.

**Literature.** Surface generation of stress pulses (coherent longitudinal phonons) by picosecond light pulses is the established picture [C-010] (abstract only); that the pulse then crosses the film in thickness over sound velocity is the reviewer's own reasoning.

**Alternatives.** Slow energy transfer from the excited carriers to the lattice (an electron-phonon thermalization delay) or heat-driven expansion would also produce a delayed Δq, and the strain-wave picture and a thermal picture both give expansion of the film on the transit time; the paper does not separate them and does not need to for this observation.

**Standard practice.** An uncertainty band is shown (P-3). Fitted timescales with errors would be normal (P-3), and a common fluence calibration between the XFEL and SR runs (P-18, see B-07).

**Strongest reading.** In the XFEL data at 3.7 mJ cm^-2 the c-axis lattice constant starts to increase after ~2 ps, reaches a maximum expansion of Δc/c ≈ 5e-4 at ~15 ps and partly relaxes by 50 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Supp. Fig. 4c
- **Summary:** XFEL Δq starts after ~2 ps, peaks near 15 ps and partly relaxes by 50 ps.

### B-03: the delayed expansion is a strain wave crossing the film

**Claim (verbatim).** "delayed rise is consistent with a photoinduced strain wave launched at the excited film surface and propagating as an acoustic phonon through the ~100-nm film thickness" (pp. 12-14)

**Internal evidence.** The rise time of ~13-15 ps combined with a film thickness of ~100 nm and a sound velocity of order 6 nm ps^-1 gives a transit time of 17 ps (100 nm / 5.88 nm ps^-1, calculated here). The time of the maximum and the width of the rise match this to within about 15%. Supporting detail: no (0 0 9) intensity change (Supp. Fig. 4b: ≤0.3%) and no width change (Supp. Fig. 4d: <0.1%) in the XFEL window, as expected for a uniform c-axis strain; later (Supp. Fig. 5e) a small ≲3% transient width increase near t = 0 in the SR data, read by the paper as a depth-dependent strain profile. The inputs (thickness, sound velocity) are not independently measured for this film (A-04, B-04).

**Literature.** Surface generation of stress pulses (coherent longitudinal phonons) by picosecond light pulses is the established picture [C-010] (abstract only). The velocity is taken from [C-003] (abstract only reached; see B-04).

**Alternatives.** (i) A delayed thermalization of the excited carriers, with the lattice expanding as the energy arrives; (ii) heat-driven expansion that is quasi-static after the strain pulse has left. Both are lattice responses and would be compatible with the later arguments (E-04). Neither contradicts "a strain wave"; they affect what else contributes. (iii) A reflection echo from the film-substrate interface would appear as structure at ~2×17 ps = 34 ps; the XFEL trace between 20 and 50 ps shows a monotonic partial relaxation without such structure, within the band.

**Standard practice.** A careful demonstration would measure the thickness and the velocity in the same film, give uncertainties, and show the strain profile or compare with a simulation (P-24). Not done; none is needed for the qualitative statement.

**Strongest reading.** The ~15 ps delay of the c-axis expansion is consistent with acoustic-transit-limited strain in a film of order 100 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Supp. Fig. 4; C-010
- **Summary:** A ~15 ps expansion in a ~100 nm film at a sound velocity near 6 nm/ps is consistent with strain-wave transit.

### B-04: transit-time velocity agrees with the bulk LuFe2O4 sound velocity

**Check.** Recomputed: 100 nm / 15 ps = 6.67 nm ps^-1, and 6.67 / 5.88 = 1.13, so the two velocities differ by 13%; equivalently the predicted transit time is 17.0 ps against a 15 ps peak (the peak of the film-averaged strain need not coincide with the transit time). No uncertainty is given for the thickness (A-04), for the peak time (no fit), or for the velocity. The velocity comes from bulk LuFe2O4, a different compound, along c; the abstract of [C-003] (the only part reached: OpenAlex abstract; the PDF at AIP was not reachable) reports coherent acoustic-phonon oscillations in LuFe2O4 but does not state 5.88 nm ps^-1, so the number itself is unverified here. A 13% difference with unstated errors is "about equal", not a test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** thickness and peak time with uncertainties, and the YbFe2O4 (or YbFe2O4-film) sound velocity.
- **Basis:** paper: Fig. 2a, p. 14; C-003 (abstract only)
- **Summary:** 6.7 vs 5.88 nm/ps differ by 13% with no uncertainties; the velocity is from LuFe2O4 and was not confirmed from the source.

### B-05: Δc/c ≈ +0.05%

**Check.** q(0 0 9) = 2π × 9 / 25.11 Å = 2.252 Å^-1. Δq = -1.1e-3 Å^-1 gives |Δq|/q = 4.9e-4 and Δc = 25.11 × 4.9e-4 = 0.0123 Å, matching +0.05% and +0.012 Å. (At the SR value, -1.3e-3, it would be 0.058%.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Δq = -1.1e-3 Å^-1 and c = 25.11 Å: 4.9e-4 and 0.0123 Å.

### B-06: SR extremum within ~200 ps and slow recovery

**Check.** Fig. 2d and Supp. Fig. 5c (p. 48): Δq falls to about -1.3e-3 Å^-1 by ~0.2 ns, is about -1.15e-3 at 1 ns and recovers to about -0.2e-3 at 100 ns, with a narrow 1σ band. The description is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2d shows the extremum near 0.2 ns and recovery to about -0.2e-3 at 100 ns.

### B-07: lattice maximum at ~15 ps, an order of magnitude before the charge-order maximum

**Claim (verbatim).** "the lattice distortion reaches its maximum and begins to relax within ~15 ps, more than an order of magnitude before the charge order reaches its maximum suppression at ~1 ns" (p. 23)

**Internal evidence.** The ~15 ps timing is the XFEL minimum of Δq (-1.1e-3 Å^-1, B-02). The SR data of Fig. 2d / Supp. Fig. 5c show a deeper shift, -1.3e-3 Å^-1 (±0.1e-3), reached by about 0.2 ns, still -1.15e-3 at 1 ns and recovering only slowly to 100 ns. The same SR trace also gives the superlattice maximum at ~0.5-1 ns (Fig. 2e, about -0.6; Supp. Fig. 5b: -0.65 at ~1 ns). So on the SR record the lattice extremum (≲0.2 ns) and the charge-order extremum (0.5-1 ns) are separated by a factor of 2.5-5 and the lattice is still at 85-90% of its extremum when charge order is at its extremum. The XFEL and SR numbers are also not reconciled: XFEL Δq is -0.75e-3 at 50 ps, SR Δq is -1.3e-3 at 0.2 ns (both at "3.7 mJ cm^-2", but with pump incidence 1° versus ~15°, different spot sizes and no stated absorbed fluence); the text (p. 14) says the XFEL response "has already entered the relaxation regime" without noting the larger SR value. No time constants with uncertainties are given for either process, so "more than an order of magnitude" compares a peak position with a peak position. The ratio 1 ns / 15 ps = 67 holds only for the first XFEL minimum.

**Literature.** Nothing cited supports the number; the comparison is the paper's own.

**Alternatives.** A second, slower lattice response (thermal expansion of the heated film after the strain pulse has left, on 0.1-1 ns) would explain both the second, deeper expansion and its persistence to 1 ns. In that case the lattice (as heating) evolves on the same timescale as the charge-order maximum, and the order-of-magnitude separation does not hold.

**Standard practice.** Two data sets from two beamlines at the same nominal fluence should be put on a common scale (absorbed fluence, geometry) before their amplitudes are compared (P-5, P-18); time constants should come from fits with errors (P-3).

**Strongest reading.** The first c-axis strain maximum (XFEL, ~15 ps) precedes the maximum suppression of the superlattice (~0.5-1 ns) by a factor of 30-70; the c-axis lattice constant as a whole stays near its maximum from ~0.2 to ~1 ns, the same time the charge order reaches its maximum, which the paper does not state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** the XFEL and SR Δq and ΔI/I traces on a common absorbed-fluence scale with fitted time constants and errors, plus the static c-axis thermal expansion of the same film.
- **Basis:** paper: Fig. 2a, 2d, 2e; Supp. Figs. 4c, 5b-c; p. 14-15
- **Summary:** The 15 ps maximum is the first XFEL minimum; the SR record has a deeper lattice shift at ~0.2 ns still near maximum at 1 ns, so the separation is 2.5-5, not >10.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (B-07, F-01), B-07 (F-02), B-06 (E-03)
- Registry changes made in this phase: none
