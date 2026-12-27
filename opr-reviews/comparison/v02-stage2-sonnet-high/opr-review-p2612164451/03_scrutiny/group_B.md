# Group B: Resistivity

### B-01: Size of the resistivity drop with pO2

**Check.** Fig. 3a, read on the log plot (factor ≈ 1.5): at 300 K the films grown at 3×10^-4 and 3×10^-5 torr have ρ ≈ 1×10^-1 and 2.7×10^-4 Ω cm (×370, 2.6 orders); at 2 K, ≈ 3.3×10^-3 and 7×10^-8 Ω cm (×4.7×10^4, 4.7 orders). The text says "five-order-of-magnitude", the caption "four-order-of-magnitude": the first fits only the 2 K ratio, loosely, the second neither. The thickness of the two films is not stated. The effect is large either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 4 against Fig. 3a caption and plot
- **Summary:** A very large drop, 2.6 orders at 300 K and 4.7 at 2 K; the stated "five" and "four" differ.

### B-02: RRR from 31 to 3897

**Check.** Fig. 3a labels RRR = 31 and 3897; from the plotted curves: 0.1/3.3×10^-3 ≈ 30 and 2.7×10^-4/7×10^-8 ≈ 3900. A factor of 126 is "two orders". The RRR = 3897 film is the 8.3 nm film (Fig. 3c, 3d), which is not stated in the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted curves.

### B-03: Low-temperature resistivity "approximately 10^-8 Ω cm"

**Claim (verbatim).** "nominal low-temperature (2 K) resistivities four orders of magnitude smaller, reaching approximately 10−8 Ω · cm, which matches the same order of magnitude previously reported for STA thin films [37]" (p. 5; Fig. 3c)

**Internal evidence.** Fig. 3c and Table S1: ρ0 = 3.5×10^-8 (11.4 nm) to 1.85×10^-7 Ω cm (44.6 nm), and 6.8×10^-8 for the 8.3 nm film with RRR 3897. Five of the six films lie between 6.8×10^-8 and 1.9×10^-7 Ω cm, not near 10^-8; the room-temperature values 1×10^-4 to 4×10^-4 give a ratio of 10^3 to 10^4. The word "nominal" is the paper's own.

**Literature.** [28] reports ≈ 8×10^-9 Ω cm at 2 K for its film and explains it as the sum of parallel conductances times the film thickness [C-001]; the present values are 4 to 20 times higher than [28]'s.

**Alternatives.** Conduction in the substrate or interface, not in the film (see B-04).

**Strongest reading.** The nominal 2 K resistivity of these films, thickness times sheet resistance, is 3×10^-8 to 2×10^-7 Ω cm, close to [28]'s order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Table S1; C-001
- **Summary:** About 10^-7 rather than 10^-8 Ω cm; the same order as [28] within a factor of ≈ 10.

### B-04: Transport cannot come from the STA layer alone

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone." (p. 5; Fig. 3d)

**Internal evidence.** Two lines. (1) The thickness trend: ρ(300 K) falls from 3.7×10^-4 Ω cm at 56.8 nm to 1.05×10^-4 at 11.4 nm but is 2.65×10^-4 at 8.3 nm (Fig. 3d), so the text's "decreases ... down to 8.3 nm" is not what the plot shows. (2) Stronger, and not made in the paper: take ρ(2 K) = 3.5×10^-10 Ω m, n = 2×10^27 m^-3 (Hall, 11.4 nm film). Then µ = 1/(e n ρ) ≈ 9 m² V^-1 s^-1 = 9×10^4 cm² V^-1 s^-1 and the mean free path l = ħ k_F µ/e ≈ 23 µm, against a film 11 nm thick. With the maximum density 1.55×10^22 cm^-3, l is still ≈ 6 µm. Boundary scattering limits a film's mean free path to about its thickness, so the 2 K conductance cannot be carried by the film.

**Literature.** [28] states that the measured resistivity "is given by G_Total^-1 multiplied by the thickness", with SrTaO3 on insulating GdScO3 at ≈ 10^-4 Ω cm, temperature independent [C-001]. [30] and [59] chose insulating substrates for this reason [C-002, C-003].

**Alternatives.** Thickness-dependent oxygen content or degradation above ≈ 25 nm as in [30] would also give a non-monotonic trend; they do not explain the mean free path.

**Strongest reading.** Parallel conduction through the substrate or interface carries the 2 K current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. S9c; C-001
- **Summary:** Mean free path from the paper's own numbers is ≥ 6 µm, far above the film thickness.

### B-05: Fermi-liquid parameters

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ · cm) and the coefficients A … and B … are consistent with prior findings for related correlated oxides such as SrNbO3 [41]" (p. 6; Table S1)

**Internal evidence.** The text gives ρ0 = 0.102 µΩ cm, A = 5.54×10^-6 µΩ cm K^-2, B = 5.54×10^-8 µΩ cm K^-3 (identical mantissas). Table S1 (SI p. 8) gives ρ0 = 0.035-0.185 (the mean of the six rows is 0.101), A = 0.71-2.1×10^-4 and B = 0.11-7.7×10^-6; the text's A and B appear nowhere in the table. Three rows do not reproduce Fig. S7: at 250 K the table gives ρ = 8.9, 9.2 and 15.5 µΩ cm for 8.3, 44.6 and 56.8 nm, against 170, 228 and 235 read from the curves; a B larger by 100 (1.1×10^-5, 1.4×10^-5) would fit, so these entries look like transcription errors. The other three (11.4, 22.3, 32.5 nm) reproduce the curves within 3% (67, 88, 129 against 67, 88, 130). Two films, 22.3 and 32.5 nm, have the same ρ0 to three figures (8.98×10^-2).

**Literature.** [41] not opened. The resistivity is also not an intrinsic film quantity (B-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: p. 6 against Table S1 and Fig. S7
- **Would settle it:** a corrected Table S1 and a statement of which values the text quotes.
- **Summary:** The text values for A and B are not in Table S1, and three table rows do not reproduce the fitted curves.

### B-06: Dominant T² dependence and electron-electron scattering

**Claim (verbatim).** "the resistivity follows a dominant T 2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions" (p. 6)

**Internal evidence.** Using Table S1: for 11.4, 22.3 and 32.5 nm, the T³ term equals the T² term at T = A/B = 18, 19 and 17 K, and exceeds it above that (at 25 K: AT² = 0.044, BT³ = 0.063 µΩ cm for 11.4 nm). The text's statement that B is orders of magnitude smaller than A holds only for the transcribed values (B-05), and units differ (K^-3 against K^-2). ρ0 (0.035) dominates the resistivity up to ≈ 10 K, where AT² = 0.007 µΩ cm, so a T² law is not tested below 10 K: no fit range or log-log slope is shown. A T³ term up to 250 K, with no linear-in-T term, is not a physical electron-phonon form. Finally the data are the nominal resistivity (B-04), not a film property.

**Alternatives.** Parallel channels; electron-phonon scattering in the substrate; a different power law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04, B-05
- **Basis:** paper: Table S1 against p. 6
- **Would settle it:** low-temperature ρ against T² over a stated range, on a film on an insulating substrate.
- **Summary:** Table S1 shows the T³ term at least as large as the T² term above ≈ 18 K for three films.

### B-07: No low-temperature upturn

**Check.** Fig. 3a, the film grown at 3×10^-4 torr (RRR = 31) shows ρ(2 K) ≈ 3.3×10^-3 above ρ(4-6 K) ≈ 2.6×10^-3 Ω cm: a rise of ≈ 25% on cooling below 4 K, an upturn. Fig. 3b: the 600 °C film also rises slightly from 5 K to 2 K (≈ 3.4×10^-7 to 3.7×10^-7). For the optimized thickness series (Fig. 3c) a log-log plot cannot show changes below about 10%; no upturn is evident. "Across all the investigated STA thin films" is therefore not supported by the paper's own Fig. 3a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** a linear plot of ρ(T) below 20 K for every film.
- **Summary:** No upturn is evident in the optimized films; the 3×10^-4 torr film shows one.

### B-08: Room-temperature resistivity comparable to Pt

**Check.** Fig. 3d gives 1.05×10^-4 to 3.7×10^-4 Ω cm (105-370 µΩ cm), as stated. The paper's introduction says SrMoO3 at 5-7 µΩ cm "outperforms" Pt, which implies Pt is higher than 7 µΩ cm but not by an order of magnitude; the values here are, on my recollection, 10 to 40 times those of Pt (not checked against a source).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Low
- **Basis:** paper: Fig. 3d, p. 1
- **Summary:** The range is right; the comparison with spin Hall metals like Pt is loose.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (parallel conduction) bears on D and E
- Registry changes made in this phase: none
