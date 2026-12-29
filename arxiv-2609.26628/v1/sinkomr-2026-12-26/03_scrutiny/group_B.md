# Group B: structure (XRD, Raman)

### B-01: Sequence of structural transitions

**Claim (verbatim).** "a sequence of pressure-induced structural transitions, from cubic 𝑃𝑚3ˉ𝑚 to 𝐼𝑚3ˉ followed by the emergence of a rhombohedral 𝑅3ˉ𝑐 phase" (Abstract)

**Internal evidence.** Run 1 (methanol-ethanol, Fig. 2a) and run 2 (neon, Fig. s1) both show Pm-3m/Im-3, then coexistence, then R-3c. Onsets differ (about 10.8 and 13.2 GPa; single phase from 18 and 29 GPa), which the text states.

**Literature.** Shan et al. index the same sequence up to 30 GPa [C-001]. The neutron study [4] attributes R-3c below 15 GPa to beam damage [C-003]; that concerns the onset pressure, not the existence of R-3c above 16 GPa.

**Alternatives.** Beam-induced transformation or nonhydrostatic stress could move the onset; see B-04.

**Standard practice.** Rietveld refinement with atom positions for the key phase (Table S1) and two media (P-17) is normal practice.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, s1, Table S1; C-001
- **Summary:** Two powder XRD runs with different media, and independent prior work, show this sequence.

### B-02: Phase ranges in run 1

**Check.** Fig. 2a shows no Im-3 marker peaks from 18 to 32 GPa. Run 2 (Fig. s1) keeps coexistence to 26.3 GPa, so the range holds for run 1 only, which the paper states on p. 21.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. s1
- **Summary:** Run 1 patterns show this; run 2 places the single-phase region higher, as the text notes.

### B-03: Space-group number

**Check.** Fig. 3, Table S1 and the computational text give R-3c as No. 167.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 7 versus Table S1 and Fig. 3 caption
- **Would settle it:** Correct the number.
- **Summary:** The paper gives R-3c as #167 everywhere else, including Table S1; #161 is R3c.

### B-04: Rejection of the radiation-damage explanation

**Claim (verbatim).** "Our data is not consistent with this scenario, in fact the main reflections of 𝐼𝑚3ˉ phase decrease in intensity above ~10 GPa and completely vanish above 16 GPa" (Results, p. 7)

**Internal evidence.** The vanishing of Im-3 reflections would also occur if the beam induced the transformation. No exposure series, fresh-spot comparison or flux variation is reported. Absence of broadening is stated, not shown as widths.

**Literature.** [4] reports Im-3 stable to at least 15 GPa and calls R-3c there an artifact [C-003]. Shan et al. also see R-3c by synchrotron XRD [C-001].

**Alternatives.** Beam damage; nonhydrostatic stress in the media (run 2, neon, gives different boundaries).

**Standard practice.** A dose test on a fresh spot (P-18).

**Strongest reading.** R-3c is the observed phase at higher pressures in both runs; the onset pressure under beam-free conditions is not settled by these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 2a, Fig. s1; C-003
- **Would settle it:** Exposure-time series at 12 GPa on fresh spots.
- **Summary:** R-3c above 16 GPa is well seen, but no dose-dependence test excludes beam influence on the onset pressure.

### B-05: Refined rotation angle plotted in Fig. 2

**Claim (verbatim).** "with the rotation angle θ increasing from 12 to 25 deg between 8 GPa and 25 GPa." (Fig. 2c caption; Fig. 2d, Fig. 1c)

**Internal evidence.** Recomputed from Table S1 (a = 4.613 Å, c = 13.100 Å, O at (1/3, 0.345(6), 5/12), Re at (0,0,1/2)): Re-O = 1.908 Å; Re-O-Re = 128.9°. For rigid a⁻a⁻a⁻ rotation by ω, cos(Re-O-Re) = 1/3 - (4/3)cos²ω, so ω = 31.9° (30.9-32.8° for y = 0.339-0.351). The lattice-parameter estimate arccos(√6 a/c) = 30.4° agrees. The plotted 25.5° equals (180° - 128.9°)/2, a relation that holds for a single-axis tilt, not for rotation about [111].

**Literature.** Shan et al. report 25-30° in this phase from a/c [C-001].

**Alternatives.** A different refinement than Table S1 could underlie Fig. 2d; the paper names no other at 25 GPa, and the match to (180° - α)/2 is exact to reading error (±0.5°).

**Standard practice.** Plotted derived angles follow from the tabulated coordinates (P-25).

**Strongest reading.** At 25 GPa the refined structure and the lattice parameters agree on a rotation of about 30-32°, which is what the text (p. 7) says; correcting the plotted values leaves that conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 2c,d
- **Would settle it:** Publish refined coordinates at each pressure and recompute θref with the rhombohedral formula.
- **Summary:** The refined coordinates in Table S1 give a 31.9° rotation and a 128.9° Re-O-Re angle at 25.2 GPa, not 25°.

### B-06: θref against θlat and saturation near 30°

**Claim (verbatim).** "whereas θref obtained directly from the refined structures remains nearly pressure independent, staying close to ~30° within the uncertainty of the refinement." (Results, p. 7)

**Internal evidence.** Read from Fig. 2d (±0.5°): θref = 30.8 (18 GPa), 22.5 (20), 25.6 (25), 24.4 (30), 25.1 (32). These do not sit at 30° within the drawn error bars. If they were formed as (180° - α)/2 (B-05), the rigid-rotation values from the same angles α are about 39, 28, 32, 30 and 31°, much closer to the text from 20 GPa up. The Table S1 coordinates give 31.9° (B-05), which supports the text rather than the figure. The 18 GPa point is not consistent with its neighbours under either formula.

**Literature.** Not needed.

**Alternatives.** Wrong conversion formula in the figure (B-05).

**Standard practice.** Text and figure give the same value (P-6).

**Strongest reading.** Rotation is near 30° at 25 GPa; pressure independence over 20-32 GPa needs corrected values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Table S1
- **Would settle it:** Corrected Fig. 2d.
- **Summary:** True of the Table S1 structure at 25 GPa, but the plotted θref at 20-32 GPa is 22.5-25.5°, not about 30°.

### B-07: Fitted bulk moduli

**Check.** Fig. s2 gives B0 = 46.0 and 47.5 GPa (R-3c) against 66.1 and 72.8 GPa (Im-3). No uncertainties or parameter correlations are given (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. s2
- **Summary:** The fit values in Fig. s2 are as stated; they carry no uncertainties.

### B-08: Enhanced compressibility of R-3c

**Claim (verbatim).** "suggesting enhanced compressibility of the rhombohedral phase." (Results, p. 13; SI p. 33)

**Internal evidence.** B(P) from the third-order Birch-Murnaghan parameters in Fig. s2. Run 1: B(Im-3)/B(R-3c) = 88/88 GPa at 10 GPa, 94/99 at 13, 103/118 at 18. Run 2: 79/95 at 10, 77/108 at 13, 68/130 at 18. B0 extrapolates two different pressure windows to zero pressure and is strongly correlated with B0' and V0 (V0 of R-3c comes out above that of Im-3 in run 1).

**Literature.** Not needed: arithmetic on the paper's parameters.

**Alternatives.** Fit-parameter correlation over narrow ranges.

**Standard practice.** Compressibilities are compared at a common pressure (P-18).

**Strongest reading.** The two phases have different fitted zero-pressure parameters; R-3c is not shown to be softer where either phase exists.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. s2a,b fit parameters
- **Would settle it:** B(P) with uncertainties for both phases over the coexistence range.
- **Summary:** At equal pressure the paper's own fit parameters give R-3c a bulk modulus equal to or larger than that of Im-3.

### B-09: Enhanced mode Grüneisen parameters

**Claim (verbatim).** "the overall enhancement of γ in the 𝑅3ˉ𝑐 phase demonstrates that these low-frequency modes become more sensitive to lattice compression" (SI p. 33; Fig. s2c,d)

**Internal evidence.** Read from Fig. s2c,d (±0.2): A-type mode, R-3c 0.1-1.8 up to 18 GPa and 0.2-0.7 at 26-34 GPa; Im-3 3.1-3.9 below 6 GPa, 2.2 at 10. E mode, R-3c 0.5-2; Im-3 6.6 at 5 GPa, 3.7 at 10. γ was formed with a constant B0 per phase, not B(P).

**Literature.** Not needed.

**Alternatives.** Mode assignment errors in coexistence (stated by the paper).

**Standard practice.** γ uses the modulus at the pressure of the frequency derivative (P-18).

**Strongest reading.** Within the coexistence range a few R-3c points exceed Im-3 points at the same pressure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. s2c,d
- **Would settle it:** Recompute γ with B(P).
- **Summary:** Fig. s2 shows no overall enhancement: above 25 GPa γ(R-3c) is about 0.2-0.7, below most Im-3 values.

### B-10: Raman agrees with XRD

**Claim (verbatim).** "the pressure-induced evolution of first-order Raman-active phonon modes in ReO3 agrees well with the multi-step structural phase transitions shown by PXRD results." (Results, p. 12)

**Internal evidence.** New modes at 2.6 GPa, splitting by 9.8-11.7 GPa, a two-band spectrum at 26.5-33.6 GPa and a changed spectrum at 47 GPa. There is no spectrum between 33.6 and 47 GPa. The paper labels Im-3 modes A1g and A2g, labels that do not exist in point group m-3; this does not affect the qualitative match. Mode assignments are offered as tentative.

**Literature.** The abstract of [4] reports Raman data on its Im-3 phase [C-003]; the mode frequencies were not available to compare.

**Alternatives.** Pressure gradients and different media.

**Standard practice.** Spectra are shown for each regime.

**Strongest reading.** As claimed, qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Changes appear near 2.6, 10 and between 34 and 47 GPa, matching the XRD regimes qualitatively.

### B-11: Inversion symmetry of the candidate high-pressure groups

**Check.** The symbol P2/c itself (two-fold axis with a perpendicular glide) implies an inversion centre; the paper's mP16 model is this group. The statement is used only to explain why no mode assignment is attempted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 (mP16-P2/c, No. 13)
- **Would settle it:** Correct the sentence.
- **Summary:** P2/c belongs to point group 2/m, which contains inversion; only R32 lacks it.

### B-12: Structural transition above 35-40 GPa

**Claim (verbatim).** "Upon further compression above ~35-40 GPa, powder X-ray diffraction results indicate a symmetry-lowering structural transition." (Abstract)

**Internal evidence.** Run 1 shows changes from 34.3 GPa; run 2 shows R-3c plus a new phase from 39.1 to 48.1 GPa and the new phase alone from 50 GPa.

**Literature.** Shan et al. report new peaks at 36.1 GPa [C-001].

**Alternatives.** Stress broadening alone would not create the new low-angle reflection seen in Fig. s1.

**Standard practice.** Two runs, two media.

**Strongest reading.** A new phase appears; its symmetry is not established (B-13).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, s1; C-001
- **Summary:** Both runs show new and vanishing reflections; prior work sees a transition near 39 GPa.

### B-13: R32-like description of the high-pressure phase

**Claim (verbatim).** "Whereas the experimental diffraction patterns can be best described by a rhombohedral-derived 𝑅32-like average distortion with effective enlargement of the crystallographic unit cell" (Abstract; Results p. 8; Conclusions p. 22)

**Internal evidence.** Table S2, R32 (L1): a = 9.876(5) Å, c = 26.632(6) Å at 55 GPa, V = (√3/2)a²c = 2249 Å³. Doubling every R-3c axis (Z = 6) gives Z = 48, so V/Z = 46.9 Å³. The same paper gives 40.2 Å³ at 25.2 GPa (Table S1) and about 37.4 Å³ at 37 GPa (Fig. s2b). The volume therefore rises by 25% on compression from 37 to 55 GPa. The other rhombohedral rows give 40.5 and 38.7 Å³, also above the 37 GPa value. The P2/c row gives 125.8/4 = 31.5 Å³, which is sensible. The lowest Rw (3.6%) belongs to the cell with the most reflections; a Le Bail fit uses free intensities and does not test atom positions. The strongest reflection moves to higher angle from 37 to 55 GPa (Fig. s1), as compression requires.

**Literature.** Shan et al. call the phase rhombohedral-II, R3c in their notation, without the cell tested here [C-002].

**Alternatives.** A typing error in a (8.876 for 9.876) would still give 37.9 Å³, above the 37 GPa volume. Indexing a multiphase or stress-broadened pattern with a large cell can give a low Rw by chance.

**Standard practice.** A proposed cell is checked for a plausible volume per formula unit, and atoms are refined or at least placed (P-19). Neither is done.

**Strongest reading.** A new phase appears and its pattern has not been reliably indexed; a large enough cell can reproduce the peak positions.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table S2; Table S1; Fig. s2b
- **Would settle it:** Re-index the 55 GPa pattern with a volume constraint, then Rietveld refinement of any surviving model, and a corrected Table S2.
- **Summary:** The fitted R32 cell is larger per formula unit than the R-3c cell at 25 GPa, which is impossible for a phase at 55 GPa.

### B-14: P2/c fit of the 55 GPa pattern

**Check.** The fit tests peak positions only, and visible residuals remain in Fig. s4; the fitted cell is not compared with the DFT cell. As the narrow statement 'can reasonably be fitted' it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. s4; Table S2
- **Summary:** A Le Bail fit with a physically sensible cell volume (31.5 Å³ per formula unit) reaches Rw 4.9%.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-12, B-13
- Registry changes made in this phase: none
