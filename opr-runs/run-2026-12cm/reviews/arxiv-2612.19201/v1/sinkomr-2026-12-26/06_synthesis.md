# Review of "Living Mechanical Metamaterials Access an Inverse-Ashby Regime, Self-heal, and Power Wireless Sensing"

| | |
|---|---|
| Paper | arXiv:2612.19201v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Ganoderma lucidum in 3D-printed TPU lattices and reports rising stiffness with falling density, recovery after damage, pause and restart, voltage generation and remote readout. Each living geometry is one specimen (stated by the paper). The measured rise of fitted modulus and fall of wet mass over 30 days stand for those specimens. The stronger readings mostly do not yet follow: the post-damage recovery is no faster than the same specimen's undamaged growth stiffening; the electrical data do not identify the proposed triboelectric source; wireless detection relies on the wired signal; the absolute moduli appear about a factor of two too low for the stated geometry; and the plotted model predictions cannot follow from the model's own equations. The most important single reason is that the controls needed to separate each claimed function from ordinary drift, drying or processing are missing.

**In plain language.** A plastic lattice seeded with a fungus got somewhat stiffer and lighter over a month. It is not yet shown that the fungus "healed" the damage, that the voltage comes from the proposed mechanism, or that the signal can be read wirelessly on its own. Some of the lightening is probably water loss.

## 2. What the paper establishes

- Fitted modulus rose and effective (wet, envelope) density fell over 30 days in all three living lattices (B-01, B-03, B-05).
- A heat-killed alpha lattice changed far less than the living one (C-01).
- Modulus rose during incubation after both damage events (E-01), and the specimen stiffened strongly between Days 30 and 60 (E-05).
- A living MycoMM-gamma lattice produced a load-following voltage whose amplitude grew about 40-fold (F-03).
- Modulus rose during 5000 cycles (G-03). The reported wireless amplitudes and their percentages are consistent (G-02).
- The beam-model algebra is correct (D-01). Full tables of weight, density and modulus, loops at every time point, a killed control, a conductive nonliving device and an open statement of n = 1 and of the unresolved water question are all sound practice.

## 3. Main problems

### 3.1 Critical

None. The central measured co-variation of stiffness and density survives in the narrow form above.

### 3.2 Major

#### I-1: Recovery after damage is not separated from background stiffening (E-02, E-03)

The intact specimen gained 0.0135 MPa/day between Days 30 and 60. Recovery rates were 0.0129 (node removal) and 0.0115 MPa/day (ligament cut) (p.10, Fig. S3). No undamaged or killed twin was followed. Photographs do show mycelium covering the voids, and healing of G. lucidum materials is reported elsewhere [C-001], so healing may well occur; its mechanical size is not measured. The two similar "healing coefficients" may both be the background rate. Resolve with damaged, undamaged and damaged-killed specimens measured over the same interval.

#### I-2: The electrical results do not establish the proposed triboelectric source (F-02, F-01, F-06)

Three observations. (a) Raising the load from 10 to 20 Mohm raises the voltage from about 62 to 292 mV; for any linear source with V = RI the ratio cannot exceed 2, so the sweep itself needs checking. (b) Eq. (43) gives 1.8 to 14 pF, a source impedance of 24 to 180 Gohm at 0.5 Hz, against a 20 Mohm power optimum. (c) The living traces hold plateaus at peak compression, where a displacement current is near zero; Fig. 4f draws an alternating signal. A large unreported parasitic capacitance could explain (b) and (c), not (a). A TENG with carbon-filled TPU/PLA films peaks at 30 Mohm [C-003], so megaohm optima occur. The silicone-nanotube device (about 6 V, also one-signed) shows the structure can act as a TENG, and the killed-fungus device gave no signal; neither identifies the source in the living device. A contact-switched offset at the pins is one untested alternative. Static-hold, lead-reversal, frequency and short-circuit current tests would decide.

![Load sweep](figures/fig4n_load_sweep.png)

*What to look at: voltage at 10 and 20 Mohm (open circles). From Fig. 4n of Meng et al., arXiv:2612.19201v1; cropped and enlarged.*

#### I-3: Current, power and "recovery" tracking are not shown (F-05)

No current data appear although the methods say short-circuit current was recorded. Power is given only at Day 30, and the healed specimen (beta) has no electrical readout.

#### I-4: Wireless detection depends on the wired signal (G-01)

Receiver traces contained periodic artifacts and were regrouped, band-filtered at the drive frequency and recombined by synchronization with the wired signal (p.19). No null run with a dead or disconnected lattice is shown. The paper notes artifact sensitivity and the need for receiver validation (pp.16, 18) yet presents wireless transmission as achieved. The fall with distance suggests a real coupled component, but not a readout a remote receiver could make alone.

#### I-5: Absolute moduli appear about twice too low (B-02)

5 mm over 76.2 mm is 6.6 % strain, but every stress-strain loop runs to about 13 %. Stress matches force over area (1227 mm^2), and k L/A gives about 3.8 MPa where E = 1.669 MPa is reported. Relative changes survive if the factor is constant. The stated definition of k (force at 25 % strain) cannot apply to tests stopped at 6.6 % (A-01).

![Strain axis](figures/fig2k_strain_axis.png)

*What to look at: the loop ends near strain 0.13, not 0.066. From Fig. 2k of Meng et al., arXiv:2612.19201v1; cropped.*

#### I-6: Plotted model predictions do not follow from the model (D-02)

With fixed geometry and only the fungal modulus updated in a linear mixing rule, the predicted modulus cannot rise by a larger factor than the fungal modulus. From Day 20 to 30 theory rises 11.7 % and the cube modulus 7.1 %. The agreement within 2.4 to 8.1 % therefore cannot be read as support for the mechanism, and it is agreement with moduli affected by I-5.

#### I-7: Dormancy and reactivation lack a comparison arm (E-06, E-07)

One already heavily handled specimen was unchanged over 30 dry days and gained 9 % after rewetting. No fed twin, rewetted killed twin or viability measurement separates a pause and restart from a maturing specimen levelling off, added nutrient or test scatter. Water uptake alone would be expected to soften rather than stiffen [C-002], which favours the paper.

#### I-8: "Unprecedented" is not shown (B-06)

A drying lignocellulosic also stiffens while losing mass [C-002]. The Fig. 1b caption rests the distinction on the density decrease, which drying also gives. The Ashby scaling compares different porosities of one solid, not one specimen whose solid changes with time.

## 4. Minor and cosmetic points

- The 4.26 nW is an apparent peak value (V_pp squared over R), as p.13 says; the abstract drops "apparent" and no time average [C-004] is given (F-04).
- Water balance: about 30 g of water was misted onto each specimen while mass fell 3.5-5 g; dry mass is needed (C-02, C-03).
- Density change for gamma is 11.0 % (p.13) or 11.2 % (Table S3); discussion gives 11.0-16.1 % where beta is 16.3 %; coefficients 0.51/0.81 and 0.52/0.80 (B-08).
- MycoMM-beta T is 15.3 %, not 16.3 % (B-09). Fig. 3d coverage label 55-60 % against text 45-50 % (B-11).
- Uncolonized 30-day data are not shown (A-02); dimensions said to be measured but volume is nominal (A-03).
- Voltage model: printed parameters give about 390 mV, not 342, and amplitude is fitted (F-08).
- Force sensitivity extraction unstated (F-07). Damage sensing is one notch (G-06). Drying untested in fatigue (G-04); no data after 5000 cycles (G-05).
- Coverage scoring, void image analysis and beta-versus-alpha mechanism unsupported by a described measurement (B-10, E-04).
- Conventional-materials statement needs restriction (B-07). Cube moduli share the fit problem (C-04).
- Ref. [1] is cited for the Ashby exponent while Gibson and Ashby (ref. 27) and ref. 32 are never cited. The listing abstract differs from the PDF abstract.

## 6. References

Ref. 20 supports its use and also reports growth stiffening, self-healing and revival of mycelium lattices, which the paper does not mention. Ref. 13 supports its use. Ref. 32 is uncited. Refs 1 and 31 could not be read. Ref 21 has a published correction [C-008] (background only).

## 7. Methods

Loops, tables, a killed control and a nonliving conductive device are sound. Gaps: strain definition and fit window; no water content; no control for healing, dormancy or wireless; no current, charge or raw voltage; unspecified filtering; model parameters and data not supplied.

## 8. What would settle the open questions

Most decisive first; items 1 to 4 are the smallest set for the headline concerns.

1. Replicate damaged and undamaged living twins and a damaged killed twin over the same 15 days.
2. Electrical tests: short-circuit current and charge, static hold, frequency sweep, lead reversal, a TPU-only device with fungus.
3. Wireless null runs and reference-free detection from raw receiver traces.
4. Raw force-displacement data, specimen height and fit window.
5. Dry-mass and moisture series with killed specimens.
6. Fed twin during dormancy; viability assay.
7. Parameter table and code for both models.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Modulus rises over 30 days | established |
| B-03: Density falls over 30 days | established |
| B-05: Stiffer and lighter together | established |
| B-06: Unprecedented regime | established in part |
| C-01: Heat-killed control | established |
| E-02: Recovery is self-healing | established in part |
| E-06: Dormancy pauses | established in part |
| E-07: Reactivation | established in part |
| F-01: Self-powered sensor and harvester | established in part |
| F-03: Voltage growth | established |
| F-04: Maximum power | established |
| F-05: Current and power track state | established in part |
| G-01: Wireless transmission | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Basis of structural stiffness k | 1 | Contradicted | Minor | High |
| A-02 | Uncolonized lattices do not evolve | 1 | Unsupported | Minor | High |
| A-03 | Dimension tracking | 1 | Partially Supported | Minor | High |
| B-01 | Modulus rises over 30 days | 2 | Supported | none | Medium |
| B-02 | Absolute modulus values | 2 | Contradicted | Major | High |
| B-03 | Density falls over 30 days | 2 | Supported | none | High |
| B-04 | Structural stiffness trend | 1 | Supported | none | Medium |
| B-05 | Stiffer and lighter together | 2 | Supported | none | Medium |
| B-06 | Unprecedented regime | 3 | Partially Supported | Major | Medium |
| B-07 | Conventional materials have k_inv <= 0 | 2 | Partially Supported | Minor | Medium |
| B-08 | Coefficient values | 1 | Partially Supported | Minor | High |
| B-09 | Beta adaptive stiffness in Fig. 2q | 1 | Contradicted | Cosmetic | High |
| B-10 | Why beta beats alpha | 2 | Unsupported | Minor | High |
| B-11 | Coverage progression | 1 | Partially Supported | Minor | Medium |
| C-01 | Heat-killed control | 2 | Supported | none | Medium |
| C-02 | Moisture matching | 2 | Unsupported | Minor | High |
| C-03 | Mass loss from metabolism | 2 | Unsupported | Minor | Medium |
| C-04 | Cube moduli | 1 | Partially Supported | Minor | Medium |
| D-01 | Beam formulas | 1 | Supported | none | High |
| D-02 | Theory follows experiment | 2 | Contradicted | Major | High |
| E-01 | Modulus rises after damage | 2 | Supported | none | Medium |
| E-02 | Recovery is self-healing | 2 | Partially Supported | Major | High |
| E-03 | Reproducible healing rate | 2 | Unsupported | Major | High |
| E-04 | Image closure agrees | 2 | Unsupported | Minor | Medium |
| E-05 | Day 30-60 stiffening | 1 | Supported | none | Medium |
| E-06 | Dormancy pauses | 2 | Partially Supported | Major | Medium |
| E-07 | Reactivation | 2 | Partially Supported | Major | Medium |
| F-01 | Self-powered sensor and harvester | 2 | Partially Supported | Major | Medium |
| F-02 | TENG-dominant mechanism | 2 | Unsupported | Major | Medium |
| F-03 | Voltage growth | 1 | Supported | none | Medium |
| F-04 | Maximum power | 1 | Supported | none | High |
| F-05 | Current and power track state | 2 | Partially Supported | Major | High |
| F-06 | Silicone control shows origin | 2 | Partially Supported | Major | Medium |
| F-07 | Force sensing | 1 | Partially Supported | Minor | Medium |
| F-08 | Model agreement | 1 | Contradicted | Minor | High |
| G-01 | Wireless transmission | 2 | Partially Supported | Major | Medium |
| G-02 | Attenuation values | 1 | Supported | none | Medium |
| G-03 | Cyclic stiffening | 1 | Supported | none | Medium |
| G-04 | Conditioning not damage | 2 | Unsupported | Minor | Medium |
| G-05 | Stabilization after 5000 cycles | 1 | Unsupported | Minor | High |
| G-06 | Damage sensitivity | 2 | Partially Supported | Minor | Medium |
| H-01 | Gap in prior work | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gantenbein et al., Nat. Mater. 2023 (ref 20), preprint read | full_text | confirmed |
| C-002 | Fu et al., Polymers 15, 3295 (2023) | abstract | confirmed |
| C-003 | Zhang and Ma, ChemistryOpen 2025 (ref 32) | full_text | corrected |
| C-004 | Zi et al., Nat. Commun. 6, 8376 (2015) | abstract | confirmed |
| C-005 | Sharma and Le Ferrand, Nat. Commun. 2025 (ref 13) | full_text | confirmed |
| C-006 | Merindol and Walther 2017 (ref 1) | metadata | unverified |
| C-007 | Diaz and Felix-Navarro 2004 (ref 31) | metadata | unverified |
| C-008 | Publisher correction to Islam et al. (ref 21) | abstract | confirmed |
| C-009 | ISO 13314:2011 (ref 29) | none | unverified |
| C-010 | ISO 7743:2017 (ref 36) | none | unverified |

## Appendix C: Limits of this review

- Videos S1-S3 were not available. No raw data or code.
- Phase 7 was done in a separate context by the same model.
- Refs 1 and 31 and the ISO standards were not read; several publisher and repository hosts were unreachable from the session.
- C-002 and C-004 were only partly retrieved and are recorded at the lower access level. C-001 is the preprint version.
- Plot readings carry the stated uncertainties; the factor-of-two strain finding is far larger than them.
- No systematic novelty search was made. The review was not checked by a person.
