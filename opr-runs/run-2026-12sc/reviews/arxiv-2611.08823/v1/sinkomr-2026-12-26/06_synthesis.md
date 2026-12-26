# Review of "Growth and fabrication of advanced PbTe-Pb quantum devices"

| | |
|---|---|
| Paper | arXiv:2611.08823v1 |
| Notices on the paper | none found (arXiv listing and journal DOI record; publisher page not opened) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a process for PbTe-Pb nanowires: cap the grown wire with Te, lift off the Si3N4 mask, pattern shadow walls in air, desorb the Te, and deposit Pb. The process steps are well documented by images, and the Pb film is continuous from wire to substrate in the cross-section shown. A mask-removed device shows a quantized plateau and Zeeman splitting that reproduce from the archived data. The central weakness is the claim of an interface of "in-situ-equivalent quality" (E-04): it rests on one STEM panel, with no superconducting-gap or other transport measurement, no in-situ reference and no chemical analysis, and in the raw image of that panel the semiconductor lattice continues past the boundary drawn by the false colour. The gate-tunability gain is real for the pair of devices shown, but those differ in much more than the mask.

**In plain language.** The authors found a way to take a delicate nanowire out of its vacuum chamber, work on it, and put it back to add a superconducting metal. The pictures show that the metal forms a continuous film. They do not yet show that the contact between wire and metal is as good, electrically, as one made without leaving vacuum.

## 2. What the paper establishes

- The mask can be lifted off with the specialised trench pattern, exposing wires for inspection (B-01, B-02).
- A Te cap covers the wire's top facet after lift-off and no Te layer is visible after annealing (D-01, D-03).
- Pb and CdTe form unbroken films from a decapped wire to the substrate in the section shown (E-01).
- A mask-removed bare device shows a plateau near 2e2/h, spin splitting with g near 16 and lever arms that reproduce from the raw data (C-01, C-02, C-04, B-05).
- Mask removal plays a real part in the larger lever arm, as the cross-section of the mask device shows the gate held away from the wire (B-06).
- The new wires are far smaller in cross-section than earlier ones (C-09). A continuous film is a sound design requirement, and earlier embedded wires did not provide it (A-01, A-02).

The data archive is a strength: the raw images and transport files made most of these checks possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Interface quality equal to in-situ growth is not shown (E-04, E-07)

No measurement compares the ex-situ-processed interface with an in-situ one. There is no PbTe-Pb transport, so no induced gap or subgap conductance, and no element analysis. The earlier work cited for the platform judged its in-situ interfaces by flatness over microns and a hard gap of about 1 meV [C-001, preprint]. A crystalline-looking image does not exclude interfacial oxygen, residual Te or ion damage, and no in-situ image is shown for comparison. The weaker, structural statement is judged separately (I-2). The claim that the technique removes the need for unbroken vacuum for a pristine interface (E-07) depends on this. Settle it with gap spectroscopy on ex-situ and in-situ devices from one growth.

### 3.2 Major

#### I-2: The Fig. 5h contact is not the straight sharp boundary the colouring draws (E-03)

The published panel paints Pb down to a straight line. In the archived raw image a square lattice with the PbTe period continues 5-6 nm above that line on the left, to about the height of the nominal 25 nm stack, whose top Pb0.97Eu0.03Te layer looks like PbTe. So part of what is coloured as Pb is probably semiconductor, and the contact is stepped. A step need not be diffuse, but the lattice fades over a few rows at both levels. No amorphous layer is visible and parts look abrupt.

![Raw STEM of the PbTe-Pb contact with the level of the false-colour boundary marked](figures/fig5h_raw_interface.png)

*Dashed line: level of the semiconductor surface on the right, about where the published false colour ends. Red bar: lattice reaching about 5 nm above it. Raw image of Fig. 5h of Yu et al., from doi:10.5281/zenodo.23384195 (CC BY 4.0); cropped, line, bar and scale bar added.*

#### I-3: A clean, intact surface after decapping is not established (D-04)

The evidence is imaging only. The wire shown after Te removal (Fig. 4f,g) is about 25 nm wide and 13.5 nm thick by its own scale bars; the capped wire (Fig. 4b,c) is about 45 nm by 25 nm, the stated 25 nm stack. These are different wires, so loss of material is not shown, but neither is its absence. Capped and decapped sections from one growth and a surface probe would settle it.

#### I-4: The film and the three-terminal devices are shown structurally only (E-02, E-05)

One cross-section and one SEM support "reliably achieved". No count, no electrical continuity, no contacted three-terminal device.

#### I-5: The size of the gate-tunability gain due to mask removal is not isolated (B-04, B-07)

Fig. 2's two devices differ in oxide thickness (30 and 15 nm), wire cross-section (about 220 by 50 nm and 110 by 20 nm), gate layout, and, according to the archived settings, field and second-gate voltage (Fig. 2b: 1 T, 3.35 V; Fig. 2d: zero field) [C-010]. The simulated 3.6-fold ratio also changes the oxide from 40 to 20 nm; a parallel-plate estimate leaves about 1.8-fold at equal thickness, so the mask-only figure lies roughly between 1.8 and 3.6. The oxide thicknesses are disclosed, and a thinner oxide is a real benefit of mask removal. Top-gated devices without a mask in related work span 8 to 50 meV/V [C-002, preprint; mask read from its images]. So the direction and a few-fold gain hold, but the factor of about 55 should not be attributed to the mask.

#### I-6: Gate control of proximitized devices is not shown to be restored (B-08)

The images show that the Pb on the mask and the undercut are gone, but no PbTe-Pb device is measured or simulated. The required continuous film also runs up one side of the trench next to the wire (Fig. 5g), where it can still screen the gate.

#### I-7: The transport tests neither disorder equivalence nor the Te-processed narrow wire (C-07, C-08)

The one ballistic device is 95 nm wide and 450 nm long, and its described growth has no Te cap. It is offered as showing that ballistic transport survives the much smaller (about 25 nm) cross-section, and that disorder is preserved, although earlier wires were reported quantized over up to 1.7 µm [C-001, preprint]. Long-channel devices and a narrow Te-processed wire are needed.

## 4. Minor and cosmetic points

- "Robust zero modes ... routinely observed": the sources report robust zero-bias peaks in particular devices (A-03).
- Ref. [40] is a theory of interface inhomogeneity, not of oxide on PbTe (A-04).
- Growth "identical" to ref. [20]: its preprint lists different Eu fraction and thicknesses; published version not opened (A-05).
- The simulated 3.6-fold gain compares 40 and 20 nm oxide, as its caption says (B-07).
- No yield data for the claimed yield gain (B-03); zero-mode control deferred (B-09); two-wire structures not made (E-06).
- 34 and 60 meV/V come from different gate configurations (C-03).
- The dip's mechanism and its link to the environment are untested (C-05, C-06).
- Te-cap protection against oxidation is not chemically checked (D-02).
- Fig. 6 caption refers to "Fig. 2(h)" for an arrow in Fig. 1(h). Typos: "develop of", "seeminglystraight-forward", "think capping layer", "clearn", "Scale bars are are".
- Ref. [28] is dated 2010; its record says 2011. Ref. [32] has a correction on record.
- The data record mentions processing codes that the archive does not contain. The sample-bias column in the Fig. 3c,d files appears to have been computed from gate voltage; plotted conductance does not use it.

## 6. References

Refs. [14] supports its use. [20], [19], [39], [23], [24], [40], [37] support theirs in part (see `04_references/`). All were read as arXiv preprints. Ref. [38] and the background references were not read.

## 7. Methods

Sound: process documentation by SEM and STEM; standard diamond and plateau analysis that reproduces; open raw data. Gaps: single examples without counts or uncertainties; no chemical analysis; no controls (uncapped, in situ, matched mask/no-mask); no PbTe-Pb transport; no analysis code.

## 8. What would settle the open questions

1. Induced-gap spectroscopy on ex-situ and in-situ PbTe-Pb devices from one growth, several of each. This resolves I-1, the one Critical finding.
2. Element maps and uncoloured sections at several positions of the Pb contact; capped and decapped sections from one growth.
3. Matched mask and mask-free devices; simulation at equal oxide thickness; gate response of a Pb-covered device.
4. Transport through a narrow Te-processed wire and long channels; a contacted three-terminal device; counts and yields.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: mask removal greatly enhances gate tunability | established in part |
| E-02: continuous Pb film to the substrate reliably achieved | established in part |
| E-03: interface remains atomically sharp | established in part |
| E-04: in-situ-equivalent interface quality | not established |
| E-05: three-terminal devices realized | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Continuous film is a requirement | 1 | Supported | none | Medium |
| A-02 | Previous wires were separated from the mask | 1 | Supported | none | Medium |
| A-03 | Robust zero modes now routine | 2 | Partially Supported | Minor | Medium |
| A-04 | Oxide degrades the interface | 1 | Partially Supported | Minor | High |
| A-05 | Growth identical to ref. [20] | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Mask is peeled off | 1 | Supported | none | High |
| B-02 | Uncovered wires can be screened | 1 | Supported | none | High |
| B-03 | Screening raises device yield | 2 | Unsupported | Minor | High |
| B-04 | Gate tunability greatly enhanced by mask removal | 2 | Partially Supported | Major | High |
| B-05 | Measured lever arms 1.1 and 60 meV/V | 1 | Supported | none | High |
| B-06 | Mask removal pivotal beyond oxide thickness | 1 | Supported | none | Medium |
| B-07 | Simulation shows 3.6-fold gain from mask removal | 2 | Partially Supported | Minor | High |
| B-08 | Mask removal solves Pb-device screening | 2 | Partially Supported | Major | High |
| B-09 | Better zero-mode control to be reported | 2 | Cannot Evaluate | Minor | High |
| C-01 | Plateau near 2e2/h | 1 | Supported | none | High |
| C-02 | Subband spacing and lever arm | 1 | Supported | none | Medium |
| C-03 | Consistent with the Fig. 2 lever arm | 1 | Partially Supported | Minor | High |
| C-04 | Zeeman-split plateau and g about 16 | 1 | Supported | none | High |
| C-05 | Zero-bias dip from dissipative tunnelling | 2 | Unsupported | Minor | Medium |
| C-06 | Dip indicates different environments | 2 | Unsupported | Minor | Medium |
| C-07 | Transport channel preserved after mask removal | 2 | Partially Supported | Major | High |
| C-08 | Ballistic transport despite small area | 2 | Partially Supported | Major | High |
| C-09 | Much smaller cross-section | 1 | Supported | none | High |
| D-01 | Te cap adheres to the top facet | 1 | Supported | none | High |
| D-02 | Te cap prevents oxidation and damage | 2 | Partially Supported | Minor | Medium |
| D-03 | Te removed with no observable residue | 1 | Supported | none | Medium |
| D-04 | Clean and intact interface ensured | 2 | Partially Supported | Major | High |
| E-01 | Pb and cap continuous to the substrate | 1 | Supported | none | High |
| E-02 | Continuous film reliably achieved | 2 | Partially Supported | Major | High |
| E-03 | Interface atomically sharp | 2 | Partially Supported | Major | Medium |
| E-04 | Interface of in-situ-equivalent quality | 2 | Unsupported | Critical | High |
| E-05 | Three-terminal devices realized | 2 | Partially Supported | Major | High |
| E-06 | Two wires can be joined for qubits | 2 | Cannot Evaluate | Minor | High |
| E-07 | Lifts the in-situ restriction | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [20], Song et al. (preprint) | full_text | confirmed |
| C-002 | Ref. [39], Wang et al. (preprint) | full_text | confirmed |
| C-003 | Ref. [14], Wang et al. (preprint) | full_text | confirmed |
| C-004 | Ref. [19], Wang et al. (preprint) | full_text | confirmed |
| C-005 | Ref. [23], Zhang et al. (preprint) | full_text | confirmed |
| C-006 | Ref. [24], Li et al. (preprint) | full_text | confirmed |
| C-007 | Ref. [40], Takei et al. (preprint) | full_text | confirmed |
| C-008 | Ref. [37], Zhang et al. (preprint) | full_text | confirmed |
| C-009 | Hoefer et al., Te capping of Bi2Te3 (preprint) | full_text | confirmed |
| C-010 | Ref. [41], Zenodo data archive | full_text | confirmed |
| C-011 | Ref. [21], Gao et al. (record only) | metadata | unverified |
| C-012 | Ref. [28], Alicea et al. (record only) | metadata | unverified |
| C-013 | Ref. [31], Aasen et al. (record only) | metadata | unverified |
| C-014 | Ref. [32], Aghaee et al. (record only) | metadata | unverified |
| C-015 | Ref. [38], Wang et al. (record only) | metadata | unverified |

## Appendix C: Limits of this review

- The journal version (Phys. Rev. Applied 26, 054018) was not opened; only arXiv v1.
- Cited works were read as arXiv preprints, and only the passages relevant to their use.
- Ref. [38] and background references were not read; records were checked.
- Readings from STEM images carry about ±1 nm, from diamond maps about ±15%. No image was re-analysed quantitatively beyond scale-bar measurements and a lattice-period estimate.
- STEM lamella thickness and imaging conditions are not given, which limits the reading of Fig. 5h.
- Sources C-011 to C-015 were checked as records only; only record details (year, erratum) rest on them.
- Core-checklist benchmark papers were not used as bases for any finding.
