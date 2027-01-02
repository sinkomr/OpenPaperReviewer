# Review of "Topologically Driven Giant Effective Spin Mixing Conductance in Antiferromagnetic FeSn/Py Heterostructures"

| | |
|---|---|
| Paper | arXiv:2605.22180v1 |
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

The paper reports a large damping increase in Py grown on FeSn, converts it into a spin-mixing conductance of 116 ± 7 nm⁻², compares it with Pt/Py, measures a larger field-symmetric voltage, and attributes both to the topological kagome surface. The damping increase and its suppression by an Al spacer are shown. The "nearly one order of magnitude" comparison is not: the paper's own Pt/Py film gives a ratio of 3.3. The topological attribution has no discriminating test, and ordinary interface mechanisms, in particular exchange coupling to uncompensated Fe planes and two-magnon scattering, are not excluded. The voltage is not separated from rectification, and by the paper's own damping values the larger g does not imply a larger pumped spin current at equal microwave drive.

**In plain language.** Putting a magnetic alloy directly on this material makes its magnetization oscillations die out much faster, and that is clearly measured. The paper says this is because the material's unusual electronic surface soaks up spin very efficiently. The experiments do not show that this is the reason. The advantage over platinum in the first measurement is about three to five and a half times, depending on which platinum value is used, not about ten.

## 2. What the paper establishes

- FeSn films of about 30 nm with near 1:1 composition on a Pt seed (A-01, A-02, A-03).
- Meff and damping trends with Py thickness; damping of FeSn/Py is several times that of Py and rises roughly as 1/t (B-01; B-04 in part).
- The excess damping needs direct FeSn/Py contact: 1 nm or more of Al removes most of it, and 3 nm roughly halves the total (D-03, D-04, D-06). This spacer series is the most informative control in the paper.
- The Mn3Ge/Py and torque results quoted from earlier work are reported there (C-03, F-03, F-04).
- Raw FMR spectra and all thickness-series linewidth fits are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological origin is not tested (D-07, F-05)

Nothing measured varies the topology, termination or electronic structure. There is no non-topological control, no other FeSn orientation, and no interface imaging. The films have 2.24 nm XRR roughness, about five unit cells, and FeSn can expose kagome or Sn terminations [C-009]; coexisting terminations have been proposed at sputtered FeSn/Py interfaces [C-005]. FeSn/Py shows interfacial exchange coupling that persists to near room temperature [C-005], and the A-type order leaves uncompensated Fe planes at the surface, a conventional source of extra damping. Page 7 says the origin 'could be' topological, but the title and abstract state it without that hedge. The title and the last sentence of the abstract therefore do not stand. A control with the proposed ingredient removed, plus cross-sectional TEM, would address this.

### 3.2 Major

#### I-2: The damping is not shown to be spin pumping, so 116 nm⁻² is an apparent value (B-06, C-01)

The 1/t slope reproduces (about 115 nm⁻² with g = 2.1, assumed here). Spin memory loss also scales with 1/t. Two-magnon scattering, which scales as 1/t², can dominate and, if fitted as linear in 1/t, give unphysically large apparent values [C-003]. The five points of Fig. 3b are close to linear, which shows no dominant curvature over 5–15 nm but does not separate these terms. The fit intercept (2.8 ×10⁻³) lies below every reference Py film, and the 5 nm data are poorly described by a line. Exchange coupling [C-005] is another contact-only loss, and the Al spacer result is what it would predict. Static exchange bias has nearly vanished at 300 K, but FeSn is still below its ordering temperature there, so this does not rule out a dynamic coupling. Subtracting the stated reference damping instead gives lower values (about 70–105 nm⁻²), so ±7 omits systematics. Out-of-plane and broadband FMR and temperature dependence would separate the terms.

#### I-3: The Pt/Py comparison (C-02, C-05)

The paper's own films give 107.12 (FeSn) and 32.06 nm⁻² (Pt) by Eq. (5): 3.3 times. Published Pt/Py values read here are about 21–26 nm⁻² [C-001] [C-002] [C-004], 4.5 to 5.5 times below 116. The Fig. 3c bar of 14.2 nm⁻² equals the Co/Pt entry in ref. 39, whose Py/Pt entry is 25.3 [C-001]; ref. 41, also cited, could not be read, so the source of 14.2 is not settled. The Eq. (5) inputs for Pt/Py are not shown, uncertainties of ±0.03 and ±0.01 nm⁻² cannot follow from α known to a few per cent, and 107 is not obtained from the stated reference-damping range (82–95).

#### I-4: The voltage comparison and its explanation (E-01, E-03, E-04, E-05, E-06, F-06)

A field-symmetric signal per Rw about nine times that of Pt/Py is visible, one spectrum shown for each. It is not separated from rectification or thermal voltages. The work read for this method uses the line shape together with a Py-only control and angle and power checks [C-004]; none of these is shown here. The FeSn/Py sample's resonance field and width in Fig. 5 differ from the FMR values of the same stack. The pumped spin current scales as g/α² at fixed rf field [C-004]; with the paper's values this ratio is 0.7–1.0 of Pt/Py, so "as a result of giant g" is contradicted. This assumes the same rf field and similar precession ellipticity for both samples; the paper reports neither. Even at equal cone angle the ratio would be only about 3.3–3.6, and conversion efficiency is defined per unit spin current, so it does not follow from g. No conversion efficiency or Berry-curvature link is derived.

## 4. Minor and cosmetic points

- A-04, B-08: the SQUID results said to be in earlier work are not in the version of ref. 16 read.
- B-02: an anisotropy field of at most 89 Oe cannot cause the kOe-scale drop in 4πMeff.
- B-03: the 5 nm fit intercept in Fig. 2d is about −5 Oe, outside the stated range.
- B-05: the plotted reference-Py slopes give about 5–7 ×10⁻³, not 6.5–8.7 ×10⁻³.
- B-07: Eq. (3) has the wrong sign and an extra µ0 for cgs; ±0.01 erg/cm² is too small.
- B-09: the intercept reproduces but is below the reference damping.
- D-01, D-02: the 0.5 nm rise is under two standard deviations; the abstract of ref. 26 describes an Ag spacer with no extra damping on direct contact [C-010].
- D-05: "1.98 to 1.03" should read about 2.34 to 1.23 (×10⁻²) from Fig. 4b.
- E-02: the printed Vsym average would cancel; w = "2.53 nm" is presumably mm.
- F-01: ref. 16 already reports spin-pumping damping in FeSn/Py, citing a study then in preparation, apparently this one [C-006].
- F-02: neutron scattering measured magnons, not electronic flat bands [C-007].
- Cosmetic: sapphire reflection labelled (002) instead of (0006); Fig. S1 caption says "FeSn/Py(5 nm)".

## 6. References

Refs 4 and 25 support their use. Refs 16, 19, 26 and 42 support it in part. Ref. 24 does not support the flat-band statement. Ref. 34 supports the quoted value. Ref. 39 does not contain a 14.2 nm⁻² Pt/Py value in the table read. Ref. 41 could not be read. Most were read as arXiv versions.

## 7. Methods

Growth characterization is adequate for composition, thickness and phase, not for the interface. FMR data are shown well, but γ, fit weighting and a two-magnon test are missing. The spacer series is a sound control for contact dependence. The voltage measurement lacks the angle, power and calibration information needed to call it ISHE. No data statement is given.

## 8. What would settle the open questions

Smallest set for the Critical finding (first two):

1. A control that removes the proposed topological ingredient while keeping an exchange-coupled, similarly rough surface; or a controlled FeSn termination.
2. Cross-sectional TEM of FeSn/Py.
3. Out-of-plane and broadband FMR, and temperature dependence, to separate two-magnon and exchange damping.
4. A Pt/Py thickness series with identical analysis and its raw data.
5. Angle and power dependence of the voltage with calibrated rf field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: damping rise solely from spin pumping | established in part |
| C-01: g↑↓eff = 116 ± 7 nm⁻² | established in part |
| C-02: nearly ten times Pt/Py | established in part |
| D-04: two-fold reduction with 3 nm Al | established |
| D-06: interfacial origin | established |
| D-07: topological kagome surface as cause | not established |
| E-01: order-of-magnitude higher ISHE voltage | established in part |
| F-05: critical role of topological interfaces | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxy of Pt and FeSn | 1 | Supported | none | Medium |
| A-02 | Film composition | 1 | Supported | none | Medium |
| A-03 | XRR thickness, roughness, density | 1 | Supported | none | Medium |
| A-04 | SQUID evidence of antiferromagnetism | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Ranges of Meff and HK | 1 | Supported | none | Medium |
| B-02 | Why Meff drops at 5 nm | 2 | Contradicted | Minor | High |
| B-03 | Range of inhomogeneous broadening | 1 | Contradicted | Minor | High |
| B-04 | αeff of FeSn/Py | 1 | Partially Supported | Minor | High |
| B-05 | αeff of the reference Py films | 1 | Contradicted | Minor | Medium |
| B-06 | Damping increase assigned solely to spin pumping | 2 | Partially Supported | Major | High |
| B-07 | MS and KS from Meff against 1/t | 1 | Partially Supported | Minor | High |
| B-08 | Agreement with SQUID MS | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | Intercept αint | 1 | Partially Supported | Minor | Medium |
| C-01 | g↑↓eff = 116 ± 7 nm⁻² | 3 | Partially Supported | Major | Medium |
| C-02 | Nearly ten times Pt/Py | 3 | Partially Supported | Major | High |
| C-03 | Larger than Mn3Ge/Py | 2 | Supported | none | Medium |
| C-04 | Literature values in Fig. 3c | 1 | Partially Supported | Minor | Medium |
| C-05 | Reference-subtraction values and their confirmation | 2 | Unsupported | Major | High |
| D-01 | Damping rise at 0.5 nm Al | 1 | Partially Supported | Minor | Medium |
| D-02 | Spin-momentum locking, by analogy with α-Sn | 2 | Unsupported | Minor | Medium |
| D-03 | Damping beyond 1 nm Al | 1 | Supported | none | High |
| D-04 | Two-fold reduction with 3 nm Al | 2 | Supported | none | High |
| D-05 | Quoted spacer values | 1 | Contradicted | Minor | High |
| D-06 | Interfacial origin | 2 | Supported | none | Medium |
| D-07 | Topological kagome surface as the cause | 3 | Unsupported | Critical | High |
| E-01 | Order-of-magnitude higher ISHE voltage | 3 | Partially Supported | Major | High |
| E-02 | Normalized charge current 34.3 µA/m | 2 | Partially Supported | Minor | Medium |
| E-03 | Symmetric component as ISHE | 2 | Unsupported | Major | High |
| E-04 | Conversion efficiency as a result of the large g | 2 | Contradicted | Major | Medium |
| E-05 | FeSn a better spin-charge converter than Pt | 3 | Unsupported | Major | High |
| E-06 | Berry curvature as the cause | 3 | Unsupported | Major | Medium |
| F-01 | First spin-pumping study of FeSn/Py | 1 | Partially Supported | Minor | Medium |
| F-02 | INS and ARPES confirm electronic flat bands | 1 | Contradicted | Minor | High |
| F-03 | Large mixing conductance in Mn3Ge/Py | 1 | Supported | none | High |
| F-04 | Earlier torque results | 1 | Supported | none | High |
| F-05 | Critical role of topologically active interfaces | 3 | Unsupported | Critical | High |
| F-06 | Efficient spin transfer and energy-efficient applications | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Tao et al., Self-consistent determination of spin Hall angle and spin diffusion length in Pt and Pd: The role of the interface spin loss, Sci. Adv. 4, eaat1670 (2018), doi:10.1126/sciadv.aat1670 | full_text | confirmed |
| C-002 | D. Hong et al., Large anomalous Nernst and inverse spin-Hall effects in epitaxial thin films of kagome semimetal Mn3Ge, Phys. Rev. Mater. 4, 094201 (2020), arXiv:2003.02203 | full_text | confirmed |
| C-003 | L. Zhu, D. C. Ralph, R. A. Buhrman, Effective spin-mixing conductance of heavy-metal/ferromagnet interfaces, Phys. Rev. Lett. 123, 057203 (2019), arXiv:1905.01577 | full_text | confirmed |
| C-004 | O. Mosendz et al., Detection and quantification of inverse spin Hall effect from spin pumping in permalloy/normal metal bilayers, Phys. Rev. B 82, 214403 (2010), arXiv:1009.5089 | full_text | corrected |
| C-005 | D. Khadka et al., High quality epitaxial thin films and exchange bias of antiferromagnetic Dirac semimetal FeSn, Appl. Phys. Lett. 117, 032403 (2020), doi:10.1063/5.0011497 | full_text | confirmed |
| C-006 | P. Gupta et al., Symmetry enhanced unconventional spin current anisotropy in a collinear antiferromagnet, Adv. Funct. Mater. e06816 (2025), doi:10.1002/adfm.202506816 | full_text | confirmed |
| C-007 | S.-H. Do et al., Damped Dirac magnon in the metallic kagome antiferromagnet FeSn, Phys. Rev. B 105, L180403 (2022), doi:10.1103/PhysRevB.105.L180403 | full_text | confirmed |
| C-008 | Z. Lin et al., Dirac fermions in antiferromagnetic FeSn kagome lattices with combined space inversion and time-reversal symmetry, Phys. Rev. B 102, 155103 (2020), doi:10.1103/physrevb.102.155103 | full_text | confirmed |
| C-009 | M. Kang et al., Dirac fermions and flat bands in the ideal kagome metal FeSn, Nat. Mater. 19, 163 (2020), doi:10.1038/s41563-019-0531-0 | full_text | confirmed |
| C-010 | J. Ding et al., Large damping enhancement in Dirac-semimetal-ferromagnetic-metal layered structures caused by topological surface states, Adv. Funct. Mater. 31, 2008411 (2021), doi:10.1002/adfm.202008411 | abstract | confirmed |
| C-011 | S. N. Panda et al., Spin-to-Charge Conversion in Orthorhombic RhSi Crystalline Thin Films, ACS Appl. Mater. Interfaces 17, 24157 (2025), doi:10.1021/acsami.5c01170 | full_text | confirmed |
| C-012 | W. Yanez et al., Spin and charge interconversion in Dirac-semimetal thin films, Phys. Rev. Appl. 16, 054031 (2021), doi:10.1103/physrevapplied.16.054031 | full_text | confirmed |
| C-013 | H. Nakayama et al., Geometry dependence on inverse spin Hall effect induced by spin pumping in Ni81Fe19/Pt films, Phys. Rev. B 85, 144408 (2012), doi:10.1103/PhysRevB.85.144408 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values from figures were read or digitized, with the uncertainties given in the extraction.
- Refs 4, 16, 19, 24, 25, 34 and 42, and the added sources C-003, C-004 and C-009, were read as arXiv versions; ref. 26 as an abstract; ref. 41 not at all. Findings on F-01, A-04, B-08 and E-06 rest on the preprint of ref. 16.
- γ (g = 2.1) is assumed; the paper does not state it.
- The equal-drive assumption behind E-04 cannot be checked from the paper.
- Crossref records a 2022 correction to ref. 24; its content was not read.
- The statement that a thin Al spacer would pass spin current is background knowledge not verified here; no verdict rests on it.
