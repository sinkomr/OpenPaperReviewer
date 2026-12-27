# Group B: Raman spectroscopy and spin-phonon coupling in CrPS4

### B-01: No new Raman modes

**Check.** The stack plots (Fig. S4, p. 19) show the same peaks at all temperatures; no extra peak is claimed or visible at the figure's resolution. The statement is limited to "suggesting"; an isostructural change would not give new modes anyway.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No new peaks in the stacked spectra; this does not exclude isostructural changes.

### B-02: CrS6-related modes deviate at T*, PS4 modes only at TN

**Claim (verbatim).** "Raman modes related to CrS6 octahedra showed deviation from anharmonic behaviour at T*, whereas modes related to PS4 tetrahedra (A8, A9) showed deviation at TN." (Sec. 3B, p. 5)

**Internal evidence.** Fig. 2 (p. 7): B1, B3, A3 and B4 leave the baseline from about 100-120 K (first departure at 100 K: B1 85.98 against a fit of 85.90 cm-1, ~0.08 cm-1; by 5 K the offsets are about -0.3, -0.6, +3.8 and -0.3 cm-1); A8 and A9 follow it down to ~TN and depart only below it. Fig. S5 (p. 21), re-read at 400-800 dpi in Phase 7: A5, B6 and A7 (Table S1: octahedra breathing, in-plane Cr-S) lie ~0.1-0.15 cm-1 below the baseline between ~45 and 100 K, as large as the onset in B1 and B3; B2 departs near 100 K; B7 shows at most a trace; the PS4 mode B5 lies 0.1-0.25 cm-1 below its baseline below ~100 K, so the contrast with PS4 modes is clean only for A8 and A9. The Phase-4 reading that A5, B6, A7 and B7 follow the baseline was not confirmed. All baselines are the same kind of curve, flat below ~40 K and extrapolated from T > ~120 K (the text says the fit "matches well up to 130 K", p. 5); no fit range or uncertainty is given. Onset departures are 0.1-0.2 cm-1, about one marker diameter.

**Literature.** Mode assignments are taken from [28] (not opened).

**Alternatives.** A lattice (thermal-expansion) anomaly would move several modes together (B-03).

**Standard practice.** Show all modes, state the fit range, and report which modes deviate, with uncertainty (P-22, P-27).

**Strongest reading.** B1, B3, A3, B4 and, by 0.1-0.15 cm-1, A5, B6 and A7 depart from the baseline below ~100-120 K, while A8 and A9 do not until ~TN. The split between CrS6 and PS4 modes is not clean (B5) and the onset departures are small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 p. 7; Fig. S5 p. 21; Table S1 pp. 19-20
- **Would settle it:** a table of all 19 modes with fit ranges, baseline parameters, and the departure at 120 K with uncertainty.
- **Summary:** Most Cr-related modes depart at 100-120 K and A8, A9 do not; the PS4 contrast is not clean (B5).

### B-03: Spin-phonon coupling persists up to T*

**Claim (verbatim).** "Raman spectroscopy reveals spin-phonon coupling persisting up to T* (~120 K)" (Abstract; Sec. 3B pp. 5-6)

**Internal evidence.** The inference is a departure from an anharmonic baseline (Eq. 1, 2) in several modes below about 100-130 K, plus a quantitative fit (Eq. 3, Table 1). The low-temperature departures are large (A3 +3.8, B3 -0.6, B1 -0.3 cm-1, Fig. 2) but their onset at 100-120 K is ~0.1 cm-1 (B-02). The fitted curves in Fig. S6 (p. 21, re-read in Phase 7) extend to ~95-100 K for B1, B3, A3, B4, A6 and A11 and to ~50 K for A8 and A9, whereas phi(T) = (1 - T/TN)^gamma in Eq. 3 vanishes at TN = 38 K and no gamma or range is given (B-05): the drawn curves are not the stated function above TN. The onset T* is defined by eye; it varies between 110 and 150 K across the paper's figures (Fig. 4a ~135 K, 4b and 5f ~150 K, Fig. 8 ~110 K).

**Literature.** Anharmonic model: Balkanski et al. (C-006, record verified only); [47]-[49] give the spin-phonon method (not opened). [29] (C-002; full text of its arXiv preprint opened in Phase 7) reports from powder XRD an anomalous b lattice parameter that decreases as T rises up to a minimum at 140 K, a cell-volume minimum at TN, and, from DFT with the measured lattice parameters, that "the observed temperature-induced shifts of the presented Raman modes above the TN are primarily of structural origin" (its modes X1-X4; below TN the spin term matters). The paper does not separate this lattice term.

**Alternatives.** (i) Quasi-harmonic contribution from the lattice anomaly: [29] indicates that a lattice anomaly alone shifts CrPS4 phonons above TN. (ii) A baseline whose range excludes the departure by construction; the paper gives no range. (iii) Laser heating (3-4 mW). Nothing in the paper excludes (i) or (iii).

**Standard practice.** A spin-phonon claim above TN would normally show a baseline fixed from a stated range above the onset, an objective onset (change-point) with uncertainty, a quasi-harmonic term from measured lattice parameters, and ideally a magnetic-field dependence (P-7, P-11, P-24, P-25, P-26).

**Strongest reading.** Several Cr-related modes (B1, B3, A3, B4, and weakly A5, B6, A7) deviate from an extrapolated anharmonic baseline starting at about 100-120 K, compatible with a spin- or lattice-related renormalisation setting in above TN. A spin-phonon origin and the specific temperature 120 K are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 2, S5, S6; Eq. 3, p. 6; C-002
- **Would settle it:** a field-dependent Raman measurement between 60 and 130 K, with a baseline including thermal expansion from measured lattice parameters.
- **Summary:** Phonon anomalies near 100-130 K are real in several modes; their spin origin and the sharp T* are not shown.

### B-04: Local isostructural distortion of the CrS6 octahedra

**Claim (verbatim).** "This suggests an isostructural distortion in CrS6 octahedra around T*." (Sec. 3B, p. 5; Discussion, p. 14)

**Internal evidence.** No direct structural probe at T* is in the paper: no temperature-dependent diffraction, EXAFS or pair distribution function. The evidence is indirect: Raman anomalies of some Cr-related modes (B-02), the cited b-lattice minimum [29], and Cr L-edge XAS at only two temperatures (Fig. S8). The abstract states "concomitant with local lattice distortion" without the hedge.

**Literature.** [29] (C-002; full text of its arXiv preprint opened in Phase 7): powder XRD gives an anomalous b parameter with a minimum at 140 K (the paper says ~130 K) and a volume minimum at TN. This supports a lattice anomaly in the 130-140 K region in the average structure; [29] ascribes it to "an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects", not to a CrS6 distortion. The published version was not opened. [59] (C-001, full text) reports Cr-Cr distance anomalies at TN, not near 120 K.

**Alternatives.** The Raman changes can come from a thermal-expansion anomaly or from a change of the sample's thermal state, without any change of octahedral geometry; XAS changes between room temperature and ~100 K can be thermal broadening.

**Standard practice.** Local-distortion claims are normally backed by a local structural probe at the relevant temperatures (P-13).

**Strongest reading.** The paper shows Raman and XAS changes that are compatible with the lattice anomaly cited from [29]; a specific distortion of CrS6 octahedra is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3B p. 5; Fig. S8 p. 23; C-001; C-002
- **Would settle it:** temperature-dependent single-crystal diffraction or EXAFS between 80 and 160 K giving Cr-S bond lengths.
- **Summary:** A lattice anomaly near 130-140 K is documented [29]; a local CrS6 distortion is inferred, not measured.

### B-05: Spin-phonon coupling constants in Table 1

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode" (Sec. 3B, p. 6)

**Internal evidence.** Table 1 (pp. 8-9) lists 12 of 19 observed modes, not "each". The values carry no unit and no uncertainty; gamma, the fit range and whether TN is fixed are not stated. The curves in Fig. S6 run to ~95-100 K (six modes) and ~50 K (A8, A9) while Eq. 3's phi(T) vanishes at 38 K (p. 6), so the plotted curves are not the stated function. Consistency check: phi(0) = 1, so lambda = -Delta omega(0) / S^2 with S^2 = 2.25. Reading the curve intercepts of Fig. S6 (400 dpi, +/- 0.05-0.1 cm-1): B1 -0.30, B3 -0.62, A3 +4.0, B4 -0.18, A6 -0.80, A8 +0.65, A9 +0.70, A11 -2.15 cm-1 imply lambda = 0.13, 0.28, -1.78, 0.08, 0.36, -0.29, -0.31, 0.96, against the listed 0.105, 0.25, -1.375, 0.06, 0.49, -0.26, -0.32, 0.75. The table is 20-25% below the figure for B1, A3, B4 and A11, within ~10% for B3, A8 and A9, and ~40% above for A6, differences larger than the reading uncertainty. The table cannot be reproduced from the figure.

**Literature.** The method is that of [47]-[51], not opened.

**Alternatives.** None for a table of fit values; the issue is reproducibility.

**Standard practice.** Report units, fit range, exponent and uncertainty for each fitted constant (P-3, P-4, P-26).

**Strongest reading.** For 12 modes, a fit with an unstated exponent and range gives numbers in the table; they cannot be compared between modes or with other materials without those details. The conclusions that coupling exists and that A3 is the largest of those listed do not depend on the exact values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1 pp. 8-9; Fig. S6 p. 21; Eq. 3 p. 6
- **Would settle it:** the fit table with gamma, range, unit and uncertainty for all 19 modes.
- **Summary:** Table 1 has 12 of 19 modes, no units or errors, and values 25% below to 40% above the Fig. S6 intercepts.

### B-06: A3 has the largest coupling

**Claim (verbatim).** "Among all active Raman modes, the A3 mode associated with CrS6 octahedral breathing exhibits the largest spin-phonon coupling constant." (Conclusion, p. 16)

**Internal evidence.** In Table 1, |lambda(A3)| = 1.375 is the largest of the 12 modes listed (A11 0.75, A6 0.49). Seven modes are not listed, so "among all" is not shown. Table S1 (p. 19) describes A3 as "In-plane Cr-S breathing", not octahedral breathing; the modes Table S1 calls octahedra breathing (A5, A6, B6) have small or no anomaly (Fig. S5) and lambda(A6) = 0.49. A3 sits at 177.4 cm-1 beside A2 (168.6 cm-1) and its width of ~6-10 cm-1 (Fig. 3c) with ~1.5 cm-1 error bars makes its peak position more fit-dependent. Its low-T hardening (~3.7 cm-1, Fig. 2c) is the largest.

**Literature.** Assignments from [28], not opened.

**Alternatives.** A large lambda for one overlapping mode can reflect fit correlation with A2.

**Standard practice.** Compare couplings across all modes with uncertainties (P-3, P-22).

**Strongest reading.** Among the 12 tabulated modes, A3 has the largest fitted |lambda|, with no stated uncertainty (it is also the largest of the eight modes plotted in Fig. S6). The sentence needs narrowing to the listed modes; no other conclusion depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Table 1 pp. 8-9; Table S1 p. 19
- **Would settle it:** the full table of couplings with uncertainties and a two-peak fit of A2/A3.
- **Summary:** Largest of 12 listed modes, not of all; the "octahedral breathing" label differs from Table S1.

### B-07: Linewidth deviations at T*

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*." (Sec. 3B, p. 6)

**Internal evidence.** Fig. 3 (p. 8): B1 widths lie above the baseline from about 100 K by ~0.1-0.2 cm-1 (error bars ~0.05-0.1); B3 similar; B4 widths fall below the baseline below ~120 K (e.g. 0.65 vs 0.97 cm-1 at 5 K); A3 widths scatter by more than their error bars (6-10 cm-1, error up to ~1.5) above TN without a clear change at 120 K. A8, A9 follow the baseline.

**Literature.** None specific.

**Alternatives.** Baseline fit range (as B-02); overlap of A2 and A3 for A3.

**Standard practice.** As B-03 (P-23, P-24).

**Strongest reading.** B1, B3 and B4 widths depart from the baseline by 0.1-0.3 cm-1 below about 100-120 K; the A3 width is too noisy to show a deviation at T*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 p. 8
- **Would settle it:** peak-fit uncertainties for all modes and a fit of A2 and A3 together.
- **Summary:** Small width departures in B1, B3, B4; A3 width too noisy.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
