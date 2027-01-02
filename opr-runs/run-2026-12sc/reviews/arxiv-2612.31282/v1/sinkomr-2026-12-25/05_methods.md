# Phase 5: Methods deep-dive

## Topic 1: STEM and EDS composition

**What the paper does.** HAADF-STEM thicknesses (Fig. 1, Table S1, ± 1 nm) and EDS maps and profiles quantified in GMS (p. 15–16).

**What standard practice requires.** Stated quantification factors or standards and an absorption treatment for absolute compositions [C-010].

**Assessment.** Thickness trends are sound and are seen across STEM, EDS, SIMS and diffraction. Gap: no quantification method or standard is described; the profile reads about 18 at.% Nb on the Si side of the control; bottom-layer values (12–18 at.% Nb) are not reconciled with NbSi2.

**Claims affected.** B-02, B-09, B-04.

**What would close it.** Quantification against an NbSi2 and an elemental standard; separate spectra of crystallites and matrix.

## Topic 2: Diffraction and phase identification

**What the paper does.** GIXRD at 3°, specular XRD, rocking curves, FFTs indexed to NbSi2 (Figs. 3, S3, S4, S7).

**What standard practice requires.** Agreement of several reflections and zone axes with a reference structure [C-008].

**Assessment.** Sound: recomputed NbSi2 positions match the plotted lines and the new peaks, and two zone axes index. No fitted rocking widths or lattice parameters are printed.

**Claims affected.** B-07, C-05, C-06.

**What would close it.** A table of fitted positions and widths.

## Topic 3: Resonator sensitivity to the silicide

**What the paper does.** States that the design has relatively high MS participation and cites [33]–[35] (p. 11).

**What standard practice requires.** A simulated participation ratio for the layer in question, so that measured loss bounds its loss tangent [C-004] [C-001].

**Assessment.** Gap: no geometry or participation is given, and whether the silicide is conducting (field excluded from the layer) or dielectric (participation growing with thickness) is not discussed.

**Claims affected.** D-01, E-01, E-02.

**What would close it.** Electromagnetic simulation of the measured layer stack and a conductivity or superconducting-gap measurement of the silicide.

## Topic 4: Loss statistics and data selection

**What the paper does.** One-way ANOVA with Tukey for TLS loss, Welch ANOVA with Games–Howell for QPI (p. 11–12).

**What standard practice requires.** A stated unit of replication, chips and cooldowns, exclusion rules, fit uncertainties and allowance for temporal fluctuation [C-006]; separation of loss terms over a sufficient power range [C-005].

**Assessment.** The raw loss-against-power curves and every plotted point are shown, which is good practice and lets the tests be approximately reproduced. Gaps: chips and cooldowns per condition are not given; QPI has fewer points than TLS loss (6 against 15 at 6 h) with no rule; absence of significance is read as absence of effect; no interval is given.

**Claims affected.** D-02, D-03, D-05, E-02.

**What would close it.** A per-resonator table (chip, cooldown, frequency, fit values, uncertainties) and hierarchical or chip-level analysis with confidence intervals.

## Topic 5: Sample preparation and controls

**What the paper does.** One room-temperature control, three in-situ anneals, one hot deposition, one combined treatment; identical patterning (p. 14–18).

**What standard practice requires.** A control differing only in the treatment, with replicate depositions where small differences are interpreted.

**Assessment.** The in-vacuum anneal before air exposure is a sound design that isolates the buried interface from surface oxidation. Gap: one film per condition appears to have been made (not stated), and thermal treatment also changes roughness, strain and Tc, so loss differences cannot be assigned to the silicide alone.

**Claims affected.** A-05, A-07, D-04, E-01.

**What would close it.** Replicate depositions.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code.

**What standard practice requires.** A repository for the data behind headline results.

**Assessment.** Gap: the per-resonator fits are not deposited.

**Claims affected.** D-05.

**What would close it.** Deposit S21 traces and fit results.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 4 |
| P-3 | Uncertainties stated | not enough detail to tell | Topics 2, 4 |
| P-4 | Calibration and propagation | departs | Topic 1 |
| P-5 | Control present | complies | Topic 5 |
| P-6 | Blinding or pre-set analysis | not enough detail to tell | Topic 4 |
| P-7 | Alternatives measured | departs | claims D-01, E-01 |
| P-8 | Processing described | not enough detail to tell | Topics 1, 4 |
| P-9 | Unprocessed data shown | complies | Figs. S1, S9 |
| P-10 | Robust to fit choices | not enough detail to tell | Topic 4 |
| P-11 | Evidence proportionate | departs | claims E-01, E-02 |
| P-12 | Independent methods | complies | claims A-03, B-07 |
| P-13 | Conclusions match results | departs | claims B-09, E-02 |
| P-14 | Values beyond limits | complies | no value beyond a known limit was found; claim B-02 |
| P-15 | Consistency of samples and values | departs | claims B-02, B-09 |
| P-16 | Numbers recompute | departs | claim C-07; B-09 |
| P-17 | Figures show what text says | departs | claims A-09, B-04, C-06 |
| P-18 | Separate data | complies | Fig. S10 repeats Fig. 5 data with one added group, as expected |
| P-19 | Replication unit and n | departs | Topic 4 |
| P-20 | Effect sizes | departs | claim D-05 |
| P-21 | Exclusions disclosed | departs | claim D-05 |
| P-22 | Scatter consistent | complies | Fig. 5 |
| P-23 | EDS quantification | departs | Topic 1 |
| P-24 | Phase and composition consistent | departs | claim B-02 |
| P-25 | Participation given | departs | Topic 3 |
| P-26 | Loss terms constrained | not enough detail to tell | Topic 4 |
| P-27 | Temporal and chip variation | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
