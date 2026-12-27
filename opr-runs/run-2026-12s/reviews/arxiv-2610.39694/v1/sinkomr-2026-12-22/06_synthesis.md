# Review of "Exceptional Superconducting Interfaces between Graphene and Atomic Chains in A15-MoRe"

| | |
|---|---|
| Paper | arXiv:2610.39694v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that as-deposited sputtered MoRe edge contacts to hBN-encapsulated graphene carry a supercurrent, that annealing removes it, that the as-deposited film contains an A15 phase, and that A15 atomic chains match graphene edges to better than 1%, explaining MoRe's transparency. The transport observations and the presence of A15 in the as-deposited film stand. The explanation does not: the paper's own XRD peaks give a lattice constant near 5.04 Å, so the chain mismatch is about 2.4%, equal to the best hcp row; the supercurrent is lost at 500 °C while the XRD A15 signal persists to 600 °C; the metal at the graphene edge is not phase-identified; and the calculation contains no graphene.

**In plain language.** The devices work before heating and stop working after strong heating, and the metal film does contain an unusual crystal form. The paper does not show that this crystal form touches the graphene or that it is why the contacts work. Its key number, a near-perfect atomic spacing match, does not agree with its own X-ray data.

## 2. What the paper establishes

- A gate-tunable supercurrent at 4.2 K in an as-deposited and a 150 °C device (A-01, A-02), with the larger critical current in the former (A-03); none in the 500 and 900 °C devices (A-04).
- The as-deposited film contains A15: XRD peaks to 600 °C (B-01) and atomic-resolution STEM of the columnar layer (B-06). The XRD support is stronger than the paper states, because three reflections index consistently.
- Annealing changes the film structure, with hcp and Mo oxide at high temperature (B-07).
- The STEM of the film, including the frank showing of an upper hcp layer and an oxide layer after 900 °C, is informative. The DFT settings are reported in detail.

## 3. Main problems

### 3.1 Critical

#### I-1: The measured lattice constant removes the sub-1% match (D-01, D-02, D-04)

The 0.6% figure uses a = 4.95 Å from ref. 42 [C-006, not accessed]. Fig. 3a peaks at 35.68°, 39.94° and 43.9° index as A15 (200), (210), (211) with a = 5.03–5.05 Å, so a/2 = 2.52 Å against graphene's 2.46 Å: 2.4% (2.0–2.8% for ±0.1° reading). Even the A15 reference lines drawn in Fig. 3a correspond to 4.98 Å (1.2%). The armchair row becomes 2.5%, and uses non-chain atoms. The best hcp row is also 2.4%, so commensurability no longer distinguishes the phases, and no image shows chains aligned with an edge. The strongest reply is that θ–2θ XRD measures the out-of-plane spacing: a compressively stressed film [C-001] could have an in-plane a small enough (about 4.97 Å or less, some 1.4% below the measured value). That is not ruled out, but nothing in the paper measures or argues it, and the paper assumes a cubic cell; confidence in this finding is therefore Medium. Resolution: in-plane lattice constant at the contact.

#### I-2: The annealing data do not tie the loss of supercurrent to the phase change (B-04, B-03, B-02, A-05, A-06, B-05)

Zero resistance is already gone at 500 °C (Fig. 2e), whereas peak A is still strong and IA/ID stays high until 700 °C (Fig. 3b). Some hcp next to SiO2 at 500 °C (ED Fig. 3) is a possible route, but no annealed contact was imaged. The IB/IC coincidence is set by the sparse device temperatures. Electrode Tc, composition and interface damage are not measured; annealing in ~0.2 Pa oxidizes Mo (MoO2, MoOx), which could itself shift the alloy to hcp. Transparency is never quantified, and there is one device per temperature. So "annealing removes the supercurrent" stands; the cause, and the necessity of A15, do not. Resolution: the same devices before and after annealing, Tc of annealed films, and diffraction at the 500 °C contact.

#### I-3: A15 is not shown to touch the graphene edge (C-02, C-01)

Fig. 4g resolves hBN layers, but the MoRe region shows no lattice or diffraction. "Columnar" is a morphology, seen at low magnification (Fig. 4f). The same as-deposited film contains hcp, and the contact grows on a different surface from the SiO2 film. Resolution: nanobeam diffraction within a few nanometres of the edge.

#### I-4: Origin of transparency and a universal A15 platform (F-04, F-06)

F-04 depends on I-1 to I-3. F-06 extrapolates from one alloy; Nb3Sn (a = 5.29 Å [C-005]) would mismatch by about 7.5%. Resolution: other A15 electrodes, and an experiment that varies matching.

### 3.2 Major

#### I-5: The calculation does not test interface hybridization (E-01, E-02, E-03)

The cell has no carbon. The plotted folded K point follows from a graphene zigzag direction at 45° to the cube axes, not parallel to the chains as in Fig. 5f. The favourable case, MoRe3, is 75% Re, while sputtered A15 is reported near Mo0.7Re0.3 [C-002]; composition here is unmeasured. Interface calculations for Mo edge contacts exist [C-003]. Resolution: an A15–graphene edge supercell at measured composition and stated orientation.

## 4. Minor and cosmetic points

- B-08: no phase fractions; thick upper hcp layer.
- C-01 (in I-3): Fig. 4f is called ABF in the caption and LAADF in the text.
- D-03: "any crystal plane" but two planes examined. D-05: d3 point needs m = 3.
- F-01: Fig. 1a itself marks ballistic junctions above 1 T for NbN, NbTi and NbTiN, so MoRe is not "uniquely" so; "among the electrodes that do" leaves the conclusions as they are.
- F-03: the premise that MoRe is more transparent than elemental metals, or expected to be amorphous, has no source; Fig. 1a shows ballistic Al with comparable current density. Prior theory on this contact [C-003] is not discussed.
- F-02: ">30 studies" not listed. F-05: priority statement without a search.
- Fig. 3b(i) points offset along the temperature axis; its caption cites "2b" for data from 2e. "interdface", "MoR", "Schemataic". ED Fig. 4 caption calls panel b both ABF and HAADF. These are cosmetic and are not separate claims.

## 6. References

Ref. 2 [C-004] supports ballistic transparent MoRe contacts. Ref. 44 [C-005] supports the chain geometry. Ref. 42 [C-006] could not be read. Other references were not deep-read.

## 7. Methods

Transport: clear supercurrent data, but no transparency measure or replication. Annealing: confounded with oxidation; no Tc or composition. XRD: clean patterns; lattice constant not extracted. STEM: useful for films, not decisive at the contact. DFT: well documented bulk calculation, no interface. No data repository or code.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) nanobeam diffraction of the metal at the edge in as-deposited and 500 °C devices; (2) in-plane lattice constant of that metal; (3) before/after annealing on the same devices with contact resistance, IcRN and electrode Tc. Then: (4) composition; (5) junctions with non-A15 MoRe and with another A15; (6) an interface calculation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: transparent as-deposited, degraded by annealing | established in part |
| B-02: annealing turns A15 into hcp | established in part |
| B-04: that change causes the degradation | not established |
| C-02: A15 touches the graphene edge | not established |
| D-01: chain mismatch below 1% | contradicted |
| D-04: commensurability is a key origin | not established |
| E-03: d orbitals possibly hybridize with the Dirac cone | established in part |
| F-04: origin of transparency elucidated | not established |
| F-06: universal A15 platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | As-deposited supercurrent | 1 | Supported | none | High |
| A-02 | Supercurrent after 150 °C | 1 | Supported | none | High |
| A-03 | Ic ordering | 1 | Supported | none | Medium |
| A-04 | No zero resistance at 500 and 900 °C | 1 | Supported | none | High |
| A-05 | Transparency and its degradation | 2 | Partially Supported | Major | High |
| A-06 | 'Exclusively' as-deposited | 2 | Unsupported | Major | High |
| B-01 | Peak A up to 600 °C | 1 | Supported | none | Medium |
| B-02 | A15 to hcp on annealing | 2 | Partially Supported | Major | Medium |
| B-03 | IB/IC and loss of zero resistance | 2 | Unsupported | Major | High |
| B-04 | Phase change causes the degradation | 3 | Unsupported | Critical | High |
| B-05 | A15 is essential | 3 | Unsupported | Major | High |
| B-06 | Columnar grain is A15 | 2 | Supported | none | Medium |
| B-07 | As-deposited A15 and changes on annealing | 2 | Supported | none | Medium |
| B-08 | A15 dominant | 2 | Partially Supported | Minor | Medium |
| C-01 | Columnar contrast at the junction | 2 | Partially Supported | Minor | Medium |
| C-02 | A15 touches the graphene edge | 3 | Unsupported | Critical | High |
| D-01 | Chain spacing matches within 1% | 3 | Contradicted | Critical | Medium |
| D-02 | Armchair registry | 2 | Partially Supported | Major | High |
| D-03 | hcp has no <1% row | 1 | Partially Supported | Minor | High |
| D-04 | Commensurability as origin | 3 | Unsupported | Critical | High |
| D-05 | Fig. 5e against its equation | 1 | Partially Supported | Minor | High |
| E-01 | Band energies near the folded K | 2 | Partially Supported | Major | Medium |
| E-02 | MoRe3 favours coupling | 3 | Unsupported | Major | High |
| E-03 | DFT and hybridisation | 3 | Partially Supported | Major | High |
| F-01 | MoRe 'uniquely' ballistic | 2 | Contradicted | Minor | High |
| F-02 | More than 30 MoRe studies | 1 | Unsupported | Minor | Medium |
| F-03 | The stated paradox | 2 | Unsupported | Minor | High |
| F-04 | Origin resolved | 3 | Unsupported | Critical | High |
| F-05 | A15 contacts never considered | 2 | Unsupported | Minor | Low |
| F-06 | Universal A15 platform | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jörg et al., Sci. Rep. 7, 7374 (2017) | full_text | confirmed |
| C-002 | Gavaler et al., Appl. Phys. Lett. 21, 179 (1972) | abstract | corrected |
| C-003 | Lee et al., arXiv:1905.10465 | full_text | corrected |
| C-004 | Calado et al., arXiv:1501.06817 (ref. 2) | full_text | confirmed |
| C-005 | Stewart, arXiv:1505.06393 (ref. 44) | full_text | confirmed |
| C-006 | Andreone et al. (ref. 42) | metadata | unverified |

## Appendix C: Limits of this review

Ref. 42 and most other references were not read. Peak positions and currents were read from raster figures (about ±0.1° and ±0.02 µA); no raw data were available. No systematic priority search. Ad hoc checklist items without an opened benchmark are the reviewer's judgement.
