# Review of "Moiré Engineering of Cooper-Pair Density Modulation States"

| | |
|---|---|
| Paper | arXiv:2602.22637v1 (published as Nature 652, 335; published text not compared) |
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

The paper reports that a 1 QL Sb2Te3 or Bi2Te3 layer on FeTe forms a moiré superlattice that modulates the superconducting gaps and the Josephson-derived pair density, and that the choice of layer controls the period and strength. The moiré superlattice and a small (about 1%) gap modulation at its wavevectors are well supported, and can be reproduced from the deposited data. The stronger statements about a pair-density state are less secure: for Sb2Te3 the Josephson evidence is one 3.8 nm linecut, for Bi2Te3 the two-dimensional map is dominated by lattice-period contrast with only about 1% at the moiré vectors, and the mechanism rests on theory this review could not read. The single most important reason for caution is that along the Josephson linecuts the moiré period is also a lattice period, and the large contrast there is not separated from lattice and junction effects.

**In plain language.** Two atom-thin crystals with different patterns are stacked, producing a larger repeating pattern. The superconductivity underneath does vary slightly with that pattern. The evidence that the density of superconducting pairs varies strongly with it, and that one can tune this by swapping materials, is thinner.

## 2. What the paper establishes

- A hexagonal-on-square superstructure exists in both bilayers, with different periods (A-02, A-03, D-01, D-06), grown by an epitaxial route (A-06).
- Both bilayers are superconducting with gaps that close near 12 K (A-04, D-02).
- In Sb2Te3/FeTe the gaps from the PtIr data modulate at the moiré vectors with amplitudes of about 0.03 meV (B-01, B-05), with means 2.58 and 3.60 meV (B-04), roughly in antiphase with height on a linecut (B-07). The shift of the outer coherence peak is visible in the raw spectra, not only in the fit.
- A clear Josephson peak with the expected junction-resistance dependence, and a strongly periodic zero-bias signal along one cut (C-01, C-04, C-05, C-07).
- A vortex-core coherence length near 3.8 nm (E-05).

Done well: millikelvin spectroscopy with clear two-feature spectra, a topograph recorded with the gap grid, and a public figure-data deposit that allowed most checks below.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Along the Josephson linecuts the moiré period is also a lattice period (C-06, D-07)

In the deposited maps [C-013] two of the three Te Bragg vectors project onto the minor diagonal at exactly the wavenumber of Q1 and Q2, so a cut in that direction cannot separate them. For Bi2Te3 the map shows which dominates: Bragg components of 10.9% and 3.8% against moiré components of 1.2% and 1.0%, consistent with the 15% seen on the linecut (Fig. 4h). The magnitude comparison (Fig. 4i) therefore does not compare moiré amplitudes. It also uses different junction conditions (RN 0.92 and 0.28 MΩ). For Sb2Te3 no map in the main text or Extended Data resolves the degeneracy.

#### I-2: The two-dimensional Josephson evidence is thin (D-05)

For Sb2Te3 there is one cut, shorter than the long moiré period, with NJ varying about fivefold while gaps vary about 2%. In the Bi2Te3 NJ map [C-013] the moiré peaks stand well above background but are about 1% of the mean; Fig. 4g filters to them only. This needs 2D maps of both compositions at matched and varied RN.

![Bi2Te3/FeTe NJ map amplitudes at moiré and Bragg wavevectors](figures/bi_nj_amplitudes.png)

*What to look at: the moiré bars are small beside the Bragg bars. Bar chart drawn by this review from the Fig. 4e data of Wang et al., arXiv:2602.22637, deposit doi:10.5281/zenodo.17139260 (CC BY 4.0).*

#### I-3: The anticorrelation with the gaps is cross-dataset (C-08)

NJ comes from a Nb-tip cut and the gaps from a PtIr-tip cut elsewhere, each compared with its own height profile (both at 10 mV). The NJ signal on that cut may also contain lattice contrast (I-1). Simultaneous Δ and NJ on one field would settle it.

#### I-4: The moiré-induced pair-density state and its mechanism are more weakly shown than stated (E-06, E-03)

No control without a moiré, setpoint series or independently varied moiré potential is shown in the text read. The term "intra-moiré-unit-cell" means a modulation with the moiré period, which does break the Sb2Te3 lattice translation. The short period (0.74 nm) is a fifth of ξ; the proposed λ/ξ law is in Supplementary Information that could not be obtained (E-02, Cannot Evaluate).

## 4. Minor and cosmetic points

- A-05: moiré between different symmetries was not unexplored. A 2021 study of FeTe on Bi2Te3 reports an interface moiré (8 × 2) with superconductivity and calls it moiré pattern engineering [C-002, abstract only]; see also [C-014]. The narrower point, a moiré-periodic pair-density modulation, was not found to be reported before.
- B-06: "negligible" lattice contribution is not shown. Q1+Q2 is a Te Bragg vector, and the component there is 0.040 meV for Δ2, larger than either moiré component (0.031 meV), and in phase with the lattice [C-013]. The moiré peaks themselves are unaffected.
- C-03: in the Nb-tip spectra the Δ2 coherence peak oscillates by at most 0.008 meV at the short period, against 0.024 meV in the PtIr linecut [C-013].
- E-02: the amplitude law could not be assessed (Supplementary Information not obtained).
- B-02: two maxima per period are not evident for Δ1.
- B-03: only Δ1 shows a component near the 4.7 nm period along the major diagonal.
- B-08: 2D phases are 1.15π-1.37π, not all close to π; quote them.
- C-02: the Bi2Te3 RN is 0.28 MΩ in the data, not 0.4 MΩ, so EJ is close to kBT.
- C-09: the cuprate analogy does not indicate an unconventional pair wavefunction here.
- D-03: cited works opened do not report multiband gaps [C-004, C-005, C-006, C-012].
- D-04, D-08, E-01, E-04: weak coherence-peak modulation; only two compositions; CDM not isolated from setpoint; universality untested.
- Fig. 4i has no x-axis label and its smoothing is not described.

## 6. References

Refs. 1, 41, 57 and 69 support their use (read as preprints or the deposit). Refs. 43-45 support the Tc statements (onset values; ref. 43 reports zero resistance at 3.1 K) but not "multiband"; ref. 46's preprint reports interface superconductivity, not multiband gaps. Refs. 58 and 59 report cuprate anticorrelations from nanoscale disorder. Ref. 42 was not reached. 67 of 69 records match; ref. 22 has no identifier and ref. 69 was confirmed on Zenodo. An uncited 2021 study bears on the novelty statement [C-002].

## 7. Methods

Gap mapping is sound as evidence that a modulation exists; it lacks fit uncertainties. Fourier analysis reproduces but cannot separate the harmonic from the lattice. Josephson STM shows a clear signal, but no Sb2Te3 map or setpoint test is shown in the text read. Cross-dataset comparisons carry the anticorrelation and the magnitude claim. No null control or replication count is given in the text read. The theory could not be assessed. Data availability is good.

## 8. What would settle the open questions

1. 2D NJ(r) and Δ(r) on the same field with one Nb tip, for Sb2Te3/FeTe, at two or more RN, quoting amplitudes at Q1, Q2 and G (I-1 to I-3).
2. The same for Bi2Te3/FeTe under matched junction conditions, comparing amplitudes at Q1 and Q2 rather than linecuts (I-1, I-2).
3. A way to separate Q1+Q2 from the lattice: setpoint dependence or a composition where the two differ (B-06).
4. A surface without moiré as a null, and replication across islands and tips.
5. The Ginzburg-Landau model with a quantitative test (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Hexagonal/square moiré seen | established |
| A-06: Epitaxial strategy | established |
| B-01: Both gaps modulate | established |
| C-06: Direct imaging of CPDM | established in part |
| D-05: Bi NJ map periodicity | established in part |
| D-06: Period control | established |
| D-07: Magnitude control | established in part |
| E-03: New mechanism | established in part |
| E-06: CPDM states demonstrated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice constants | 1 | Supported | none | Medium |
| A-02 | Hexagonal/square moiré seen | 2 | Supported | none | Medium |
| A-03 | Sb moiré √3a2×11a2 | 1 | Supported | none | High |
| A-04 | Gap closes ~12 K | 1 | Supported | none | Medium |
| A-05 | Mixed-symmetry moiré unexplored | 2 | Contradicted | Minor | Medium |
| A-06 | Epitaxial strategy | 2 | Supported | none | Medium |
| B-01 | Both gaps modulate | 2 | Supported | none | Medium |
| B-02 | Minima at Te, two maxima | 2 | Partially Supported | Minor | Medium |
| B-03 | Major-diagonal modulation | 2 | Partially Supported | Minor | Medium |
| B-04 | Mean gaps | 1 | Supported | none | High |
| B-05 | Map peaks at Qmoiré | 2 | Supported | none | High |
| B-06 | Te lattice negligible | 2 | Unsupported | Minor | Medium |
| B-07 | 1D phase ≈ π | 2 | Supported | none | Medium |
| B-08 | 2D phase ≈ π | 2 | Partially Supported | Minor | High |
| C-01 | NJ ∝ gJRN² | 1 | Supported | none | Medium |
| C-02 | Phase-diffusive | 1 | Partially Supported | Minor | Medium |
| C-03 | Nb matches PtIr | 2 | Partially Supported | Minor | Medium |
| C-04 | Zero-bias Josephson peak | 1 | Supported | none | High |
| C-05 | Periodic zero-bias signal | 2 | Supported | none | High |
| C-06 | Direct imaging of CPDM | 3 | Partially Supported | Major | Medium |
| C-07 | NJ maxima at Te+ | 2 | Supported | none | Medium |
| C-08 | NJ-gap anticorrelation | 3 | Partially Supported | Major | Medium |
| C-09 | Cuprate analogy | 3 | Unsupported | Minor | Medium |
| D-01 | Bi moiré period | 1 | Supported | none | Medium |
| D-02 | Bi gap closes ~12 K | 1 | Supported | none | High |
| D-03 | Two gaps, multiband | 2 | Partially Supported | Minor | Medium |
| D-04 | Bi coherence-peak modulation | 2 | Partially Supported | Minor | Medium |
| D-05 | Bi NJ map periodicity | 3 | Partially Supported | Major | Medium |
| D-06 | Period control | 2 | Supported | none | Medium |
| D-07 | Magnitude control | 3 | Partially Supported | Major | Medium |
| D-08 | Programmable by Bi/Sb | 2 | Partially Supported | Minor | Medium |
| E-01 | CDM at ±100 mV | 2 | Partially Supported | Minor | Medium |
| E-02 | GL amplitude law | 2 | Cannot Evaluate | Minor | Low |
| E-03 | New mechanism | 3 | Partially Supported | Major | Medium |
| E-04 | Universality | 3 | Cannot Evaluate | Minor | Low |
| E-05 | ξ = 3.8 nm | 1 | Supported | none | Medium |
| E-06 | CPDM states demonstrated | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kong L et al., Observation of Cooper-pair density modulation state in an iron-based superconductor, Nature 640, 55 (2025) | full_text | confirmed |
| C-002 | Qin H et al., Moiré Superlattice-Induced Superconductivity in One-Unit-Cell FeTe, Nano Letters 21 (2021) | abstract | confirmed |
| C-003 | Cho D, Bastiaans KM, Chatzopoulos D, Gu GD, Allan MP, A strongly inhomogeneous superfluid in an iron-based superconductor, Nature 571, 541 (2019) | full_text | confirmed |
| C-004 | Liang J et al., Studies on the origin of the interfacial superconductivity of Sb2Te3/Fe1+yTe heterostructures, PNAS 117, 221 (2020) | full_text | confirmed |
| C-005 | Yi H et al., Dirac-fermion-assisted interfacial superconductivity in epitaxial topological-insulator/iron-chalcogenide heterostructures, Nature Communications 14, 7119 (2023) | full_text | confirmed |
| C-006 | He QL et al., Two-dimensional superconductivity at the interface of a Bi2Te3/FeTe heterostructure, Nature Communications 5, 4247 (2014) | full_text | confirmed |
| C-007 | Kimura H, Barber RP, Ono S, Ando Y, Dynes RC, Scanning Josephson tunneling microscopy of single-crystal Bi2Sr2CaCu2O8+δ with a conventional superconducting tip, PRL 101, 037002 (2008) | full_text | confirmed |
| C-008 | Joo SH et al., Cooper pair density of Bi2Sr2CaCu2O8+x in atomic scale at 4.2 K, Nano Letters 19, 1112 (2019) | full_text | confirmed |
| C-009 | Koz C, Rößler S, Tsirlin AA, Wirth S, Schwarz U, Low-temperature phase diagram of Fe1+yTe studied using x-ray diffraction, PRB 88, 094509 (2013) | full_text | confirmed |
| C-010 | Mansour AN et al., Structural characterization of Bi2Te3 and Sb2Te3 as a function of temperature, J. Appl. Phys. 116, 083513 (2014) | metadata | unverified |
| C-011 | Han X et al., Observation of stacked vortex structure with number controllable Majorana zero mode in Bi2Te3/FeTe heterojunction, arXiv (2026) | full_text | confirmed |
| C-012 | Yi H et al., Interface-induced superconductivity in magnetic topological insulators, Science 383, 634 (2024) | full_text | confirmed |
| C-013 | Wang Z, Data for "Moiré Engineering of Cooper-Pair Density Modulation States", Zenodo (2025/2026) | full_text | confirmed |
| C-014 | Han X et al., Twofold symmetry observed in Bi2Te3/FeTe interfacial superconductor, arXiv (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Information was not obtained (host refused by the session's network policy). The peer-review file was not opened, by design.
- The published Nature text was not compared with v1; some points may have changed there. The deposit contains a panel (Extended Data Fig. 5f) absent from v1.
- Deposit analyses use this review's own scripts (FFT amplitudes, quadratic peak fits, polynomial backgrounds); the numbers depend somewhat on those choices and no error bars are assigned to them.
- Most cited sources were read as preprints or repository manuscripts; Qin et al. only as an abstract; ref. 42 not at all.
