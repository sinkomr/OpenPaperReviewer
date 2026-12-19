# Phase 5: Methods deep-dive

## Topic 1: Single-emitter identification by photon correlation

**What the paper does.** HBT g(2) on bright spots: example at room temperature (Fig. 2a, g2(0) ≈ 0.1), at 12 K (Fig. 3a, minimum 0.28 on a plateau of 1.55), on a SEM-imaged particle (Fig. S1, 0.26 ± 0.08) and as a histogram over 67 spots (Fig. S4: 57 below 0.5). Single-emitter criterion g2(0) < 0.5 (p. 3).

**What standard practice requires.** Single-photon purity is estimated from g(2)(0) and a background spoils it [C-001]; the criterion g2(0) < 0.5 is normally applied to a function normalized to its long-delay plateau, with a stated background treatment.

**Assessment.** Sound for the question "is the emitter in this spot single?". The plateaus of 1.25–1.55 in three inset plots and a "B = 0.35" in the S1 legend are not explained (bunching from blinking, or an unnormalized trace), but under either reading the minimum is below 0.5 (raw or divided by plateau), so the criterion is passed. Gap: the 67 spots were chosen without a stated rule, and the unit is a spot, not a SEM-identified particle.

**Claims affected.** A-03, A-05, A-06, A-07, A-08.

**What would close it.** g(2) on every particle in SEM-registered fields, with the normalization and background correction stated.

## Topic 2: Location of the guest and characterization of the particles

**What the paper does.** Reprecipitation of C78 with GQDs in THF into methanol, spin coating, SEM on Si/SiO2 for size (Figs. 1e, S2, S8), PL maps co-registered with SEM for one field (Fig. 1) and with the optical image for another (Fig. S1). The particles are "almost spherical", with fused dimers, trimers and agglomerates (S2). TEM is "planned" (p. 6).

**What standard practice requires.** A claim of embedding rests on a depth-resolving probe (cross-section TEM, tomography) and on a control without the guest.

**Assessment.** Gap. Size is measured; location of the guest, crystallinity and internal structure are not. The SI calls the particles "crystals" and the text speaks of crystallinity as an open question. No undoped-C78 control spectrum or map is given. The paper's own lifetime argument places many emitters near the surface.

**Claims affected.** A-04, A-08, C-09, E-08, E-09, E-13, F-05.

**What would close it.** Cross-sectional TEM or diffraction on particles after PL characterization, and an undoped control.

## Topic 3: Lifetime measurement and fitting

**What the paper does.** TRPL on single emitters, monoexponential fits (Figs. 2b, 3b), statistics over 17–18 emitters (Fig. S4), four emitters at 12 K (p. 5).

**What standard practice requires.** Fit window, IRF, background treatment and uncertainty per decay; the same procedure for sample and reference; the choice of background changes a monoexponential lifetime.

**Assessment.** Gap in disclosure. By digitization, the plotted fits in Figs. 2b and 3b are monoexponentials plus a constant background (τ = 3.08 ns with ≈10 counts; 2.79 ns with ≈66 counts), and a straight exponential through the same curves gives ≈3.8 and ≈4.0 ns, so lifetimes depend on an undisclosed choice by up to ≈25%. The printed values (3.1, 2.8 ns) are consistent with the plotted fits. Fits start at ≈1.5 ns and the IRF is not mentioned. Counts reach 300–1300 at the peak, enough for stable fits.

**Claims affected.** B-05, B-06, C-05, C-06, C-07, D-03, D-04.

**What would close it.** Fit window, offset, IRF and per-decay uncertainties, and identical treatment of the PS and solution data.

## Topic 4: Reference conditions (solution and polystyrene)

**What the paper does.** Solution: τ = 2.6 ns, QY above 90% (p. 4). PS: ZPL 664 nm; lifetimes ≈2.3 ± 0.1 ns, range 2.1–2.55 ns; one 12 K spectrum (p. 3–4, Fig. S7).

**What standard practice requires.** A comparison against a reference shows the reference data, with n, handled the same way (P-6, P-24).

**Assessment.** Gap. The reference data carry the lifetime and ZPL arguments but no figure, table or citation shows them. The solution QY agrees with [2] (C-002: 91%). The PS ZPL and lifetimes could not be verified in [2]'s main text.

**Claims affected.** B-02, B-03, C-01, C-02, C-04, C-06, C-09.

**What would close it.** A supplementary figure of the PS and solution measurements.

## Topic 5: Quantum-yield inference from lifetimes

**What the paper does.** Infers QY from τ/τR with τR scaled by 1/n (82–99% in PS), and argues that the longer NP lifetime and the lifetime's temperature independence show that QY is maintained and non-radiative channels negligible (pp. 4–6).

**What standard practice requires.** QY = τ/τR; one of the two is measured in each environment, or QY is measured by an absolute method.

**Assessment.** Gap, the most consequential in the paper. In the NP the radiative lifetime is concluded to be changed, so the total lifetime cannot give the QY. For a mean τ of 3.2 ns, QY = 1.0, 0.8, 0.64 or 0.5 for τR = 3.2, 4.0, 5.0 or 6.4 ns; all agree with the data. The refractive-index scaling is the paper's "rough" choice; with two other standard local-field forms τR,PS is 2.0 or 2.35 ns and the implied PS QY exceeds 100% for part of the range.

**Claims affected.** C-04, C-07, C-08, D-04.

**What would close it.** An absolute QY measurement of the particles (integrating-sphere on an ensemble or dense film), or an independent determination of τR.

## Topic 6: Low-temperature spectroscopy, resolution and integration time

**What the paper does.** 12 K PL, 30 s spectrum (Fig. 3a), time-resolved series at 3 s (Fig. 4a) and 1 s (Fig. 4c); linewidths of 1.5 meV and 0.7 meV; 0.7 meV "corresponds to the current spectral resolution" (pp. 5–6); excitation 13 kW·cm⁻².

**What standard practice requires.** The resolution is measured with a narrow line; widths are compared at equal integration time; the quoted width is an upper bound on the true width if it equals the resolution; the excitation dependence of the jitter is checked [C-001, on spectral diffusion].

**Assessment.** Partly sound: the time-trace approach is the right way to show spectral diffusion, and the plots support the readings (E-01 to E-03). Gaps: the resolution value has no measurement behind it, the two emitters have different integration times, there is no power dependence, and the sample temperature and sample environment are not described. The ≈4 nm blue-side line in Fig. 4c is not explained.

**Claims affected.** D-01, E-01, E-02, E-03, E-10, E-11, E-12.

**What would close it.** Instrument response from a laser line, widths of the same traces rebinned to equal times, a power series.

## Topic 7: The size series and its sampling

**What the paper does.** C78 concentration doubled to enlarge the particles (mean 585 → 900 nm; n = 24 and 25, Fig. S8); one emitter from each preparation compared at 12 K (Fig. 4).

**What standard practice requires.** A comparison of conditions has several independent emitters per condition, the size of each measured particle, and one varied parameter [C-001, on spectral diffusion in matrices].

**Assessment.** Gap, acknowledged by the authors as "preliminary". The size histograms overlap (about 600–800 nm), the measured particles' sizes are unknown, other variables change with concentration (growth kinetics, GQD loading, crystallinity), and the SI gives the concentrations in two incompatible ways (1/2 or 0.1/0.2 mg/mL).

**Claims affected.** E-10, E-12, E-13.

**What would close it.** A statistical series with SEM-measured particle sizes and a stated GQD:C78 ratio.

## Topic 8: Statistics, selection and sample sizes

**What the paper does.** 67 spots for g(2); "over 70" for ZPL; 18 (text) or 17 (figure) lifetimes; 35 spots for photostability; four lifetimes at 12 K; two 12 K time traces; four polarization examples; one PS spectrum.

**What standard practice requires.** The unit of replication, the selection rule and the number of preparations are stated (P-19, P-20).

**Assessment.** Gap in reporting; the descriptive statistics that are shown reproduce (85% below 0.5, 63% above 300 s, mean sizes, lifetime mean and SD). There is no statement on how spots were chosen, how many preparations were made, or how typical the examples are; the PS reference spread (0.1 ns) against the NP spread (0.6 ns) is not discussed.

**Claims affected.** A-04, A-06, A-07, B-01, B-04, B-05, D-03, E-12.

**What would close it.** Selection rules and the number of preparations, and per-emitter tables.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** Supplementary figures S1–S8 are included in the PDF; "Supporting Information Available" has no text; no data or code statement.

**What standard practice requires.** A stated location of the data behind the main results, or a reason why not.

**Assessment.** Gap. The raw data behind the headline measurements are not available or pointed to.

**Claims affected.** All quantitative claims.

**What would close it.** A repository with spectra, decays, g(2) traces and SEM size lists.

## Topic 10: Internal consistency

**What the paper does.** Numbers recur in the text, figure captions and SI.

**What standard practice requires.** One value for each quantity.

**Assessment.** Mostly sound; the values recomputed reproduce (2.89 and 2.57 ns, 85%, 63%, 585 and 900 nm, 3.2 ± 0.6 ns, the 12 K peak positions and replicas). Departures: 18 lifetimes in the text against 17 in Fig. S4; "over 70" against 67; concentrations (1/2 against 0.1/0.2 mg/mL); the Fig. S3 caption names panels (a) and (c) for a figure with (a) and (b) and the figure is not referred to in the text; "Supporting Information Available" without content.

**Claims affected.** A-01, B-05.

**What would close it.** Reconciling the counts and concentrations.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 1, 3; A-01, B-01 |
| P-3 | Uncertainty on headline quantities | departs | B-01, B-05, C-01; Topic 3 |
| P-4 | Uncertainty carried through | departs | C-01, C-04 |
| P-5 | Calibrations described | departs | E-11; Topic 6 |
| P-6 | Control where effect absent | departs | A-04, C-02, F-05; Topics 2, 4 |
| P-7 | Alternatives tested | departs | A-08, C-04, C-09, E-09; Topics 2, 5, 7 |
| P-8 | Processing steps described | departs | A-05, B-06; Topic 3 |
| P-9 | Raw data shown with processed | departs | B-01, D-03; Topic 3 |
| P-10 | Robustness to processing | departs | B-06; Topic 3 |
| P-11 | Evidence in proportion | departs | E-12, C-08; Topic 7 |
| P-12 | Independent lines of evidence | departs | A-08, C-08, E-12 |
| P-13 | Conclusions match results | departs | A-08, C-08, E-12, E-13 |
| P-14 | Values beyond established limits | complies | E-11 (g2(0) ≥ 0; QY above 100% is shown to arise only under alternative models, C-04); no value exceeds a limit as reported |
| P-15 | Same samples and values everywhere | departs | A-01, B-05; Topic 10 |
| P-16 | Derived numbers recompute | complies | A-02, A-06, B-04, C-03, E-06; Topic 10 |
| P-17 | Figures show what text says | complies | E-01, E-03, E-10; Fig. S3 caption is mislabelled |
| P-18 | Separate panels, separate data | complies | A-03, D-02; no repeated trace found in Figs. 2–4 and S1–S8 |
| P-19 | Independent units stated | departs | A-07, E-12; Topic 8 |
| P-20 | Analysis choices disclosed | departs | A-06, A-07; Topic 8 |
| P-21 | Scatter fits the measurement | not enough detail to tell | B-05 (SD 0.6 against 0.1 ns in PS, not discussed) |
| P-22 | g(2) normalization and criterion | not enough detail to tell | A-05; Topic 1 |
| P-23 | Occupancy per nanoparticle | departs | A-07, A-08; Topic 1 |
| P-24 | TRPL fit procedure stated and matched | departs | B-05, B-06, C-02; Topic 3 |
| P-25 | QY supported by measurement | departs | C-07, C-08, D-04; Topic 5 |
| P-26 | Linewidth at equal time, resolution measured | departs | E-11, E-12; Topic 6 |
| P-27 | Jitter mechanism and size effect tested | departs | E-08, E-09, E-12, E-13; Topic 7 |

## Effect on verdicts

No verdict changed.
