# Review of "Release-free phononic crystal with strong microwave coupling"

| | |
|---|---|
| Paper | arXiv:2607.29666v1 |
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

The paper reports a lithium niobate phononic-crystal cavity that stays on its substrate and couples to a NbTiN microwave resonator. The central result holds: Fig. 5 shows a clear avoided crossing, and an independent digitisation of the figure by this review gives gem/2π = 30.6 MHz against the reported 30 MHz, with both loss rates near 4–5 MHz and a cooperativity of order 180. What does not hold as written is the explanation of the standalone devices' loss (radiation, hence fabrication disorder) and some breadth statements. The loss attribution rests on material limits that the appendix does not derive, and no control excludes loss in the electrodes or surfaces.

**In plain language.** The authors made a tiny vibrating structure that sits on a chip instead of hanging free, and showed that it exchanges energy strongly with an electrical circuit. That result is well shown. Why the vibrations still die out as fast as they do has not been established.

## 2. What the paper establishes

- Strong coupling in a release-free phononic-crystal cavity (D-01, D-02, D-03, D-04): gem/2π ≈ 30 MHz, one device, 10 mK.
- Standalone devices on Si and sapphire reach Qi ≈ 1.0 × 10^4 at high drive (C-02), with telegraph noise below one phonon (C-04) and near-critical coupling on sapphire (C-07).
- Room-temperature sweeps over many geometries show frequency tuning over about 1 GHz and Qi of a few hundred on both substrates (B-01, B-04, B-06); non-working devices are marked in the maps.
- To the extent searched, this is the first release-free wavelength-scale crystal cavity shown in strong coupling (E-01).
- The temperature sweep (C-10) and the cooling shift (C-01) behave as expected.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Radiation and fabrication disorder are not shown to limit Qi (C-08, C-09, E-05)

The paper argues that devices are "likely limited by radiation loss", and concludes they are "limited by imperfections rather than design". The argument is by elimination: the weak power dependence removes saturable two-level systems, and material loss is put at Qmat ≈ 5 × 10^4 (low power) and 2 × 10^5 (high power) "(App. G)". App. G derives neither number. It says quantitative cryogenic material-loss data for such hybrids "remains limited", gives low-excitation literature values "down to Qi ∼ 10^4", and calls the high-power regime "radiation- and metal-loss-limited". The paper's own reference [27] (C-002, read as the preprint) sees higher Q with electrodes off the defect than on it, and its authors suspect aluminium grain-boundary loss sets an approximately temperature-independent limit in the on-defect devices. The strongest reply is that this limit is about 1.4 × 10^5 (2 GHz, suspended), far above 10^4, and that App. G cites it. That makes electrode loss less likely but does not exclude it: here the film and frequency differ, and the electrodes cover every cell and hold 12–20 % of the elastic energy (App. G), so an aluminium Q of 1.2–2 × 10^3, not measured either way, would alone give 10^4. Surface or interface loss from milling, transfer and annealing is not separated either. What stands is that saturable loss is not dominant at high drive. Resolution: measure Qi against mirror-cell number and against electrode coverage or metal.

#### I-2: Scalability is a prospect, not a result (E-04)

"Compact, scalable interfaces" rests on one coupled device, whose mechanical Q is 1200, six to eight times below the standalone devices, without comment, and on a transfer process with offsets up to 3 µm (App. C) and fractures (App. J). Compactness and strong coupling stand. Resolution: several coupled devices with g, κ, γ and yield.

#### I-3: "Above 10^4" is not shown for sapphire (C-03)

Fig. 4d,e reach 1.02 × 10^4 (LNOS) at high drive, but the highest sapphire (LiSa) point is 9.98 × 10^3 (reading about ±30), for one selected mode per substrate. Below one phonon the values are 7.0 × 10^3 and 8.5 × 10^3 (Table II). "About 10^4 at high drive" is what is established, and Sec. V words it that way. This changes only the wording of the abstract; the result (C-02) stands. It is rated Major only because the rubric requires that for a headline claim that holds in narrower form.

## 4. Minor and cosmetic points

- D-06: both printed S21 expressions have 2gem² where App. F's own equations give 4gem². As printed, 30 MHz would give a 42 MHz splitting, not 60 MHz. The reported g is consistent with the correct form.
- D-05: the 33 MHz cross-check uses an unshown room-temperature γc, and γc changes two- to four-fold between the paper's two setups, so the agreement is good to a factor of about 1.5.
- E-03: the room-temperature geometry sweep, material-limited by the paper's own reasoning, cannot show good confinement; compatibility with state transfer stands on the coupled device.
- D-07: the Fig. 5 "simulated" lines are at the fitted 5.27 GHz, not App. E's simulated 5.44 GHz; say they come from the fitted model (as Fig. 12 does).
- C-05: the LNOS inset of Fig. 4b (dip −6.1 dB, width about 0.64 MHz) implies γc/2π near 160–170 kHz, not 117 kHz (reviewer reading, low confidence).
- C-06: the two- to four-fold rise of γc on cooling is put down to the measurement environment without a test.
- B-02, B-03: absolute γc values carry that uncertainty; device counts and the unit of the means are missing.
- B-05: no data for the quoted maxima of 810 and 690. B-06 points to the Fig. 3b inset for what Fig. 3d shows.
- B-07: the room-temperature benchmarks span 300–940.
- D-08: the bare-resonator Qi of 75 000 is not shown. D-09, D-10, D-11: the three loss hypotheses are untested; the Purcell term of the main mode is already inside the coupled-mode fit.
- D-12, D-13: electrode trimming and "above 100 MHz" are projections (arithmetic gives 108 MHz from an uncalibrated sapphire γc and a silicon-chip capacitance).
- D-14: Table I's σg = 1.9 sq should be of order 1.9 × 10^3 sq.
- E-02: no gem was measured on sapphire. E-06: Table II's "This work" rows combine values from different devices and should say so. E-07: room-temperature critical coupling at lower frequency is an outlook without an estimate.
- A-01, A-02: index guiding and "radiation does not limit" are statements about ideal structures.
- Reproducibility: unit-cell dimensions, electrode thickness and simulation loss inputs are not given.
- Moores et al. (C-011), a release-free surface-wave Bragg cavity in strong coupling, would be worth citing and distinguishing.

## 6. References

Ten references were opened as preprints or arXiv copies. [27] supports the Q benchmark in part and also carries the electrode-loss finding used in I-1 (C-002). [17], [21], [30], [31], [39] and [46] support their use (C-001, C-004, C-007, C-005, C-009, C-010). [38] and [45] support in part (C-003, C-006). The 950 value attributed to [29] was not found in the preprint and the published version was not opened (C-008). [28], [35] and [37] were not opened (C-012, C-013, C-014); no verdict rests on them. All 45 references with identifiers match their records; [8] has a published correction.

## 7. Methods

Sound: a large and unambiguous splitting, a fit that reproduces it, sweeps that show spread and failed devices, a stated attenuation budget, and a useful admittance-loading simulation of resonator loss. Gaps: absolute calibration of γc, no fit uncertainties, loss channels not separated by experiment, device counts and selection rules missing, geometry and simulation inputs missing, data only on request.

## 8. What would settle the open questions

1. Qi at 10 mK against mirror-cell number and against electrode coverage or metal (settles I-1; the smallest set for the loss question).
2. A few coupled devices with g, κ, γ and yield (I-2), and cryogenic Qi over part of the geometry sweep (E-03).
3. Qi with uncertainties and phonon number for all cooled devices (I-3).
4. A calibrated γc on one device in both setups.
5. Corrected S21 equation, σg and Table II rows; fit posteriors; bare-resonator data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: release-free cavity strongly coupled | established |
| D-02: gem/2π ≈ 30 MHz | established |
| D-03: g exceeds both loss rates | established |
| D-04: cooperativity about 180 | established |
| C-03: Q above 10^4 at millikelvin | established in part |
| E-01: first release-free crystal with strong coupling | established |
| E-04: compact, scalable interfaces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Mode below the sound cone | 1 | Partially Supported | Minor | High |
| A-02 | Design not radiation limited | 2 | Partially Supported | Minor | Medium |
| A-03 | Simulated coupling for a 10 fF resonator | 1 | Supported | none | High |
| A-04 | Cavity length trade-off | 1 | Supported | none | Medium |
| A-05 | High-impedance resonator parameters | 1 | Supported | none | Medium |
| B-01 | Frequency range of the sweep | 1 | Supported | none | High |
| B-02 | External coupling rates | 1 | Partially Supported | Minor | Medium |
| B-03 | Measurement confirms simulated coupling | 1 | Partially Supported | Minor | Medium |
| B-04 | Room-temperature Q means | 1 | Supported | none | Medium |
| B-05 | Highest room-temperature Q | 1 | Cannot Evaluate | Minor | High |
| B-06 | Radiation loss negligible at room temperature | 1 | Supported | none | Medium |
| B-07 | Room-temperature loss matches expectation | 1 | Partially Supported | Minor | Medium |
| C-01 | Frequency shift on cooling | 1 | Supported | none | Medium |
| C-02 | Q of 1e4 at high power | 2 | Supported | none | High |
| C-03 | Abstract: Q above 1e4 | 2 | Partially Supported | Major | High |
| C-04 | Low-power loss and fluctuations | 1 | Supported | none | High |
| C-05 | Coupling rates on cooling | 1 | Partially Supported | Minor | Low |
| C-06 | Cause of the coupling increase | 2 | Unsupported | Minor | High |
| C-07 | Near critical coupling | 1 | Supported | none | High |
| C-08 | Cryogenic material-loss limits | 2 | Unsupported | Major | High |
| C-09 | Devices radiation limited | 2 | Unsupported | Major | Medium |
| C-10 | Temperature dependence | 1 | Supported | none | High |
| D-01 | Strong coupling shown | 2 | Supported | none | High |
| D-02 | Coupling rate 30 MHz | 2 | Supported | none | High |
| D-03 | Coupling exceeds both losses | 2 | Supported | none | High |
| D-04 | Cooperativity 180 | 2 | Supported | none | Medium |
| D-05 | Independent estimate agrees | 2 | Partially Supported | Minor | Medium |
| D-06 | Transmission model equation | 1 | Contradicted | Minor | High |
| D-07 | Dashed lines described as simulated | 1 | Partially Supported | Cosmetic | Medium |
| D-08 | Loading of the resonator | 1 | Cannot Evaluate | Minor | High |
| D-09 | Parasitic modes add loss | 2 | Partially Supported | Minor | Medium |
| D-10 | Purcell-like decay | 2 | Unsupported | Minor | Medium |
| D-11 | Disordered film | 2 | Unsupported | Minor | High |
| D-12 | Trimming electrodes | 2 | Unsupported | Minor | Medium |
| D-13 | Projection above 100 MHz | 2 | Partially Supported | Minor | High |
| D-14 | Geometry factor | 1 | Contradicted | Cosmetic | High |
| E-01 | Novelty | 2 | Supported | none | Medium |
| E-02 | Transfer to sapphire | 2 | Partially Supported | Minor | High |
| E-03 | Sweep shows well-confined modes and state transfer | 2 | Partially Supported | Minor | High |
| E-04 | Compact scalable interfaces | 2 | Partially Supported | Major | Medium |
| E-05 | Imperfections, not design | 2 | Unsupported | Major | Medium |
| E-06 | Literature table rows | 1 | Partially Supported | Minor | High |
| E-07 | Room-temperature critical coupling at lower frequency | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Burger et al., Design of a release-free piezo-optomechanical quantum transducer, APL Photonics 10, 010801 (2025) | full_text | confirmed |
| C-002 | E. A. Wollack et al., Loss channels affecting lithium niobate phononic crystal resonators at cryogenic temperature, Appl. Phys. Lett. 118, 123501 (2021) | full_text | confirmed |
| C-003 | S. J. Bosman et al., Approaching ultrastrong coupling in transmon circuit QED using a high-impedance resonator, Phys. Rev. B 95, 224515 (2017) | full_text | confirmed |
| C-004 | F. M. Mayor et al., Gigahertz phononic integrated circuits on thin-film lithium niobate on sapphire, Phys. Rev. Applied 15, 014039 (2021) | full_text | confirmed |
| C-005 | M. Maksymowych et al., Spectral diffusion of nanomechanical resonators due to single quantum defects, Phys. Rev. Applied 24, 044066 (2025) | full_text | confirmed |
| C-006 | R. G. Gruenke et al., Surface modification and coherence in lithium niobate SAW resonators, Sci. Rep. 14, 6663 (2024) | full_text | confirmed |
| C-007 | L. Shao et al., Phononic band structure engineering for high-Q gigahertz surface acoustic wave resonators on lithium niobate, Phys. Rev. Applied 12, 014022 (2019) | full_text | confirmed |
| C-008 | W. Jiang et al., Efficient bidirectional piezo-optomechanical transduction between microwave and optical frequency, Nat. Commun. 11, 1166 (2020) | full_text | confirmed |
| C-009 | W. Jiang et al., Lithium niobate piezo-optomechanical crystals, Optica 6, 845 (2019) | full_text | confirmed |
| C-010 | W. Wang et al., Circuit quantum acoustodynamics in a scalable phononic integrated circuit architecture, arXiv:2512.04953 (2025) | full_text | confirmed |
| C-011 | B. A. Moores et al., Cavity quantum acoustic device in the multimode strong coupling regime, arXiv:1711.05913 (2017) | full_text | confirmed |
| C-012 | C. J. Sarabalis et al., S-band delay lines in suspended lithium niobate, J. Appl. Phys. 127, 054501 (2020) | metadata | unverified |
| C-013 | Z. Schaffer et al., Measurement of intrinsic mechanical loss in aluminum films from 3 to 25 GHz by HBAR spectroscopy, IEEE IUS (2023) | metadata | unverified |
| C-014 | M. Scigliuzzo et al., Phononic loss in superconducting resonators on piezoelectric substrates, New J. Phys. 22, 053027 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the references were not opened; the findings from [27] (I-1) rest on its preprint, and the passages were found by text search and one figure page.
- [28] was not reachable (no open copy found); [35] and [37] were not read; the published [29] was not opened.
- Raw data are not public, so fits could not be repeated; values from figures are reviewer readings from rendered pages.
- The novelty check was two web searches plus the paper's references.
- No person has checked this review.
