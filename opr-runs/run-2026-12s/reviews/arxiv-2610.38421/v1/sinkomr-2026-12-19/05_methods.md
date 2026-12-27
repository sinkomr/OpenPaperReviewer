# Phase 5: Methods deep-dive

## Topic 1: The Josephson signal gJ and its normalisation

**What the paper does.** Zero-bias dI/dV with a 50 µV lock-in modulation (captions), identified with the Josephson peak of a fluctuation-dominated junction; Im ∝ gJ ∝ Ic² (p. 3, fig. S3). Two setpoints: Vs = 5 mV with Is = 2-6 nA (inside the sample gap) and Vs = 14 mV with Is = 80 nA (above the gap edge, figs. S4, S6, S17). Maps are taken in constant-current mode with simultaneous gJ(r); no normalisation by GN or RN.

**What standard practice requires.** Ic ∝ GN with a GN-independent P(E) [C-011]; the superfluid-density-like quantity is (Ic RN)² [C-008]. So an unnormalised gJ ∝ GN² follows the tip height; the pattern must be shown at equal GN or as a function of GN.

**Assessment.** Gap. Sound on one point: at the 14 mV setpoint, where the quasi-particle current approximates the normal-state value, the constant-current feedback makes GN equal at the four site types (fig. S4A), and the zero-line pattern is still seen (S4B, S6, S17). The 5 mV data (Figs. 1-3) sit on the rising flank of the gap edge, where the current is sensitive to local gap and DOS (fig. S17G, H shows a ≈ 3-fold variation of dI/dV at ±6 mV across the lattice), and there is no GN(r) at that setpoint and no gJ-against-GN approach curve at a zero-line position and a midpoint (Q-3, Q-4). The ratio of the 2Q to the Q Fourier peak argues against a simple height effect (C-02, calculation). The amplitude of gJ varies by a factor of ≈ 4-8 between datasets at nominally similar setpoints (0.2, 0.5, 0.8 µS), as expected for tip-dependent GN, which makes absolute comparison with the model impossible and makes the pattern, not the amplitude, the evidence.

**Claims affected.** B-05, B-06, C-01, C-02, D-02.

**What would close it.** gJ against GN (approach curves) at a zero-line position and at a midpoint, on the same tip, at Vs = 5 mV; or maps at constant GN normalised to Ic RN.

## Topic 2: Tip preparation and characterisation

**What the paper does.** Pb-coated PtIr tip, T below 150 mK; the recipe is said to be the same for all samples but is not given (p. 22); gap Δt ≈ 0.92 meV from Pb/Si(111) spectra (fig. S10C); a different microscopic tip for fig. S7. The model assumes a point-like s-wave tip with a BCS Ft(ω).

**What standard practice requires.** A characterised superconducting tip (gap, quality of the BCS spectrum), and reproduction on more than one tip [C-001 assumes an s-wave point-like tip; C-013 gives a Nb tip of ≈ 0.9 meV for comparison].

**Assessment.** Largely sound: the tip gap is measured, the tip is the same type on the controls, and a second tip reproduces the pattern. Gap: the apex structure of the tip is not characterised on the films themselves; the tip gap 0.92 meV is below the 1.41 meV gap of the Pb film measured in the same figure (fig. S10C), which suggests a small or proximitised Pb apex (an inference). Zero lines located on the mirror lines in three maps argue against an asymmetric apex.

**Claims affected.** B-06, D-01, D-02.

**What would close it.** A statement of the tip preparation and the number of tips used.

## Topic 3: Sample preparation and characterisation

**What the paper does.** MBE growth on Nb:SrTiO3 with stated cell purities and temperatures (p. 17); 1-UC area identified by the step height 0.58 nm; Tc by extrapolation (S2); electron-only pockets by QPI (S1). The other four samples (FeSe/STO, bulk Fe(Te,Se), Pb/Si(111), Bi2212) are not described.

**What standard practice requires.** Composition, thickness and Tc with uncertainties; Fermi surface by ARPES for the bands used in the pairing argument.

**Assessment.** Sound for the main film (recipe, step height, spectra). Gaps: no uncertainty on x or Tc; the main-text "confirmed" for the Fermi surface is stronger than the SM's "suggests" (A-03); the number of films is not stated; the controls are undescribed. The same group's [39] reports intra-unit-cell gap modulation of ≈ 7 % and glide-mirror breaking in these films (C-009), which the paper does not mention and which bears on the symmetry classification (D-04).

**Claims affected.** A-01, A-02, A-03, A-04, D-04.

**What would close it.** Uncertainties on x and Tc, the number of films, growth details of the control samples, and a sentence on the glide-mirror point.

## Topic 4: Data processing

**What the paper does.** gJ taken as the zero-bias dI/dV (lock-in); for the line cut of Fig. 2, a constant g0 = 0.064 µS from the linear I-V background is subtracted (S18); for Bi2212, g(±140 µV) is subtracted (S11); for the maps in Figs. 3 and 5 no subtraction is stated. FTs are shown without windowing information. The Pb/Si(111) map scale (65-96 nS) and its line-cut values (≈ 52 nS) differ (E-04).

**What standard practice requires.** A stated, uniform treatment of the non-Josephson background, and the raw and processed versions side by side; a check of the dependence on the choices.

**Assessment.** Mostly sound: raw spectra and I-V curves are shown (Fig. 2B, S18A); the effect of the constant background is small (B-07: minima 0.1 µS raw, ≈ 0.02 µS after subtraction, against maxima ≈ 1.3 µS). Gap: three different background treatments are used for the different datasets without saying why, and the line cut and map of the Pb sample differ by an unexplained offset.

**Claims affected.** B-05, B-07, E-04, E-05.

**What would close it.** One stated procedure for all datasets and the same procedure applied to the maps.

## Topic 5: Controls and alternative explanations

**What the paper does.** Four other samples with the same type of tip (Fig. 5); gap spectra at four site types (S4); bias-dependent maps (S17); the lattice-harmonic argument (SM p. 24); one defect (S16); a second setpoint (S6) and a second tip (S7).

**What standard practice requires.** A comparison in which the effect must be absent, shown absent (P-6); each ordinary alternative tested by measurement (P-8).

**Assessment.** Sound on the main points: Pb and bulk Fe(Te,Se) show no zero-line pattern; the 14 mV spectra equalise the junction conductance; the 2Q/Q ratio is not what a height effect gives. Gaps: the positive d-wave control (Bi2212) is one 1 nm map and one line cut; the FeSe/STO control is itself of disputed pairing; no s-wave multiband control with a known sign-structure; the defect experiment does not discriminate (C-06).

**Claims affected.** B-06, C-01 to C-06, E-01 to E-06.

**What would close it.** Counts per sample, a second Bi2212 area at larger field of view, and impurity experiments as in [14].

## Topic 6: Statistics and replication

**What the paper does.** No uncertainties, counts or contrast statistics; a few representative maps, line cuts and spectra; the data statement says that all data are in the paper.

**What standard practice requires.** The number of independent films, tips and areas, how the shown ones were chosen, and the effect size (contrast between zero lines and maxima) with a noise estimate.

**Assessment.** Gap, with limited consequence for the conclusion because the effect is large (gJ ratio above 10 between maxima and zero-line positions) and appears in three maps with two tips. It matters for the claims of generality (E-02, E-06).

**Claims affected.** B-05, B-06, E-02, E-06.

**What would close it.** A table of tips, films, areas and the fraction showing the pattern, and the zero-line/maximum ratio with its uncertainty.

## Topic 7: Symmetry analysis and model calculation

**What the paper does.** Ic(r) from the lowest-order point-like-tip theory [C-001]; symmetry classification at M [C-005]; lowest-harmonic expansions (S13); a tight-binding and hydrogen-like-orbital model [C-007] with Δ0 = 10 meV, Δt = 1 meV, height 0.5 nm, Zeff = 3.7 (S14); an s± scan at four gap ratios (S15).

**What standard practice requires.** The assumptions of the theory stated and tested; a classification for the symmetry that is present; inputs from verifiable sources; a discriminating comparison.

**Assessment.** Sound: the symmetry argument is correct under its assumptions, is clearly written, and its limits (|Ic|² only, partial phase sensitivity) are stated in the SM. Gaps: the classification is for a free-standing plane while the film has broken glide-mirror symmetry [C-009] (no consequence for the σd-even/odd split); the multi-orbital extension is the authors' own; Zeff = 3.7 is attributed to Fe-3d (Slater estimate 6.25 for 3d, 3.75 for 4s; the Clementi-Raimondi table was not reached); the model comparison is by eye and the lowest-harmonic pattern is fixed by symmetry, so it cannot discriminate σd-odd states; the s± scan covers four gap ratios at one height.

**Claims affected.** D-01 to D-08.

**What would close it.** Sensitivity of the model maps to z and the orbital radius; a quantitative comparison with the data; an s± scan over the parameters.

## Topic 8: Consistency and availability

**What the paper does.** Data "available in the main text or the supplementary materials"; no code or raw data. Captions give the conditions of every dataset.

**What standard practice requires.** Raw data and analysis scripts available, or enough detail to repeat.

**Assessment.** Gap for availability: no repository or code; the maps and FT analysis would be hard to repeat exactly. Consistency is good (temperatures, setpoints and sizes in the captions agree with the text); small points: "below 150 mK" against T = 151 mK (fig. S5), "confirmed" against "suggests" (A-03), map against line-cut offset for Pb (E-04), Zeff attribution (D-08).

**Claims affected.** none directly.

**What would close it.** A data and code repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 4, 8 |
| P-3 | Uncertainties stated | departs | B-02, A-02, A-04; Topic 6 |
| P-4 | Uncertainties carried through | departs | A-02, D-08; Topic 7 |
| P-5 | Calibration described | complies | A-04, A-05; Topic 2 (tip gap measured) |
| P-6 | Control where effect absent | complies | E-03, E-04, C-03; Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | B-05, B-06; Topic 6 |
| P-8 | Alternatives tested by measurement | complies | C-01 to C-04; Topic 5 |
| P-9 | Processing steps described | departs | B-07, E-04; Topic 4 |
| P-10 | Unprocessed data shown | complies | Fig. 2B, S18A; Topic 4 |
| P-11 | Robust to processing choices | complies | B-07; Topic 4 |
| P-12 | Tier-3 evidence strength | complies | D-02, D-05, D-06; F-01 |
| P-13 | Independent lines of evidence | departs | D-06, C-06; one phase-sensitive probe plus the gap |
| P-14 | Conclusions matched to results | departs | F-01, F-03, F-06, E-02 |
| P-15 | Values beyond limits | complies | C-05 (modulation depth ≈ 100 % has a symmetry origin) |
| P-16 | Same values everywhere | departs | A-03, E-04; Topic 8 |
| P-17 | Numbers can be recomputed | complies | B-02 (0.19 nm, 0.14 nm, pixel pitch) |
| P-18 | Figures show what the text says | complies | B-02, B-05; Topic 5 |
| P-19 | Separate measurements differ | complies | B-01, E-01 (checked Fig. 1G, S4B, 3B, S6B, S7B) |
| P-20 | Number of independent samples | departs | B-06, E-02, E-06; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | B-05; Topic 6 |
| P-22 | Choices disclosed | not enough detail to tell | B-06; Topic 6 |
| P-23 | Scatter fits the measurement | complies | B-02 (peak heights vary ≈ 30 %) |
| P-24 | Normalisation to normal-state conductance | departs | C-01, C-02; Topic 1 |
| P-25 | Regime and gJ ∝ Ic² justified | complies | A-06 |
| P-26 | Tip characterised, reproduced | complies | B-06; Topic 2 |
| P-27 | Positive and negative controls at comparable size | departs | E-05, E-06; Topic 5 |
| P-28 | Observable phase-sensitive? assumptions stated | complies | D-02, D-11, F-01 |
| P-29 | Classification for the actual symmetry | departs | D-04, D-07 |
| P-30 | Conflicting literature discussed | departs | E-02, D-05 |
| P-31 | Model inputs verifiable, sensitivity shown | departs | D-08; Topic 7 |
| P-32 | Model discriminates | departs | D-05, D-08; Topic 7 |

## Effect on verdicts

No verdict changed.
