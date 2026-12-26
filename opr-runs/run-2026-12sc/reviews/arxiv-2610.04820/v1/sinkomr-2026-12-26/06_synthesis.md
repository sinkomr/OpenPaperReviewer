# Review of "Sidewall spacer passivated epitaxial NbN/AlN/NbN Josephson junctions for superconducting qubit applications"

| | |
|---|---|
| Paper | arXiv:2610.04820v1 |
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

The paper applies a self-aligned SiO2 sidewall-spacer process to sputtered NbN/AlN/NbN trilayers on MgO and reports dc current-voltage curves. The junction results hold for what is shown: a 5.53–5.58 mV gap voltage and low subgap leakage in four junctions with Jc from 1.13 A/cm² to 1.21 kA/cm², and Jc values spanning about 0.3 to 1.1×10⁴ A/cm². The broader statements are stronger than the data. Epitaxy is not measured, quality is not shown at either end of the Jc range, the etch test is one 79 µm² junction with unstated conditions, and no yield, uniformity or microwave data support "scalable" or "high-coherence". The main reason for caution is that the evidence is a few large junctions.

**In plain language.** The team built superconducting tunnel junctions with a simpler way of insulating their edges, and the electrical curves look good. They do not yet show that the method works reliably for the very small junctions that qubits use, or that qubits made this way keep quantum information longer.

## 2. What the paper establishes

- Spacer-passivated NbN/AlN/NbN junctions that work were made, with less SiO2 before etching and fewer steps than planarized processes (A-04).
- Gap voltage 5.53–5.58 mV (B-01) and Rsg/RN of 17 to 101 for the four junctions shown (B-02, B-03), in line with earlier NbN/AlN/NbN work [C-001] (B-05).
- Jc depends exponentially on nominal AlN thickness; a fit to the ten plotted points reproduces the slope, 9.84 ± 0.22 nm⁻¹ (C-01). The Jc values in Table 1 recompute from Vg, RN and area.
- The I-V curve of one junction is unchanged by the BHF step at plot resolution (D-03). Comparing the same junction before and after is a sound design.

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands in at least a narrower form.

### 3.2 Major

#### I-1: Epitaxy is asserted, not measured (A-01)

No XRD, TEM or other structural data are reported; the SEM in Fig. 1(g) does not resolve the layers. Earlier work reports epitaxial NbN/AlN/NbN, on MgO in ref 25 [C-015, abstract] and over a wide Jc range in ref 22 [C-001, abstract], so it is expected, but not shown for these films. A φ scan or a cross-section TEM would settle it.

#### I-2: Jc control and junction quality are shown more narrowly than stated (C-03, C-04)

I-V curves and Rsg/RN cover 1.13 to 1.21k A/cm² only, not 0.3 or 10⁴ A/cm². The thinnest barriers, where pinholes would appear first, are not shown. In Fig. 3 the point at 1.27 nm reads about 3.7×10³ A/cm², while junction a, labelled 1.27 nm, has 1.21×10³ (factor 3.0; reading uncertainty about ±3 %). The value 1.21k is close to the 1.41 nm point, so a label may be wrong, or the spread at fixed thickness is large. At 1.77 nm Fig. 3 reads 16 A/cm² against 21.7. A table of all junctions behind Fig. 3, with their I-V parameters, would resolve both.

#### I-3: The etch test cannot show what matters for qubit junctions (D-04)

One junction, 79 µm² (about 10 µm across), with no BHF concentration or time, no before/after numbers, and no image showing that the oxide under the wiring was removed. Edge attack changes area by roughly twice the total width reduction divided by the diameter. Taking the 80 nm that ref 40 reports for Al layers [C-004] purely as a yardstick, that is 1.6 % at 10 µm but about 15 % at 1.08 µm. Refs 29 and 30, both cited by the paper, already report that BHF leaves NbN/AlN/NbN junctions intact, ref 29 after a 10 min etch with a junction of 0.9 µm design diameter [C-002, C-005]. That supports compatibility; the paper does not say so where it presents its own test.

#### I-4: "Scalable" and "high-coherence platform" go beyond dc data on large junctions (E-01, E-02)

No yield, junction count, spread or sub-µm junction is reported (areas 9–314 µm²). There are no resonator or qubit data. The introduction says earlier NbN qubits were limited by MgO substrate loss [C-007, C-008], and these junctions are on MgO; the conclusions do not return to this.

## 4. Minor and cosmetic points

- Table 1, junction c: Ic is listed as 64.3 µA (same digits as RN). Fig. 2c and IcRN = 3.18 mV give about 49.5 µA (B-04).
- The statement that the process does not degrade the junctions has no same-trilayer control (B-06).
- The barrier height of 1.0 eV follows only with the free-electron mass (0.92 eV); m* = 0.3–0.4 gives 2.3–3.1 eV. State the mass. The cited comparison could not be read (C-02).
- Ref 1 does not give the transmon Jc it is cited for (C-05).
- Ref 35 used ammonium fluoride and acetic acid, not BHF (D-02).
- The SEM does not identify the spacer clearly (A-03).
- No qubit-scale junction is shown for the "various types of superconducting qubits" statement (C-06).
- No uncertainties and no data availability statement.
- In Fig. 4 the supercurrent is about 9.7 µA, roughly 60 % of the Ambegaokar-Baratoff value estimated from the plot, lower than the 73–77 % in Table 1; a short comment would help.

## 6. References

Refs 40 and 26 support the use made of them. Ref 29 supports in part. Ref 22 supports the gap and leakage comparison (abstract only); its barrier height could not be checked. Refs 30 and 35 support in part. Ref 1 does not support the Jc statement. Ref 41 gives no Jc value in its text, but ref 42 implies about 1 A/cm². The prior coherence times quoted from refs 23, 25, 31 and 32 agree with the abstracts or preprint read [C-014, C-015, C-016, C-017]. Forty-one of 42 records matched; ref 8 differs only in the collective author form and carries a correction notice to its Fig. 3a labels [C-018], with no claim here resting on it.

## 7. Methods

Parameter definitions are stated and the derived numbers recompute. Gaps: no structural or thickness calibration, nominal areas only, no junction counts or spread, no uncertainties, and undocumented etch conditions.

## 8. What would settle the open questions

1. Before and after BHF data (Ic, RN, Rsg) on several junctions down to sub-µm size, with etch conditions and an SEM showing the oxide removed. (Addresses I-3.)
2. A table of all junctions with thickness, area, Jc and Rsg/RN, including the ends of the range; explain the 1.27 nm values. (I-2.)
3. XRD or TEM of a trilayer. (I-1.)
4. Wafer-level yield and RN spread; resonator or qubit measurements, ideally on a low-loss substrate. (I-4.)

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: spacer-passivated epitaxial junctions | established in part |
| A-04: less dielectric and simpler process | established |
| B-01: gap voltage 5.6 mV | established |
| B-02: low subgap leakage | established |
| C-03: Jc 0.3 to 10⁴ A/cm², precisely controlled | established in part |
| C-04: high quality over that range | established in part |
| D-04: BHF does not degrade junctions | established in part |
| E-01: scalable process | established in part |
| E-02: platform for high-coherence qubits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we developed sidewall spacer passivated epitaxial NbN/AlN/Nb… | 2 | Partially Supported | Major | Medium |
| A-02 | MgO substrates were chosen to enable the direct epitaxial gr… | 1 | Supported |  | Medium |
| A-03 | A cross-sectional scanning electron microscopy (SEM) image o… | 1 | Partially Supported | Minor | Low |
| A-04 | using a fabrication process that reduces both the volume of … | 2 | Supported |  | Medium |
| B-01 | The fabricated junctions exhibited a large gap voltage of ap… | 1 | Supported |  | High |
| B-02 | low subgap leakage currents | 1 | Supported |  | High |
| B-03 | the junction quality factor Rsg /RN was approximately 100 fo… | 1 | Supported |  | High |
| B-04 | The critical current Ic listed in the second column of Table… | 1 | Contradicted | Minor | High |
| B-05 | The obtained gap voltages and subgap leakage currents were c… | 1 | Supported |  | Medium |
| B-06 | These results indicate that the fabrication process applied … | 2 | Partially Supported | Minor | Medium |
| C-01 | Jc increased exponentially with decreasing dAlN and was fitt… | 1 | Supported |  | High |
| C-02 | The barrier height estimated using the Simmons model [39] wa… | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Jc was controlled over a wide range from 0.3 to 104 A/cm2 by… | 2 | Partially Supported | Major | High |
| C-04 | high-quality junctions were fabricated over a wide range of … | 2 | Partially Supported | Major | High |
| C-05 | Conventional transmon qubits are typically designed with Jc … | 1 | Unsupported | Minor | Medium |
| C-06 | The wide tunability of Jc demonstrated in this work, togethe… | 2 | Partially Supported | Minor | Medium |
| D-01 | for Nb/Al/AlOx /Nb trilayer junctions, even brief etching in… | 1 | Supported |  | High |
| D-02 | buffered hydrofluoric acid (BHF) is commonly used at the end… | 1 | Partially Supported | Minor | Medium |
| D-03 | No significant differences were observed between the current… | 1 | Supported |  | High |
| D-04 | the wet etching process did not degrade the electrical chara… | 2 | Partially Supported | Major | High |
| E-01 | These results establish a scalable fabrication process for e… | 2 | Partially Supported | Major | High |
| E-02 | provide a promising platform for high-coherence nitride-base… | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., High-quality epitaxial NbN/AlN/NbN tunnel junctions with a wide range of current density, Appl. Phys. Lett. 102, 142604 (2013) | abstract | corrected |
| C-002 | Qiu and Terai, Fabrication of deep-sub-micrometer NbN/AlN/NbN epitaxial junctions on a Si-substrate, Appl. Phys. Express 13, 126501 (2020) | full_text | confirmed |
| C-003 | Anferov et al., Improved coherence in optically defined niobium trilayer-junction qubits, Phys. Rev. Applied 21, 024047 (2024) | full_text | confirmed |
| C-004 | Anferov et al., Millimeter-wave superconducting qubit, PRX Quantum 6, 020336 (2025) | full_text | confirmed |
| C-005 | Kim et al., Enhanced coherence of all-nitride superconducting qubits epitaxially grown on silicon substrate, Commun. Mater. 2, 98 (2021) | full_text | confirmed |
| C-006 | Koch et al., Charge-insensitive qubit design derived from the Cooper pair box, Phys. Rev. A 76, 042319 (2007) | full_text | confirmed |
| C-007 | Qiu et al., Measurement of quality factor and losses in superconducting microwave resonator integrated with NbN/AlN/NbN qubit circuit, J. Phys. Conf. Ser. 507, 042032 (2014) | full_text | confirmed |
| C-008 | Watanabe et al., Loss mechanisms of epitaxial NbN coplanar waveguide resonators on an MgO substrate, IEEE Trans. Appl. Supercond. 35, 1700205 (2025) | abstract | confirmed |
| C-010 | Grimm et al., A self-aligned nano-fabrication process for vertical NbN-MgO-NbN Josephson junctions, Supercond. Sci. Technol. 30, 105002 (2017) | full_text | confirmed |
| C-011 | Grönberg et al., Side-wall spacer passivated sub-µm Josephson junction fabrication process, Supercond. Sci. Technol. 30, 125016 (2017) | full_text | confirmed |
| C-012 | Zhao et al., Merged-element transmon, Phys. Rev. Applied 14, 064006 (2020) | full_text | confirmed |
| C-013 | Mamin et al., Merged-element transmons: design and qubit performance, Phys. Rev. Applied 16, 024023 (2021) | full_text | confirmed |
| C-014 | Yu et al., Coherent temporal oscillations of macroscopic quantum states in a Josephson junction, Science 296, 889 (2002) | abstract | confirmed |
| C-015 | Nakamura et al., Superconducting qubits consisting of epitaxially grown NbN/AlN/NbN Josephson junctions, Appl. Phys. Lett. 99, 212502 (2011) | abstract | confirmed |
| C-016 | Sethi et al., Native-oxide-passivated trilayer junctions for superconducting qubits, Phys. Rev. Applied 24, 064056 (2025) | abstract | confirmed |
| C-017 | Wang et al., All-nitride superconducting qubits based on atomic layer deposition, Nat. Mater. 25, 944 (2026) | full_text | confirmed |
| C-018 | Google Quantum AI and Collaborators, Author Correction: Quantum error correction below the surface code threshold, Nature (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref 22 was read as an abstract only, after an OpenAlex and arXiv search.
- Refs 1, 29, 30, 32, 35, 36, 37, 40, 41 and 42 were read as preprints.
- Refs 23, 25, 27 and 31 were read as abstracts; other background references were checked as records only.
- Plot values were read from renders of the PDF; raw data are not available.
- No supplementary material exists or was referred to.
