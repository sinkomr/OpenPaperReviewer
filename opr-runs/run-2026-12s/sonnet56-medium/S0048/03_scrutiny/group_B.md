# Group B

### B-01: mode count

**Check.** Table S1 lists 19 modes up to 607.6 cm-1, consistent with 17A+19B minus acoustic modes and incomplete visibility. Assignments follow ref. 28 [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 19 modes are tabulated.

### B-02: no structural transition

**Check.** Fig. S4 shows no new strong peaks on cooling. A lack of new Raman peaks suggests, but cannot exclude, a transition; the claim is worded as a suggestion. Nguyen et al. report that the Raman spectrum correlates with the magnetic transition [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No new strong peaks appear in the stacked spectra.

### B-03: softening on warming

**Check.** Most modes soften on warming (Figs. 2c-f, S5). B1, B2 and B3 instead harden from 4 K to about 100 K (Figs. 2a,b, S5) before softening, and part of the A3 softening is itself attributed to spin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, S5
- **Would settle it:** Reword to state the exceptions.
- **Summary:** Three low-frequency modes harden on warming below 100 K.

### B-04: onset of anharmonic departure

**Claim (verbatim).** "The fit matches well up to 130 K, while a significant deviation from the anharmonic behaviour is observed below ~130 K, along with a sudden change at TN (40 K)." (Sec. 3B, Fig. 2)

**Internal evidence.** Above 120 K the curves follow the data (Figs. 2, S5). Departures set in differently: B1, B3 near 90-100 K, A3 by about 120 K, B4 near 100 K, A8 and A9 near TN. "Sudden change at TN" is not visible in B1 or B3, which vary smoothly through 40 K. The text says the fit matches "up to 130 K" and deviates "below ~130 K". The fit window, omega(0) and A are not reported (P-10).

**Literature.** Fas et al. attribute shifts above TN mainly to lattice changes for the lines their calculation follows, not for the line near 184 cm-1 (A3) [C-001].

**Alternatives.** The departure temperature of a small shift depends on the fit window and the baseline form.

**Standard practice.** Residuals with uncertainties and a stated window are needed (P-14, P-15).

**Strongest reading.** Several modes leave a high-temperature three-phonon extrapolation below about 90-120 K, others only near TN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S5, S6
- **Would settle it:** Residuals against a baseline fitted on stated windows, with uncertainties.
- **Summary:** Departures are mode-dependent with no common 130 K onset or uniform step at TN.

### B-05: spin-phonon coupling up to T*

**Claim (verbatim).** "Temperature-dependent Raman spectroscopy reveals spin-phonon coupling persisting up to T* (~120 K)" (Abstract, sentence 2)

**Internal evidence.** Fig. S6 residuals are near zero above about 100 K and grow below it for several modes; A3 reaches about 3.9 cm-1. The shifts of the other modes are 0.2-2 cm-1. The link to spin rests on the departure from an extrapolated three-phonon law. The spin model (Eq. 3) vanishes at TN, yet the fits are drawn to about 100 K (B-09).

**Literature.** Fas et al. conclude from XRD and DFT that shifts above TN are primarily structural; their calculation does not reproduce the 184 cm-1 (A3) line, and their field-dependent shift of the 410 cm-1 (A8) line follows the susceptibility up to 150 K [C-001]. Neutron mPDF supports in-chain correlations to about 100 K [C-005]; Pandey et al. report a spin-phonon anomaly in a P-S mode [C-008].

**Alternatives.** Quasi-harmonic (lattice-parameter) shifts, including the anomalous b axis, and the choice of baseline window both produce departures. Nothing in the paper separates these from spin correlation; no lattice term or field dependence is used.

**Standard practice.** P-15: a spin assignment above TN normally subtracts a lattice contribution or ties the residual to measured spin correlations.

**Strongest reading.** Phonon anomalies extend above TN, to roughly 100 K in several modes. A spin origin is plausible (correlations, mode pattern, the failure of lattice parameters to explain A3) but not isolated, and 120 K is not a measured onset. A field-induced shift in the paramagnet does not by itself show short-range correlation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S6; C-001; C-005
- **Would settle it:** Baseline including the measured lattice-parameter (Gruneisen) term, and correlation of residuals with <Si.Sj>(T).
- **Summary:** Anomalies above TN are shown; their spin origin and 120 K limit are not.

### B-06: local lattice distortion

**Claim (verbatim).** "concomitant with local lattice distortion." (Abstract, sentence 2)

**Internal evidence.** No measurement of the local geometry is presented. The paper's case (Sec. 5) is that Raman is itself a local probe, that CrS6 modes deviate (B-07), that the b parameter of ref. 29 is anomalous and that XAS differs between two temperatures (D-06). Raman shifts report force constants, which change with spin correlation without any change of bond geometry, and B-07 does not hold as written.

**Literature.** Fas et al. find the b minimum at 140 K in powder XRD, an average-structure quantity, and discuss magnetostriction, lattice dynamics and crystal-field effects as causes [C-001]. They report no local distortion.

**Alternatives.** Spin-phonon renormalisation without distortion, ordinary anisotropic thermal expansion, or both.

**Standard practice.** P-8: a local distortion claim needs a local structural probe (PDF, EXAFS, diffraction refinement of Cr-S lengths).

**Strongest reading.** The average b parameter behaves anomalously (literature) and several phonons are anomalous. No change in the CrS6 octahedra is measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 3B, Sec. 5, Fig. S8; C-001
- **Would settle it:** Temperature-dependent Cr-S bond lengths from X-ray PDF or EXAFS across 40-200 K.
- **Summary:** No measurement of the local geometry supports a distortion at T*.

### B-07: mode selectivity at T*

**Claim (verbatim).** "Importantly, only phonon modes involving CrS6 octahedral vibration showed strong changes at T*" (Sec. 5, Discussion)

**Internal evidence.** Fig. S5 modes assigned to P-S motion flatten below about 90-100 K: A4 by about 0.35 cm-1, B5 by about 0.25 and A10 (PS4 breathing) by about 0.2, compared with about 0.2 for B4 and 0.3 for B1, which are counted among the CrS6 modes. Table 1 gives A4 (0.11) and A10 (0.07) larger couplings than B4 (0.06).

**Literature.** Pandey et al. report an anomaly in the P-S rocking mode [C-008].

**Alternatives.** Mixed eigenvectors make a strict Cr/P split unlikely.

**Standard practice.** P-4: selectivity needs all modes compared with one criterion and uncertainties.

**Strongest reading.** The largest departures (A3, B3; A11 is unassigned) include CrS6 modes; departures setting in near 100 K are not confined to them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, S5 (A4, B5, A10); Table 1; Table S1
- **Would settle it:** A table of residual size and onset for all 19 modes.
- **Summary:** P-S modes in Fig. S5 depart below T* about as much as a CrS6 mode.

### B-08: linewidth anomaly

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*." (Sec. 3B (after Eq. 3), Fig. 3)

**Internal evidence.** B1, B3 (excess) and B4 (deficit) leave the curves gradually below about 120 K. A3 scatters by about 1.5 cm-1 around its curve from 80 to 300 K and falls only below about 70 K, so the mode with the largest shift shows no linewidth anomaly at T*. A8, stated to deviate only near TN, lies below its curve under about 60 K (Fig. 3e).

**Literature.** No outside source needed.

**Alternatives.** Fit-window dependence of the baseline.

**Standard practice.** P-13: A3 error bars of about 1.5 cm-1 cannot resolve a change at 120 K.

**Strongest reading.** Some low-frequency CrS6 modes show linewidth departures below about 100-120 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Residual plot per mode with a stated onset criterion.
- **Summary:** Holds for B modes, not for the A3 breathing mode.

### B-09: coupling constants

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode" (Sec. 3B, Table 1)

**Internal evidence.** Table 1 gives no uncertainties and Eq. 3 no gamma. Eq. 3 uses phi = 1-(T/TN)^gamma, zero at TN = 40 K, but Fig. S6 fit curves run to about 100 K (B1, B3, A3, B4, A6, A11). Because phi is at most 1, lambda should be at least |d|/2.25 for a 4 K residual d. That bound is B1 0.14 (table 0.105), B3 0.28 (0.25), A3 1.73 (1.375), B4 0.08 (0.06), A11 0.93 (0.75): the table lies below it. A6 (bound 0.34, table 0.49), A8 and A9 are compatible. Residuals are plotted as experiment minus fit although labelled the reverse. S = 3/2 is a per-ion spin, not "for the unit cell".

**Literature.** Eq. 3 form is cited to refs. 49-51, not opened here.

**Alternatives.** Baseline window changes d and so lambda.

**Standard practice.** P-5, P-14, P-16.

**Strongest reading.** Signs and order of magnitude of lambda; A3 and A11 are largest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Eq. 3, Fig. S6
- **Would settle it:** Fit parameters, order parameter actually used, and uncertainties.
- **Summary:** Fits run past TN, gamma is missing and several values fall below the residual-implied minimum.

### B-10: largest coupling in A3

**Claim (verbatim).** "Among all active Raman modes, the A3 mode associated with CrS6 octahedral breathing exhibits the largest spin-phonon coupling constant." (Sec. 6, Conclusion)

**Internal evidence.** A3 has the largest tabulated magnitude, 1.375 against 0.75 for A11, and its 4 K residual (about 3.9 cm-1) is the largest in Fig. S6. Only 12 of 19 modes are tabulated; the other seven show sub-cm-1 departures in Fig. S5. The A3 peak is visible in Fig. S4.

**Literature.** Nguyen et al. report a correlation between phonon modes and the magnetic transition [C-007], without naming A3 in the abstract.

**Alternatives.** A3 is weak and about 10 cm-1 wide at high temperature, which makes its baseline and position less certain than its ranking.

**Standard practice.** P-5.

**Strongest reading.** A3 shows the largest magnetic-temperature shift of the measured modes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Figs. 2c, S6
- **Summary:** A3 residual is several times that of most modes.

### B-11: anomalies at TN

**Check.** Figs. 2 and S5 show changes at TN in several modes; refs. 28 and 40 report magnetic-order sensitivity [C-007] [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Changes at TN agree with earlier reports.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
