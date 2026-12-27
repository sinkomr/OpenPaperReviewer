# Phase 5: Methods deep-dive

## Topic 1: SQUID magnetometry and AC susceptibility under rotation

**What the paper does.** MPMS3 with rotator; DC extraction, numerical dM/dH; AC 120 Hz, 0.5 mT, 3-point scans of 2 s; AC and DC fields parallel; α from −40° to 95° in 5° steps; 1 mT field steps held during measurement; no demagnetization correction (Sec. II.A). Characteristic fields from maxima, shoulders and inflection points (Sec. III.A).

**What standard practice requires.** The criteria used for this material in [16] (C-002), whose inflection-point criterion for H_t1, H_t2 was checked against SANS; for a threshold angle, a stated detection criterion and sampling fine enough near the threshold (T-MAGNETOMETRY 4; C-STATISTICS 4).

**Assessment.** Sound for the transition fields: the criteria follow [16], the same sweep provides dM/dH and χ, and both χ′ and χ″ are shown, which lets the reader see the dissipative signature directly. Gap for the angular limits: the 5° step and the absence of a detection criterion for "resolved" weak features (H_s1^d at 20°, H_s2^u at 15°) make the limits a visual judgement, and the method of numerical differentiation (and any smoothing) is not stated.

**Claims affected.** C-02, A-07, E-02.

**What would close it.** Finer steps (1–2°) between 15° and 30°; the peak height of the H_s1^d maximum against α with its scatter; a statement of how dM/dH was computed.

## Topic 2: Broadband microwave spectroscopy and field cycling

**What the paper does.** CPW with 1 mm signal line in a two-axis vector magnet; VNA S21 1–15 GHz, 7 MHz steps; normalization to 700 mT; sweeps −220 → +220 mT in 2 mT steps for α = 0°–90° in 5° steps; 100 cycles of ±4 mT at Hcyc for α ≤ 30° (Sec. II.B). Spectra shown for 8 of 19 angles, cycled data for 4 of 7 angles.

**What standard practice requires.** Mode identification against established spectra and theory ([27], C-003); stated excitation geometry; stated microwave power (to exclude nonlinear or heating effects); cycling protocol specified well enough to repeat (Hcyc values); for intensity comparisons across angles, normalization of spectral weight.

**Assessment.** Sound for mode identification and for the cycled versus uncycled comparison at fixed angle, which is a well-controlled within-sample control (D-04). Geometry is stated precisely (A-06) and the paper itself flags the changing out-of-plane component. Gaps: microwave power, VNA settings and averaging not stated; Hcyc values not given; thermal history between angles not stated; spectra at 5°, 15°, 25° (cycled) not shown; spectral weights not quantified. The number of cycles (100) is low compared with the several thousand at which LTS nucleation saturates along ⟨100⟩ ([29], C-004), which limits what the absence at 30° can show.

**Claims affected.** D-07, D-08, E-08, E-15, E-17.

**What would close it.** Hcyc values and thermal history per angle; the cycled spectra at 25°; a cycle-number series (to several thousand) at 25°–30°.

## Topic 3: Field and angle calibration across two set-ups

**What the paper does.** Angular zero offset of 2–3° inferred from ±α asymmetry in magnetometry (Sec. III.B); a 15 mT discrepancy between the Kittel-mode minimum and H_c2 at 90° attributed to remanent fields and offsets of the vector magnet (Sec. III.D). No calibration of either magnet or rotator is reported.

**What standard practice requires.** The field at the sample determined independently, with remanent fields measured, particularly for low-field features such as H_s1^d ≈ 14 mT (T-SAMPLE-ENVIRONMENT 1); the angular accuracy of the rotator and the vector magnet (C-UNCERTAINTY 3).

**Assessment.** Gap, with limited effect. The internal symmetry check for the angle is a good use of the negative-angle data. The microwave offset is not explained by measurement, but where the LTS claims are made (α ≤ 30°), the two techniques agree on the characteristic fields, so the claims do not rest on the vector-magnet calibration. The remanent field of the MPMS magnet after the ±150 mT excursions is not stated; any such offset would shift the low-field H_s1^d ≈ 14 mT by the same amount at every angle and so does not affect E-04.

**Claims affected.** A-07, A-09.

**What would close it.** A field calibration of the vector magnet at large α; the rotator's angular accuracy.

## Topic 4: Sample, replication and shape

**What the paper does.** One cuboid from one crystal (A-02); no second sample; the paper states that the angular limits may depend on sample shape and field history (E-11).

**What standard practice requires.** For a threshold that the paper itself expects to be shape-dependent, a second sample of different shape (T-REPRODUCIBILITY 1–3); [16] (C-002) used several shapes to show the shape sensitivity of LTS signatures along ⟨100⟩.

**Assessment.** Gap, acknowledged by the paper. Using the same sample in both techniques is a strength: it removes sample-to-sample variation from the comparison of techniques. But the numerical limits (20°, 40°) apply to this sample and shape.

**Claims affected.** E-02, E-05, E-11.

**What would close it.** The same protocol on a sphere or a cuboid of different aspect ratio.

## Topic 5: Consistency between techniques

**What the paper does.** Compares transition fields (dotted lines in Figs. 3, 4) and the angular range of the LTS between magnetometry and microwave spectroscopy on the same sample with the same rotation geometry.

**What standard practice requires.** Same quantity in both, same field scale, same history (C-EVIDENCE 2).

**Assessment.** Sound. Field scales agree for α ≲ 40° (D-11); the LTS ranges overlap (E-15). The histories differ (one sweep with AC excitation versus deliberate cycling), which the paper discusses (E-13); its explanation is untested but does not affect the agreement itself.

**Claims affected.** E-15, E-13.

**What would close it.** A magnetometry sweep without AC excitation (tests E-13).

## Topic 6: Data availability and completeness of what is shown

**What the paper does.** No data or code availability statement; Fig. 1 shows all magnetometry angles 0°–90°, Fig. 2 shows −40° to 95°; microwave spectra shown for 8 of 19 angles.

**What standard practice requires.** Data for the main results in a repository or a statement of availability (C-AVAILABILITY 1); disclosure of which data are shown (C-STATISTICS 3).

**Assessment.** Gap for availability; partly sound for completeness (the selection of angles is stated in the caption and text, but the omitted cycled spectra include 25°, the angle that would narrow the microwave limit).

**Claims affected.** D-08, E-15.

**What would close it.** A data deposit with all spectra and magnetization curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis described | not enough detail to tell | Topic 1; B-03 |
| P-3 | Same values throughout | complies | C-08, C-09; abstract vs text checked |
| P-4 | Derived numbers recomputable | complies | E-12 |
| P-5 | Figures show what text says | complies | Groups B, C, D |
| P-6 | Separate measurements distinct | complies | Fig. 3(a)/(b) vs Fig. 5(a) differ as expected (same 0° data shown as spectrum cut) |
| P-7 | Null comparison | complies | D-03, D-04 (uncycled spectra; α ≥ 45°) |
| P-8 | Protection against expectation | departs | C-02, D-07 (no detection criterion) |
| P-9 | Alternatives tested | departs | E-08, E-13, B-05 |
| P-10 | Evidence matches tier | complies | Group E |
| P-11 | Independent lines of evidence | complies | E-02, E-05, E-15 |
| P-12 | Conclusions match results | departs | E-08 (narrower than written) |
| P-13 | Values beyond limits | complies | C-09 |
| P-14 | Processing steps described | not enough detail to tell | Topic 1 (dM/dH), Topic 2 (VNA settings) |
| P-15 | Unprocessed data shown | complies | Fig. 1 shows dM/dH and χ directly; Fig. 5 shows normalized spectra; A-05 not shown |
| P-16 | Robustness to processing | not enough detail to tell | C-02 |
| P-17 | Number of samples and repeats | departs | Topic 4 |
| P-18 | Effect sizes with uncertainties | departs | E-03, D-09 |
| P-19 | Choice of data shown disclosed | departs | D-08, Topic 6 |
| P-20 | Scatter vs measurement | complies | D-07 |
| P-21 | Uncertainties stated | departs | A-07, C-03 |
| P-22 | Uncertainties carried through | not enough detail to tell | E-04, E-12 |
| P-23 | Calibration described | departs | Topic 3 |
| P-24 | Dimensions, orientation, mounting | complies | A-02 |
| P-25 | Signal above detection limit | not enough detail to tell | C-02, D-07 |
| P-26 | Demagnetization handling | complies | Fields given as applied, stated; near-cubic shape; A-08, E-04 |
| P-27 | Field and frequency at sample | departs | A-09, Topic 3 |
| P-28 | Microwave power stated | departs | Topic 2 |
| P-29 | Probe coupling to the order | complies | B-06, D-05, E-16 (CCW mode); E-05 (signatures only) |
| P-30 | Transition vs crossover | complies | Sec. III.A coexistence acknowledged |
| P-31 | Volume fraction | complies | E-17 (qualitative, stated as such) |
| P-32 | Hysteresis intrinsic | complies | C-11 |
| P-33 | Transition width and inhomogeneity | not enough detail to tell | Sec. III.D discussion of inhomogeneous internal field |
| P-34 | Field at sample, remanence | departs | Topic 3 |
| P-35 | Full thermal and field history | departs | Microwave history between angles; Hcyc values |
| P-36 | Sweep direction and rate | complies | Sec. II (both directions, steps, cycling rate) |
| P-37 | Number of samples | departs | Topic 4 |
| P-38 | Independent preparations | departs | Topic 4 |
| P-39 | Variation tied to sample properties | departs | E-11 |
| P-40 | Preparation details | complies | CVT growth by citation; crystals from a stated source |
| P-41 | Comparison with other labs | complies | E-06, E-09, Phase 4 references |
| AH-1 | CCW identification criteria | complies | D-05 |
| AH-2 | Excitation geometry stated | complies | A-06 |
| AH-3 | Spectral weight normalized across angles | departs | E-17 (qualitative only) |
| AH-4 | Cycling protocol specified and adequate | departs | E-08, Topic 2 |

## Effect on verdicts

No verdict changed.
