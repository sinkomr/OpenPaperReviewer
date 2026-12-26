# Review of "Synthesis of Bulk Superconducting LiNbO2 Crystals through CaH2 Reduction"

| | |
|---|---|
| Paper | arXiv:2607.06819v3 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. A later published version of this work appears to exist (Advanced Materials, seen only as a search listing); it was not opened or compared, so this review applies to arXiv v3 only.

## 1. Summary

The paper reduces LiNbO3 single crystals with CaH2 and reports layered, hole-doped, bulk superconducting LiNbO2 with a resistive Tc onset up to 14.4 K, a 77 % superconducting volume and an upper critical field near 26 T. The conversion to thick, mostly LiNbO2 layers and the zero-resistance transition near 13 K are well supported. Bulk superconductivity is not: the only magnetization curve on a sizeable sample (Fig. 8) is zero-field-cooled screening that starts near 9 K, well below the transport transitions. Hole doping by delithiation is also not shown: the paper's own XPS gives Li/Nb near 1, and its composition does not balance with the stated Nb valence. Surface diffraction peaks and an unfitted powder peak leave open a niobium-containing by-product, which could affect the screening signal; this is a hypothesis, not a finding that niobium is present.

**In plain language.** The team turned a transparent crystal into a black, metallic material that loses its electrical resistance when cold. That part is convincing. It is not yet shown that most of the material is superconducting at the quoted 14 K, or why it superconducts. A few further measurements could settle both.

## 2. What the paper establishes

- CaH2 treatment at 650 °C converts thick outer regions of LiNbO3 crystals mainly into polycrystalline, partly c-textured LiNbO2, leaving a LiNbO3 core (A-01, A-02; A-04). Powder XRD, SEM, EDS and optical cross sections agree.
- Reduced samples are metallic and reach zero resistance; the best onset is 14.4 K and zero is 13.3 K (D-01, D-02, D-03). The resistive transitions under field are clean and shift smoothly.
- The as-reduced surface is strongly enriched in Li (C-07), and the near-surface Li-cluster yield is at least ten times lower than in LiNbO3 (C-02).
- One formula fits Tc(H) from transport and tunnel-diode data with values 6 % apart (E-06).
- XPS finds no metallic Nb at the outer surface and powder XRD no major Nb phase (the narrower forms of A-07, C-08).
- The one transformation shown supports saying the method can be used to make such a material (G-02); transfer to other oxides is untested.
- Nickelate-like oxygen diffusion with 1.0-1.5 eV cannot account for the reaction depth (F-01).
- A LiNbO3 control is used for SIMS and XPS, and the demagnetization factor of 0.86 follows the published cuboid formula.

## 3. Main problems

### 3.1 Critical

#### I-1: Hole doping by delithiation is not shown (C-01, C-04, C-05, C-06, C-09)

The abstract says SIMS and XPS show a hole-doped phase. XPS on the polished layer gives Li0.96±0.225NbO1.83±0.187, no Li deficiency within the uncertainty, which also does not exclude one (p.7). The delithiation evidence is a Li2+/NbO+ ratio 12-22 times below the LiNbO3 control (Fig. 5a): a near-surface, cross-matrix ion ratio from a sample washed in NH4Cl/methanol, with no washed control. The same profiles show H up by about 30-80 times (Fig. 5b), which the paper treats as electron doping. The XPS composition implies an average Nb valence of +2.70; the Nb 3d fit gives +3.86. The "Nb3+" doublet sits at about 203.7 eV, whereas Howard et al. give 204.1 eV for Nb3+ [C-001] and a niobium-film study gives 203.6 eV for NbO [C-012]; Howard et al. also report an over-oxidized surface component and Li removal by water. Carrier sign is not measured. The later proposal that Li-poor regions within an unchanged average cause the superconductivity rests on one lateral ion map with no depth or composition scale (Fig. S3).

Hole doping remains a reasonable hypothesis, since superconducting Li1-xNbO2 is Li-deficient [C-005]. To resolve it: Hall or Seebeck sign, bulk Li and O analysis of separated reduced layers, and washed controls.

#### I-2: The data do not establish bulk superconductivity or a 77 % volume (E-01, E-02, E-03)

![Resistivity and zero-field-cooled magnetization](figures/fig7a_fig8.png)

*Resistance vanishes near 13 K (left), but screening on the magnetization sample starts only near 9 K (right). The two curves may be from different samples. From Figs 7a and 8 of Paxson et al., arXiv:2607.06819v3; cropped and placed side by side.*

Fig. 8 (480 h sample, zero-field cooled, 1 mT) shows no visible diamagnetism between 10 and 25 K, departs from zero near 9.2 K and is still falling at 1.8 K. So at 10-13 K, where the Fig. 7a sample has zero resistance, the screened fraction of this sample is near zero. The value 4πχ = -0.77 measures screening at 1.8 K. Screening can be produced by a superconducting skin or network around material that is not superconducting, and the sample contains a LiNbO3 core. The text calls this a "Meissner effect", but no field-cooled curve is shown, although the methods say one was measured. The tunnel-diode crystal begins to screen near 12 K, but its signal is normalized and gives no volume fraction. The number also depends on the assumed slab: using the full 0.5 mm thickness instead of 0.37 mm gives about 0.71-0.73 in place of 0.77 (reviewer's estimate).

Explanations that fit, none established: a spread of Tc in which only a small connected path superconducts above 9 K; screening by a surface layer of impure niobium (Tc 9.25 K, lowered by dissolved oxygen [C-013]; see I-3); or simply differences between samples. The tunnel-diode signal, with a 12 K onset that persists to 8 T, argues that not all superconductivity is niobium.

To resolve it: heat capacity or a field-cooled Meissner fraction on the same piece used for resistance, and magnetization of ground powder and after polishing away the outer surface. Specific heat has been used in this way for Li0.68NbO2 at 5 K [C-003].

### 3.2 Major

#### I-3: Niobium-containing or other surface phases are not excluded (A-07, B-02, C-08)

The strongest peak of the surface scan is at 38.6° (Fig. 4b) and is assigned to LiNbO3 (006). With the paper's own LiNbO3 cell that line belongs at 38.90°, and (104) at 32.67° rather than 32.3°, while the LiNbO2 (00l) lines in the same scan agree within about 0.1°. The strongest LiNbO3 powder line at 23.7° is absent from that scan. Metallic Nb (110) falls at 38.5° (textbook lattice constant, recalled). The powder pattern (Fig. 3) also has an observed peak near 38.5° that the fit misses, against the statement that no Nb or NbOx peaks are seen. XPS shows no metallic Nb in the outer few nanometres but cannot see beneath a surface crust. None of this proves Nb is present. It should be indexed or excluded, because it bears directly on I-2.

#### I-4: The 26 T critical field is an orbital-only extrapolation (E-05)

Data extend to 9 T at t = 0.74 (Fig. 9b) and are extrapolated with an orbital interpolation that excludes magnetic pair breaking [C-009]. For Tc = 14.4 K the weak-coupling Pauli field is about 27 T. A Maki-type estimate, Hc2 = Horb/√(1+α²) with α = √2 Horb/Hp ≈ 1.37, gives about 15 T (reviewer's calculation; formulas recalled, assuming g = 2 and no spin-orbit scattering, which would raise it back toward 26 T). "26 T" should be stated as an orbital estimate, possibly an upper one. High-field measurements would settle it.

## 4. Minor and cosmetic points

- A-03: Fig. 2c shows an oxygen gradient of order 15-20 % in one layer, against the caption's "not observed".
- A-05: no thickness-versus-time data are shown.
- C-06: the XPS composition is of a polished surface with overlapping lines; the paper states the uncertainty, but it does not balance with +3.86.
- A-06: the ±0.3 % on phase fractions is a fit error only; some peaks are unfitted.
- B-01: the c-axis orientation is partial, as p.5 itself notes.
- B-03: surface impurities are assumed, not identified.
- C-03: the H-/NbO2- increase is about 30-80 times, not "almost an order of magnitude".
- D-04: no data at temperatures other than 650 °C.
- D-05, D-06: one sample per point; the 14.4 against 14.2 K margin is within the visible scatter.
- D-08: superconductivity in Li1-xNbO2 single crystals was reported before [C-002, C-004].
- E-04: a proximity effect needs a metallic neighbour; the cited case had Mg metal [C-010], and LiNbO3 is an insulator.
- F-02, F-03, F-04: stated speculations or postulates without direct evidence.
- Cosmetic, not registered as claims: Fig. 7a is a 120 h sample in the text and 480 h in the caption (values match the 240 h point of Fig. 7c); vacuum 0.133 Pa (p.3) against 1e-3 Pa (p.12); onset 14.3 K (conclusion) against 14.4 K; references to "Figure 1(c)", "Figure 1(a)", "Figure 1" (p.6, p.9, p.11) and "Figure 3(a)" (Fig. S1) point to the wrong figures; reference 4 has a malformed URL; reference 6 gives the first author's surname as "Romero" where the record has "Denis Romero".

## 6. References

Soma et al. (ref. 27) support the 4.2 K film value and hole doping by delithiation [C-005]. Howard et al. (ref. 33) support XPS valence analysis of LiNbO2 in part: their Nb3+ position differs and they warn of surface oxidation [C-001]. Ref. 39 gives the fit formula as used, for orbital limiting only; Werthamer et al. (ref. 37, abstract) show that paramagnetism and spin-orbit scattering change the limit [C-014]. Ref. 38 gives N for a uniform perfect diamagnet. Ref. 40 concerns a metallic neighbour. Moshopoulou et al. (not cited by the paper, abstract) report superconducting Li1-xNbO2 studied as single crystals [C-004]. Refs 23, 24, 25, 26 and 32 could not be read; only the title of ref. 25 was seen (it reports 14-17 K). The record check of the DOI references found no retraction or correction notices and one author-name difference (ref. 6).

## 7. Methods

- **Magnetometry and TDR:** demagnetization formula applied correctly; field-cooled data missing, no uncertainty, no bulk-sensitive check.
- **Diffraction:** LiNbO2 identification is sound; minor and surface phases are incompletely indexed.
- **Composition:** controls on unreduced LiNbO3 and separate as-reduced and polished XPS are good practice; no wash control, standards or bulk analysis.
- **Transport and Hc2:** zero resistance is clear; Tc criterion, geometry and uncertainties are not given.
- **Replication and consistency:** one sample per condition and no sample measured by all of transport, magnetization and composition.
- **Availability:** data on request only.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Heat capacity, or field-cooled and zero-field-cooled magnetization, on the same piece whose resistance is measured, before and after removing the outer surface and as ground powder.
2. Bulk Li and O analysis (ICP-OES or neutron diffraction) of separated reduced layers, with washed and unwashed controls.
3. Hall or Seebeck measurement of the carrier sign.
4. Surface XRD to 2θ = 80° indexing the 32.3° and 38.6° peaks against Nb, NbO, CaO and others.
5. High-field transport to test the 26 T extrapolation.
6. Depth-profiled XPS or XANES for the Nb valence; replicate samples for the orientation trends.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: superconducting LiNbO2 made from LiNbO3 by CaH2 reduction | established |
| C-01: hole-doped through delithiation | not established |
| D-01: metallic, Tc onset up to 14.4 K | established |
| E-01: bulk nature of superconductivity confirmed | not established |
| E-02: superconducting volume fraction about 77 % | established in part |
| E-05: upper critical field approaching 26 T | established in part |
| G-02: effective method that can be used for exotic bulk materials | established (one case shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Conversion of crystals to superconducting LiNbO2 | 2 | Supported | — | High |
| A-02 | Layered cross section | 1 | Supported | — | High |
| A-03 | No oxygen gradient | 1 | Contradicted | Minor | Medium |
| A-04 | O ratio 3 to 2 | 1 | Supported | — | Medium |
| A-05 | Thickness grows with time | 1 | Unsupported | Minor | High |
| A-06 | Phase fractions | 1 | Partially Supported | Minor | Medium |
| A-07 | No Nb or NbOx diffraction peaks | 2 | Partially Supported | Major | Medium |
| B-01 | c-axis normal | 1 | Partially Supported | Minor | Medium |
| B-02 | Assignment to LiNbO3 reflections | 2 | Contradicted | Major | Medium |
| B-03 | Unindexed rings are surface impurities | 1 | Unsupported | Minor | Medium |
| C-01 | Hole doping by delithiation | 2 | Unsupported | Critical | Medium |
| C-02 | Li2+/NbO+ ratio | 1 | Supported | — | High |
| C-03 | H-/NbO2- increase | 1 | Contradicted | Minor | High |
| C-04 | SIMS shows delithiation and hydrogenation | 2 | Partially Supported | Major | Medium |
| C-05 | Average Nb valence +3.86 | 2 | Unsupported | Major | Medium |
| C-06 | XPS bulk stoichiometry | 2 | Partially Supported | Minor | Medium |
| C-07 | Li-rich as-reduced surface | 1 | Supported | — | High |
| C-08 | No metallic Nb clusters at the surface | 2 | Partially Supported | Major | Medium |
| C-09 | Local Li deficiency induces superconductivity | 2 | Unsupported | Major | Medium |
| D-01 | Metallic with Tc onset 14.4 K | 2 | Supported | — | High |
| D-02 | Zero-resistance 13.3 K | 1 | Supported | — | High |
| D-03 | Room-temperature resistivity | 1 | Supported | — | Medium |
| D-04 | 650 °C is ideal | 1 | Unsupported | Minor | High |
| D-05 | Optimum time depends on orientation | 1 | Partially Supported | Minor | Medium |
| D-06 | Y-128 reaches the highest Tc fastest | 1 | Partially Supported | Minor | Medium |
| D-07 | Comparison with previous Tc values | 1 | Supported | — | Medium |
| D-08 | Only powders and thin films before | 1 | Contradicted | Minor | Medium |
| E-01 | Bulk superconductivity confirmed | 2 | Unsupported | Critical | Medium |
| E-02 | Volume fraction 77 % | 2 | Partially Supported | Major | High |
| E-03 | Robust bulk Meissner effect | 2 | Unsupported | Major | High |
| E-04 | Proximity effect in non-reduced layers | 2 | Unsupported | Minor | Medium |
| E-05 | Hc2(0) = 25.92 T | 2 | Partially Supported | Major | Medium |
| E-06 | TDR Hc2 agrees with transport | 1 | Supported | — | High |
| F-01 | Diffusion estimate | 2 | Supported | — | Medium |
| F-02 | Permeable product layer and front | 2 | Unsupported | Minor | Medium |
| F-03 | c-axis nucleation from surface energy | 2 | Unsupported | Minor | Medium |
| F-04 | Terraced surface speeds diffusion | 2 | Unsupported | Minor | Medium |
| G-01 | First conversion of bulk crystals | 2 | Supported | — | Low |
| G-02 | General method for exotic bulk materials | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. A. Howard et al., Direct observation of delithiation as the origin of analog memristance in LixNbO2, APL Materials 7, 071103 (2019) | full_text | confirmed |
| C-002 | E. R. Ylvisaker and W. E. Pickett, First principles study of the electronic and vibrational properties of LiNbO2 (2006) | full_text | confirmed |
| C-003 | G. T. Liu et al., Evidence of s-wave pairing symmetry in layered superconductor Li0.68NbO2 from the specific heat measurement (2006) | full_text | confirmed |
| C-004 | E. G. Moshopoulou, P. Bordet, J. J. Capponi, Superstructure and superconductivity in Li1-xNbO2 (x~0.7) single crystals, Phys. Rev. B 59, 9590 (1999) | abstract | confirmed |
| C-005 | T. Soma, K. Yoshimatsu, A. Ohtomo, p-type transparent superconductivity in a layered oxide, Sci. Adv. 6, eabb8570 (2020) | full_text | confirmed |
| C-006 | M. J. Geselbracht, T. J. Richardson, A. M. Stacy, Superconductivity in the layered compound LixNbO2, Nature 345, 324 (1990) | metadata | unverified |
| C-007 | N. Kumada et al., Superconductivity of hydrogen inserted LiNbO2, Mater. Res. Bull. 35, 1743 (2000) | metadata | unverified |
| C-008 | Z. Xue, A. Dong, Y. Guo, G. Che, Structure and electrical characterization of Li1-xNbO2 superconductor with Tc = 14-17 K, J. Alloys Compd. 476, 519 (2009) | metadata | unverified |
| C-009 | R. Prozorov and V. G. Kogan, Practically universal representation of the Helfand-Werthamer upper critical field, Phys. Rev. Applied 22, 064006 (2024) | full_text | confirmed |
| C-010 | R. Prozorov et al., Energy gap and proximity effect in MgB2 superconducting wires, Phys. Rev. B 64, 180501 (2001) | full_text | confirmed |
| C-011 | R. Prozorov and V. G. Kogan, Effective demagnetizing factors of diamagnetic samples of various shapes, Phys. Rev. Applied 10, 014030 (2018) | full_text | confirmed |
| C-012 | J. Verjauw et al., Investigation of microwave loss induced by oxide regrowth in high-Q Nb resonators (2020) | full_text | confirmed |
| C-013 | H. Hu, Y.-K. Kim, D. Bafia, Impact of nitrogen and oxygen interstitials on niobium SRF cavity performance (2025) | full_text | confirmed |
| C-014 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field Hc2 III, Phys. Rev. 147, 295 (1966) | abstract | confirmed |
| C-015 | H. M. Chan, Z. Zhuang, D. M. Smyth, Phase separation in reduced LiNbO3, MRS Proc. 60, 95 (1985) | metadata | unverified |
| C-016 | J. C. Shank, B. M. Tellekamp, W. A. Doolittle, The crystallization and properties of sputter deposited lithium niobite, Thin Solid Films 609, 6 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- Not read beyond record or title: refs 23, 24, 25, 26, 32. Moshopoulou et al. and WHH (1966) were read as abstracts only. Several sources were read as preprints or accepted manuscripts.
- The Pauli and Maki formulas, the Nb lattice constant and the Cu Kα wavelength are recalled standard values.
- No raw data: peak positions and curve values were read from figures.
- The published version was not compared.
- The Phase 1 ad hoc items for XRD, XPS and SIMS practice are the reviewer's judgement without a verified benchmark.
