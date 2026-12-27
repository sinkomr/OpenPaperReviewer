# Group D: Linker turning and the 270 band

### D-01: linker angle against loading

**Check.** Fig. 4a gives 10°, 14°, 22°, 35°; the text states the dependence on packing. These are 30 ps fixed-cell runs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The simulated angles are as plotted, with path dependence stated.

### D-02: turning is collective

**Claim (verbatim).** "the four linkers around a four-membered Zn4 window (a four-ring) turn together, to 29–38◦ against less than 23◦ for the rest, and no ring settles in between" (p. 4; S4.2)

**Internal evidence.** Fig. S4: across 42 uMOF-MH trajectories no ring mean lies in 23.1–28.6°. But S5.4 reports that in further cells 5 of 130 empty-window rings "ended inside the gap", and after window deletion bare r2SCAN rings sit at 24.1–24.5° (S5.2).

**Literature.** None needed.

**Alternatives.** Threshold depends on potential.

**Standard practice.** P-9.

**Strongest reading.** In the 42 uMOF-MH trajectories four-ring means are bimodal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S5.2, S5.4; Fig. S4
- **Would settle it:** Histogram including all cells and potentials.
- **Summary:** Bimodality holds for the Fig. S4 set; other cells and potentials do settle in the gap.

### D-03: six-ring gates open

**Check.** No six-ring aperture, angle or figure is given for this statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Six-ring aperture distributions for turned and unturned cells.
- **Summary:** Asserted without evidence.

### D-04: turned linkers move the flex to about 270

**Check.** Fig. 4b: in the 50 N2 minima of all four potentials turned linkers carry about 0.96 of their 250/270 intensity in the 270 band. All structures started from one uMOF-MH-built cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; S4.3
- **Summary:** Calculated per-linker shares show the upward move in all four potentials.

### D-05: band intensity as a measure of turned rings

**Claim (verbatim).** "The intensity of the band is therefore a direct measure of how many rings have turned. Across 27 relaxed cells from 2 to 55 N2 , the 270 cm−1 share rises in proportion to the fraction of turned linkers (r = 0.98)" (p. 4; Fig. S5)

**Internal evidence.** Fig. S5: 27 uMOF-MH cells, of which only 7 have turned linkers. The 20 unturned cells spread over shares of about 0.06–0.14 (the highest at the lowest loadings), more than the fitted slope times f = 0.1; residual SD 0.028 corresponds to about 0.07 in f. r is set by the separation of the two groups. S4.3 calls the inverted fractions illustrative.

**Literature.** No independent measure of linker angle is cited.

**Alternatives.** Other intensity in the window (overlap of the shifting 250 and 283 bands, multiphonon wings) also changes the share; the calculation uses fundamentals only.

**Standard practice.** P-14: the calibration is not tested outside the model that produced it.

**Strongest reading.** In uMOF-MH the share rises with turned fraction, and large fractions are distinguishable from zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5; S4.3
- **Would settle it:** The same calibration in the other three potentials, and an independent structural measure of turned fraction on the dosed powder.
- **Summary:** A one-potential trend with a broad zero-turn baseline, not yet a calibrated measure.

### D-06: intensity counts threading in situ

**Claim (verbatim).** "its intensity directly counts the threading over the slow, macroscopic timescale of gas uptake, in situ" (Abstract)

**Internal evidence.** Three links are needed: intensity to turned linkers (D-05, one potential), turned rings to threaded molecules (E-02), and both to the experiment. At 55 N2 six rings are turned but 4–5 windows are occupied (Fig. S9b). The turned fraction in a simulated cell is set by how it was packed (p. 4; S5.4), and 77 K MD cannot thread molecules (S6.3), so the simulations give no independent count at a given loading. Spectra were taken at 15 K after each dose, not during uptake.

**Literature.** Casco et al. [C-002] used the same dose-then-cool protocol on hydrogenous ZIF-8.

**Alternatives.** Turned linkers without a threaded molecule; loading gradients through the powder, with some crystals much fuller than the mean; simulations that miss threading at low loading. None is excluded by measurement.

**Standard practice.** P-5, P-7, P-14: no independent count of occupied windows (diffraction on this sample would be one).

**Strongest reading.** The 270 cm−1 intensity rises with dose and is a plausible relative indicator of turned linkers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9b; S4.2, S4.3; S1; C-002
- **Would settle it:** Neutron or synchrotron diffraction on the same dosed states giving four-ring site occupancy, compared with the spectral share.
- **Summary:** A dose-dependent proxy for turned linkers is plausible; an absolute count of threading is not established.

### D-07: turned fractions at each dose

**Claim (verbatim).** "about an eighth of the linkers have turned by the third dose, and more than half by the sixth" (p. 4; S4.3)

**Internal evidence.** Inversion of share = 0.091 + 0.408 f gives 0.04, 0.13, 0.13, 0.31, 0.38, 0.60, 1.0, with prediction ranges of about ±0.1 (S4.3), which the main text does not give. A share of 0.143 (dose 2) is just above the unturned cells' spread (Fig. S5). The simulated cells' own ring counts (none up to 41 N2, S4.2) cannot test these values: they depend on packing (S5.4), and rings stay turned at 30 N2 when window molecules are present (S5.3).

**Literature.** No outside measurement.

**Alternatives.** Inhomogeneous loading; baseline differences between experiment (empty share 0.068) and model (intercept 0.091).

**Standard practice.** P-2, P-9, P-14.

**Strongest reading.** In the uMOF-MH calibration the turned fraction is small over the first three doses and roughly half by the sixth, each to about ±0.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S4.3; Fig. S5
- **Would settle it:** An independent structural determination of linker angle or site occupancy at doses 2–4.
- **Summary:** A rising turned fraction follows from one potential's calibration; the stated values carry about ±0.1 and the SI calls them illustrative.

### D-08: hydrogenous collapse as measured

**Claim (verbatim).** "in a fully turned framework the two bands collapse into one, exactly as measured, repeatedly and by different groups, for hydrogenous ZIF-8 saturated with nitrogen" (p. 4; Figs. S6, S7)

**Internal evidence.** Fig. S7a shows one main band at 299.5 cm−1 with a shoulder, from [25] data; the all-turned simulation gives 293.5.

**Literature.** Casco et al. [C-002, Fig. 1] show a changed, sharpened-upward 34–37 meV feature that still has a second, smaller maximum; its authors call it a change in relative intensity. [25] could be opened only as an abstract [C-005].

**Alternatives.** Merging can also follow from stiffening without ring turning.

**Standard practice.** P-8.

**Strongest reading.** Published hydrogenous spectra show the lower band losing intensity and a dominant upper band on N2 saturation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; C-002; C-005
- **Would settle it:** The two published data sets plotted together at matched conditions.
- **Summary:** One data set shown; the second source is only in part consistent with a single band.

### D-09: deuteration separates the band

**Check.** Fig. S6 and S7b,c: the same force constants give a separate 266–269 cm−1 band with D and none with H. [C-003] reports mass-induced redistribution for ZIF-8. The separation is shown by calculation plus the measured deuterated spectra; no H sample was dosed in this work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7; C-003
- **Summary:** Calculations and the measured deuterated spectra show the separation.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-06
- Registry changes made in this phase: none
