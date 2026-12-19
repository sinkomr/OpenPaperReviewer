# Phase 5: Methods deep-dive

## Topic 1: Samples and their characterisation

**What the paper does.** Natural crystals from one mine; the 350 mg crystal used for neutrons is the one used in [25] (Sec. II). SM S1: EPMA Cu:S = 4:1 (±4%), powder XRD of a crushed crystal single-phase. The specimens used for SH, magnetization, NMR and ESR (mass, shape, whether cut from the same crystal) are not identified.

**What standard practice requires.** Characterisation of the specimens actually measured, and for single-crystal magnetic refinement, twinning and stacking disorder quantified and included in the model (P-42, P-43, P-53). [C-001] reported peak doubling along a*, twinning and order–disorder transitions in crystals from the same source.

**Assessment.** Gap. Composition and phase purity are shown and sound. Twinning and stacking disorder are not addressed, although they bear directly on the single-crystal magnetic refinement (domain-averaged intensities) and possibly on NMR line multiplicity. The specimen for each technique is not identified.

**Claims affected.** A-01, B-10, C-07.

**What would close it.** Single-crystal diffraction of the neutron crystal quantifying twin and stacking-fault fractions; identify each specimen.

## Topic 2: Specific heat and magnetization

**What the paper does.** Long-relaxation SH on a bare Cernox chip calibrated in field to 24 T at three temperatures, sample in Apiezon grease, two-axis rotator with Hall-sensor angle readout, 25 T cryogen-free magnet; PPMS SH to 0.3 K and 9 T; ΔCp plotted relative to a 24.1 T curve (Figs. 2, 3). Magnetization: PPMS dc to 14 T, sample re-glued manually for each angle (1–3°); pulsed-field data in Fig. 1d taken from earlier work.

**What standard practice requires.** Sample mass, addenda, absolute Cp and the reference used for ΔCp (P-31, P-32, P-13); M(H) temperature, sample mass and normalisation, angular uncertainty (P-35–P-37) [C-001 reports these for its own data].

**Assessment.** Sound for the purpose: transition positions in T, H and angle do not depend on absolute Cp, and two probes (SH, M) agree (A-10, A-15). Gaps are reporting gaps: no masses, no absolute Cp or entropy, no temperatures for Fig. 4 and Fig. 1d in their captions, no error bars on phase boundaries, inconsistent ΔCp reference between the Fig. 2 and Fig. 3 captions, SH data at 5–9 T down to 0.3 K not shown (A-06).

**Claims affected.** A-06 (Unsupported); otherwise none.

**What would close it.** Report masses, measurement temperatures, the ΔCp reference per panel, and show the 0.3 K data.

## Topic 3: Polarized neutron diffraction and its reduction

**What the paper does.** TAS-1, Heusler monochromator/analyzer, Mezei flipper, Px and Pz (SM) configurations, flipping ratio ~20 at 50 K, corrections following [38–40], ΔISF = I(1.6 K) − I(9 K) (Figs. 7, S2). Unpolarized CNCS maps confirm k = 0 (Fig. 6).

**What standard practice requires.** Magnetic origin by temperature dependence and polarization (P-23); correction for finite flipping ratio and for hydrogen spin-incoherent scattering, which appears largely in the SF channel (P-26); spurion checks (P-27); the full reflection list with errors (P-18) [C-001].

**Assessment.** Largely sound: polarization analysis plus temperature scans is the right tool for weak magnetic signals on strong nuclear peaks, and the (1 2 0) and (2 0 0) data are clear (B-02, B-03). Gaps: the correction parameters and the treatment of hydrogen incoherent background are not described; Fig. 7c shows 15 reflections while 23 are said to be collected (B-05); the interpretation of (2 0 0) omits the 0.23 m_a projection along c that the SM uses elsewhere (B-03).

**Claims affected.** B-03, B-05.

**What would close it.** A table of all reflections with corrected intensities and errors; the calculated (2 0 0) contribution of the a-component.

## Topic 4: Magnetic structure refinement

**What the paper does.** Γ4 (P2′1/a) chosen; the scale factor fixed from paramagnetic data; all four Cu moments fixed equal; moments constrained to the ab-plane; four angles refined at fixed moments 0.4–1.1 µB (Table S3); two "most symmetric" models shown (Fig. 8) with 0.47(1) and 0.70(1) µB; a P-1 collinear-chain model reported as "significantly worse" without numbers.

**What standard practice requires.** Refine all symmetry-allowed models against the same data and report their agreement factors with a significance criterion (P-24, P-47); quantify parameter correlations and derive the moment's confidence interval from the R-factor profile (P-46, P-49); state form factor, extinction and absorption (P-25); test collinear alternatives within the chosen irrep (P-8) [C-001].

**Assessment.** Gap, and the one that bears most on the headline. The fixed-moment scan is a reasonable way to expose the size–angle correlation, and the paper is candid that no solution is unique. But: (i) RwF2 is flat from 0.6 to 1.1 µB (14.1–15.0%), so the moment is not determined, and the text's "0.45 to 0.9 µB" range and the ±0.01 µB uncertainties do not match Table S3 (B-07, B-08); (ii) the best fits sit at or above the spin-only Cu2+ moment (~1.0 µB for g ≈ 2.03), an implausible value for a quasi-1D S = 1/2 magnet with an earlier estimate of 0.3 µB, and 0.4 µB fits much worse (36.7%), so either the earlier estimate or the present normalisation needs explaining (P-12); (iii) no R-factor is reported for any collinear model (B-12), so "noncollinear" is a preference within the constraints, not a demonstrated result (B-10); (iv) the equal-moment and in-plane constraints, and possible twinning (Topic 1), are untested inputs.

**Claims affected.** B-07, B-08, B-10, B-11, B-12, E-03, E-05.

**What would close it.** Refine the best collinear Γ4 model (common direction free in the ab-plane), the Fig. 8 models, and a model with b-components fixed to zero against the same reflections; report RwF2, χ² and a Hamilton-type significance test; give the moment's interval and the normalisation (nuclear reflections used, extinction).

## Topic 5: Proton NMR

**What the paper does.** Field-swept 1H spectra at fixed frequency, H∥a* at 149.65 and 315.1 MHz and H∥b at 149.65 MHz, 1.7–150 K; field calibrated with 27Al; spectra normalised; interpretation qualitative (Sec. III.D, IV).

**What standard practice requires.** Shift reference and relation of shifts to bulk susceptibility (P-29); distinguishing static internal fields from shifts and fluctuations, line assignment, and conversion of internal fields with a stated coupling (P-30); simulations for candidate structures [C-005].

**Assessment.** Gap. The data are good and the two-frequency design is valuable, but it is not exploited: the shifts of the low-field line above TN scale at least with the applied field (ratio 2.3–2.8 for a field ratio of 2.1), the signature of a field-induced shift rather than the quasi-static SRO the paper reports (C-05). No T1/T2 data, no shift-versus-χ plot, no dipolar-field simulations for the collinear and noncollinear structures (C-07, D-03). Symmetry of P2′1/a gives one ± pair of lines per H site for any Γ4 structure, so line counting cannot separate collinear from noncollinear order (C-07).

**Claims affected.** C-05, C-07, C-09, D-03, D-05, D-06, D-07.

**What would close it.** Plot shift versus T and versus χ for both frequencies; measure T1 and T2 across 6–40 K; simulate spectra from dipolar fields for the candidate ordered and high-field states.

## Topic 6: Consistency between techniques and with earlier work

**What the paper does.** Combines SH, M, polarized and unpolarized neutrons, NMR and ESR; compares with [25–27].

**What standard practice requires.** The same quantity has the same value across sections and sources, and differences are explained (P-3, P-54).

**Assessment.** Mixed. Sound: Ha, Hb, TN and the magnetization doubling agree across SH, M and the literature (A-10–A-13). Gaps: the gap used for the spin-flop estimate (1.5 meV) differs from the 1.0(1) meV of the cited source (B-15); the ordered moment (0.5–1.1 µB) differs from the earlier 0.3 ± 0.15 µB without comment; the Discussion invokes "small moment canting off the ab-plane" for H∥c while the abstract says "confined to the ab-plane"; Jb and Ja are attributed to [25, 26], which do not give them (B-14).

**Claims affected.** B-07, B-10, B-14, B-15.

**What would close it.** Reconcile the gap and moment values with [25], and state the source of Jb and Ja.

## Topic 7: Statistics and uncertainties

**What the paper does.** Two moment values carry uncertainties (±0.01 µB); critical fields, TN, g, shifts, Jb, Ja and R-factor differences carry none; one crystal per technique.

**What standard practice requires.** Uncertainties on reported quantities and their derivation (P-17, P-20, P-21); number of independent specimens (P-16, P-53).

**Assessment.** Gap. The single quoted uncertainty is not consistent with the refinement (B-08); model preferences rest on R-factor differences without a criterion (B-10, B-12). Single-specimen measurements are usual for natural crystals, and agreement with [25] and [27] partly substitutes for replication.

**Claims affected.** A-10 (note only), B-08, B-10, B-12.

**What would close it.** Error bars on phase-boundary points and critical fields; moment interval from the R profile; R-factor significance tests.

## Topic 8: Availability of data and supplementary material

**What the paper does.** "The data that support the findings of this article are not publicly available. The data are available from the authors upon reasonable request." (Sec. VI). The SM is not in the arXiv PDF and has no ancillary-file entry; it is inside the arXiv source archive.

**What standard practice requires.** Data in a repository with an identifier, or a reason for withholding (P-1); analysis inputs (reflection lists, refinement files) sufficient to repeat (P-2).

**Assessment.** Gap. Data and refinement inputs (reflection list, FullProf files) are not available; readers cannot repeat the refinement or the NMR shift analysis.

**Claims affected.** B-05, B-07, B-10, C-05.

**What would close it.** Deposit the reduced neutron intensities, refinement files, SH maps and NMR spectra in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 4, 8 |
| P-3 | Same value everywhere | departs | B-07, B-15; Topic 6 |
| P-4 | Derived numbers recompute | complies | A-14, B-15 (arithmetic correct; input gap differs) |
| P-5 | Figures match text | departs | B-05; A-13 (30 T not in figure) |
| P-6 | Control comparison | complies | A-05, B-02, C-04 (H∥c, NSF, H∥b serve as controls) |
| P-7 | Protection against expectation | not enough detail to tell | not addressed in paper |
| P-8 | Alternatives tested by measurement | departs | A-09, B-10, B-12, C-05, C-07, D-02, D-03 |
| P-9 | Evidence proportionate | departs | B-10, C-05, D-05 |
| P-10 | Independent lines of evidence | complies | A-10, A-15 (SH + M); B-10 partly (neutrons + bulk) |
| P-11 | Conclusions match results | departs | B-11, D-04, D-08, E-03 |
| P-12 | Values beyond limits | departs | Topic 4 (fits at/above 1 µB) |
| P-13 | Processing steps described | not enough detail to tell | Topics 2, 3 |
| P-14 | Unprocessed data shown | departs | A-06, B-13, D-02 (data not shown) |
| P-15 | Robust to processing | not enough detail to tell | Topic 2 (ΔCp reference) |
| P-16 | Sample size stated | not enough detail to tell | Topic 7 |
| P-17 | Effect sizes with uncertainties | departs | Topic 7 |
| P-18 | Selection of what is shown disclosed | departs | B-05 |
| P-19 | Scatter fits measurement | complies | A-08, B-02 (scatter as expected) |
| P-20 | Uncertainty stated | departs | A-11, Topic 7 |
| P-21 | Uncertainty propagated | departs | B-08 |
| P-22 | Calibration described | complies | A-10 (thermometer, Hall sensors, 27Al) |
| P-23 | Magnetic origin of scattering | complies | B-02 |
| P-24 | Symmetry analysis and alternatives | departs | B-06, B-10 |
| P-25 | Ordered-moment normalisation | not enough detail to tell | B-08, Topic 4 |
| P-26 | Hydrogen incoherent scattering | not enough detail to tell | B-04, Topic 3 |
| P-27 | Spurious scattering excluded | complies | B-01 (temperature differences remove spurions) |
| P-28 | Inelastic features vs resolution | not enough detail to tell | B-14 |
| P-29 | NMR shift reference and χ relation | departs | C-05 |
| P-30 | Static field vs fluctuation; assignment | departs | C-02, C-05, C-07 |
| P-31 | SH sample mass and share | not enough detail to tell | Topic 2 |
| P-32 | Addenda subtraction | not enough detail to tell | Topic 2 |
| P-33 | Method resolves anomaly | complies | A-02–A-04 |
| P-34 | Anomaly size / entropy | not enough detail to tell | Topic 2 |
| P-35 | Magnetization mounting and moment | not enough detail to tell | A-08 |
| P-36 | Normalisation to µB/f.u. | not enough detail to tell | A-12 |
| P-37 | M(H) temperature stated | departs | A-08 |
| P-38 | Order parameter of field-induced transition | departs | D-04 |
| P-39 | Crossover vs transition | complies | D-07 (crossover reading reasonable) |
| P-40 | Order of transition (hysteresis) | not enough detail to tell | A-15 |
| P-41 | Static long-range order vs SRO | departs | A-06, C-05, C-09 |
| P-42 | Order belongs to main phase | complies | A-01 |
| P-43 | Structural disorder considered | departs | A-01, Topic 1 |
| P-44 | ESR field, frequency, directions | departs | D-02 |
| P-45 | Parameters vs data | complies | B-10 (4 angles + scale vs 23 reflections) |
| P-46 | Parameter correlations | departs | B-07, Topic 4 |
| P-47 | Model-comparison criterion | departs | B-06, B-10, B-12 |
| P-48 | Fixed/tied parameters and their effect | departs | B-07, Topic 4 |
| P-49 | Origin of fitted uncertainties | departs | B-08 |
| P-50 | Beam footprint and sample | not applicable | single crystal fully bathed is standard; not material to claims |
| P-51 | Resolution stated | not enough detail to tell | B-14 (CNCS resolution given in [25], not here) |
| P-52 | Instrument configuration | complies | Sec. II (TAS-1 and CNCS settings given) |
| P-53 | Number of specimens | not enough detail to tell | A-01, Topic 1 |
| P-54 | Comparison with other laboratories | complies | A-10, A-11 (agreement with [25], [27] discussed) |

## Effect on verdicts

No verdict changed.
