# Group E: Threading

### E-01: turned rings and window occupancy below 55 N2

**Check.** S5.1 and Fig. S9b give 395/395 and 0/17 989. The restriction to below 55 N2 matters (E-02). At 77 K nothing exchanges, so block counts are not independent samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S5.1; Fig. S9b
- **Summary:** The counts hold for the stated trajectories.

### E-02: new band traced to threaded N2 turning its ring

**Claim (verbatim).** "The simulations trace it to single N2 molecules threaded end-on through four-ring windows, each turning its ring of linkers and propping the window open" (Abstract; pp. 6, 23)

**Internal evidence.** Deletion tests and occupancy counts (E-01) support the link below 55 N2. Turned rings in relaxed cells come from packing that places a molecule into a closed window with the framework frozen (S5.4); three gradual-dosing chains to 55 N2 turned none. At 55 N2, six rings turn but 4–5 windows are occupied (Fig. S9b; 69 turned-but-empty snapshots, Fig. S13f).

**Literature.** Hobday et al. [C-001] located N2 in the four-ring window of the high-pressure phase (room temperature, 3.25 GPa). Coudert [21] is cited for continuous deformation.

**Alternatives.** The measurement sees intensity, which calculation ties to linker angle; turning without threading (as in the pressure-induced or swing-effect structures) would look the same. The authors can answer that below 55 N2 turned rings always hold a molecule, and the experiment's apparent loadings do not exceed 49.5 N2 for the six doses. But the inversion puts the 700 mbar state at all linkers turned (S4.3), which the simulations reach only at 55 N2, where the two counts differ.

**Standard practice.** P-5, P-7: the assignment to threading rests on simulation alone.

**Strongest reading.** In uMOF-MH below 55 N2, turned rings carry a threaded molecule that keeps them turned, and such rings give intensity near 270 cm−1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9b, S13f; S5.3, S5.4; C-001
- **Would settle it:** Site occupancy from diffraction on the dosed states, and calculated spectra of turned but empty rings.
- **Summary:** Shown in simulation below 55 N2; turning and threading separate at 55 and are not distinguished experimentally.

### E-03: deletion snaps the ring back

**Claim (verbatim).** "Delete the molecule and the ring snaps back, in all three potentials tested, whereas deleting molecules from the cage wall changes nothing" (p. 6; S5.2)

**Internal evidence.** S5.2: uMOF-MH 34–35° to 21–22°; r2SCAN to 24.1–24.5°; UMA-D4rev 36.5/37.6° to 28.7/29.9°, still at or above the paper's 28.6° threshold for turned. Wall deletion changes angles by under 0.5°.

**Literature.** None needed.

**Alternatives.** UMA-D4rev angles may sit higher overall, so a uMOF-derived threshold may not apply.

**Standard practice.** P-9.

**Strongest reading.** Removing the window molecule reduces the ring angle by about 8–13° in three potentials; wall molecules do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S5.2
- **Would settle it:** UMA-D4rev empty-window angle distribution and its own threshold.
- **Summary:** Rings relax on deletion, but in UMA-D4rev not below the paper's turned threshold.

### E-04: window apertures

**Check.** Fig. S13 gives 2.2, 2.6 and 2.7–3.0 Å from 150, 100 and threaded snapshots; the text allows rarer larger fluctuations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S6.2; Fig. S13
- **Summary:** Values match the SI, with the sampling limit stated.

### E-05: unbiased threading events

**Check.** Two events in one of eight runs, at 200 K, in a fixed cell with one potential (S6.4, S6.5); the body says so, the abstract does not give the temperature. The claim as written is that such events occur, which the trajectory shows.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–c; S6.4
- **Summary:** Two unbiased events are documented, both at 200 K in a single run.

### E-06: free-energy minimum and barriers

**Check.** S6.6: barriers 131–164 meV with block-bootstrap errors; extension changes barriers by at most 4 meV; ten windows are shorter. One potential, one window; errors exclude potential error, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; S6.6
- **Summary:** Umbrella sampling supports a metastable threaded minimum at 200 K.

### E-07: crowding favours threading

**Check.** Threaded minus waiting falls from 61 ± 3 to 14 ± 4 meV with two molecules added (S6.6), larger than the up to 16 meV drift on extension. Threaded remains the higher state at 200 K. One window, 50 against 52 N2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6.6; Fig. 5e
- **Summary:** The calculated free-energy cost falls on adding two molecules.

### E-08: balance tips towards threading at 77 K

**Claim (verbatim).** "cooling weakens the entropy penalty: extrapolated to 77 K, the balance tips towards the threaded state" (p. 9; S6.6)

**Internal evidence.** S6.6: linear extrapolation gives threaded minus waiting = −40 meV at 52 N2 and +12 meV at 50 N2. Check: ΔF = ΔU − TΔS(200 K) × 77/200; 52: −72 + 84 × 0.385 = −40; 50: −18 + 77 × 0.385 = +12 meV. The +12 meV is within the uncertainty of ΔU (±18 meV), so the sign at 50 N2 is not resolved. The preceding sentence concerns crowding, and 55 N2 cells are cited as consistent. S6.6 calls the extrapolation a trend, not a prediction, and p. 9 says such differences are below MLIP accuracy.

**Literature.** None needed.

**Alternatives.** ΔU uncertainty ±18 meV at 50 N2.

**Standard practice.** P-13.

**Strongest reading.** Cooling moves the balance towards threading, which is favoured in the extrapolation at 52 N2 and undecided at 50 N2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S6.6; p. 9
- **Would settle it:** Free-energy profiles computed at 77 K with enhanced sampling, at several loadings.
- **Summary:** The extrapolation favours threading at 52 N2; at 50 N2 it is +12 meV, not resolved from zero.

### E-09: experiment settles the balance

**Claim (verbatim).** "the experiment settles the question: the 270 cm−1 band grows with loading, so in the real powder the balance does tip" (p. 9)

**Internal evidence.** The inference uses the band's growth as proof that threading is favoured, which presumes the band counts threading (D-06, E-02).

**Literature.** None needed.

**Alternatives.** The band may grow through turning without threading, or through kinetics without a change in equilibrium preference.

**Standard practice.** P-5.

**Strongest reading.** The band grows with loading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: p. 9; Fig. S9b
- **Would settle it:** An independent measurement of window occupancy against loading.
- **Summary:** Circular: it assumes the assignment it is used to support.

### E-10: rings wait and stay turned

**Claim (verbatim).** "Each ring waits for its own threading event and, once threaded, stays turned, because at 77 K the surrounding crowd barely moves (SI Figure S14a) and cannot release it." (p. 9)

**Internal evidence.** The only barriers computed are 0.13–0.16 eV out of the window (200 K). Order-of-magnitude estimate (reviewer's calculation, not in the paper): k = ν exp(−ΔF/kT), ν = 10^12 s−1 assumed, kT = 6.64 meV at 77 K. ΔF = 131 meV: exp(−19.7) = 2.7×10^−9, k ≈ 3×10^3 s−1, lifetime ≈ 0.4 ms; ΔF = 164 meV: lifetime ≈ 50 ms. Entry from waiting at 50 N2 (131 + 61 = 192 meV): k ≈ 0.3 s−1. A one-hour lifetime would need about 0.24 eV. Short MD (up to 375 ps) cannot show otherwise.

**Literature.** No kinetic measurement is cited.

**Alternatives.** Gradual band growth can follow from a shifting equilibrium occupancy with loading, or from gas transport through the powder.

**Standard practice.** P-13. Assumes the 200 K barriers hold at 77 K; ν from 10^11 to 10^13 s−1 moves lifetimes tenfold either way; +50 meV on the barrier multiplies them by about 2×10^3.

**Strongest reading.** At 77 K molecules near windows move very little on picosecond scales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6.6, S6.3
- **Would settle it:** Barriers computed at 77 K, or a time-resolved INS or diffraction series after a single dose.
- **Summary:** Picosecond immobility does not show irreversibility over minutes; the computed barriers suggest reversibility.

### E-11: capture explains slowing uptake

**Claim (verbatim).** "the slow, window-by-window capture explains why the uptake itself slows as the band grows" (p. 2)

**Internal evidence.** A cell has six four-rings, so window capture involves at most 6 of about 50 molecules. Using the paper's own fractions, doses 5 and 6 add (0.60 − 0.31) × 6 ≈ 1.7 threaded rings while about 13 N2 per cell are taken up. No kinetic model links the two.

**Literature.** Tian et al. [C-006] report that equilibration time in the ZIF-8 adsorption step depends on particle size, through kinetic hindrance (abstract).

**Alternatives.** Slowing near the adsorption step: rising equilibrium pressure, crowding-limited diffusion, heat removal.

**Standard practice.** P-5.

**Strongest reading.** Uptake slows over the doses in which the band is large.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-10
- **Basis:** paper: Fig. 1a; S4.3; C-006
- **Would settle it:** Band intensity and uptake recorded against time after one dose.
- **Summary:** No quantitative link; window capture involves a small fraction of the gas.

### E-12: non-exponential doses have the fastest growth

**Claim (verbatim).** "why the uptake turns non-exponential in the very doses in which the band grows fastest" (p. 9)

**Internal evidence.** S4.3 fractions 0.13, 0.31, 0.38, 0.60 for doses 3–6 give steps of 0.18 (dose 4), 0.07 (dose 5) and 0.22 (dose 6). Dose 4 is one of the exponential doses and grew more than dose 5. On average the two non-exponential doses still grew faster per dose (0.15) than the first four (0.08), and dose 6 has the largest step among the six.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** The band grows faster, on average, over the two non-exponential doses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S4.3, S1.2; p. 9
- **Summary:** Holds as an average over doses 5 and 6; exponential dose 4 grew more than dose 5. The causal reading is judged in E-11.

### E-13: regions and passages

**Check.** Fig. 5d and S6.7 give regional MSD fits and 49 and 98 passages, all by wall molecules. D values describe local mobility only, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; S6.7
- **Summary:** Supported for the 200–250 K trajectories analysed.

## Group E summary

- Verdicts: 6 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
