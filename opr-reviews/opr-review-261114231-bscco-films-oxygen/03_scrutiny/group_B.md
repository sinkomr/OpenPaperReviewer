# Group B: XPS and oxygen

Re-read for this group: pp. 6–7, Fig. 3 (PDF p. 22, viewed at 250 dpi), SI S9–S11 (Figs. S8, S9).

### B-01: Assignment of the 527 eV component to an X-ray satellite

**Claim (verbatim).** "additional peak positioned at 527 ± 0.5 eV occurred because of characteristic of a residual X-ray satellite associated with minor Kα3,4 emission lines that are not fully suppressed by the monochromator, [50] as shown in Fig. 3 (a) and (b)." (p. 7)

**Internal evidence.** The fitted "satellite" share of the O 1s area printed in Fig. 3(a,b) is 12.78 % (840 °C), 12.35 % (860 °C), 23.61 % (880 °C), 32.14 % (0.5 h), 17.28 % (1 h), 16.19 % (2 h). An instrumental satellite of the X-ray line is a replica of the parent photoelectron line produced by a fixed fraction of the source intensity; its area relative to the parent O 1s line cannot change from sample to sample. Here it varies by a factor of 2.6, and in the 0.5 h spectrum it is a sharp peak half the height of the main line (Fig. 3b). The position is also given inconsistently: 527 ± 0.5 eV (main text), 526 ± 0.5 eV, with a further "satellite of (O2−)" at 525 eV attributed to "plasmon loss and the adsorption of oxygen molecules" (SI p. 11). Energy-loss features appear on the high-binding-energy side of a line, not 3–5 eV below it. Whatever the low-BE component is, it is a sample-dependent part of the spectrum, and its inclusion in the denominator changes every "lattice oxygen fraction" in Fig. 3(c).

**Literature.** [50] (Nichols et al., C-008) concerns band-gap measurement of low-k organosilicate films from the onset of inelastic energy loss in XPS core-level spectra; its abstract does not concern X-ray satellites of a monochromated source, and only the abstract was reached, so the citation verdict is "Could not access" (ref_50). Standard fitting practice requires that each component be justified physically [C-011, abstract].

**Alternatives.** A genuine low-binding-energy oxygen species (the reviewer recalls lattice O 1s in cuprates being reported below 529 eV; this was not verified in this run and is not used as evidence), differential charging, or an energy-reference error after Ar⁺ etching removed the adventitious carbon used for calibration (SI S9; P-44). None is tested.

**Standard practice.** P-45, P-46: constrained fits with reference spectra and residuals; a fixed satellite/parent ratio if a satellite is fitted.

**Strongest reading.** The O 1s spectra contain a low-binding-energy component whose share varies strongly between samples; its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); SI S9 p. 10–11
- **Would settle it:** O 1s of a reference oxide (e.g. SrTiO3 or CuO) measured on the same instrument under the same conditions, giving the satellite/parent ratio, and refits with that ratio fixed.

### B-02: Lattice oxygen non-monotonic in annealing temperature, peaking near the optimum

**Claim (verbatim).** "The lattice oxygen fraction exhibits a non-monotonic dependence on both annealing temperature and duration, peaking near optimal growth conditions [Fig. 3(c)]." (p. 7; temperature part)

**Internal evidence.** Fig. 3(c)(i) gives roughly 46, 51, 67, 88, 55, 67 % for 830–880 °C (read from the plot; 840, 860, 880 °C match the 51.46, 87.65, 68.43 % printed in Fig. 3a). The fitted lattice-component share is thus largest at 860 °C, and the dependence is non-monotonic, with a second rise from 870 to 880 °C. Spectra for 830, 850 and 870 °C are shown only in Fig. S8. No uncertainty is given for any fraction (P-3), and robustness to the fit model is not shown (P-11). The share depends directly on how the low-BE component (B-01) and the background are treated: the 860 °C fit has no Ox⁻+OH⁻ component at all, while the others do. The measurement samples the top ~7 nm after a 30 s Ar⁺ etch (SI S9) of a film that contains Bi2O3 and 2201 in proportions that change with temperature (Table S1), so the lattice-oxygen share also mixes oxygen from different phases (P-47, P-48). Ar⁺ bombardment preferentially removes oxygen, as the paper itself notes for FIB (p. 3).

**Literature.** No outside source is needed for the observation itself.

**Alternatives.** Changes in phase composition of the probed layer (Bi2O3 and 2201 have their own O 1s components), differences in surface reduction by the etch, and fit-model choices could each move the share by tens of percent. None is excluded.

**Standard practice.** P-45 to P-48: residuals, constraints, sensitivity to background, and a statement of depth and sputter effects.

**Strongest reading.** In the fits shown, the share of the ~529.8 eV component in the O 1s envelope is largest for the 860 °C film and varies non-monotonically with temperature. That it measures "lattice oxygen" of the 2212 phase, or the oxygen content of the film, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 3(c)(i); Table S1; SI S9
- **Would settle it:** the same fits with uncertainties and with the satellite ratio fixed from a reference (B-01), repeated on two films per condition and on an unetched and a differently etched surface.

### B-03: Lattice oxygen non-monotonic in duration; reduced at prolonged annealing

**Claim (verbatim).** "The lattice oxygen fraction exhibits a non-monotonic dependence on both annealing temperature and duration, peaking near optimal growth conditions [Fig. 3(c)]. … At higher temperatures or prolonged annealing, reduced lattice oxygen reflects oxygen loss and compositional instability" (p. 7)

**Internal evidence.** Fig. 3(c)(ii) covers 0.5, 1, 2 and 3 h only: about 62, 70, 69, 88 %. The highest value is the last point measured, so no peak is shown, and no XPS data exist for 4 h or 5 h, so "reduced lattice oxygen" at "prolonged annealing" has no measurement behind it. Fig. 3(b) caption speaks of "enhanced lattice oxygen contribution at intermediate annealing times" for 0.5/1/2 h (1 h is 70.14 %, 2 h 63.39 % in panel b, while panel c(ii) plots ~69 % for 2 h; P-16). The 3 h point is the 860 °C/3 h film of the temperature series.

**Strongest reading.** Over 0.5–3 h the fitted lattice share rises, with a flat step between 1 and 2 h; behaviour beyond 3 h is not measured.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3(b); Fig. 3(c)(ii); Fig. S9
- **Would settle it:** O 1s spectra of the 4 h and 5 h films fitted the same way.

### B-04: Oxygen incorporation governs structural ordering

**Claim (verbatim).** "This trend directly correlates with improved crystallinity from XRD, indicating that oxygen incorporation governs structural ordering and defect reduction." (p. 7)

**Internal evidence.** The pairs available are few and do not track closely: at 840 °C FWHM2212 = 0.2484° (near the minimum) with lattice share ~51 %; at 0.5 h FWHM = 0.2448° with ~62 %; at 860 °C/3 h 0.2398° with ~88 %; at 880 °C 0.321° with ~67 %, higher than 870 °C (~55 %) whose FWHM is similar (0.3186°). No correlation coefficient or uncertainty is given. Even a correlation would not show that oxygen governs ordering rather than both following the anneal, since annealing temperature changes both.

**Alternatives.** A common cause (annealing temperature and time drive both crystallization and surface chemistry); phase-composition changes in the probed layer.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); Table 1; Tables S1, S2
- **Would settle it:** an experiment that changes oxygen content at fixed crystallinity (e.g. low-temperature re-oxygenation or reduction of one film) and measures FWHM and XPS before and after.

### B-05: Reduced defect oxygen means improved ordering within the CuO2 planes

**Claim (verbatim).** "Importantly, the relative increase in lattice oxygen is accompanied by a reduction in defect-related oxygen components, indicating improved ordering within the CuO2 planes and reduced disorder, at 860◦ C for 3h annealing." (p. 7)

**Internal evidence.** In the 860 °C fit (Fig. 3a) the Ox⁻+OH⁻ component is absent, while it is 35.76 % at 840 °C and 7.96 % at 880 °C. XPS of a multiphase film after Ar⁺ etching cannot assign an O 1s component to the CuO2 planes as opposed to SrO, BiO, Bi2O3 or 2201; no site-resolved probe is used. The paper notes that the non-stoichiometric and hydroxyl components overlap and "complicates their contributions" (p. 6).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3(a); p. 6
- **Would settle it:** a site-sensitive probe (e.g. O K-edge XAS of the pre-edge hole peak) on the same films.

### B-06: Oxygen stoichiometry governs hole concentration in cuprates

**Check.** As a general statement about Bi-2212 this is established: Eisaki et al. obtained under- and overdoped crystals "by reducing and oxidizing OP samples" to control hole concentration [C-005], and the Tc(p) relation used by Sterpetti et al. rests on the same chemistry [C-007]. The claim is supported as background; whether the XPS quantity in this paper measures that oxygen is a separate question (D-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (B-02, B-03, B-05), B-02 (C-07, D-04, D-05, F-01)
- Registry changes made in this phase: none (B-02/B-03 split was made in Phase 2)
