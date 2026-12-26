# Review of "Disentangling bulk and surface states in the electronic structure of PtBi2(0001)"

| | |
|---|---|
| Paper | arXiv:2607.26804v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports VUV-ARPES on the two faces of trigonal PtBi2 with DFT bulk bands and slab surface spectra. The main bulk dispersions at two photon energies, several surface features on the decorated-honeycomb (DH) face, the 0.2 eV offset of the Dirac-like crossing, its absence on the Kagome-like (KL) face and the qualitative link between orbital character and polarization are supported. The main thing that holds only in narrower form is the abstract's statement that surface states are separated and assigned on both faces: on KL one state is clear, one likely, one tentative and one not observed. A smaller point is that intensity dips are explained by hybridization between bulk bands of different kz, which crystal-momentum conservation does not allow as argued. Part of the supporting material is in a supplement that is not available. No finding is Critical.

**In plain language.** The measurements of how electrons move in this crystal look solid for the main features, especially on one of its two surfaces. On the other surface fewer of the predicted features can be picked out than the summary of the paper suggests. One side explanation, about electron bands mixing, links states that the laws of crystal momentum keep separate. Part of the supporting material was not available.

## 2. What the paper establishes

- Bulk bands disperse strongly with kz, and the measured main dispersions at 56 and 18 eV correspond to the calculated Γ-side and A-side bands (B-01, B-02, B-03, B-05, B-11). The photon-energy assignment is consistent with a literature inner potential that the paper does not quote (B-12).
- On DH, features near the calculated surface states are resolved (C-02, C-03, C-06); the Dirac-like crossing sits at about −0.9 eV against −0.7 eV calculated (C-04), and is not present in KL calculation or data (C-08). The KL Fermi arc is steep and mixes with bulk in calculation (C-07, B-10).
- The two terminations differ markedly (C-14).
- The polarization contrasts for (5) and (7) fit the calculated orbital characters at a qualitative level, which is all the paper claims (D-12).
- The orbital projections themselves are clear: most DH surface states are mixed, and the Γ-point crossing is mainly pz (D-01, D-02, D-13).
- Done well: two complementary facilities, both polarizations, side-by-side calculation and data, an explicit statement of the discrepancies for (5) and (6), and an explicit note that Γ–M is not a mirror plane (D-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: On the KL face the separation and assignment of surface states is only partial (C-10, E-01, E-02, E-03)

On KL, state (2) is clearly seen. State (1) recurs at about the same momentum across photon energies and agrees with the group's dedicated data [23], but lies against the bulk continuum. State (3) is marked on one steep feature that is not told apart from a bulk band, and (4) is not observed. The paper states on p. 4 that (1) and (3) are close to bulk states and that (4) is not clearly observed, but the abstract speaks of both terminations without that qualification. On DH several states recur at the same (E, k) at different photon energies (Figs. 3 and 6), which supports them, although no positions are fitted. So the abstract's three statements (disentangled, assigned with good agreement, coherent picture) hold fully for DH and in part for KL. What would resolve it: fitted E(k) for each KL feature at several photon energies over the bulk projection, and KL data in both polarizations (Fig. S3 was not available).

## 4. Minor and cosmetic points

- Intensity dips are attributed to hybridization between kz = 0 and kz = 0.5 bulk bands (B-09). Bloch states with different kz do not hybridize, and no surface-induced mixing is argued or computed; the cited Ref. [34] (abstract only) concerns graphene on Ir(111). The summary clause on "band hybridization effects" should be withdrawn or supported by a calculation and line cuts.
- Momentum-axis rescaling factor not given (A-07).
- Intensity dips shown without line profiles (B-08).
- Fig. S1 to S6 statements cannot be checked (B-04, C-05, C-13, D-05, D-14).
- The difficulty attributed to Ref. [15] could not be checked (B-07).
- The reason offered for not seeing state (4) is untested; matrix elements are not considered (C-12).
- No intensity normalization between Fig. 6 panels (D-04).
- (5) in p-polarization is a weak test of its pz character, being bright in s-polarization at 18 eV (D-09). (7) should be attributed to px and py together, whose weights are equal at Γ by C3 symmetry, and the field geometry (40° incidence) alone favours in-plane orbitals in s (D-10).
- Cosmetic: Fig. 6 caption says (b–d) for panels (b–e); "spin spitting" (p. 2); "(b-–d)" (p. 4); the title of Ref. [9] is out of date; Ref. [35] is a placeholder; Eq. (1) writes E where the text says vector potential.
- Ref. [11] has an erratum dated after this preprint, and Ref. [17] has a recorded correction; neither content was read.

## 6. References

Refs. [3], [6], [7], [8], [9], [17], [22], [23] and [36] support the uses checked (read as arXiv versions). Ref. [23] shares authors with this paper. Refs. [15] and [34] were read only as abstracts: what is taken from them specifically could not be confirmed. Other background references were checked for bibliographic record only.

## 7. Methods

Sound: cleaved single crystals, two ARPES facilities, several photon energies and both polarizations, a standard relativistic DFT plus Wannier slab treatment. Gaps: the DH and KL main-figure comparisons differ in beamline, geometry and polarization; the termination assignment rule, crystal and cleave numbers, filter and rescaling parameters, inner potential, slab settings and intensity normalization are not stated; agreement is judged by eye; the supplement and data are unavailable.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Fitted E(k) at several photon energies for each assigned surface feature, above all on KL, in matched geometry (I-1).
2. A kz-specific or surface calculation and data line cuts at the arrowed points, or withdrawal of the hybridization reading (B-09).
3. Flux-normalized s/p ratios per feature, with a one-step calculation (D-04, D-09).
4. Post the Supplemental Material; state V0, the termination criterion, processing parameters and slab settings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: bulk dispersions disentangled from surface states on both faces | established in part |
| E-02: several surface states assigned on both faces, with good agreement | established in part |
| E-03: coherent picture across both faces | established in part |
| C-08: Dirac-like crossing on DH absent on KL | established |
| C-14: surface structure highly sensitive to termination | established |
| D-12: orbital character connects to polarization dependence | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Motivation: reports of surface superconductivity | 1 | Supported | none | High |
| A-02 | Tc values from Ref. [3] | 1 | Supported | none | High |
| A-03 | Null result of Ref. [8] | 1 | Supported | none | High |
| A-04 | STM gap homogeneity | 1 | Supported | none | High |
| A-05 | Gap in the literature | 2 | Supported | none | Medium |
| A-06 | Same termination on re-cleaving | 1 | Supported | none | Medium |
| A-07 | Momentum rescaling | 1 | Unsupported | Minor | High |
| A-08 | Surface calculation method | 1 | Supported | none | High |
| A-09 | Orbitals near EF | 1 | Supported | none | High |
| A-10 | Bulk symmetry | 1 | Supported | none | High |
| B-01 | Three-dimensional bulk bands | 1 | Supported | none | High |
| B-02 | Inner Rashba-like branch | 1 | Supported | none | High |
| B-03 | 56 eV data against Γ-plane bands | 2 | Supported | none | Medium |
| B-04 | Rashba branches over a broad hν range | 2 | Cannot Evaluate | Minor | High |
| B-05 | 18 eV data against A-plane bands | 2 | Supported | none | Medium |
| B-06 | Steep bands at EF | 1 | Supported | none | Medium |
| B-07 | Prior difficulty per Ref. [15] | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Local intensity dips | 1 | Partially Supported | Minor | Medium |
| B-09 | Intensity dips attributed to hybridization | 2 | Unsupported | Minor | High |
| B-10 | Green-arrow band as mixed surface–bulk | 2 | Supported | none | Medium |
| B-11 | Overall bulk agreement | 2 | Supported | none | Medium |
| B-12 | kz assigned to photon energies | 1 | Supported | none | Medium |
| C-01 | Complementary terminations | 1 | Supported | none | High |
| C-02 | DH surface states and flat arc | 2 | Supported | none | Medium |
| C-03 | DH states (2), (3), (4), (6) | 2 | Supported | none | Medium |
| C-04 | Dirac-like crossing energy | 2 | Supported | none | High |
| C-05 | State (7) | 2 | Cannot Evaluate | Minor | High |
| C-06 | DH calculation against data | 2 | Supported | none | Medium |
| C-07 | KL arc is steep and mixes with bulk | 2 | Supported | none | High |
| C-08 | Dirac-like crossing absent on KL | 2 | Supported | none | Medium |
| C-09 | KL state (2) | 2 | Supported | none | Medium |
| C-10 | KL states (1) and (3) | 2 | Partially Supported | Major | Medium |
| C-11 | KL state (4) not seen | 1 | Supported | none | High |
| C-12 | Why state (4) is missing | 1 | Unsupported | Minor | Medium |
| C-13 | KL s-polarized data | 1 | Cannot Evaluate | Minor | High |
| C-14 | Termination sensitivity | 1 | Supported | none | Medium |
| D-01 | Mixed orbital character | 2 | Supported | none | High |
| D-02 | Feature (5) is pz | 2 | Supported | none | High |
| D-03 | Feature (7) is px, py | 1 | Supported | none | Medium |
| D-04 | s against p at 26 eV | 2 | Partially Supported | Minor | Medium |
| D-05 | Enhancement across 10–40 eV | 2 | Cannot Evaluate | Minor | High |
| D-06 | Asymmetry of the band at the zone border | 2 | Supported | none | Medium |
| D-07 | 32 eV polarization dependence | 2 | Supported | none | Medium |
| D-08 | Selection rules | 1 | Supported | none | High |
| D-09 | (5) in p-pol explained by pz | 2 | Partially Supported | Minor | Medium |
| D-10 | (7) in s-pol attributed to py | 2 | Partially Supported | Minor | High |
| D-11 | pz character of steep bands | 1 | Supported | none | High |
| D-12 | Orbital character explains polarization dependence | 2 | Supported | none | Medium |
| D-13 | Orbital rotation of the inner branch | 2 | Supported | none | Medium |
| D-14 | No systematic dependence near M | 2 | Cannot Evaluate | Minor | High |
| E-01 | Bulk and surface states disentangled | 2 | Partially Supported | Major | Medium |
| E-02 | Several states assigned on both terminations | 2 | Partially Supported | Major | Medium |
| E-03 | Coherent picture across terminations | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuibarov et al., Nature 626, 294 (2024) | full_text | confirmed |
| C-002 | O'Leary et al., Phys. Rev. B 112, 085154 (2025) | full_text | confirmed |
| C-003 | Hoffmann et al., Adv. Phys. Res. 4, 2400150 (2025) | full_text | confirmed |
| C-004 | Schimmel et al., Nat. Commun. 15, 9895 (2024) | full_text | confirmed |
| C-005 | Huang et al., Surface-extended Andreev bound states emerging from intrinsic surface superconductivity of PtBi2 (2025) | full_text | confirmed |
| C-006 | Vocaturo et al., Phys. Rev. B 110, 054504 (2024) | full_text | confirmed |
| C-007 | Mathisen et al., Fermiology and spin polarization of topological surface states in PtBi2 (2026) | full_text | confirmed |
| C-008 | Feng et al., Nat. Commun. 10, 4765 (2019) | full_text | confirmed |
| C-009 | Jiang et al., J. Appl. Phys. 128, 135103 (2020) | abstract | unverified |
| C-010 | Tusche et al., Appl. Phys. Lett. 108, 261602 (2016) | abstract | unverified |
| C-011 | Damascelli, Physica Scripta T109, 61 (2004) | full_text | confirmed |
| C-012 | Kuibarov et al., Phys. Rev. B 112, 144518 (2025) | full_text | confirmed |
| C-013 | Zabala et al., J. Phys.: Condens. Matter 36, 285701 (2024) | full_text | confirmed |
| C-014 | Mæland, Bahari, Trauzettel, Erratum, Phys. Rev. B 114, 259903 (2026) | metadata | unverified |
| C-015 | Correction recorded for Vocaturo et al., Phys. Rev. B 110, 054504 | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material (Figs. S1–S6) was not available; B-04, C-05, C-13, D-05 and D-14 are Cannot Evaluate for that reason, and D-03 is judged on the main-text contrast.
- Refs. [15] and [34] were read as abstracts only; all other full texts read were arXiv versions, not the published ones.
- No raw data or code; values were read from 300 dpi renderings of the PDF figures (about ±0.03 eV, ±0.01 Å⁻¹), and the intensity comparison in D-06 uses grey levels of processed images.
- The inner-potential check assumes a work function of 4.5 eV. The field-component estimate neglects Fresnel refraction and takes 40° in Fig. 6(a) as the angle to the surface.
- The method looked at no information about the authors.
- Values read from figures for C-10 and E-01 (recurrence of states across photon energies) are by eye, without fits.
- No person has checked this review.
