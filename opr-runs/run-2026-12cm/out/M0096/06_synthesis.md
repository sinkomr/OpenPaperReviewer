# Review of "Site-resolved observation of the superfluid to Bose-glass transition in an optical quasicrystal"

| | |
|---|---|
| Paper | arXiv:2612.33407, v1 |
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

The paper images ultracold bosons in an eight-fold optical quasicrystal site by site with a matter-wave magnifier, reconstructs the lattice, and follows cloud size, condensate fraction and the distribution over local environments from 1 to 4 Er. The imaging and reconstruction stand, and the data show clearly that above about 2.5-3 Er the prepared cloud stops following the mean-field ground state. The reading that a Bose glass forms first at the edge, blocks transport and freezes occupations fits these data but is stated more firmly than they show: no measurement varies ramp or hold time or reports atom number against depth, and the text's "direct" evidence for edge-first localization is also what the delocalized ground state does. Two statements about the condensate fraction go beyond Fig. 3B. No finding is Critical.

**In plain language.** The researchers took pictures of an ultracold gas in a patterned lattice that never repeats, sharp enough to see individual lattice sites. As the lattice gets deeper, the gas stops rearranging the way an equilibrium calculation says it should. That fits a "stuck" glassy phase, but other causes were not ruled out by measurement.

## 2. What the paper establishes

- Single-site imaging of the quasicrystal with a magnification of about 55, with trap, astigmatism and focusing characterised (A-01, A-02).
- Reconstruction of the lattice geometry from each image with few parameters (A-04), and a dephasing stage that is included in the simulation (A-03).
- A mapping of sites onto an octagon of local environments, uniform at shallow depth and narrowing as depth grows (D-01 to D-04).
- A cloud-size plateau above 2.5 Er while the simulated ground state keeps growing, after agreement below it (C-06, C-07, C-08), and ring widths that level off at similar values and leave their ground-state curves (D-07, D-08, D-09).
- Sparser occupation at deep lattices (C-04), a central critical depth compatible with 3.6 Er from TOF images (C-10).
- Cited foundations check out: 1.78(2) Er (B-01), the edge-first expectation (B-03), the absence of rare regions in the usual sense (B-04), and the simulated square-root density shift and deep-glass exponent (B-02, B-05).
- The history and outlook statements hold at their stated strength (E-01, E-02, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Localization, blocked transport and frozen occupations are inferred from plateaus without tests of other causes (C-01, C-05, C-09, D-11, D-12)

Each lattice depth is a separate 45 ms loading. The plateaus in size (Fig. 3B) and width (Fig. 4B) show that the prepared state differs from the one-layer mean-field ground state. They do not show why. Nothing varies ramp or hold time or lowers the lattice again, and total atom number against depth is not shown, although the text says it stays broadly the same and the Fig. 4 caption invokes three-body losses at deep lattices. A rough scaling estimate (size proportional to N^(1/4), a hypothesis) suggests loss alone is unlikely to explain the whole plateau, but its share is unknown. The earlier experiment on this system found restoration of coherence impossible inside the glass and condensate fraction independent of loading above 30 ms [C-001], which favours the authors' reading; it did not measure these density observables. Supported in narrower form: above about 2.5-3 Er the cloud size and ring-averaged widths stop changing with final depth and differ from the simulated ground state, consistent with a localized phase. Resolution: ramp, hold and ramp-back series and atom number per depth.

#### I-2: The edge-first result rests on the order of the plateaus, which still needs a floor check (D-06)

The evidence that holds is that the outer ring stops following the mean-field ground state and levels off at about 2.6-2.8 Er, against about 3.1-3.3 Er for the inner rings (Fig. 4B), as the density dependence of the transition leads one to expect (B-03). The text also calls the earlier narrowing of the outer ring a direct confirmation. It is not: that ring narrows already at 1.2-1.5 Er, below the 1.78 Er at which even non-interacting atoms localize (B-01, [C-002]), and the mean-field curves show the same order (D-05, rated Minor because the plateau passage on p. 5 gives the same order of the rings). What remains untested is whether the plateau of the weak outer ring is a floor of the occupation fit, and whether the plateaus mark localization (I-1). Supported in narrower form: the outer ring departs from the ground state first. Resolution: compare each ring's departure from its own ground-state curve and run synthetic ground-state images through the analysis.

## 4. Minor and cosmetic points

- C-02: "almost all atoms are superfluid" up to 2.5 Er, but the condensate fraction in Fig. 3B is about 0.61 at shallow depth and 0.50 at 2.5 Er, and the simulated superfluid fraction of Fig. S8A at 2.5 Er is about 0.5 or less.
- C-03: the fraction is still about 0.10 at 3.6 Er and nears zero only around 3.8-4 Er (Fig. 3B).
- D-05: the early narrowing of the outer ring does not "directly" confirm that it localizes first (I-2).
- D-10: the saturated widths are not above the densest homogeneous curve of Fig. S8B (n = 7.2: about 0.11 lambda at 3.5 Er against 0.098-0.105 for the inner and middle rings); they are above curves up to n = 4.3 and above the trapped ground state. The units of n are not given.
- A-05: no method for the 0.033 rad phase uncertainty.
- A-06: no noise floor, occupation uncertainty or recovery test.
- D-13: the three-body-loss attribution has no data.
- No data or code statement; condensate-fraction extraction not described (methods Topics 5, 6).
- Eq. S14 prefactor, Eq. S19 missing area factor, and the Pell-number wording (methods Topic 6, B-05).

## 6. References

All ten cited references read in depth (preprint or arXiv copies) support their use, two of them in part: [26] concerns a different 2D model that also has extended states, and [17] treats tight-binding models and not the optical potential. A record check of 62 references with identifiers found no mismatch of substance; [54]'s DOI was not found in the registry used, and [32] carries a correction notice (background use). Not cited: a site-resolved study of 2D quasiperiodic localization [C-011], relevant to the outlook. The remaining references were not opened.

## 7. Methods

Magnifier characterisation is sound and recomputes. Gaps: no validation or uncertainty for occupation fitting; no test separating localization from heating, loss or slow relaxation; one simulated layer with atom number fitted (declared), ring densities and units of n not given; condensate-fraction extraction not described; no data or code statement. Three repeats with error bars are stated throughout.

## 8. What would settle the open questions

1. At fixed deep lattices, vary loading ramp and hold time, and ramp back to shallow depth; check whether size, widths and coherence change (I-1). **Smallest decisive set together with item 2.**
2. Plot total atom number against depth from the same images (I-1).
3. Pass simulated ground-state images with measured noise and aberrations through the analysis, per ring (I-2, A-06).
4. Change the trap frequency at fixed depth and follow the size, as a direct transport test (C-09).
5. State ring densities in the units of Fig. S8 and describe the condensate-fraction fit (D-10, C-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-site imaging of the 8QC | established |
| C-01: SF to BG transition observed in real space | established in part |
| D-06: Bose glass forms first at the edge | established in part |
| C-09: glass halts global mass transport | established in part |
| D-12: occupations frozen away from the ground state | established in part |
| E-02: consistent with non-ergodic behaviour | established |
| E-01: no earlier site-resolved imaging | established (limited search) |
| E-03: platform for further studies | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-site imaging | 2 | Supported | none | High |
| A-02 | Magnification | 1 | Supported | none | High |
| A-03 | Dephasing stage preserves occupations | 2 | Supported | none | Medium |
| A-04 | Lattice reconstruction | 2 | Supported | none | High |
| A-05 | Phase uncertainty of 0.033 rad | 1 | Unsupported | Minor | High |
| A-06 | Site occupations from Wannier fits | 2 | Partially Supported | Minor | Medium |
| B-01 | Single-particle critical depth | 1 | Supported | none | High |
| B-02 | Square-root density shift | 2 | Supported | none | Medium |
| B-03 | Edge localizes first (expectation) | 1 | Supported | none | High |
| B-04 | No rare regions in quasicrystals | 2 | Supported | none | Medium |
| B-05 | Deep-glass width scaling | 1 | Supported | none | High |
| C-01 | Real-space observation of the SF-BG transition | 2 | Partially Supported | Major | Medium |
| C-02 | Almost all atoms superfluid | 1 | Contradicted | Minor | High |
| C-03 | Condensate fraction vanishes above 3.6 Er | 1 | Partially Supported | Minor | High |
| C-04 | Sparser occupation in the glass | 1 | Supported | none | High |
| C-05 | Atom number constant with depth | 1 | Unsupported | Major | High |
| C-06 | Growth due to repulsion and deep-site concentration | 2 | Supported | none | Medium |
| C-07 | Cloud size constant above 2.5 Er | 2 | Supported | none | High |
| C-08 | Simulation matches up to 2.5 Er | 2 | Supported | none | Medium |
| C-09 | Glass halts global mass transport | 2 | Partially Supported | Major | Medium |
| C-10 | Central critical depth about 3.6 Er | 2 | Supported | none | Medium |
| D-01 | Sites fill an octagon | 1 | Supported | none | High |
| D-02 | Uniform filling at shallow depth | 2 | Supported | none | High |
| D-03 | Width decreases toward the glass | 2 | Supported | none | High |
| D-04 | Outer ring narrows first | 2 | Supported | none | High |
| D-05 | Early narrowing shows the outer ring localizes first | 2 | Unsupported | Minor | High |
| D-06 | Bose glass forms first at the edge | 2 | Partially Supported | Major | Medium |
| D-07 | Common saturation value | 2 | Supported | none | High |
| D-08 | Outer ring freezes around 2.5 Er | 2 | Supported | none | Medium |
| D-09 | Agreement, then deviation from simulation | 2 | Supported | none | Medium |
| D-10 | Above even denser homogeneous systems | 2 | Partially Supported | Minor | Medium |
| D-11 | Glass cannot adiabatically follow | 2 | Partially Supported | Major | Medium |
| D-12 | Glass freezes local occupations away from the ground state | 2 | Partially Supported | Major | Medium |
| D-13 | Occupation drop from three-body loss | 1 | Unsupported | Minor | High |
| E-01 | Site-resolved imaging was not available before | 2 | Supported | none | Medium |
| E-02 | Consistent with non-ergodic behaviour | 2 | Supported | none | Medium |
| E-03 | Platform for further studies | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J.-C. Yu, S. Bhave, L. Reeve, B. Song, U. Schneider, Observing the two-dimensional Bose glass in an optical quasicrystal, Nature 633, 338 (2024) | full_text | confirmed |
| C-002 | M. Sbroscia et al., Observing localization in a 2D quasicrystalline optical lattice, Physical Review Letters 125, 200604 (2020) | full_text | confirmed |
| C-003 | E. Gottlob, U. Schneider, Hubbard models for quasicrystalline potentials, Physical Review B 107, 144202 (2023) | full_text | confirmed |
| C-004 | P. J. D. Crowley, A. Chandran, Mean-field theory of failed thermalizing avalanches, Physical Review B 106, 184208 (2022) | full_text | confirmed |
| C-005 | U. Agrawal, R. Vasseur, S. Gopalakrishnan, Quasiperiodic many-body localization transition in dimension d>1, Physical Review B 106, 094206 (2022) | full_text | confirmed |
| C-006 | A. Szabo, U. Schneider, Mixed spectra and partially extended states in a two-dimensional quasiperiodic model, Physical Review B 101, 014205 (2020) | full_text | confirmed |
| C-007 | L. Asteria, H. P. Zahn, M. N. Kosch, K. Sengstock, C. Weitenberg, Quantum gas magnifier for sub-lattice-resolved imaging of 3D quantum systems, Nature 599, 571 (2021) | full_text | confirmed |
| C-008 | B. Song, S. Bhave, E. Gottlob, L. Reeve, U. Schneider, Quantum quenches across the Bose-glass transition, arXiv:2609.05589 (2026) | full_text | confirmed |
| C-009 | R. Gautier, H. Yao, L. Sanchez-Palencia, Strongly interacting bosons in a two-dimensional quasicrystal lattice, Physical Review Letters 126, 110401 (2021) | full_text | confirmed |
| C-010 | D. Johnstone, P. Ohberg, C. W. Duncan, The mean-field Bose glass in quasicrystalline systems, Journal of Physics A 54, 395001 (2021) | full_text | confirmed |
| C-011 | J. Hur et al., Stability of many-body localization in two dimensions, arXiv:2508.20699 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; arXiv versions were read (see the citations table), by targeted passages rather than cover to cover.
- References other than those in Appendix B were checked only as records.
- Numbers from figures were read by eye from rendered crops; uncertainties are given with them.
- No raw data or code were available; the simulations were not rerun.
- The novelty statements were checked with two web searches only.
