# Review of "Silver/alumina-capped Janus particles: a dispersible hyperbolic metamaterial"

| | |
|---|---|
| Paper | arXiv:2611.27736v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper coats polystyrene microspheres with a four-period alumina/silver(-germanium) stack and calls the result a dispersible hyperbolic metamaterial. The particles were made, a layered cap is visible near the pole of one sectioned particle, and samples coated with the multilayer look darker than samples coated with a single silver film in bright-field, fluorescence and resonance imaging. The two claims in the title are not established. No particle was dispersed. Nothing measured is specific to hyperbolic behaviour: lower intensity is what any more absorbing, less reflective multilayer would give, and in the resonance-imaging comparison the waveguide that carries the light is itself coated with the two different films.

**In plain language.** The authors coated tiny plastic beads with very thin alternating layers meant to bend light in an unusual way. The layers are there, at least on the top of a bead. But the beads were never floated in a liquid, and "they look dimmer" does not show that the coating has the unusual optical property.

## 2. What the paper establishes

- Capped particles were fabricated by line-of-sight evaporation (A-01), with a silver-matched control (A-03).
- Near the pole of the sectioned particle, faint bands with about the expected period are present and the total thickness agrees with the planar stack to the reading uncertainty (A-05, A-06).
- HMM-coated films and clusters are darker than Ag-coated ones (B-01, D-01).
- In the clusters shown, interior particle rims are dimmer relative to the outer rims for the multilayer than for silver (C-01, C-02). This is a clear, reproducible-looking contrast worth following up.
- The planar stack's hyperbolic character above about 403 nm is reported in the cited earlier work, by ellipsometry fitting and calculation (A-02).
- The 51 % intensity ratio in Fig. 5G reproduces arithmetically for the six particles plotted (part of D-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Hyperbolic character of the caps is not shown (E-01, E-02, E-03, C-05, C-06, C-07)

The case is that intensity is lower, so light goes into high-k modes, so the cap is hyperbolic. No lifetime, emission-rate, angle-resolved or dispersion measurement is made. The control is one thick silver layer, which absorbs far less than the multilayer: a transfer-matrix estimate made for this review (approximate optical constants) gives planar absorption of about 0.15 against 0.02 at 632 nm and about 0.5 against 0.05 at 500 nm. The paper's own planar spectra point the same way: read from Fig. 3D, H (taking D as a fraction), R + T for the HMM film is about 0.6 at 500 nm and 0.8 at 632 nm against about 1.0 for Ag, although the reflectance calibration is doubtful (B-02). Ordinary loss therefore predicts the observed direction. The best reply for the paper is that a lower photoluminescence intensity has been read as coupling to high-k states; in that work it came with lifetime measurements and a control of similar absorption loss [C-011]. In resonance imaging, a smooth film under evanescent or plane-wave light does not by itself supply the in-plane momentum of high-k modes. Dye close to the cap could couple in the near field, but showing that needs a lifetime change, and the edge scattering the paper mentions (p. 7) is not shown to do it. Lifetime changes against a loss-matched metal control are the established test [C-011]; gratings or embedded emitters are used to get high-k light out [C-012].

**Resolves it:** time-resolved emission with a loss-matched or non-hyperbolic multilayer control, or a wavelength sweep across the calculated transition.

#### I-2: The resonance-imaging comparison does not isolate the cap (D-07, D-08)

The particles and the waveguide are coated in the same deposition (p. 3), so the LED light reaches the Ag particles along a silver-clad guide and the HMM particles along a multilayer-clad guide. In the review's estimate at 632 nm the loss per reflection is 0.04-0.07 (s) and 0.15-0.23 (p) for Ag against 0.12-0.21 and 0.30-0.47 for the multilayer. Four s-polarised reflections at 45 deg already give a ratio of 0.52. The waveguide dimensions are not given, so this is not a prediction of the 51 %, but it indicates that the confound could be as large as the effect. The finding rests on the design (different coatings on the guide, no normalisation), not on these estimates. A systematic of this kind is invisible in the LED-to-LED spread. The same issue removes the "independent confirmation" of the fluorescence result.

**Resolves it:** move both cap types onto identical bare waveguides, or include a bare reference region and reference particles on each.

#### I-3: Dispersibility is not demonstrated (E-05, E-06)

All particles stayed on their substrates inside a continuous coating. There is no release, suspension or measurement in liquid; sonication is said to be straightforward without data, and the paper's future work lists isolating the particles. Core-shell particles with hyperbolic coatings are already reported [C-009], [C-010], and release of multilayer particles into water with measurements there has been shown for a dielectric stack [C-008].

**Resolves it:** release, image the caps after release, and measure optically in water.

### 3.2 Major

#### I-4: Structure and optics are shown more narrowly than concluded (A-08, E-04)

One particle of one size, layers resolved within about +/-60 deg of the pole (half of the hemisphere's area lies outside that), no composition map and no cap-only optical measurement. The layers thin roughly as cos(theta), so whether they remain continuous and hyperbolic toward the equator is open (A-07).

#### I-5: The 51 % figure has no sample uncertainty (D-06)

One particle per environment, three per sample. The +/-13 % is the spread over LEDs; channel by channel the reduction is 28-69 %. Many particles on several independently coated guides are needed.

#### I-6: Application claim goes beyond the data (E-07)

No emission enhancement or resolution is measured.

## 4. Minor and cosmetic points

- Fig. 3D is labelled transmittance (%) but the values look like fractions (a factor of 100); Fig. 3H has Ag reflectance about 100 % and spikes above it, so R + T exceeds 1 (B-02).
- No feature marks 403 nm in Fig. 3H (B-03). Agreement with Tumkur et al. could not be checked (B-04).
- "Mass conservation" does not ensure intact layers (A-04); the resolution explanation for the edges is untested (A-07).
- Self-normalised single examples cannot show that one cap removes more light (C-04); the chain-versus-cluster difference is near reading uncertainty (C-03).
- "Reflection" is used where Fig. 4 shows fluorescence (p. 7).
- Ag clusters in Fig. 5E also show a bright outer rim (D-02); one weak LED channel does not show more uniform scattering (D-05).
- The speckled texture is not quantified, and the cited speckle is sub-diffraction near-field speckle (D-09).
- Bright-field and fluorescence samples use 2.0 um particles; the sectioned and resonance-imaging particles are 2.4 um.
- The supplement (S1, S2) is not posted (D-04); no data statement.

## 6. References

Records match for all 64 references with a DOI ([55] and [57] have none). The record for [15], a background reference, carries a correction notice (doi:10.1038/s44310-025-00079-0), which was not read. [52] and [54] support their use. [61], [62], [63] support it in part; [29] is a dielectric (not hyperbolic) multilayer particle and supports it in part. [58] and [64] could not be read well enough to judge. [33] and [34] report core-shell hyperbolic particles as described (abstracts). The other references were checked as records only.

## 7. Methods

Sound: the FIB-SEM cross-section and tilt treatment near the pole; equal camera settings within each imaging mode; a silver-matched control; reporting that intensities cannot be quantified against dye loading. Gaps: a control that cannot separate loss from hyperbolicity; a substrate film that differs along the RIM light path; reflectance calibration; no replicate counts; no lifetime or dispersion measurement on particles.

## 8. What would settle the open questions

The first three are the smallest set that resolves the Critical findings.

1. RIM with both cap types on identical bare guides (I-2).
2. Fluorescence lifetime on HMM, Ag and non-hyperbolic-multilayer caps with the same emitter (I-1).
3. Release, post-release SEM and optical measurement in water (I-3).
4. Intensity statistics over many particles and independent depositions (I-5).
5. TEM/EDX from pole to equator (I-4).
6. Recalibrated planar R and T.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: HMM-capped Janus particles are fabricated | established |
| A-08: multilayer retained on the curved surface | established in part |
| B-01: cap opacity follows the planar films and differs from Ag | established |
| C-07: selective fluorescence reduction, explained by restricted outcoupling | established in part |
| D-06: RIM intensity 51 % lower | established in part |
| D-07: reduction due to the HMM cap | not established |
| E-01: fluorescence reduction caused by hyperbolicity | not established |
| E-02: RIM verifies HMM nature of a single particle | not established |
| E-03: high-k modes present | not established |
| E-04: cap retains planar structural and optical characteristics | established in part |
| E-05: dispersible HMM approach is valid | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Particles were made | 1 | Supported | none | High |
| A-02 | Planar stack earlier identified as HMM | 1 | Supported | none | Medium |
| A-03 | Control has the same silver | 1 | Supported | none | High |
| A-04 | Layers stay intact along line of sight | 1 | Partially Supported | Minor | Medium |
| A-05 | Nine layers in Fig. 2D | 2 | Supported | none | Medium |
| A-06 | Cap thickness matches planar film | 1 | Supported | none | Medium |
| A-07 | Edge layers lost to resolution | 1 | Unsupported | Minor | Medium |
| A-08 | Multilayer retained on the curved surface | 2 | Partially Supported | Major | High |
| B-01 | Cluster opacity follows the films | 1 | Supported | none | Medium |
| B-02 | Planar spectra confirm lower R and T | 1 | Partially Supported | Minor | High |
| B-03 | Steeper rise past 403 nm | 2 | Partially Supported | Minor | High |
| B-04 | Agreement with Tumkur et al. | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Dark rims and bright boundaries | 1 | Supported | none | Medium |
| C-02 | Interior rims weaker than outer rims | 2 | Supported | none | Medium |
| C-03 | Chains show still weaker interior | 2 | Partially Supported | Minor | Medium |
| C-04 | Single HMM particle attenuates more | 3 | Unsupported | Minor | High |
| C-05 | Chains behave as a planar HMM | 3 | Unsupported | Major | Medium |
| C-06 | Caps absorb fluorescence, possibly into high-k modes | 3 | Unsupported | Major | High |
| C-07 | Selective reduction, explained by restricted outcoupling | 3 | Partially Supported | Major | High |
| D-01 | Ag sample brighter | 1 | Supported | none | High |
| D-02 | Rim pattern differs between samples | 1 | Partially Supported | Minor | Medium |
| D-03 | Differences between environments | 1 | Supported | none | Medium |
| D-04 | Instrument variability of 6 % | 1 | Cannot Evaluate | Minor | High |
| D-05 | Scattering spread more uniformly | 2 | Unsupported | Minor | High |
| D-06 | 51 % lower intensity | 2 | Partially Supported | Major | High |
| D-07 | Reduction attributed to the cap | 2 | Unsupported | Critical | High |
| D-08 | Intrinsic to light propagation in the caps | 2 | Unsupported | Major | High |
| D-09 | Speckled planar film indicates non-uniform transmission | 2 | Unsupported | Minor | Medium |
| E-01 | Fluorescence reduction is caused by hyperbolicity | 3 | Unsupported | Critical | High |
| E-02 | RIM verifies the HMM nature of one particle | 3 | Unsupported | Critical | High |
| E-03 | Reduced intensity suggests high-k modes | 3 | Unsupported | Critical | High |
| E-04 | Cap retains planar structural and optical characteristics | 2 | Partially Supported | Major | High |
| E-05 | Dispersible HMM approach is valid | 2 | Unsupported | Critical | High |
| E-06 | Removal by sonication is straightforward | 1 | Unsupported | Major | High |
| E-07 | Access to particles for emission enhancement or super-resolution | 3 | Unsupported | Major | High |
| E-08 | Two prior candidates | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Kattekola, V. M. Menon, A. Couzis, I. Kretzschmar, Ellipsometric Identification of Tran | full_text | confirmed |
| C-002 | A. Rashidi, M. W. Issa, I. T. Martin, A. Avishai, S. Razavi, C. L. Wirth, Local measuremen | abstract | confirmed |
| C-003 | T. U. Tumkur, J. K. Kitur, B. Chu, L. Gu, V. A. Podolskiy, E. E. Narimanov, M. A. Noginov, | abstract | unverified |
| C-004 | Y. U. Lee, J. Zhao, Q. Ma, L. K. Khorashad, C. Posner, G. Li, G. B. M. Wisna, Z. Burns, J. | full_text | confirmed |
| C-005 | C. Amra, M. Zerrad, M. Lequime, Trapped light scattering within optical coatings: A multil | abstract | confirmed |
| C-006 | D. C. Prieve, J. Y. Walz, Scattering of an evanescent surface wave by a microscopic dielec | abstract | confirmed |
| C-007 | C. Liu, T. Kaiser, S. Lange, G. Schweiger, Structural resonances in a dielectric sphere il | metadata | unverified |
| C-008 | Y. Tang, S. Ha, T. Begou, J. Lumeau, H. P. Urbach, N. H. Dekker, A. J. L. Adam, Versatile | full_text | confirmed |
| C-009 | P. Wang, A. V. Krasavin, F. N. Viscomi, A. M. Adawi, J.-S. G. Bouillard, L. Zhang, D. J. R | abstract | confirmed |
| C-010 | H.-I. Lin, K. Yadav, K.-C. Shen, G. Haider, P. K. Roy, M. Kataria, T.-J. Chang, Y.-H. Li, | abstract | confirmed |
| C-011 | H. N. S. Krishnamoorthy, Z. Jacob, E. Narimanov, I. Kretzschmar, V. M. Menon, Topological | full_text | confirmed |
| C-012 | T. Galfsky, H. N. S. Krishnamoorthy, W. Newman, E. E. Narimanov, Z. Jacob, V. M. Menon, Ac | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Material (Sections S1, S2, Figure S1) was not available; no ancillary files on arXiv.
- [58], [62], [63], [54], [33], [34], Galfsky et al. were read as abstracts only; [64] not read. Some repository hosts were blocked by this session's network.
- Optical constants in the transfer-matrix estimates are approximate literature values quoted from memory, not fetched; the alumina index is assumed. The estimates show sign and rough size only and are not fitted to the measured spectra. The RIM guide geometry is unknown.
- Plot values were read by colour-digitising the embedded figure panels.
- No raw data were available. References not leaned on were checked as records only.
