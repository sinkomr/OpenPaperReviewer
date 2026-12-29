# Review of "Optically induced charge transfer in a topological insulator observed with 10.8 eV time-resolved photoemission spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.21808v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a 10.8 eV, 120 kHz time-of-flight TR-ARPES setup and, on cleaved Bi2Se3 at room temperature, reports that 1.5 eV excitation is followed by bulk-to-surface electron transfer and a non-equilibrium surface distribution lasting about 6 ps. The data show a clear, internally consistent rise in momentum-integrated photocounts (-0.35 to 0.6 eV, about 37 percent at 0.6 ps) that disappears non-exponentially by about 6 ps. Reading this as transferred surface electrons is plausible and agrees with earlier work, but assumes that the photoemission matrix element does not depend much on energy and that bulk states add little; neither is tested. The claim that the distribution is not Fermi-Dirac between 0 and 6 ps is not tested either, and the energy resolution of the new setup is not measured.

**In plain language.** A laser flash excites a crystal whose surface conducts differently from its inside, and a second flash counts surface electrons afterwards. More electrons are counted shortly after the first flash, which may well mean they moved from the inside to the surface. The paper does not rule out other reasons for the extra counts, and does not test its statement that the electrons' energies depart from a heated equilibrium pattern.

## 2. What the paper establishes

- A working setup with 2D momentum coverage and a measured cross-correlation of at most 475 fs (A-02, A-03, A-05, A-06).
- Static surface-state dispersion with narrow momentum distributions comparable to literature (B-01, B-02).
- Energy-dependent transients: higher states fill first, rise times differ by about 0.2 ps, decay times lengthen from 1.24 to 3.91 ps toward EF, and the hole signal stays flat to about 4 ps (C-01, C-03, C-06; C-02, C-05 in part).
- A robust excess of counts above EF relative to the loss below at early times, balanced after about 6 ps (D-06, E-01, E-02). Fig. 3D and an independent integration of the Fig. 4 spectra agree.
- The count decay is not a single exponential ending at the pre-pump level (D-07). This rests on the plotted points; the plotted fit curve is itself one exponential and no residuals are shown.
- Indirect population of the surface state at 1.5 eV, as cited (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Count excess read as electrons moving between bulk and surface without testing the alternatives (D-02, D-03, D-08)

All intensity is assigned to surface-state filling (p. 9). Photocounts are |M|^2 × density of states × f. If |M|^2 is larger for states above EF than below, or if bulk conduction-band electrons are detected, counts rise when carriers are excited and fall as they relax, with less or no transfer. The paper argues from Fig. 3B that bulk states contribute little (p. 9), but Fig. 2D,E show sizeable intensity away from the surface-state peaks and no separation is made. In favour of the paper: a matrix element alone would need to be several times larger for filled than for emptied states, the transfer needs only about 1 percent of the absorbed photons (estimate in D-02, fluence and reflectivity assumed), and bulk-to-surface filling is reported for Bi2Se3 [C-001] [C-003]. "Dominated" holds, even granting the assumption, mainly for the first 2-3 ps. The later back transfer to the bulk is inferred from the same total counts: the decay is non-exponential, as stated, but its shape does not show where the electrons go. To resolve: surface and bulk momentum masks, and a bound on the matrix-element energy dependence.

#### I-2: Non-Fermi-Dirac character not established by the distribution analysis (E-04, E-06, F-01)

- Fig. 4C compares only -2 and 9 ps. Fitting these implies nothing about other delays (E-06).
- Simple tests here find hot Fermi-Dirac forms fit the 0.6-6 ps spectra no worse than the 9 ps one, both in the 0.1-0.55 eV tails and in the ratio to -2 ps from -0.2 to 0.3 eV (E-04). They ignore resolution and are not proof of thermalization.
- Ref. 43 [C-002] varied temperature and chemical potential and reports thermalized surface electrons at all resolved delays; ref. 42 [C-003] likewise uses hot Fermi-Dirac fits.
- What stands: the pumped distribution differs strongly from the pre-pump one up to and beyond 6 ps (F-01). Non-thermal behaviour in the first picoseconds is plausible [C-004], but is not shown here.
- Related, minor: no model supports the statement that a time-dependent temperature cannot give the flat hole signal (C-08). The 395 K at 9 ps is conditional on an input 300 K, while the raw pre-pump tail is broader than that (E-07).

To resolve: fit all delays with T(t), mu(t), one fixed density-of-states and matrix-element factor and a measured resolution.

![Fig. 4B,C of the paper](figures/fig4bc.png)

*What to look at: panel B, smooth high-energy tails at all delays; panel C, the only comparison with a Fermi-Dirac model (-2 and 9 ps), with a departure near EF. From Fig. 4 of Chulkov et al., arXiv:2612.21808v1; cropped to panels B and C and resized.*

#### I-3: Energy resolution of the headline instrument not measured (A-01)

Only a 10-20 meV bandwidth is stated. The MDC-width comparison cannot distinguish 15 from 60 meV (B-04). Time resolution (475 fs) is between published values of 250 fs [C-007] and 700 fs [C-006]. To resolve: a Fermi-edge measurement.

## 4. Minor and cosmetic points

- Eq. (4) as printed is negative and unbounded before onset (C-07); probably (1/2)[1 + erf] was fitted (hypothesis).
- "Almost 30%" is about 37 percent at the peak of Fig. 3D; no uncertainty; axis label N/Nmax exceeds 1 (D-01).
- Depletion below EF saturates within the time resolution of the high-energy peak, though the fits put it 0.2-0.3 ps later (C-02).
- Fig. 3D should show residuals: its single-exponential fit curve lies above the points after 5.5 ps (D-07).
- The hole-signal argument against a temperature-only model has no calculation (C-08); 395 K needs an uncertainty and its 300 K assumption stated (E-07).
- Novelty of the population change is not shown (D-05); Hajlaoui et al. [C-004] is relevant uncited work.
- Probe duration is an upper bound; trace energy is 0.525 eV in text and 0.6 eV in the Fig. 1 caption (A-03).
- Bandwidth, space-charge absence, fit-parameter interdependence, kink motion, deviation from exponential fits and recovery "by 6 ps" need caveats (A-04, B-03, B-05, C-04, C-05, E-03, E-05, E-08, F-02).
- Figure callouts: "Fig. 2B" for 3B (p. 9), "Fig. 3B" for 3D (p. 12), Table 1 caption "Fig. 2C" for 3C. Eq. (2) prints h for ħ. Refs. 27/45 and 29/46 are duplicates (27 dated 2003).

## 6. References

[41], [47], [17], [18] and [40] support their use. [43] and [42] support it in part (chemical potential omitted; electron-phonon cooling concerns temperature, not particle number). [44] could not be accessed. Ref. 47's preprint figure reads about 38-68 meV at 250 K against the paper's 34-69 meV; the published version was not opened.

## 7. Methods

Sound: the nearly collinear geometry, spot characterization, count rate below one electron per pulse on average, long pre-zero baseline, and 2D momentum collection. Gaps: energy resolution and space-charge tests; surface/bulk separation; exact fit function and residuals; per-delay distribution fits; doping, fluence definition, repeats, normalization and a data deposit.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Surface-mask versus bulk-mask counts against delay, and a matrix-element check (I-1).
2. Global Fermi-Dirac fits of all delays with a measured resolution (I-2, I-3).
3. Fermi edge versus probe and pump intensity (space charge).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: combined high-performance capability | established in part |
| A-02: large momentum coverage | established |
| D-02: bulk-to-surface electron transfer in 0.6 ps | established in part |
| D-03: dynamics dominated by charge transfer | established in part |
| F-01: non-equilibrium, non-Fermi-Dirac surface population | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Combined capability of the setup | 1 | Partially Supported | Major | High |
| A-02 | Large momentum coverage | 1 | Supported |  | High |
| A-03 | Probe pulse duration | 1 | Partially Supported | Minor | High |
| A-04 | Probe bandwidth | 1 | Unsupported | Minor | High |
| A-05 | Comparison of time resolution | 1 | Supported |  | High |
| A-06 | Collinear geometry | 1 | Supported |  | High |
| B-01 | Momentum distribution widths | 1 | Supported |  | Medium |
| B-02 | Self-energy broadening | 1 | Supported |  | Medium |
| B-03 | No space-charge broadening | 2 | Partially Supported | Minor | Medium |
| B-04 | Energy resolution inferred from MDC width | 2 | Unsupported | Minor | High |
| B-05 | Surface-state selectivity | 2 | Partially Supported | Minor | Medium |
| C-01 | Upper states fill first | 2 | Supported |  | Medium |
| C-02 | Timing of the depletion maximum | 2 | Partially Supported | Minor | Medium |
| C-03 | Rise time grows toward EF | 1 | Supported |  | High |
| C-04 | Correlation of rise and onset | 2 | Unsupported | Minor | Medium |
| C-05 | Slower, less exponential decay at low energy | 2 | Partially Supported | Minor | Medium |
| C-06 | Flat hole population | 2 | Supported |  | High |
| C-07 | Fit function, Eq. (4) | 1 | Contradicted | Minor | High |
| C-08 | Hot Fermi-Dirac cannot give the flat hole population | 2 | Unsupported | Minor | High |
| D-01 | Size of the population rise | 2 | Partially Supported | Minor | High |
| D-02 | Bulk-to-surface electron transfer | 2 | Partially Supported | Major | Medium |
| D-03 | Dynamics dominated by charge transfer | 2 | Partially Supported | Major | Medium |
| D-04 | No direct population of the surface state | 1 | Supported |  | Medium |
| D-05 | Change not reported before | 2 | Unsupported | Minor | Medium |
| D-06 | Population returns by about 6 ps | 2 | Supported |  | High |
| D-07 | Decay is not exponential | 2 | Supported |  | Medium |
| D-08 | Back transfer inferred from non-exponential decay | 2 | Partially Supported | Major | Medium |
| E-01 | Electron-hole imbalance at 0.6 ps | 2 | Supported |  | High |
| E-02 | Balance after 6 ps | 2 | Supported |  | High |
| E-03 | Moving kink | 2 | Partially Supported | Minor | Medium |
| E-04 | Kink as non-equilibrium fingerprint | 2 | Unsupported | Major | Medium |
| E-05 | Equilibrium description before and after | 2 | Partially Supported | Minor | Medium |
| E-06 | Not Fermi-Dirac in between | 2 | Unsupported | Major | High |
| E-07 | Temperatures 300 K and 395 K | 2 | Partially Supported | Minor | Medium |
| E-08 | Resolution suffices for the temperature change | 2 | Unsupported | Minor | High |
| F-01 | Non-equilibrium, non-Fermi-Dirac surface population | 2 | Partially Supported | Major | Medium |
| F-02 | Persistence to 6 ps and recovery | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. A. Sobota et al. / doi:10.1103/PhysRevLett.108.117403 | full_text | confirmed |
| C-002 | A. Crepaldi et al. / doi:10.1103/PhysRevB.86.205133 | full_text | confirmed |
| C-003 | Y. H. Wang et al. / doi:10.1103/PhysRevLett.109.127401 | full_text | confirmed |
| C-004 | M. Hajlaoui et al. / doi:10.1021/nl301035x | full_text | corrected |
| C-005 | R. C. Hatch et al. / doi:10.1103/PhysRevB.83.241303 | full_text | confirmed |
| C-006 | S. Peli et al. / arXiv:1911.05590 | full_text | confirmed |
| C-007 | C. Lee et al. / arXiv:1910.14068 | full_text | confirmed |
| C-008 | D. Puntel et al. / no identifier | none | unverified |
| C-009 | J. A. Sobota et al. / doi:10.1103/PhysRevLett.113.157401 | full_text | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 3D and 4 were digitized from the figures embedded in the PDF; raw data were not available. Integrals of the Fig. 4 spectra agree with Fig. 3D within a few percentage points; gain-to-loss ratios are sensitive to normalization. No formal uncertainty was assigned to fitted temperatures. The D-07 test assumes independent points and no intensity drift.
- The Fermi-Dirac tests use an assumed density of states and ignore matrix elements and resolution; they show compatibility, not proof of thermalization.
- Ref. 44 was not accessible. Sources were read as arXiv preprints, not published versions.
- References without identifiers were not record-checked.
- No supplementary material exists for this version.
