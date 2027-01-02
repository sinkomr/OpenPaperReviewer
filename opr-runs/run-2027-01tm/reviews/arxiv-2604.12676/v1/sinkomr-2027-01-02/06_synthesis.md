# Review of "Robust topological surface states in skyrmion-host magnets Eu(Ga,Al)4: evidence for dual topology"

| | |
|---|---|
| Paper | arXiv:2604.12676v1 (Arai et al.) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on EuGa2Al2 and EuAl4, with DFT and STM, and argues that surface states arising from bulk Dirac nodal lines make Eu(Ga1−xAlx)4 a magnet with topology in both real and momentum space. The measurements show surface states on EuGa2Al2 (S1, S2), analogues on EuAl4, two surface terminations, and replica bands below the Néel temperature at the magnetic wave vector. The topological character rests on calculation, and the link between the observed state and a bulk nodal line is incompletely shown: the node where the surface band ends lies at different energies in different figures, only one momentum line is shown, and part of the band lies where the plotted Zak phase is zero. The replica bands shown are not identified as surface states, the termination contrast in the magnetic coupling is in supplementary material that was not available, and the skyrmion-control outlook cites theory for insulators. The single most important limitation is that the link between the observed states and the bulk topology is not demonstrated consistently.

**In plain language.** The authors shine ultraviolet light on crystals and see electrons that live at the surface. They also see the material's magnetic order leave a copy of some electron bands. Calculations suggest the surface electrons are "topological", but the paper's own graphs do not fully agree with one another, and it does not show that the magnetic copies are of those special electrons.

## 2. What the paper establishes

- S1 and S2 are surface states of the reconstructed, Eu-poor surface of EuGa2Al2: they do not shift with photon energy, lie largely in gaps of the projected bulk bands, and appear in a slab calculation (B-03). The S1 energy is off by about 0.2 eV.
- The surface has a 2×1 superstructure, seen by STM and by matching replicas in momentum space (B-01). Two domains with different Ga content were mapped with a micro-focused beam (D-03).
- A soft x-ray measurement shows no surface-state-like bands (D-06).
- Below TN, replica bands appear with an offset that matches the published magnetic wave vector, about 0.19 reciprocal-lattice units (E-02, E-03). This is the clearest new result.
- The calculation gives a π Berry phase around DNL1 (C-01). No earlier work among the sources opened claims topological surface states here (A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The link between S2 and a bulk Dirac nodal line is not consistently demonstrated (C-04, C-05)

The node where S2 is said to end is at 0.65 eV in Figs. 1(h),(i) and 3(e), while DNL1 in Fig. 2(a) is at 0.52 eV (reading uncertainty ±0.02 eV), with no explanation. The drumhead is shown along one momentum line only, and the measured band stops short of the node. The Berry phase of π around DNL1 (C-01) and the slab calculation do support the assignment in theory. Two related points are minor: the Zak-phase rule as worded holds only near DNL1, which the paper's note on DNL2 and DNL3 explains (C-02), and S2 beyond about 0.8 π/a lies where θ = 0 (C-03). The unit-cell origin used for θ is not stated. Resolution: one calculation giving nodal lines, θ(kx,ky) with a termination-matched origin, and slab states, compared with a measured constant-energy map.

![Calculated bulk bands and Zak phase](figures/fig2_zak.png)

*Compare the DNL1 energy in panel (a), 0.52 eV, with the 0.65 eV node of Figs. 1(h),(i); in panel (b), θ is zero beyond ±0.8 π/a. From Fig. 2 of Arai et al., arXiv:2604.12676v1; cropped, otherwise unchanged.*

#### I-2: The topology of the Eu-surface state S3 is by analogy (D-05)

S3 is visible in the Fermi-surface map (Fig. 3f) and in the slab calculation, but the paper states that the part connecting it to the bulk node overlaps band B2, so that connection is seen only in calculation. Its flat dispersion is shown inside a contrast-enhanced box under a guide line (D-04, minor). Resolution: data that separate S3 from B2, with unenhanced panels and Fermi-function-divided EDCs.

#### I-3: Robustness and family-wide generality exceed the comparisons made (D-01, D-08)

Reconstruction, termination and magnetism are each tested on a different band or without a reference surface. Persistence is also expected of many trivial surface states. EuAl4 shows S1 clearly and S2 weakly; only x = 0.5 and 1 were measured, while the statement covers 0.5 to 1. Resolution: track one state quantitatively across each change; add invariants for EuAl4 and an intermediate composition.

#### I-4: Coupling of the magnetism to the topological states is not shown (E-04, E-05, F-02)

The replica marked in Fig. 4 is of a band passing through X at 0.5 eV, which is not where S3 lies at that energy; no main-text panel identifies a replica of S1, S2 or S3. The absence of folding on the GaAl surface is referred to Supplemental Section 10, which was not available. No gap, splitting or intensity ratio is given, and nothing is tuned. The replicas themselves stand (E-03). Resolution: identify the parent band of each replica, show both terminations at 7 K under the same conditions, and quantify replica weight.

#### I-5: "Firmly established" dual topology (A-01, F-01)

Skyrmion lattices are demonstrated for EuAl4. For x = 0.5 the cited evidence is a topological Hall signal, which the source itself describes as topological or non-coplanar textures. With I-1 and I-4 open, the supported statement is that EuAl4 is a skyrmion host with calculated nodal lines and observed surface states, and EuGa2Al2 a strong candidate.

## 4. Minor and cosmetic points

- The skyrmion-control outlook (F-04) rests on predictions for topological insulators; ref. [20] assumes an insulating magnetic film, and in ref. [21] we found bound states but no electric-field control. Eu(Ga,Al)4 is a metal with large bulk Fermi surfaces, where such control is not expected (reviewer's inference). The outlook should say so.
- S3's flat dispersion near E_F is shown only with local contrast enhancement (D-04).
- The Zak-phase wording and the extent of S2 relative to θ = π need a sentence each (C-02, C-03).
- The helix in Fig. 4(f) and "helical antiferromagnetic order" do not match refs. [39], [40], which report a cycloid in the lowest-temperature phase; data are at 7 K (E-07).
- The three-sheet argument compares 113 eV data (kz ~0) with a kz = π calculation (B-02).
- The S1 energy offset is attributed to surface potential without a test (B-04).
- The "GaAl" label is not shown to exclude a partial Eu layer; for EuAl4 the termination evidence is not shown, and refs. [34] and [36] bear on it differently (B-05, D-07).
- Presence of S2 on a 2×1 surface does not show topological protection; Fig. 1(c), cited for it, shows S1 (D-02).
- S3 persistence below TN is judged by eye (E-01). The surface-moment mechanism is a hypothesis (E-06).
- Ref. [27] concerns EuGa4, not the family (A-02). The comparison materials were not checked (F-03).
- The charge-density waves of both compounds are not mentioned.
- Fig. 4(e) labels the axis kx for a cut along ky. The colour bar of Fig. 1(c) appears reversed. The reference-37 link is a placeholder "(URL)". No data statement.

## 6. References

Refs. [34] and [36] support their use. [20], [21], [24] and [27] support narrower statements than the ones made; [21] was found to address bound states only. [39] and [40] give the wave vector used but not a helix at 7 K. Record checks matched for all entries looked up; [35] carries a correction and [5] an erratum, neither relied on for a claim. Refs. [44]–[46] were not opened.

## 7. Methods

The surface-state identification for S1 and S2 (photon energy, projected gap, slab, soft x-ray contrast) is sound, as is the temperature-and-wave-vector test for magnetic replicas. Gaps: contrast enhancement without unenhanced data, FFT filtering and resolution not described in the main text, no uncertainties, number of cleaves not stated, Zak-phase convention not stated, termination assignment only relative, CDW not discussed.

## 8. What would settle the open questions

1. A consistent calculation of nodal lines, θ(kx,ky) and slab states, with measured constant-energy maps overlaid (I-1).
2. Identification of the parent band of each replica, and GaAl versus Eu data at 7 K with quantified intensity (I-4).
3. Data separating S3 from B2, with EDCs and unenhanced panels (I-2).
4. Core-level and STM evidence for each termination, including EuAl4.
5. Invariants and data for an intermediate composition; scattering evidence for skyrmions at x = 0.5 (I-3, I-5).

There are no Critical findings; items 1 and 2 address the most consequential Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: skyrmion-host family | established in part |
| C-05: TSSs from bulk Dirac nodal lines observed | established in part |
| D-01: exceptionally robust TSSs | established in part |
| E-03: replica bands driven by magnetic order | established |
| E-04: folding includes the TSSs | cannot be evaluated from the material supplied |
| E-05: termination dependence of the coupling | cannot be evaluated from the material supplied |
| F-01: dual-topology family firmly established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Real-space topology from the literature | 1 | Partially Supported | Major | Medium |
| A-02 | A family that hosts Dirac nodal lines | 1 | Partially Supported | Minor | High |
| A-03 | No earlier direct evidence of TSSs | 2 | Supported |  | Medium |
| B-01 | C2 symmetry from a 2×1 reconstruction | 1 | Supported |  | Medium |
| B-02 | Three sheets against two calculated as evidence for surface states | 2 | Unsupported | Minor | Medium |
| B-03 | S1 and S2 are surface states | 2 | Supported |  | Medium |
| B-04 | S1 energy mismatch attributed to surface potential | 2 | Unsupported | Minor | High |
| B-05 | GaAl termination with Ga-Al-Ga stacking | 1 | Partially Supported | Minor | Medium |
| C-01 | Berry phase π around DNL1 | 2 | Supported |  | Medium |
| C-02 | Zak phase π outside DNL1 and not inside | 2 | Partially Supported | Minor | Medium |
| C-03 | S2 location agrees with the Zak phase | 2 | Partially Supported | Minor | Medium |
| C-04 | S2 connects to the bulk nodal line as a drumhead | 2 | Partially Supported | Major | Medium |
| C-05 | TSSs from bulk Dirac nodal lines directly observed | 2 | Partially Supported | Major | Medium |
| D-01 | Exceptional robustness against three perturbations | 2 | Partially Supported | Major | Medium |
| D-02 | Persistence under reconstruction shows topological protection | 2 | Unsupported | Minor | High |
| D-03 | Eu and GaAl domain identification | 1 | Supported |  | Medium |
| D-04 | A flat S3 band near E_F on the Eu surface | 2 | Partially Supported | Minor | Medium |
| D-05 | S3 is topological by analogy with S2 | 2 | Unsupported | Major | Medium |
| D-06 | Surface-derived features absent in soft x-ray data | 2 | Supported |  | Medium |
| D-07 | Al-terminated EuAl4 with 2×1 folding | 1 | Cannot Evaluate | Minor | Medium |
| D-08 | EuAl4 analogues establish the family property | 2 | Partially Supported | Major | Medium |
| E-01 | S3 persists below TN | 2 | Partially Supported | Minor | Medium |
| E-02 | Replica vector matches the magnetic ordering vector | 1 | Supported |  | High |
| E-03 | Replica bands driven by magnetic order | 2 | Supported |  | Medium |
| E-04 | Folding includes the topological surface states | 2 | Cannot Evaluate | Major | Medium |
| E-05 | Clear termination dependence of the coupling | 2 | Cannot Evaluate | Major | Medium |
| E-06 | Interaction mediated by surface Eu moments | 2 | Unsupported | Minor | Medium |
| E-07 | The order below TN is helical | 1 | Contradicted | Minor | High |
| F-01 | A dual-topology family is firmly established | 2 | Partially Supported | Major | Medium |
| F-02 | Strong and tunable coupling | 2 | Unsupported | Major | Medium |
| F-03 | Both topologies are inherent, unlike comparison materials | 2 | Partially Supported | Minor | Low |
| F-04 | Charged skyrmions and electric-field control | 3 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chan et al., Phys. Rev. B 93, 205132 (2016); arXiv:1510.02759v2 | full_text | confirmed |
| C-002 | Moya et al. 2022, arXiv:2110.11935v4 | full_text | corrected |
| C-003 | Vibhakar et al. 2023, arXiv:2304.07903v2 | full_text | confirmed |
| C-004 | Li et al., arXiv:2509.04742v1 | full_text | confirmed |
| C-005 | Eaton et al., arXiv:2409.16468v1 | full_text | confirmed |
| C-006 | Moya et al. 2023, arXiv:2302.03076v1 | full_text | confirmed |
| C-007 | Lei et al., arXiv:2208.06407v2 | full_text | confirmed |
| C-008 | Hurst et al., arXiv:1412.0772v2 | full_text | confirmed |
| C-009 | Andrikopoulos et al., arXiv:1511.04237v2 | full_text | confirmed |
| C-010 | Takagi et al., Nat. Commun. 13, 1472 (2022) | full_text | confirmed |
| C-011 | Arai et al., Nat. Commun. 17, 3162 (2026); read as arXiv:2604.12674v1 | full_text | confirmed |
| C-012 | Stavinoha et al., arXiv:1804.02076v1 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available (placeholder URL, no arXiv ancillary files, no published version found). Experimental conditions, calculation details, SOC effects, photon-energy series, core levels, Eu-surface STM and magnetic folding on the GaAl surface could not be checked.
- Published versions of most sources were not opened; arXiv versions were read, mostly in the passages relevant to the claim (full text opened and searched, not read end to end). The published version was read for C-010 only.
- Not opened: refs. [28], [33], [35], [44]-[46] and the background references (records only); no statement of this review rests on their content. Core-checklist benchmark papers were not reopened in this run.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- No calculation was rerun.
