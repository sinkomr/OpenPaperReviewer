# Group B: Quantum oscillations and masses

### B-01: Oscillations up to 9 kT

**Claim (verbatim).** "The TDO signal exhibits well-defined quantum oscillations with multiple frequencies extending up to ∼9 kT." (Abstract; Figs. 3, 4)

**Internal evidence.** Ripples are visible in the raw trace (Fig. 3(a) inset) and in Fig. 3(c), and a peak near 9 kT appears at angles from −8 to 42 degrees (Fig. 4(b)). 'Well-defined' applies to this component and the 50 T oscillation; weaker peaks are treated under B-02.

**Literature.** Sources: no outside source needed.

**Alternatives.** Noise or FFT artefact: excluded for 9 kT by the raw-signal ripples and angular reproducibility.

**Standard practice.** Checklist P-4, P-11.

**Strongest reading.** Holds: oscillations with at least a low (about 50 T) and a high (about 9 kT) frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), 3(e), Fig. 4
- **Summary:** Fast oscillations are visible in the raw inset and subtracted traces, and the 9 kT peak recurs across angles.

### B-02: Six frequencies

**Claim (verbatim).** "In contrast, the high-field FFT spectrum reveals several additional frequencies at 775 T, 1.62 kT, 6.65 kT, 8.95 kT, and 17.61 kT." (Sec. III.B, p. 7; Fig. 3)

**Internal evidence.** The points in Fig. 3(e) are 0.27 kT apart, so 775 T is the third point from zero and corresponds to about three periods in the transformed interval; 1.62 kT to about six. This region also receives background residue and leakage from the 50 T oscillation, which has less than one period there. The second, 15-41.5 T window (p. 7: the components are also present there; Fig. 3(d)) shows small bumps near 0.9 and 1.6 kT on the falling tail of the 48 T peak, which supports that something is there, although the lower one sits about 0.1 kT above 775 T. No window function or second background order is shown. Fig. 3(c) shows a modulation of period about 0.0013 per tesla, so something is present near 750 T. 6.65 and 8.95 kT are many periods and also visible at other angles. No frequency has an uncertainty.

**Literature.** Sources: no outside source needed.

**Alternatives.** Residual of the third-order polynomial, leakage from the low frequency, or mixing (TDO torque-like interaction): none is excluded for 775 T and 1.62 kT.

**Standard practice.** Checklist P-2, P-4, P-7, P-11.

**Strongest reading.** 6.65 and 8.95 kT are established; 775 T and 1.62 kT are candidate features, seen in two field windows of one background-subtracted trace type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 3(d), 3(e); Fig. 4(b); Fig. 8(a)
- **Would settle it:** Redo the FFT for several background orders and field windows and show the low-frequency peaks are fixed.
- **Summary:** The high frequencies are credible; 775 T and 1.62 kT are 3 and 6 FFT points from zero; weak bumps in the wider window support them only partly, and background dependence is not shown.

### B-03: FFT field window

**Claim (verbatim).** "The resulting FFT spectra are presented in Figs. 3(d) and 3(e) for the 15–41.5 T and 30–41.5 T field windows, respectively." (Sec. III.B, p. 7)

**Internal evidence.** Delta(1/H) for 30–41.5 T is 1/30 − 1/41.5 = 0.00924 per tesla, so transform points are at most 1/0.00924 = 108 T apart (closer with zero padding, never wider). The plotted points are 0.27 ± 0.01 kT apart, implying Delta(1/H) ≈ 0.0037, that is about 36–41.5 T, which is also the range drawn in Fig. 3(c) (0.024–0.028). This step assumes the markers are the transform's own points. Independently of the markers, the trace in Fig. 3(c) ends inside its frame at 1/H = 0.0278 (36 T), so the plotted 30-41 T data cover only about 36-41.5 T.

**Literature.** Sources: no outside source needed.

**Alternatives.** Decimated plotting: possible and not stated.

**Standard practice.** Checklist P-6, P-9.

**Strongest reading.** The high-field spectrum comes from a high-field window; its stated limits are doubtful.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), 3(e)
- **Would settle it:** State the window, padding and taper used for each spectrum.
- **Summary:** A 30-41.5 T window allows points no farther apart than 108 T; Fig. 3(c) plots only about 36-41.5 T, and the 272 T point spacing of Fig. 3(e) matches that.

### B-04: High frequencies in related kagome metals

**Check.** [56] reports frequencies up to about 9000 T (C-010) and [58] near 9 kT (C-006). [59], ScV6Sn6, reports a highest frequency near 2.8 kT (C-007). [37], [54], [57], [60], [61] were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-010
- **Would settle it:** Drop [59] from this list.
- **Summary:** [56] and [58] report signals near 9 kT; [59] reports a highest frequency near 2.8 kT.

### B-05: Low-frequency branch angle independence

**Claim (verbatim).** "The low-frequency component persists over the entire angular range investigated, up to θ = 92◦, with its FFT peak remaining nearly unchanged in frequency." (Sec. III.B, p. 7; Fig. 4(b))

**Internal evidence.** In Fig. 4(b) the lowest peak is at the second or third point of a 272 T grid at most angles; at 8 degrees the largest peak is near 1.4 kT and at 92 degrees the spectrum has many peaks of similar size. Fig. 8(a) plots this branch between 530 and 760 T, about ±18 %, with 465 T at 67 degrees. A peak that stays at the same few transform points at all angles is also what background residue would give. At 32 degrees the wider-window spectrum of Fig. 5(b) shows no distinct peak near 680 T, although a weak one could be lost under the 59 T signal. In the authors' favour, Fig. 3(d) shows a small bump near 0.9 kT at 0 degrees in the 15-41.5 T window.

**Literature.** Sources: no outside source needed.

**Alternatives.** Background or leakage artefact (hypothesis): would be angle-independent; not excluded. A test is whether it moves with the window width.

**Standard practice.** Checklist P-7, P-11.

**Strongest reading.** A feature below 1 kT recurs at many angles; that it is one Fermi-surface orbit is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. 8(a)
- **Would settle it:** Show the branch is unchanged with a wider window and a different background.
- **Summary:** A peak below 1 kT is present at most angles, but it sits at 2-3 transform points and its extracted value varies from 530 to 760 T.

### B-06: Angular shift of 8.95 kT

**Claim (verbatim).** "the feature near 8.95 kT, indicated by the arrow in Fig. 4(b), can be resolved up to θ ≈ 42◦ and shifts systematically toward higher frequencies with increasing θ." (Sec. III.B, p. 7)

**Internal evidence.** Read from Fig. 4(b) (± 0.15 kT): 9.05 (−8°), 8.95 (0°), 9.1 (8°), 8.95 (12°), 7.85 (22°), 8.35 (27°), 8.9 (32°), 9.3 (42°). Fig. 8(b) shows the same dip. The shift is not systematic; it rises only from 22 to 42 degrees.

**Literature.** Sources: no outside source needed.

**Alternatives.** A different orbit tracked at 22° and 27° (the lower branch merging): possible, not discussed.

**Standard practice.** Checklist P-9.

**Strongest reading.** Resolved to 42°, rising from 22° to 42°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Fig. 8(b)
- **Would settle it:** Give the branch assignment at 17-27 degrees.
- **Summary:** The arrowed peak is about 9.0 kT up to 12 degrees, drops to 7.85 kT at 22 degrees and returns to 9.3 kT at 42.

### B-07: 17.61 kT as harmonic

**Check.** 17.61/8.95 = 1.97; 2 × 8.95 = 17.90, about one 0.27 kT step away. Worded as a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e), 4(b)
- **Summary:** Ratio 1.97, within about one transform point of 2; worded as a suggestion.

### B-08: Only one frequency at 32 degrees

**Check.** Fig. 4(b) at 32° has a strong peak near 8.9 kT, and Fig. 8 plots 32° points at about 9 kT, 680 T, 250 T and 160 T. The authors could mean the temperature-dependent data alone: Fig. 5(b), which extends to 1 kT, shows no distinct 680 T peak. It cannot show 9 kT, and Fig. 4 has that component at 32 degrees, so 'only' does not hold for this orientation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b), Fig. 8
- **Would settle it:** Say that only the 59 T component was analysed.
- **Summary:** Figs. 4(b) and 8 show about 9 kT and about 680 T at 32 degrees.

### B-09: 175 T as second harmonic

**Claim (verbatim).** "A small peak is observed at approximately twice the frequency of Fα, corresponding to the second harmonic of Fα." (Sec. III.B, p. 8)

**Internal evidence.** 175/59 = 2.97. In the 5 and 7 K spectra themselves the main maximum is at about 85 T, and 175 T is about twice that, but the paper assigns it to Fα = 59 T. It appears at 5 and 7 K and not as a distinct peak at 0.6 K, whereas a harmonic damps faster with temperature than its fundamental. Fig. 8(a) treats a branch near 150-170 T as a separate orbit.

**Literature.** Sources: no outside source needed.

**Alternatives.** A third harmonic: same temperature objection. An independent orbit or a background feature: possible.

**Standard practice.** Checklist P-5, P-9.

**Strongest reading.** There is a feature at 175 T in the 5 and 7 K spectra.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b) and caption
- **Would settle it:** Re-assign after transforming all temperatures over one window.
- **Summary:** The peak is at 175 T, three times 59 T, not twice.

### B-10: LK description of amplitude

**Claim (verbatim).** "The measured amplitude is well described by the thermal damping term of the LK expression." (Sec. III.B, p. 9; Fig. 5(b) inset)

**Internal evidence.** A refit of values read from the inset gives m* = 0.63 me, matching the paper. With m* = 0.64 at 30 T the curve gives 0.68 at 5 K against 0.50 measured, and 0.09 at 15 K against 0.155: residuals several times the reading error. In Fig. 5(a) the traces end at different 1/H, and in Fig. 5(b) the main peak moves from 55-60 T (0.6, 1.6 K) to about 85 T (5, 7 K).

**Literature.** Sources: no outside source needed.

**Alternatives.** Changing background with temperature (the sample is paramagnetic with large Ho moments above 2.4 K): likely contributor, not excluded.

**Standard practice.** Checklist P-7, P-12.

**Strongest reading.** Amplitude falls with temperature roughly as LK predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), 5(b)
- **Would settle it:** Fit amplitudes obtained with one window and background at all temperatures, and show residuals.
- **Summary:** The trend follows LK, but points depart by up to 0.18 of the zero-temperature amplitude and the spectra use different field ranges.

### B-11: Effective mass value

**Claim (verbatim).** "The fit yields an effective mass of m∗ = 0.64(6)me, where me is the free-electron mass." (Sec. III.B, p. 9)

**Internal evidence.** Refit of read points: 0.63 me with all nine; 0.73 using T ≤ 7 K; 0.58-0.70 dropping single points. The frequency shift with temperature (B-10) adds uncertainty that is not quantified. No Dingle temperature is reported.

**Literature.** Sources: no outside source needed.

**Alternatives.** Background artefacts altering amplitudes.

**Standard practice.** Checklist P-2, P-12.

**Strongest reading.** m* is a few tenths to about 0.7 me for the 59 T orbit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Same as B-10.
- **Summary:** A light mass of order 0.6-0.7 me follows; the 10 % error omits systematic effects of at least that size.

### B-12: Geometry and masses determined

**Claim (verbatim).** "Angular- and temperature-dependent measurements are used to determine the Fermi-surface geometry and cyclotron effective masses, respectively." (Abstract)

**Internal evidence.** A single mass, 0.64 me for the 59 T orbit, is given. No mass is reported for 6.65, 8.95 kT or the other branches, although abstract and conclusions say 'masses'. No dimensionality or shape is extracted from the angle dependence; it is compared with DFT (D-01 to D-03). Page 7 argues only qualitatively that the low- and high-frequency orbits differ in geometry.

**Literature.** Sources: no outside source needed.

**Alternatives.** None; this is a matter of what is reported.

**Standard practice.** Checklist P-8.

**Strongest reading.** Angle dependence was measured to 42° for the high branch and one orbit's mass was estimated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, 8; Sec. IV
- **Would settle it:** Report masses for the high-frequency branches or say 'one mass'.
- **Summary:** Only one effective mass is reported, and the geometry is not derived from the angle data but compared with calculation.

### B-13: Mass within literature range

**Claim (verbatim).** "This value falls within the range of effective masses reported for low-frequency quantum oscillations in other 166 kagome compounds" (Sec. III.B, p. 9)

**Check.** The values the sentence lists are 0.36, 0.19, 0.19 and 0.10-0.14 me; 0.64 is 1.8 times the largest (with the LuV6Sn6 value of 0.29, B-14, still outside). The list is introduced by 'including', so it need not be complete: [56] also reports 0.79 me at 1470 T and 1.21 me at 850 T (C-010). Those orbits are 14 to 25 times larger than the 59 T orbit, and whether they count as 'low-frequency' is not defined. The evidence offered does not show the statement, and the opened sources do not strictly exclude it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-006; C-007; C-008; C-010
- **Would settle it:** Cite a low-frequency mass of 0.64 me or more, or say the mass is heavier than those listed.
- **Summary:** All listed values (0.10 to 0.36 me) lie below 0.64 me; heavier masses in [56] belong to much higher frequencies.

### B-14: LuV6Sn6 mass

**Check.** [58], read as the accepted manuscript on OSTI (published version not opened), states m*α = 0.29 m0 for the α-orbit at 12 T (C-006); no 0.19 appears. The 0.19 me at 77 T for ScV6Sn6 is correct (C-007), as is 0.36 me at 95 T in GdV6Sn6 (C-010).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Check the published value.
- **Summary:** The accepted manuscript of [58] gives 0.29 me for the 12 T orbit.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06, B-09
- Registry changes made in this phase: none
