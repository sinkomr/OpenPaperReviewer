# Phase 3: Group E, Post-cycling characterisation

### E-01: Absorption unchanged

**Claim (verbatim).** "The absorption spectra of the Pre and Post control, ET and DMF-treated samples, shown in Figure S7(a) exhibit nearly overlapping profiles" (p. 14, Fig. S7a)

**Internal evidence.** Fig. S7 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14
- **Would settle it:** Supply Fig. S7.
- **Summary:** Evidence is only in missing supplementary material.

### E-02: Post-cycling lattice expansion, largest for ET

**Claim (verbatim).** "According to Bragg's law, these shifts to lower diffraction angles correspond to an increase in interplanar spacing, or lattice expansion. The largest shift observed for the ET-treated film" (p. 15, Fig. 5a, S7b)

**Internal evidence.** In Fig. 5a, ET minus control is -0.22, -0.20, -0.25, -0.25, -0.22, -0.16, -0.20, -0.19° from (100) to 50° and -0.21° for the substrate peak near 30° (±0.05°): no growth with tanθ, which strain requires (a -0.22° shift at (100) would be about -0.85° at 50°). The paper compares before with after (ET 13.73 → 13.59°), from separate scans with no internal reference. Measured between Figs 2a and 5a, ET moves about as much at (220) as at (100) (-0.15, -0.10°), and its substrate peak moves too (-0.07°); strain would give about three times the (100) shift at (220).

**Literature.** Films on ITO/glass are expected in tension [C-002].

**Alternatives.** Sample-height or zero offset between mounts and sessions.

**Standard practice.** Internal standard; several reflections (P-11).

**Strongest reading.** Apparent peak positions differ between scans.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-002
- **Would settle it:** Referenced XRD of the same film before and after cycling.
- **Summary:** The shift is rigid, including the substrate peak, so no lattice expansion is shown.

### E-03: PL position and onsets similar after cycling

**Check.** Fig. 5b shows peaks near 763 nm for all three cycled films, as in Fig. 2b before cycling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 5b
- **Summary:** Peak positions coincide before and after.

### E-04: Work function falls after cycling

**Claim (verbatim).** "a decrease in work function from 5.35, 5.29 and 5.32 eV to 5.21, 5.20 and 5.19 eV for the control, ET- and DMF-treated samples" (p. 15, Fig. S8)

**Internal evidence.** Fig. S8 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** Supply Fig. S8 with repeatability.
- **Summary:** Evidence is only in missing supplementary material.

### E-05: Domain shrinkage matches strain relaxation

**Claim (verbatim).** "the morphological changes reveal a qualitative correspondence between the reduction in projected domain area and the shift in the principal perovskite diffraction peak" (p. 16)

**Internal evidence.** The correspondence is between two three-point sets, one of which (the peak shift) is not strain (E-02). The area reductions (14.3, 26.7, 13.8 %, which recompute from the means) have no uncertainty. No mechanism is shown for grains to shrink during a 150 °C excursion.

**Alternatives.** Different films or fields of view imaged; segmentation differences.

**Strongest reading.** Mean segmented areas are smaller in the post-cycling images analysed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: p. 16; paper: Fig. 5a
- **Would settle it:** Same-area imaging before and after, with counting statistics.
- **Summary:** Rests on a peak shift that is not strain.

### E-06: ET leakage barely changes

**Claim (verbatim).** "The minimal variation in leakage current for the ethanol-treated devices following thermal stressing and also during the recovery phase reflects a more stable and high-quality buried interface" (p. 17, Fig. 6b)

**Internal evidence.** Fig. 6b: ethanol reverse current at -0.15 V is about 4×10^-5 (Pre), 3×10^-4 (Post) and 3×10^-3 mA/cm² (RC), a rise of roughly 70-100 times, and it is worst after recovery, where it is close to the control's 5×10^-3. Immediately after cycling its change is the smallest of the three and it leaks far less than the control (about 3) and DMF (about 0.5); from Pre to recovery its rise is the largest (control about 5 times, DMF about 30).

**Alternatives.** Separate devices or contact damage at Post; see the control, whose Post curve implies a shunt near 50 Ω cm², which could not coexist with the 85-92 % FF retention in Fig. 4g.

**Strongest reading.** The ethanol device had much lower dark leakage than the others immediately after cycling, but not after 48 h.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a, b; paper: Fig. 4g
- **Would settle it:** Dark J-V on the same, identified devices at all three stages, several per group.
- **Summary:** Ethanol leakage rises roughly 70-100 fold by recovery, against the claim for that stage.

### E-07: Ideality factor changes

**Claim (verbatim).** "n increased from 1.46 to 1.76 for the control and from 1.24 to 1.42 for ET-treated devices, whereas it decreased from 1.30 to 1.10 for DMF-treated devices" (p. 17, Table S4)

**Internal evidence.** Table S4 and the fitting model are not supplied. A fit to the strongly shunted control Post curve of Fig. 6a would not determine n well.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17; paper: Fig. 6a
- **Would settle it:** Supply Table S4, fit range and model.
- **Summary:** Fit values are only in missing material.

### E-08: Transient photocurrent shows control recovers worst

**Claim (verbatim).** "A single-exponential fit to the decay edge [Figure S9(a)] gives a markedly larger time constant for the recovered state ([t₁ ≈ 9.4 µs]) than for the pre- and post-stress states ([1.9 and 1.3 µs])" (p. 18, Fig. 6d, S9)

**Internal evidence.** Fig. 6d's control RC curve is about 0.83 at 6 µs, 0.25 at 8 µs and 0.05 at 10 µs. A single exponential with τ = 9.4 µs would fall only from 0.83 to 0.83·exp(-4/9.4) = 0.54 between 6 and 10 µs. The curve is visibly broader than Pre, but not 5-fold slower. The text also says the control edge moves later after stress; Post is slightly earlier than Pre.

**Alternatives.** A fit window on the plateau or tail; an instrument-limited edge after a pulse.

**Standard practice.** State pulse, load, circuit response and fit window (P-5).

**Strongest reading.** The control RC decay is later and broader than the other curves. That qualitative result, which is what the paper draws from TPC (p. 18, Fig. 6d-f), stands without the 9.4 µs value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6d
- **Would settle it:** Raw transients, instrument response and fit windows.
- **Summary:** A 9.4 µs exponential cannot produce the plotted decay.

### E-09: Light-intensity VOC

**Claim (verbatim).** "the ET-treated devices maintain a more consistent trend across most of the intensity range" (p. 18, Fig. S10)

**Internal evidence.** Fig. S10 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 18
- **Would settle it:** Supply Fig. S10.
- **Summary:** Evidence is only in missing supplementary material.

### E-10: Lower control PL due to defects

**Claim (verbatim).** "the reduced PL intensity observed in Figure 5(b) for the thermally cycled control sample is mostly due to higher defect distribution quenching the radiative emission rather than improved charge extraction" (p. 18-19, Fig. 5b)

**Internal evidence.** The difference is about 10 % (10.6 against 11.4-11.7 ×10^5) on one film each. Before cycling (p. 7) lower PL was read as better extraction; here lower PL is read as more defects, with no film-level measurement that separates them. All three cycled films are also 3-5 times brighter than the Fig. 2b films, with no statement that settings matched.

**Alternatives.** Sample-to-sample or alignment variation of 10 %.

**Standard practice.** TRPL or PLQY (P-12).

**Strongest reading.** The cycled control film is slightly dimmer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; p. 7
- **Would settle it:** Replicate films with TRPL.
- **Summary:** A 10 % single-film difference assigned to defects without a test.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06
- Registry changes made in this phase: none
