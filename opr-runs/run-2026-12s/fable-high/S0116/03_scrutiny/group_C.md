# Group C: Band gap and carrier dynamics from trARPES

### C-01: Band gap of 0.554 eV (FM) and 0.487 eV (AFM)

**Claim (verbatim).** "The size of the band gap, defined here as the energy separation between E1 and E2, is 0.554 eV for the FM and 0.487 eV for the AFM samples, respectively." (Sec. III, p. 4; Fig. 3a, e)

**Internal evidence.** The maps in Fig. 3a and 3e carry the labels 0.55 eV and 0.49 eV, in agreement with the text. The paper states its definition, but the definition does not give a band gap. E1 is described on the same page as the region "right above the EF (E1) where the valence band crossing was previously observed": it is the pump-induced population in valence states at the Fermi level of a p-type crystal, so its energy is set by EF and the electronic temperature, not by the valence-band maximum. E2 − E1 therefore measures the conduction-band minimum relative to EF. The values are quoted to three figures with no uncertainty, from data with a stated resolution of 100 meV.

**Literature.** Scanning tunnelling spectra of FM and AFM MST crystals in ref. [10] give "a bulk band gap of about 0.4 eV, with valence band maximum at 0.2 eV above EF" for both [C-003]. A conduction-band minimum 0.5 to 0.55 eV above EF is consistent with that picture and corresponds to a gap of roughly 0.3 to 0.35 eV, not 0.55 eV.

**Alternatives.** Not applicable to a definition.

**Standard practice.** P-26 (gap measured between band edges), P-3 (uncertainty against resolution).

**Strongest reading.** The transient population near the conduction-band minimum is centred 0.55 eV (FM) and 0.49 eV (AFM) above the population at EF, with an unstated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 4; Fig. 3a, e; C-003
- **Would settle it:** the fitted positions of E1 and E2 with uncertainties, and the position of the valence-band maximum relative to EF for each crystal
- **Summary:** The E1 to E2 separations are as labelled, but E1 sits at EF, so the quantity is the conduction-band minimum above EF, quoted without uncertainty.

### C-02: Consistency with the gap of Xi et al. [35]

**Claim (verbatim).** "These values are consistent with the work of Xi et al. [35] where a 7.2 eV probe was used, although here the gap in FM MST is slightly smaller." (Sec. III, p. 4)

**Internal evidence.** The paper does not quote the value from ref. [35], so the comparison cannot be checked from the paper.

**Literature.** Ref. [35] could not be opened in this run; only its bibliographic record was confirmed [C-009, unverified].

**Alternatives.** Not applicable.

**Standard practice.** A comparison should state both numbers.

**Strongest reading.** None can be given without the source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** the gap values and their definition in ref. [35], quoted beside the present ones
- **Summary:** Ref. [35] was not accessible and the paper does not quote its value, so the stated consistency cannot be judged.

### C-03: A 100 meV gap difference reflecting Mn content

**Claim (verbatim).** "The 100 meV difference in the gap size of the FM and the AFM samples reflects the difference in Mn content and, consequently, the concentration of antisite defects [10]." (Sec. III, p. 4)

**Internal evidence.** The two values in the preceding sentence differ by 0.554 − 0.487 = 0.067 eV, not 100 meV. The difference rests on one crystal of each composition and has no uncertainty. Because the quantity is the conduction-band minimum relative to EF (C-01), a difference between the crystals could equally come from a different Fermi-level position, that is, a different hole density.

**Literature.** Ref. [10] reports, from tunnelling spectra, the same gap of about 0.4 eV for its FM and AFM crystals: "Both samples have a bulk band gap of about 0.4 eV" [C-003]. Its calculations show that site mixing changes the calculated gap, but its measurement does not show a gap difference between the two magnetic types.

**Alternatives.** Different EF position in the two crystals; sample-to-sample scatter.

**Standard practice.** P-15: a derived number that follows from its inputs.

**Strongest reading.** E2 − E1 is 67 meV larger in the FM crystal than in the AFM crystal measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Sec. III, p. 4; C-003
- **Would settle it:** the gap, measured between band edges with uncertainties, for several crystals of each composition
- **Summary:** The quoted values differ by 67 meV, not 100 meV, and ref. [10] measured the same gap for FM and AFM crystals.

### C-04: Phonon-assisted recombination in about 2.4 ps

**Claim (verbatim).** "phonon-assisted recombination follows on a time scale of ≈ 2.4 ps, similar for the two cases, as shown in Figs. 3c and g." (Sec. III, p. 4; Fig. 3c, g)

**Internal evidence.** The decay constants printed for the upper energy window are 2.35 ± 0.06 ps (as-grown FM) and 2.4 ± 0.2 ps (as-grown AFM), which supports "≈ 2.4 ps, similar for the two cases". This takes the blue traces as the E2 window, as the coloured brackets in the maps and the text indicate; the legends of Fig. 3c, d, g, h label them the other way round. The fit function is not given. The mechanism, "phonon-assisted", is named but not tested: no dependence on temperature or fluence is shown.

**Literature.** Decay constants of the photoemission intensity describe population dynamics and give "only phenomenological/qualitative estimates of the underlying scattering times" [C-006].

**Alternatives.** Other relaxation channels (carrier diffusion out of the probed depth, defect-assisted recombination) would give a decay of similar form.

**Standard practice.** P-3, P-21: the constants carry fit uncertainties, which is sound; the fit model is missing.

**Strongest reading.** The transient signal near the conduction-band minimum decays with a constant of about 2.4 ps in both as-grown crystals, which is the claim; the label "phonon-assisted" is the usual reading of a picosecond decay and is noted here as untested, not held against the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, g; Sec. III, p. 4; C-006
- **Summary:** The 2.4 ps decay constants are shown with fit uncertainties for both as-grown crystals; the phonon-assisted label is untested.

### C-05: Dynamics unchanged in FM and slower by 1 ps in AFM

**Claim (verbatim).** "Regarding the effect of H+ intake, the recombination dynamics remain unchanged in the FM sample, while they become slower by 1 ps in the AFM sample (Figs. 3d and h)." (Sec. III, p. 4)

**Internal evidence.** Recomputed from the constants printed in Fig. 3. Upper window, FM: 2.35 ± 0.06 to 2.6 ± 0.1 ps, a change of +0.25 ± 0.12 ps. Upper window, AFM: 2.4 ± 0.2 to 3.10 ± 0.05 ps, a change of +0.70 ± 0.21 ps, not 1 ps. Window at EF, FM: 0.57 ± 0.02 to 0.97 ± 0.05 ps, an increase of 70 % that the sentence does not mention; AFM: 0.83 ± 0.07 to 0.86 ± 0.03 ps. So the direction holds for the upper window, the size is overstated, and "unchanged in the FM sample" does not hold at EF. The Methods add a confound: fluences of 20 and 400 µJ/cm² were used, and "For the case of hydrogenated samples, the lowest fluence was used". No panel states its fluence. If the as-grown data used the higher one, each comparison spans a factor of 20 in excitation.

**Literature.** Population relaxation times "are strongly affected by the momentum- and energy-dependence of the out-of-equilibrium electronic distribution and light-induced modifications of the scattering phase space" [C-006], so they depend on how strongly the sample is excited.

**Alternatives.** Different pump fluence, cleave quality or immersion time.

**Standard practice.** P-24, P-4, P-15.

**Strongest reading.** The fitted decay constant of the upper window is 0.25 ± 0.12 ps longer in the hydrogenated FM measurement and 0.70 ± 0.21 ps longer in the hydrogenated AFM measurement, under excitation conditions that may differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d, g, h; Sec. II, p. 2; C-006
- **Would settle it:** the fluence of every panel, and as-grown and hydrogenated traces taken at the same fluence
- **Summary:** The printed constants give +0.25 ps (FM) and +0.70 ps (AFM), not 0 and 1 ps, and the pump fluence may differ between the compared runs.

### C-06: Gap reduced by about 30 meV on hydrogenation

**Claim (verbatim).** "Regarding the gap size, a reduce by ≈ 30 meV is observed upon hydrogenation in both cases, though this effect remains subtle." (Sec. III, p. 4)

**Internal evidence.** The labels in Fig. 3 give 0.55 to 0.53 eV for FM (0.02 eV, or 0.024 eV from the text's 0.554 eV) and 0.49 to 0.46 eV for AFM (0.03 eV). No uncertainty is given, the stated energy resolution is 100 meV, and the labels are rounded to 10 meV, so a difference of 20 to 30 meV cannot be assessed from what is shown. The paper itself calls the effect subtle. Since E1 marks EF (C-01), a smaller E2 − E1 can mean that EF moved up by 20 to 30 meV with the gap unchanged. In the parabolic-band estimate of B-06 that corresponds to a hole density lower by roughly 15 to 20 %, the kind of change ref. [18] reports for hydrogenation [C-001]. On that reading the observation is a small doping shift, which the paper says elsewhere is absent (B-06, B-07).

**Literature.** As under C-01 and B-06 [C-003, C-001].

**Alternatives.** A shift of EF; fitting scatter; different excitation (a band-gap renormalization would depend on fluence).

**Standard practice.** P-3, P-4, P-26.

**Strongest reading.** The labelled E2 − E1 separations are 0.02 to 0.03 eV smaller in the hydrogenated measurements, with unknown uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3a, b, e, f; Sec. III, p. 4; C-003
- **Would settle it:** fitted E1 and E2 positions with uncertainties at equal fluence, and the valence-band edge relative to EF before and after hydrogenation
- **Summary:** The labels differ by 20 to 30 meV without uncertainty at 100 meV resolution, and the change may be a Fermi-level shift, not a gap change.

### C-07: Larger effect expected and observed in the AFM sample

**Claim (verbatim).** "Assuming also that the HCl dosing time is sufficient to reach saturation, the effect in AFM should be substantially larger than in FM, as it is indeed observed." (Sec. III, p. 4)

**Internal evidence.** The argument is that hydrogen heals defects, defects speed up the decay, so healing slows it. Three steps are open. Saturation is assumed, with no dose series and different immersion times for the two crystals. The expectation of a larger effect in the AFM crystal is not derived, and it runs against the paper's own premise on p. 1 that the Mn-rich (FM) samples "contain higher concentration of antisite defects": if hydrogen acts by healing antisite-related defects, the crystal with more of them should respond more. And the paper describes the defects as "primarily elastic scattering centers"; elastic scattering changes momentum, not energy, and does not by itself remove carriers from the conduction-band minimum. The observation the sentence points to is the +0.70 ± 0.21 ps of C-05, with its fluence confound.

**Literature.** None opened for this step.

**Alternatives.** Different fluence, immersion time or surface quality between the runs.

**Standard practice.** P-7 (alternatives tested), P-14 (consistent premises).

**Strongest reading.** The decay constant changed more in the AFM pair than in the FM pair.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Sec. III, p. 4; Sec. I, p. 1; Fig. 3d, h
- **Would settle it:** a series of immersion times on one composition at fixed fluence, showing the decay constant saturating
- **Summary:** Saturation is assumed, and the paper's own premise that the FM crystal has more antisites would predict the larger effect there.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 and C-06 (B-06, F-02)
- Registry changes made in this phase: none
