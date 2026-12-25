# Review of "Mechanical control of competing magnetic order in crystalline MnPtGa membranes"

| | |
|---|---|
| Paper | arXiv:2609.12425v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 11 nm MnPtGa films grown on graphene/Ge(111), released on tape, and studied by magnetometry and, for the supported film, pump-probe reflectivity. It concludes that a 140 K anomaly, linked to a putative spin-density wave, survives release and is suppressed by rippling. The growth and structural quality of the film, and a clear 141 K derivative maximum in it, are supported. The central mechanical-control result is not: when the ZFC curves of Fig. 2(b) and 2(c) are differentiated on the same footing, the flat and rippled membranes have nearly the same slope at 140 K (0.090 and 0.081 μemu cm⁻² K⁻¹). The stark contrast between the plotted panels comes mostly from unequal derivative scaling.

**In plain language.** The authors made very thin magnetic films and peeled them off their support. They report that wrinkling the peeled film switches off a low-temperature magnetic feature. The plotted raw curves of the flat and wrinkled pieces change at nearly the same rate there, so that conclusion does not yet follow. The suggested wave-like magnetic order remains possible but is not demonstrated.

## 2. What the paper establishes

- An epitaxial, c-oriented 11 nm MnPtGa film with smooth interfaces was grown on graphene/Ge(111) by a seed-and-anneal method, and material can be lifted off with tape (A-02, A-03, A-04, A-05, A-09, F-05). Laue fringes give a coherent thickness of about 11.5 nm.
- The supported film orders magnetically near 225 K (B-02) and has a clear maximum in the ZFC derivative at 141 K (B-03). Showing ZFC and FCW curves for three sample states is a sound basis for this.
- The fitted reflectivity decay time of the supported film is largest at the 147 K setting (part of C-01), which is compatible with a density-wave bottleneck (C-04, C-05).
- The paper correctly says that M(T) alone cannot separate the candidate states (B-08), and mostly words the SDW as putative.
- Cited bulk sequence, computed energy scales and skyrmion report are represented correctly (F-01, F-03, F-04, B-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Rippling is not shown to suppress the 140 K feature (D-01, D-02, D-03)

Slopes obtained from the digitized ZFC curves (20 K windows, μemu cm⁻² K⁻¹) are, at 100, 140 and 170 K, 0.053, 0.090 and 0.081 for the flat membrane and 0.059, 0.081 and 0.112 for the rippled one. The plotted derivatives nevertheless differ at 140 K by a factor of about 7 even after the ×10 in (b) is removed. The derivative axes have no units, the conversion from curve slope to plotted value differs about fivefold between (b) and (c) (a different sample area would explain this but is not stated), and only (b) is magnified below about 165 K. A shallow local maximum near 150 K in (b), about 0.016 above the following minimum, is absent in (c). With one piece of each, on different supports, no measured strain, and no description of the rippling procedure, that small difference cannot be assigned to strain. The claims of mechanical control and of a strain-tuning platform rest on it; the platform claim also lacks any optical measurement on a membrane. To resolve: plot both derivatives from raw data on one scale with units, repeat on several flat and rippled pieces from one film, and measure the strain.

### 3.2 Major

#### I-2: Persistence of the anomaly after release is weak (B-04, B-05)

In the flat membrane the maximum exceeds the following minimum by about 20 %, against nearly fourfold in the film (Fig. 2). Other features change on release: ZFC sign, pinched loops, coercivity 11 to 4.7 kOe, Mr/Msat 0.89 to 0.40 at 5 K. A broad weak maximum survives; "well defined" and "same qualitative magnetic features" go further. The negative ZFC moment at +100 Oe suggests that magnet remanence or sample history should be checked [C-012].

#### I-3: An unexplained magnetic signal and differences from bulk (B-01)

The film and membrane show saturating loops at 300 K with 31–42 % of the 5 K Msat, well above the stated Tc of 225 K, and M(T) tails with steps near 285–295 K. Bulk MnPtGa has a linear M(H) at 300 K, a much smaller coercive field and M(T) kinks that the film's FC curves do not show [C-001]. A secondary phase (Mn5Ge3 orders at 298 K [C-011]) or a background-subtraction error are candidates; neither is tested or mentioned. To resolve: blanks, raw loops and a secondary-phase search.

#### I-4: The optical data do not identify an SDW (C-01, C-03, C-06)

The peak is one point among seven temperatures spaced 25–50 K apart, and τ rises again at 246 K near the ferromagnetic onset. The pump (450 μJ/cm², 80 MHz, about 18 mW on an 8 μm spot) can heat the film by an estimated 2–15 K steadily and 15–60 K transiently (assumed absorptance and thermal constants; see C-01), so the coincidence with 141 K is uncertain. The cited UNiGa5 work used about 1 μJ/cm² [C-005]. No fluence series, substrate reference, membrane or non-SDW control is shown. The data are compatible with an SDW; they do not favor it over a k = 0 reorientation. To resolve: dense low-fluence τ(T) with references, and ideally diffraction.

#### I-5: Membrane crystallinity is not shown (A-01)

Diffraction is reported for the supported film only, and the in-plane data are in supplementary material that was not supplied. To resolve: φ scan and diffraction after release.

## 4. Minor and cosmetic points

- Bulk canted order develops below 175 K in the cited neutron study, not near 200 K (F-02) [C-001].
- "Msat decreases more strongly" through 140 K has no data between 75 and 200 K (E-04).
- At 200 K the membrane's Mr/Msat equals the film's (about 0.08); pinching is evident at 5 and 75 K, not 200 K (E-05); the strain explanation is untested (E-06).
- The 200 K Msat maximum rests on one point (E-02); canting is not diagnosed by these loops (E-03).
- The a lattice constant and the comparison with sapphire films could not be checked (A-06, A-07), nor the absence of SDW in the prior film (B-07).
- TR-R suitability for membranes is not demonstrated (C-02); Sec. V says "flake" where the text says supported film.
- Derivative axes need units; the acknowledgments contain "primarily support by".

## 6. References

[1], [2], [5], [6], [8] and [10] support their use, [1] except for the 200 K statement. [4] supports, in another compound, that rippled membranes carry strain-induced magnetic changes (abstract; it has an author correction that only adds a funding acknowledgement). Access levels are in Appendix B. [3] supports the skyrmion report (space group not checked). [7] supports the canted state from its abstract; the absence of SDW and its lattice constants were not checked. [9] and [11] support the general bottleneck mechanism, [11] with a magnon-involving bottleneck.

## 7. Methods

Growth and out-of-plane structure are sound; film composition and membrane structure are missing. Magnetometry lacks a protocol, background treatment and consistent derivative scaling. Pump-probe lacks fluence, heating, substrate and density-of-points checks. The rippling experiment lacks a procedure, strain measurement and replicates. No data statement is given.

## 8. What would settle the open questions

The first two items are the smallest set that addresses the Critical issue.

1. Raw M(T) for flat and rippled pieces, differentiated identically and plotted on one scale.
2. Several pieces from one film, flat and rippled at measured strains, with a degaussed magnet.
3. Blank substrate and tape loops; search for Mn–Ge or Mn–Ga phases.
4. Low-fluence τ(T) every 5–10 K from 100 to 200 K, with bare graphene/Ge and a membrane.
5. Satellite diffraction (neutron or resonant x-ray) to test for an SDW.
6. In-plane diffraction of film and membrane.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-crystalline membranes grown and released | established in part |
| A-02: diffraction confirms crystalline quality | established |
| B-01: key bulk features reproduced | established in part |
| B-04: 140 K anomaly persists after release | established in part |
| C-01: coincident relaxation-time peak | established in part |
| C-06: data favor an SDW-containing state | established in part |
| C-03: optical fingerprint for films and membranes | established in part |
| D-01: rippling suppresses the anomaly | not established |
| D-02: mechanical control of the low-temperature state | not established |
| D-03: platform for detecting and strain-tuning | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-crystalline membranes | 2 | Partially Supported | Major | Medium |
| A-02 | crystalline quality | 1 | Supported |  | Medium |
| A-03 | only even 000L reflections | 1 | Supported |  | Medium |
| A-04 | Laue fringes | 1 | Supported |  | High |
| A-05 | c lattice constant | 1 | Supported |  | High |
| A-06 | a lattice constant | 1 | Cannot Evaluate | Minor | High |
| A-07 | closer to bulk than films on sapphire | 2 | Cannot Evaluate | Minor | High |
| A-08 | possible origin of bulk-like lattice | 1 | Supported |  | Low |
| A-09 | exfoliation by tape | 1 | Supported |  | High |
| B-01 | film and membrane reproduce bulk | 2 | Partially Supported | Major | High |
| B-02 | bifurcation near 225 K | 1 | Supported |  | High |
| B-03 | 140 K ZFC kink in film | 1 | Supported |  | High |
| B-04 | anomaly persists after exfoliation | 2 | Partially Supported | Major | High |
| B-05 | membrane retains the same features | 2 | Partially Supported | Major | High |
| B-06 | prior assignments of the kink | 1 | Supported |  | Medium |
| B-07 | prior film lacked SDW | 1 | Cannot Evaluate | Minor | High |
| B-08 | magnetometry is not unique | 1 | Supported |  | High |
| C-01 | coincident relaxation-time peak | 2 | Partially Supported | Major | Medium |
| C-02 | TR-R suited to films and membranes | 1 | Partially Supported | Minor | Medium |
| C-03 | optical fingerprint for films and membranes | 2 | Partially Supported | Major | High |
| C-04 | consistent with a bottleneck | 1 | Supported |  | Medium |
| C-05 | SDW produces a bottleneck | 1 | Supported |  | Medium |
| C-06 | data favor SDW over k = 0 reorientation | 3 | Partially Supported | Major | Medium |
| D-01 | rippling suppresses the anomaly | 2 | Unsupported | Critical | High |
| D-02 | mechanical control demonstrated | 3 | Unsupported | Critical | High |
| D-03 | platform for detecting and strain-tuning | 3 | Unsupported | Critical | High |
| D-04 | membranes permit continuous strain | 1 | Supported |  | Medium |
| E-01 | film hysteresis below Tc | 1 | Supported |  | Medium |
| E-02 | Msat, Mr and Hc trends | 1 | Partially Supported | Minor | High |
| E-03 | divergence indicates reorientation | 2 | Partially Supported | Minor | Medium |
| E-04 | Msat falls more strongly through 140 K | 1 | Unsupported | Minor | High |
| E-05 | membrane more heterogeneous near 200 K | 1 | Unsupported | Minor | High |
| E-06 | broadening attributed to strain | 2 | Unsupported | Minor | Medium |
| E-07 | membrane Mr and Msat monotonic | 1 | Supported |  | High |
| F-01 | bulk magnetic sequence | 1 | Supported |  | High |
| F-02 | bulk canted order near 200 K | 1 | Contradicted | Minor | High |
| F-03 | P3m1 polymorph hosts skyrmions | 1 | Supported |  | Medium |
| F-04 | competing states from first principles | 1 | Supported |  | Medium |
| F-05 | streaky RHEED of the film | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cooley et al., Evolution of noncollinear magnetism in magnetocaloric MnPtGa, Physical Review Materials 4, 044405 (2020) | full_text | confirmed |
| C-002 | Ibarra et al., Noncollinear magnetic order in epitaxial thin films of the centrosymmetric MnPtGa hard magnet, Applied Physics Letters 120, 172403 (2022) | abstract | confirmed |
| C-003 | Fecher, Sahoo, Felser, Magnetic order and anisotropy in hexagonal MnPtGa: Noncollinear magnetism contra frustration, Physical Review Materials 9, 124401 (2025) | abstract | confirmed |
| C-004 | Srivastava et al., Observation of Robust Néel Skyrmions in Metallic PtMnGa, Advanced Materials 32, 1904327 (2020) | abstract | confirmed |
| C-005 | Chia et al., Quasiparticle relaxation across the spin-density-wave gap in the itinerant antiferromagnet UNiGa5, Physical Review B 74, 140409 (2006) | full_text | confirmed |
| C-006 | Meng et al., Density-wave-like gap evolution in La3Ni2O7 under high pressure revealed by ultrafast optical spectroscopy, Nature Communications 15, 10408 (2024) | abstract | confirmed |
| C-007 | Pogrebna et al., Spectrally resolved femtosecond reflectivity relaxation dynamics in undoped spin-density wave 122-structure iron-based pnictides, Physical Review B 89, 165131 (2014) | abstract | confirmed |
| C-008 | LaDuca et al., Cold Seeded Epitaxy and Flexomagnetism in GdAuGe Membranes Exfoliated From Graphene/Ge(111), Nano Letters 24, 10284 (2024) | abstract | confirmed |
| C-009 | Du, Hu, Kawasaki, Strain and strain gradient engineering in membranes of quantum materials, Applied Physics Letters 122, 170501 (2023) | abstract | confirmed |
| C-010 | Kiraly et al., Electronic and Mechanical Properties of Graphene-Germanium Interfaces Grown by Chemical Vapor Deposition, Nano Letters 15, 7414 (2015) | abstract | confirmed |
| C-011 | Zeng, Yao, Niu, Weitering, Linear magnetization dependence of the intrinsic anomalous Hall effect, Physical Review Letters 96, 037204 (2006) | full_text | confirmed |
| C-012 | Sawicki, Stefanowicz, Ney, Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26, 064006 (2011) | full_text | confirmed |
| C-013 | Du et al., Epitaxy, exfoliation, and strain-induced magnetism in rippled Heusler membranes, Nature Communications 12, 2494 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material (RSM, reflectivity traces and fits, rocking curve, RHEED sequence) was not supplied and not found in arXiv ancillary files.
- Slopes and values were digitized from the figure images, not from raw data; window choice changes the flat-to-rippled ratio at 140 K between roughly 0.8 and 1.1.
- Several sources were read at abstract level only.
- Heating figures are order-of-magnitude estimates with assumed optical and thermal constants.
- No person has checked this review.
