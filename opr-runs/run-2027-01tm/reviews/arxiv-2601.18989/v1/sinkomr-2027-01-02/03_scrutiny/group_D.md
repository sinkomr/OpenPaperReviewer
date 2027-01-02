# Phase 3: Group D, Quantum oscillations and Weyl interpretation

### D-01: A second frequency appears at low Mn

**Claim (verbatim).** "With just 0.5% Mn, the main oscillation peak splits into two peaks. For 1.9% Mn, the second peak is even more distinct" (p.7; Fig. 4e; abstract 'emergence of a second quantum oscillation frequency')

**Internal evidence.** Fig. 4e: arrows at 12.8 and 19.3 T (0.5 %) and 12.8 and 21.3 T (1.9 %). Separations 6.5 and 8.5 T compare with a full width at half maximum of about 7.5 T for the single peak of the undoped film (measured from the panel). At 0.5 % the 12.8 T maximum, about 0.3 of the main one, is about as tall as the unarrowed 36 T feature (0.30 against 0.29). The plotted maxima are separated by clear dips, and the one undoped film shows a single maximum. The field window, window function, padding and polynomial are not given, and raw H-parallel-I data and derivatives are not shown.

**Literature.** Zhao et al. [C-003] found two frequencies (43 and 54 T) in undoped Cd3As2 crystals at one field orientation and ascribed them to nested ellipsoids, so a second frequency is not specific to Mn (their densities are far higher).

**Alternatives.** Polynomial-background residue and window side lobes in a second derivative; interference in a short record; two regions of different density; a film-to-film difference. The 0.4 % film, measured (Fig. 4c,d), is not in Fig. 4e.

**Standard practice.** Showing raw oscillations, varying window and background, and a two-frequency fit with uncertainties (P-4, P-7, P-10).

**Strongest reading.** The 0.5 and 1.9 % films give two FFT maxima under the processing used; robustness and a Mn origin are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-003
- **Would settle it:** Raw d2rho/dH2 against 1/H with two-frequency fits over varied windows, including the 0.4 % film and a second undoped film.
- **Summary:** Two maxima are plotted for two films, at a separation comparable to the FFT peak width.

### D-02: Shoulders are harmonics

**Check.** At 0.5 % a maximum at 36 +/- 1 T sits near 2 x 19.3 = 38.6 or 3 x 12.8 = 38.4 T, and is about as tall as the 12.8 T maximum counted as a bulk frequency. No phase, temperature or amplitude analysis identifies harmonics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Temperature dependence of each FFT feature.
- **Summary:** No harmonic test is shown; the 0.5 % feature at 36 T is not small relative to the claimed partner.

### D-03: Broadening above 3.1 %

**Check.** Half-maximum widths measured on the panel (+/-1 T): 0 %: 7.5; 3.1 %: 12; 5.4 %: 8.5; 8.3 %: 8 T. One maximum is seen in each of the last three, but only 3.1 % is clearly broadened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Widths against field window for each film.
- **Summary:** The 3.1 % peak is broad; the 5.4 and 8.3 % peaks are about as narrow as the undoped one.

### D-04: Aligned Mn splits Dirac points into nested surfaces

**Claim (verbatim).** "We hypothesize here that partial ferromagnetic alignment of Mn ions in these films splits the Dirac points, producing two nested Fermi surfaces" (p.7)

**Internal evidence.** Stated as a hypothesis. Tests from the paper's numbers: (i) moment: see D-06. (ii) Carrier count (calculation, spherical spin-resolved pockets, two Dirac nodes): frequencies 12.8/19.3 T hold 7.4e17 cm-3 against a Hall value of 3.5e17 (the same estimate already gives 1.5 times Hall for the undoped film); at fixed anisotropy the split pair should satisfy F1^1.5+F2^1.5 = 2 F0^1.5 with F0 = 15 T x (n/4.5)^(2/3), but the 0.5 % pair exceeds this by about 45 % and the 1.9 % pair by about 20 % (reading and Hall-density errors of about 10 % each leave the first significant). (iii) Resolution: see D-01.

**Literature.** The splitting of Dirac into Weyl points by an aligned Mn moment is predicted [C-001]; a Zeeman field alone does the same in that model.

**Alternatives.** Applied-field Zeeman splitting of pristine Cd3As2, inversion-breaking or Lifshitz-region two-pocket surfaces [C-003], processing artefact, inhomogeneity.

**Standard practice.** Angle dependence, an undoped replicate and Mn-independent controls (P-3, P-10).

**Strongest reading.** A hypothesis compatible with the direction of theory, not yet tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,e; C-001; C-003
- **Would settle it:** Angle-resolved SdH on 0, 0.5 and 1.9 % films: the splitting should follow M(H) and Mn content.
- **Summary:** The moment budget, carrier count and FFT resolution do not yet support this reading.

### D-05: Zeeman energy from frequency ratio

**Claim (verbatim).** "we calculate that a Zeeman energy of 22-29 meV is needed to reproduce the ellipsoid surfaces consistent with the measured split oscillation frequencies" (p.7; SI Note 3)

**Internal evidence.** Fig. S3e: ratio 1.50 crosses the 60 meV curve near 22 meV; 1.67 crosses between the 60 and 80 meV curves near 29 meV for 67 meV. Reading errors of +/-1 T on each frequency give a ratio of 1.50 +/- 0.14, or roughly 17-27 meV (calculation), and the curves depend strongly on chemical potential.

**Literature.** Model as in [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Uncertainties propagated from frequencies and chemical potential (P-2).

**Strongest reading.** Within the k.p model and if both maxima are Weyl-split bulk pockets, Zeeman energies of a few tens of meV would be needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3e
- **Would settle it:** Error propagation on the ratio and mu.
- **Summary:** The values follow from Fig. S3e for the chosen chemical potential but carry large uncertainty.

### D-06: Implied moment agrees with magnetization

**Claim (verbatim).** "This would theoretically correspond to ferromagnetic alignment of Mn ions carrying 1.8-2.4 µB each, in agreement with figure 3b" (p.7; SI Note 3)

**Internal evidence.** SI converts E to moment as (E/72 meV) x 5.92 muB. The 72 meV refers to 2 % Mn fully aligned [C-001] (one Mn in 48 sites, 5.0 muB). The exchange splitting scales with Mn magnetization, i.e. concentration x moment (virtual-crystal, molecular-field [C-002]; [C-001] also says the contribution depends on doping). Calculation: full alignment gives 72 x 0.5/2.08 = 17 meV at 0.5 % and 72 x 1.9/2.08 = 66 meV at 1.9 %. So 22 meV at 0.5 % needs 5 x 22/17.3 = 6.4 muB per Mn, if all of it is Mn exchange as SI Note 3 assumes,, above the 5 muB maximum; 29 meV at 1.9 % needs 2.2 muB.

**Literature.** C-001 and C-002 as above.

**Alternatives.** Fields of the oscillations (up to 31 T) exceed the 1 T of Fig. 3, so the moment there could be larger than 0.6 muB; this does not help the 0.5 % case, which is impossible even at saturation. The one dilute point in Fig. 3b (0.33 %, 2.5 muB, range 1-4) matches 1.8-2.4 only without concentration scaling. Pristine Zeeman splitting could supply part of the energy, but then it is not evidence for Mn.

**Standard practice.** M(H) to the field range of the oscillations (P-11).

**Strongest reading.** At 1.9 % the required 2.2 muB is not excluded at high field but is not what Fig. 3b shows (0.6 +/- 0.2 at 1 T); the 0.5 % splitting cannot be Mn exchange alone if the 72 meV/2 % calibration holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, SI Note 3; C-001; C-002
- **Would settle it:** Redo the conversion with concentration scaling and measure M to 30 T.
- **Summary:** Fig. 3b gives 0.6 muB at 1.9 %, and for 0.5 % the required splitting exceeds what fully aligned Mn can give.

### D-07: Applied field emulates 2 % Mn

**Check.** Ness et al. [C-001]: 6 mRy (72.2 meV) gives bands with strong resemblance to the 1-in-48 Mn cell, apart from an apparent gap explained by a slightly canted field. Moments there are ferromagnetically aligned.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited calculation says so, as a strong resemblance.

### D-08: Preliminary evidence for a Weyl-consistent change

**Claim (verbatim).** "provide preliminary evidence of Mn-induced changes in the electronic structure that are consistent with a Weyl phase" (Abstract; Sec. 3, 4)

**Internal evidence.** The wording is hedged, and the Discussion says the signature 'is not definitive on its own'. What is shown: M(H) changes with Mn; two FFT maxima in the 0.5 and 1.9 % films and one at 0, 3.1, 5.4, 8.3 %. The link fails quantitative checks (D-04, D-06) and the resolution and reproducibility tests are missing (D-01). No anomalous Hall, angle dependence or negative magnetoresistance result is offered.

**Literature.** Theory predicts the Dirac-to-Weyl splitting [C-001]; undoped Cd3As2 can also show two frequencies [C-003].

**Alternatives.** As in D-01 and D-04.

**Standard practice.** An independent probe and an undoped control at matched density (P-3, P-5).

**Strongest reading.** Two low-doped films show two FFT maxima that a Weyl splitting could in principle produce; Mn origin is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, D-04
- **Basis:** paper: Figs. 3, 4e; C-001; C-003
- **Would settle it:** Angle- and field-resolved SdH correlated with M(H), or ARPES.
- **Summary:** The data show two FFT maxima and changing magnetization, not that Mn caused a Weyl-type change.

### D-09: Mn clearly alters electronic properties

**Check.** The mobility fall (C-06) supports the general statement; it does not speak to topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Mobility falls clearly at high Mn content.

### D-10: Second frequency seen in rho_xy

**Check.** Fig. 4e and its caption, and p.6-7, give the FFT of the second derivative of rho_xx for H parallel to I. No rho_xy frequency analysis is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; p.7
- **Would settle it:** Correct to rho_xx or show the rho_xy analysis.
- **Summary:** The FFT analysis uses rho_xx, not rho_xy.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
