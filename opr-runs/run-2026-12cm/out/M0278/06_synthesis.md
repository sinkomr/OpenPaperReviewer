# Review of "Demixing and Stepwise Crystallization in a Binary Colloidal System Driven by Critical Casimir Force"

| | |
|---|---|
| Paper | arXiv:2612.11106v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images a quasi-two-dimensional mixture of equal-sized silica and MF-COOH spheres in water-C12E5 and reports temperature-driven demixing, two-step crystallization, rate- and history-dependent pathways and area-fraction-dependent structures. The central observation holds: near the solvent critical temperature the two species separate into single-species crystalline domains. Much of what is built on it needs narrowing or repair. The most important reason is that several statements disagree with the paper's own figures: the ΔT2 trends and "ΔT2 > 0 in all cases" (Fig. 2i), the smaller fast-quench MF clusters (Fig. A3a), the silica skeleton (Fig. 5e), and the diffusion coefficients (Fig. A3b against A3c). The attribution to the COOH group, and the trapping of distinct states by thermal history, are not isolated by the experiments made.

**In plain language.** Two kinds of tiny beads of the same size, warmed in a special soapy water, clump with their own kind and form crystals. That is clearly seen. Why they do so, and exactly how the clumping unfolds, is less settled than the paper says. Some sentences say the opposite of what the paper's graphs and pictures show.

## 2. What the paper establishes

- Single-species domains form as the temperature approaches the solvent critical point, at three number ratios (B-01, B-02, B-05). The images are direct and the two species are easy to tell apart, which is a strength of this particle pair.
- Like particles attract, and unlike particles are repelled or much more weakly attracted; the data do not say which (B-04).
- Silica's onset comes first at all three ratios, by a small margin at 1:2 (B-06, B-07).
- At 1:1, silica aggregates and orders at a somewhat higher ΔT than MF-COOH (B-06).
- Aggregation switches on in the temperature order expected for critical Casimir attraction (G-01), though reversal on cooling is not shown.
- Faster ramps shorten the aggregation and ordering times (D-05).
- Coarsening continues for hours (E-07).
- At low area fraction, small single-species clusters form (F-02).
- The critical temperature used agrees with the literature (A-05).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form: each has a narrower statement that the data support.

### 3.2 Major

#### I-1: The network in Fig. 5e is not the one described (E-08, E-09, F-03)

The text says a fractal SiO2 network forms the skeleton with MF-COOH locked in voids. The paper identifies MF-COOH as the dark-rimmed spheres. Classifying the particles in Fig. 5e by the brightness around each centre gives a largest dark cluster holding 64% of dark particles and spanning 82% × 100% of the field, against 14% and 39% × 39% for the largest white cluster (neighbour cut 1.25 spacings; 83% and 23% at 1.35). A second, independent classification made during verification gave 64-66% and 13-23%. The mechanism offered (silica orders first and builds the network) also relies on a species delay that Fig. 3f puts at only about 50 s at the ramp rate used for Fig. 5. Bicontinuity is not tested by any percolation analysis. A per-species cluster and percolation analysis of the original frames would settle it.

![Overlay on Fig. 5e marking the largest connected cluster of each species](figures/fig5e_clusters.png)

*Red: largest cluster of dark-rimmed (MF-COOH) particles; orange: other dark-rimmed particles; dark blue: largest cluster of white (SiO2) particles; light blue: other white particles. From Fig. 5e of Tian et al., arXiv:2612.11106v1; cropped, enlarged, and overlaid by this review with detected particle centres. A few dots are false detections or misclassified particles.*

#### I-2: Two-step and asynchrony panels disagree with the text (C-01, C-02, C-03, C-04)

Fig. 2i plots ΔT2 = 0 for SiO2 at 2:1 and for MF-COOH at 1:2, against "∆T2 > 0 in all cases", and its two ΔT2 series run opposite to the trends stated; the explanation by majority species then points the wrong way. Dense-before-ordered is supported for the 1:1 data only. The onset table behind these panels, checked against the legends, would resolve it.

#### I-3: MF clusters are larger, not smaller, at the fast rate (D-04)

Fig. A3a shows larger, not smaller, MF clusters at the fast rate, which removes the MF support for direct formation of small crystallites.

#### I-4: Diffusion coefficients (D-07)

With MSD = 4Dt as the paper states, Fig. A3b gives D ≈ 0.0055 µm²/s at ΔT = 7 K and about 0.0011 µm²/s at 2 K (from the values at 100 s), against 0.021 and about 0.005 in Fig. A3c. At the 1-10 s lags the ratio is about 3. The plotted a²/D, used as the rearrangement time, is then too small by a factor of at least about 3. The proposed comparison with the quench time (D-08) loses most of its separation of timescales.

#### I-5: The pathway descriptions go beyond the measurements (D-01, D-02, D-06)

At 1.5 °C/min the paper's own times still put aggregation 300 s before crystallization, so a direct, one-step route is not shown. Inside-out growth is read from snapshots without order-parameter maps. Per-cluster density and ψ6 histories would decide both.

#### I-6: What causes the contrast (A-01, G-02, G-05)

The particles differ in core material as well as surface group, and no pair potential, adsorption or charge was measured. Segregation shows a preference for like neighbours (B-04, supported as worded); it does not assign that preference to COOH. The paper calls the adsorption picture "plausible, not established" in its discussion; the abstract is firmer. Same-core particles with and without COOH, and dilute pair measurements, would settle it.

#### I-7: Final states and history (E-01, E-02, E-04, E-06)

The four ramp rates give overlapping curves 40-45 min after arrival, one run each, while the sample still ages for hours. The stepwise sample had at least 2 h per temperature step, so its denser clusters cannot be separated from longer ageing. The mean square displacement has no plateau and so does not probe cage motion. A direct quench held for the same total time is the decisive control.

#### I-8: Two transitions from susceptibility peaks (C-06)

The two peaks are single points one temperature step apart, without replicates, and their magnitudes do not match Eqs. 5 and 7.

#### I-9: Arrested alloy (F-04)

At area fraction 0.74 a mixed crystalline lattice is imaged; no dynamics show arrest, and crystallization there is expected from packing alone.

## 4. Minor and cosmetic points

- At 1:2, silica leads only at onset; MF has overtaken it by 3 K (Fig. A1k; B-07).
- The silica crystalline curve of Fig. A2b reproduces the MF curve of Fig. A2a; no quoted number uses it (C-08).
- Sec. II.E says onset moves closer to Tc as area fraction rises; Fig. 6 and its caption show the reverse (F-01).
- 0.18 nm is the water-lutidine correlation length amplitude, not the correlation length (A-02).
- The wider window quoted for water-C12E5 could not be checked (A-03).
- 0.001 °C accuracy is not supported by a calibration (A-04).
- The cross peak crosses one between 3.5 and 3 K, not at 3.5 K with a value below one (B-03).
- The composition shift in I shrinks after normalising to random mixing (B-08).
- Fig. 2g curves end at 1.0 and appear normalised (C-05).
- ΔT1 rests on an undefined survival measure at grid-step resolution (C-07).
- "Higher cluster number" at the fast rate holds only early (D-03).
- D-08's mechanism is offered as plausible and depends on D.
- Fractal dimensions rest on one decade with no uncertainty (E-03).
- N_max steps up again at 9.5 h (E-05).
- The cited adsorption study finds the temperature effect with added salt (G-03).
- The ranking UAA > UBB is not supported at low ΔT (G-04).
- Caption of Fig. 1e,f says ΔT = 3 K, the panels say 2K; Figs. 3c and A3a say °C/s; "Fig. S3e" should be Fig. A3e.
- Ramp start temperatures differ between Sec. IV.B and Figs. 3 and 5.

## 6. References

Refs 3, 8, 11, 25, 26 and 38 support the uses made of them, ref 26 being a simulation. Ref 49 supports the adsorption statement only in part, and ref 35 gives Tc but the correlation-length comparison was not found in the passages searched. Ref 42 was reached as an abstract only. Refs 36 and 50-53 were not opened.

## 7. Methods

Sound: matched particle size, visually distinct species, a tunable solvent, several composition ratios and area fractions, four ramp rates, and a long observation to 10 h. Gaps: no replicates or uncertainties; no same-core control or interaction measurement; no calibration or Tc measurement; undefined onset and relaxation measures; several derived panels inconsistent with text; data on request only.

## 8. What would settle the open questions

1. Recheck Figs. 2i, A2, A3a, A3c and 5e, and the Sec. II.E sentence on Fig. 6, against the source data (the smallest set for the text-figure conflicts).
2. A direct quench aged as long as the stepwise run, with replicates.
3. Same-core particles with and without COOH, and dilute-limit pair measurements.
4. Per-cluster density and ψ6 histories at both ramp rates.
5. Per-species percolation analysis.
6. Cooling cycles and Tc measured in the cell.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: surface chemistry the only difference | established in part |
| B-01: single-species domains | established |
| B-04: like attraction, unlike avoidance (or weaker attraction) | established |
| C-01: two-step through dense liquid | established in part |
| D-01: fast quench merges crystallites directly | established in part |
| D-02: slow quench crystallizes inside out | established in part |
| E-01: convergent final states | established in part |
| E-02: distinct trapped states | established in part |
| E-06: deep in two-phase region | established in part |
| F-02: low area fraction crystallites | established |
| F-03: bijel-like at intermediate | established in part |
| F-04: arrested alloy | established in part |
| G-01: Casimir-driven demixing | established |
| G-02: COOH asymmetric boundary condition | established in part |
| G-05: design route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Surface chemistry as the only difference | 2 | Partially Supported | Major | High |
| A-02 | Correlation length of water-lutidine | 1 | Contradicted | Minor | High |
| A-03 | Window of attraction in water-C12E5 | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Temperature accuracy | 2 | Unsupported | Minor | Medium |
| A-05 | Critical temperature used | 1 | Supported | none | Medium |
| B-01 | Species-selective clusters form | 2 | Supported | none | High |
| B-02 | Like-pair peaks grow | 1 | Supported | none | High |
| B-03 | Where the cross peak falls below one | 1 | Contradicted | Minor | High |
| B-04 | From structure to pair interactions | 2 | Supported | none | Medium |
| B-05 | Same pair-correlation trends at other ratios | 1 | Supported | none | High |
| B-06 | Silica leads at 1:1 | 2 | Supported | none | Medium |
| B-07 | Silica leads at every ratio | 2 | Partially Supported | Minor | Medium |
| B-08 | Composition and demixing onset | 2 | Partially Supported | Minor | Medium |
| C-01 | Dense liquid before crystal | 2 | Partially Supported | Major | Medium |
| C-02 | Two-step at every ratio | 2 | Contradicted | Major | High |
| C-03 | Direction of the ΔT2 trends | 2 | Contradicted | Major | High |
| C-04 | Majority species has the wider window | 2 | Contradicted | Major | Medium |
| C-05 | Fractions of dense and ordered particles | 2 | Partially Supported | Minor | Medium |
| C-06 | Two susceptibility peaks | 2 | Unsupported | Major | Medium |
| C-07 | Lead of silica in crystallisation onset | 2 | Partially Supported | Minor | Medium |
| C-08 | Silica onsets in Fig. A2 | 1 | Contradicted | Minor | High |
| D-01 | Fast quench: direct crystallites | 2 | Partially Supported | Major | Medium |
| D-02 | Slow quench: inside-out crystallisation | 2 | Partially Supported | Major | Medium |
| D-03 | Cluster number and size for silica | 2 | Partially Supported | Minor | Medium |
| D-04 | MF clusters under fast quench | 2 | Contradicted | Major | High |
| D-05 | Timescales shorten with rate | 1 | Supported | none | Medium |
| D-06 | Near-simultaneity at fast rates | 2 | Partially Supported | Major | High |
| D-07 | Diffusion coefficients from the MSD | 2 | Contradicted | Major | High |
| D-08 | Quench time against rearrangement time | 2 | Unsupported | Minor | Medium |
| E-01 | Same state at all rates | 2 | Partially Supported | Major | High |
| E-02 | History-trapped states | 2 | Partially Supported | Major | High |
| E-03 | Fractal dimensions | 2 | Partially Supported | Minor | Medium |
| E-04 | Cage dynamics against mesoscale structure | 2 | Unsupported | Major | Medium |
| E-05 | Largest cluster saturates | 1 | Partially Supported | Minor | High |
| E-06 | Deep in the two-phase region | 2 | Partially Supported | Major | Medium |
| E-07 | Coarsening over hours | 2 | Supported | none | Medium |
| E-08 | Which species is the skeleton | 2 | Contradicted | Major | High |
| E-09 | Asynchrony builds the network | 2 | Unsupported | Major | Medium |
| F-01 | Area fraction and onset temperature | 2 | Contradicted | Minor | High |
| F-02 | Low area fraction | 1 | Supported | none | High |
| F-03 | Bijel-like at intermediate density | 2 | Partially Supported | Major | Medium |
| F-04 | Arrested alloy at high density | 2 | Partially Supported | Major | Medium |
| G-01 | Casimir forces drive the demixing | 2 | Supported | none | Medium |
| G-02 | Attribution to the COOH groups | 2 | Partially Supported | Major | High |
| G-03 | Silica adsorption and temperature | 1 | Partially Supported | Minor | High |
| G-04 | Proposed hierarchy of attractions | 2 | Unsupported | Minor | Medium |
| G-05 | Route and design principle | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | O. Zvyagolskaya, A. J. Archer, C. Bechinger, Criticality and phase separation in a two-dimensional binary colloidal fluid induced by the solvent critical behavior, EPL 96, 28005 (2011) | full_text | confirmed |
| C-002 | A. Gambassi, A. Maciolek, C. Hertlein, U. Nellen, L. Helden, C. Bechinger, S. Dietrich, Critical Casimir effect in classical binary liquid mixtures, Phys. Rev. E 80, 061143 (2009) | full_text | confirmed |
| C-003 | T. E. Kodger et al., Composite colloidal assembly by critical Casimir forces, J. Chem. Phys. 164 (2026) | full_text | confirmed |
| C-004 | Y. Ma et al., Synergistic role of temperature and salinity in aggregation of nonionic surfactant-coated silica nanoparticles, Langmuir 39, 5917-5928 (2023) | full_text | confirmed |
| C-005 | L. Helden, T. Knippenberg, L. Tian, A. Archambault, F. Ginot, C. Bechinger, Critical Casimir interactions of colloids in micellar critical solutions, Soft Matter 17, 2737-2741 (2021) | abstract | confirmed |
| C-006 | C. P. Royall, A. Malins, The role of quench rate in colloidal gels, Faraday Discussions 158, 301-311 (2012) | full_text | confirmed |
| C-007 | L. Tian, C. Bechinger, Surface melting of a colloidal glass, Nature Communications 13, 6602 (2022) | full_text | confirmed |
| C-008 | S. Zang et al., Direct observation and control of non-classical crystallization pathways in binary colloidal systems, Nature Communications 16 (2025) | full_text | confirmed |
| C-009 | F. Varrato et al., Arrested demixing opens route to bigels, PNAS 109, 19155-19160 (2012) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Videos 1-3 were not supplied; the arXiv record has no ancillary files.
- No raw data: all values were read from the figures (200 dpi embedded images).
- The particle classification of Fig. 5e was made on the published image, not on the original frames; it did not try to verify the stated 1:1.33 ratio.
- Ref 42 was read as an abstract only (publisher refused, repository host not reachable, no arXiv copy found). Refs 36, 50-53 were not opened; the correlation-length amplitude rests on refs 3 and 38 instead.
- Refs 3, 11, 26, 35 and 38 were read as arXiv versions.
- Refs 8, 25 and 49 were read in part verbatim.
- The Okolab temperature specification was not reached.
- The review was made by one model; no person has checked it.
