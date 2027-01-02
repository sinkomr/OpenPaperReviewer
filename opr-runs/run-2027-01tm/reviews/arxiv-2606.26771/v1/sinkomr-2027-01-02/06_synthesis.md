# Review of "Controlled chemical vapor deposition for synthesis of emerging Mo(W)Te2 systems"

| | |
|---|---|
| Paper | arXiv:2606.26771v1 (journal reference listed: Materials Today 98, 103390; not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a confined-space CVD recipe for MoTe2, WTe2, their alloys and heterostructures, and studies lateral MoTe2/WTe2 junctions by Raman, AFM, STEM/EDX and STM/STS. The existence of a lateral junction with two spatially separated materials and continuous lattice rows is well supported. The broader claims of controlled, reproducible, scalable synthesis, atomic sharpness, and agreement with theory are stated more strongly than the data shown, and the written recipes list no tellurium source. The most important single point is that the main text gives no statistics, controls or complete recipe from which the "deterministic" synthesis could be judged or repeated.

**In plain language.** The authors grew thin crystals in which one region is molybdenum telluride and the neighbouring region is tungsten telluride. Several kinds of measurement show that such joined crystals exist. The paper does not show how often the recipe works, and it leaves out where the tellurium comes from. Some statements about how perfect the join is and how well the electronic measurements match theory go beyond what is shown.

## 2. What the paper establishes

- A lateral MoTe2/WTe2 heterostructure was grown: Raman spectra and maps (C-01, C-03 in its narrower form), EDX (D-01) and Z contrast (D-05) place the two materials side by side.
- The junction of the flake examined by AFM has no height step (C-02).
- In the STEM field shown, lattice rows continue across the composition step (D-03).
- STM shows a long, straight boundary (E-01), stripe lattices consistent with 1T' on both sides (E-04), similar but distinct spectra (E-05), and different dI/dV contrast on the two sides at +0.5 and -0.6 V (E-09).
- The lattice constants of the two materials are close (A-08), and the quoted earlier growth temperatures agree with the cited work (A-06).
- The broad features of the WTe2 spectrum on Au(111) resemble a published monolayer WTe2 spectrum (E-07, in its narrower form; C-005).
- No earlier experimental report of this lateral junction turned up in limited searches (F-01, low confidence).

Using EDX, Raman and Z contrast together to identify the two sides is a sound combination.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in at least a narrower form.

### 3.2 Major

#### I-1: The recipes list no tellurium source (A-07)

Every recipe in Methods lists MoO3 and/or WO3 with NaCl and H2/Ar, and no Te. Fig. 1a shows the same. The authors' comparison recipe (ref. 7) states 0.5 g Te powder upstream (C-001). Fig. S2 might show it, but was not available. As written the synthesis cannot be repeated. State the Te form, mass, position and temperature.

#### I-2: Control, reproducibility and scalability are asserted, not measured (A-01, A-02, F-02, F-04)

No run count, yield or fraction of flakes of each type is given, and there is no large-area data. Confinement is not isolated: compared with ref. 7, the precursors, salt, H2 flow and hold time all differ (C-001). No stacking order is determined. What is shown is that selected flakes of the intended kinds can be obtained.

#### I-3: Phase and quality of crystals, alloys and vertical stacks rest on material not available (A-03)

The main text shows only optical images and schematics for these. Figs. S3-S8 are said to hold the data. This is a limit of what could be checked, not evidence that the data are wrong.

#### I-4: Atomic sharpness, direct STM imaging of stitching, and monolayer character (D-02, E-03, F-05)

The width comes from one smoothed STEM line profile reading about 2 nm, about three zigzag chains (0.64 nm period, Fig. 5c), or six metal atomic rows, if the boundary follows the chains. That supports a narrow transition at that place (2 nm is best read as an upper limit there), not atomic sharpness in general. The paper says "nearly" and gives the 2 nm, but p. 4 and the Fig. 4 caption say "atomically sharp".

The text says Fig. 5b "reveals seamless stitching of the two lattices", but the panel shows no atomic corrugation. Atomic resolution appears only in separate images of each side (Fig. 5c).

![Fig. 5b: STM topograph across the junction with no atomic lattice visible](figures/fig5b.png)

*No lattice is resolved, and a raised bright strip lies on the WTe2 side. From Fig. 5b of Deng et al., arXiv:2606.26771v1, CC BY 4.0; cropped and resampled.*

The conclusion places the interface "within a single atomic layer". The STEM sample of Fig. 4b is called bilayer, the AFM flake is about 2.6 nm thick, and the monolayer assignment of the STM sample has no height data. An atomic-resolution image through the junction, column-resolved STEM at several places and a layer count would settle these.

#### I-5: Agreement with calculation is not shown, and absence of substrate effects only in part (E-06, E-07, F-06)

No calculated curve or peak-energy comparison appears. Ref. 25 is an STM study of step edges on bulk WTe2; its supplement does give a calculated monolayer WTe2 density of states, with states at the Fermi level and a feature near +0.4 eV, but nothing on MoTe2 (C-003). Ref. 24 was read as an abstract only (C-004). In the authors' favour, the WTe2 curve of Fig. 5d looks much like a published monolayer WTe2 spectrum on bilayer graphene: low around the Fermi level, rising steeply below -0.5 V, with a peak near +0.5 V (C-005). So Au(111) does not wipe out the broad WTe2 features. That spectrum also has a gap of only about 55 meV inside a low-conductance region, which a wide-bias curve like Fig. 5d cannot test. Nothing comparable was checked for MoTe2, and no calculation is compared. Needed: low-bias spectra with set point stated, reference spectra on bare Au, and an overlay with monolayer calculations for both materials.

#### I-6: "Nearly ideal in-situ experimental system" (F-03)

All microscopy followed KOH wet transfer. A same-substrate, side-by-side platform, which is what pp. 2-3 describe, is shown; an in-situ one in the usual sense is not.

## 4. Minor and cosmetic points

- "Fully inert environment from precursor loading to postgrowth characterization" conflicts with aqueous transfer and PMMA protection against oxidation (A-04).
- The band-bending explanation is untested (E-08). The paper words it cautiously ("can be attributed to", p. 3) and no conclusion rests on it. The spectral change spans roughly 20 nm on the WTe2 side, where Fig. 5b also shows a raised strip; strain, decoupling or residue there are ordinary alternatives. On a metal substrate a lateral charge perturbation should be screened within about a nanometre: for a line charge at height d = 0.3-0.5 nm (assumed) above a perfect conductor, V is proportional to ln(1 + 4d^2/x^2), about 1% at x = 10 nm of its value at 1 nm.
- The lateral and vertical programmes differ in temperature, ramp, hold time and the moment H2 is raised (Fig. 2b), so temperature is not shown to select the geometry (B-04).
- MoTe2 temperature is 680 C on p. 2 and 650 C in Methods (A-05).
- Ref. 19 states that stacking disorder in thin MoTe2 cannot be attributed to exfoliation, the opposite of what it is cited for (F-08, C-002).
- The l window is given without data (B-01), h without a value (B-02).
- MoTe2-only growth at step 1 and the growth sequence of Fig. 2c are identified optically (B-03, B-05).
- Raman maps cannot show atomic sharpness: the focus is at least about 360 nm (NA 0.9 assumed) (C-03).
- Abrupt apparent height does not show abrupt chemistry (E-02); refs. 22, 23 concern WSe2-MoS2 (C-007, C-008; the latter unverified).
- Monolayer thickness of the Fig. 4c insets is not demonstrated (D-04). Micrometre length is shown, atomic sharpness along it is not (F-07).
- Fig. 5c puts b along the chains (period about 0.64 nm along "a", 0.32 nm along "b"); some opened studies use the opposite setting, so the paper could state its convention (E-04).
- Raman MoTe2 peak reads about 264 cm-1 in Fig. 3c against 260 in the text (C-01).
- "1Td" stacking is not defined for a single layer (C-002).
- Dark voids and bright patches in Fig. 4b, c are not discussed (D-03).

## 6. References

Ref. 7 supports the quoted temperatures. Ref. 19 contradicts its use. Ref. 25 supports the DOS comparison only in part (WTe2, no comparison made). Ref. 24 could not be judged from its abstract. Ref. 21 concerns bulk structural transitions and interlayer bonding. Ref. 20 and ref. 23 were not read. A comparison with published monolayer WTe2 spectroscopy (C-005) would be expected.

## 7. Methods

Sound: complementary identification of the two sides by Raman, EDX and Z contrast; STEM lattice continuity. Gaps: incomplete recipe and no run statistics; one smoothed STEM profile; STS set point, tip reference and number of spectra unreported; transfer exposure not described; three different thicknesses across techniques; no data statement, and the supplement is absent from the arXiv version.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Full recipes including Te, with h, run counts and yields.
2. Atomic-resolution STM and column-resolved STEM through the junction at several places, with raw data and layer number.
3. STS with stated set point on bare Au and on both materials, overlaid with monolayer calculations and published spectra; spectra across a junction without a topographic strip.
4. One-variable growth series for confinement, temperature and l.
5. The supplementary figures posted with the preprint.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: confined CVD lowers growth temperature | established in part |
| A-02: deterministic synthesis | established in part |
| A-03: pure-phase crystals, control across the family | not established |
| D-02: nearly atomically sharp boundaries | established in part |
| D-03: lattice-continuous junction | established |
| E-03: STM images seamless boundaries | established in part |
| E-09: distinct real-space LDOS | established |
| F-01: first report | established |
| F-02: reproducible clean interfaces | established in part |
| F-03: nearly ideal in-situ system | established in part |
| F-04: scalable, controlled stacking | established in part |
| F-05: interface in a single atomic layer | established in part |
| F-06: confirms theory | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lower growth temperatures | 2 | Partially Supported | Major | High |
| A-02 | Deterministic synthesis | 2 | Partially Supported | Major | High |
| A-03 | Pure-phase single crystals and control across the family | 2 | Cannot Evaluate | Major | High |
| A-04 | Fully inert environment | 1 | Contradicted | Minor | Medium |
| A-05 | MoTe2 recipe temperature | 1 | Contradicted | Minor | High |
| A-06 | Earlier growth temperatures | 1 | Supported | none | High |
| A-07 | Recipe without a tellurium source | 2 | Unsupported | Major | High |
| A-08 | Lattice match | 1 | Supported | none | Medium |
| B-01 | Separation window | 2 | Cannot Evaluate | Minor | High |
| B-02 | Role of h | 2 | Unsupported | Minor | High |
| B-03 | MoTe2 alone at step 1 | 2 | Partially Supported | Minor | Medium |
| B-04 | Lateral versus vertical mechanism | 2 | Unsupported | Minor | High |
| B-05 | Growth sequence | 1 | Partially Supported | Minor | Medium |
| C-01 | Raman identification | 1 | Supported | none | High |
| C-02 | Uniform height | 1 | Supported | none | High |
| C-03 | Sharpness from Raman maps | 2 | Partially Supported | Minor | High |
| D-01 | EDX maps | 1 | Supported | none | High |
| D-02 | Interface width | 2 | Partially Supported | Major | Medium |
| D-03 | Lattice continuity | 2 | Supported | none | Medium |
| D-04 | Monolayer insets | 1 | Partially Supported | Minor | Medium |
| D-05 | Z contrast | 1 | Supported | none | High |
| E-01 | Straight interface | 1 | Supported | none | High |
| E-02 | Chemistry from topography | 2 | Unsupported | Minor | High |
| E-03 | STM imaging of seamless boundaries | 2 | Partially Supported | Major | High |
| E-04 | 1T' lattice and chain direction | 1 | Supported | none | Medium |
| E-05 | Spectral differences | 1 | Supported | none | Medium |
| E-06 | Agreement with calculated DOS | 2 | Unsupported | Major | Medium |
| E-07 | No substrate effect | 2 | Partially Supported | Major | Medium |
| E-08 | Band bending at the interface | 2 | Unsupported | Minor | Medium |
| E-09 | Distinct real-space LDOS | 2 | Supported | none | Medium |
| F-01 | First report | 2 | Supported | none | Low |
| F-02 | Reproducible clean interfaces | 2 | Partially Supported | Major | High |
| F-03 | In-situ experimental system | 2 | Partially Supported | Major | High |
| F-04 | Scalable, controlled stacking | 2 | Partially Supported | Major | High |
| F-05 | Single atomic layer | 2 | Partially Supported | Major | Medium |
| F-06 | Confirming theory | 2 | Partially Supported | Major | Medium |
| F-07 | Micron-scale atomically sharp boundaries | 2 | Partially Supported | Minor | Medium |
| F-08 | Exfoliation and stacking order | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhou et al., Large-area and high-quality 2D transition metal telluride, Advanced Materials 29, 1603471 (2017) | full_text | confirmed |
| C-002 | J. L. Hart et al., Emergent layer stacking arrangements in c-axis confined MoTe2, Nature Communications 14, 4803 (2023) | full_text | confirmed |
| C-003 | L. Peng et al., Observation of topological states residing at step edges of WTe2, Nature Communications 8, 659 (2017) | full_text | confirmed |
| C-004 | J. Chen et al., Quantum Effects and Phase Tuning in Epitaxial Hexagonal and Monoclinic MoTe2 Monolayers, ACS Nano 11, 3282 (2017) | abstract | confirmed |
| C-005 | S. Tang et al., Quantum spin Hall state in monolayer 1T'-WTe2, Nature Physics 13, 683 (2017) | full_text | confirmed |
| C-006 | H.-J. Kim et al., Origins of the structural phase transitions in MoTe2 and WTe2, Physical Review B 95, 180101 (2017) | full_text | confirmed |
| C-007 | M.-Y. Li et al., Epitaxial growth of a monolayer WSe2-MoS2 lateral p-n junction with an atomically sharp interface, Science 349, 524 (2015) | abstract | confirmed |
| C-008 | C. Zhang et al., Strain distributions and their influence on electronic structures of WSe2-MoS2 laterally strained heterojunctions, Nature Nanotechnology 13, 152 (2018) | metadata | unverified |
| C-009 | M. Ohfuchi and A. Sekine, Quantum Spin Hall States in 2D Monolayer WTe2/MoTe2 Lateral Heterojunctions, ACS Applied Nano Materials 6, 2020 (2023) | full_text | confirmed |
| C-010 | W. G. Dawson and D. W. Bullett, Electronic structure and crystallography of MoTe2 and WTe2, J. Phys. C 20, 6159 (1987) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S14 and Note S1 were not available: not in the arXiv version, and the publisher and university repository hosts were refused by the session's network policy.
- The journal version (Materials Today) was not opened; findings apply to arXiv v1.
- Refs. 7, 21, 25 and 18, and the Tang study, were read as preprints. Ref. 24 was read as an abstract only. Refs. 20 and 23 were not read.
- Figure values were read from the PDF images (about 2 cm-1, 0.2 nm in height, 0.02 nm in STM periods).
- No raw data were available.
