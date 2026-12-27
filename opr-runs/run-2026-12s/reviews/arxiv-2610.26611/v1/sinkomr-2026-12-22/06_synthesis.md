# Review of "Stabilization of Ferroelectric Domains via Interfacial Strain in HoFeO3-BaTiO3 Nanofiber Heterostructures for Enhanced Hybrid Energy Harvesting"

| | |
|---|---|
| Paper | arXiv:2610.26611v1 |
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

The paper reports HoFeO3–BaTiO3 nanofibres made by electrospinning, and says that strain at the oxide interfaces stabilizes ferroelectric domains and so raises the output of a PDMS-based generator. Phase identification by XRD and the recorded device voltages are reasonably shown. The mechanism is not. XRD shows no shift or broadening of the BaTiO3 reflections, no poling step or control demonstrates a piezoelectric output, and the polarization loops are internally inconsistent: the plotted currents are 34–51 times too small to produce the plotted polarizations. That last point is the most important, because it can be checked from Fig. 6 and the stated frequencies alone.

**In plain language.** The authors made a mixed ceramic fibre and put it in a soft plastic film that produces small voltages when tapped. The film with the mixed fibre gave a larger signal than the others in the test shown. The tests do not show why, and one of the key graphs does not add up.

## 2. What the paper establishes

- Both HoFeO3 and a BaTiO3 perovskite are present, with no reaction phases seen by XRD (A-03, B-10); BaTiO3 reflections are unchanged in the composite (A-04).
- The samples are crystalline (A-07), and the BaTiO3 reference fibres show the signature of tetragonal order (A-02).
- The heterostructure loop has a local current peak at about 7 kV/cm against 3.5 for BaTiO3 (C-02), and the paper correctly warns that its zero-field polarizations include leakage (C-04).
- Under the stated excitation the three films gave steady voltage pulses, largest for the heterostructure (D-01, D-05). The power arithmetic is reproducible from the formula given.
- The fibres in the film are not switched during harvesting (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Polarization and current scales cannot both be right (C-01)

P is the time integral of J, so over half a period |ΔP| ≤ Jmax·T/2. BaTiO3: 2.3 µA/cm2 × 0.4 s = 0.92 µC/cm2, plotted swing 31.6. Heterostructure: 1.8 × 0.4 = 0.72, plotted 36.9. HFO: 0.58 × 0.333 = 0.19, plotted 8.9 (Fig. 6; frequencies in Experimental). The plotted heterostructure loop also reaches about +17.6/−19.3 µC/cm2 at zero field, not 16.39. Resolution: raw I(t), V(t) and specimen geometry, then PUND.

#### I-2: No piezoelectric channel is demonstrated (E-01, E-02)

No poling step is described, and unpoled randomly oriented ferroelectric grains in PDMS have no net piezoelectric response to first order. There is no PDMS blank, polarity reversal or separated-mode measurement, though such separation exists in the cited literature [C-004]. The 11% triboelectric share subtracts powers of different devices; combining load voltages instead gives 56% under the same assumption about the HFO device. Resolution: poled in both directions versus unpoled, with a blank.

#### I-3: Interfacial strain and stabilized domains are not shown (B-01, C-03, E-03, E-04, E-05)

The paper's XRD gives a null result for BaTiO3 strain (≤0.02°, about 0.06% in d-spacing). HRTEM has no strain analysis. Raman broadening has untested causes. The current-peak shift occurs in loops the paper itself calls leaky, in a two-phase compact where field redistribution or conduction could move it. No endurance test supports resistance to depolarization. Resolution: local strain mapping at boundaries, a physical-mixture control, PFM.

### 3.2 Major

#### I-4: Power comparison rests on one device per material at one load (D-03, D-04, F-04)

No replicates, load sweep, load-voltage traces or uncertainties. The 24.31 µW/cm3, 2.4× and 8.7× values are arithmetic on single measurements.

#### I-5: Raman text, table and figure do not support the assignments (B-03, B-04)

Table 1 lists HFO modes at 223, 284, 346 where Fig. 4 has maxima at 243 and 328 and a minimum near 286, and a BaTiO3 mode at 181 where the trace is flat. The A1(TO3) mode is 521→524 in the text and 514→518 in the table; the fitted component in Fig. 4 is consistent with an upward shift, but it is very broad and has no stated uncertainty, so 3 cm−1 is not established. The cited assignment study did not measure HoFeO3 [C-006].

#### I-6: Calculations are not described (B-05, B-06)

No method, structures, units or difference maps; no displacement or polarization computed.

#### I-7: The route to phase contact is not explained (A-01)

Alternate spinning from two syringes is said to give contact, yet both phases appear inside one fibre thinner than either parent fibre.

## 4. Minor and cosmetic points

- Grains of 4–9 nm conflict with XRD widths (≥ about 18 nm) and with SAED spot lattices (A-05). HRTEM phase indexing is not quantified (A-06).
- Fig. 7a and its caption show intact alternating layers, but the fibres were stirred into PDMS for 30 minutes (D-06).
- Table 2 gives 407 µW/cm2 where the source reports 4.07 mW/m2 [C-001], which is 0.407 µW/cm2 (F-02). It also lists an SrTiO3-optimized device as BaTiO3 (F-03).
- Anisotropy, charge retention and robustness are claimed in the correlation section without data (F-05).
- A coercivity change in M–H does not isolate strain (B-09).
- Figure S1 is missing (A-08).
- "~1–9 cm−1" shifts are not what Table 1 gives (B-02).
- The HFO fraction is never stated (B-07). Magnetization units appear to be emu/g, not emu/cm3 (B-08).
- "About 14 V peaks" in the conclusions and Table 2 is peak-to-peak (D-02).
- The HoFeO3 loop value shares the scale problem (C-05).
- No supplement or raw data (F-06).
- A drafting note remains in the correlation section ("[If fiber orientation … add the anisotropy argument here …]").
- Fig. 2e,f are labelled (010) with a and b axes. Fig. 6 axis titles are cropped. HFO and BaTiO3 methods each give two annealing temperatures.
- Methods say XRD to 80°; Fig. 1 shows 20–60°.

## 5. Concerns raised at intake

None: standard review; the run was automated.

## 6. References

[44] contradicts the value taken from it. [34] gives the family's mode symmetries but no HoFeO3 Raman data. [29] and [23] support hybrid operation and the quoted nanofibre values. [39] supports the general caution about loops, not the HoFeO3 sentence it follows. [25] supports local distortion only. [11] concerns coherent epitaxy. [14] could not be read. [28] reports an SrTiO3-filled optimum. Reference entries: [30] as cited was not found; [31] article number differs (109264 in the record); [46] is incomplete.

## 7. Methods

Phase identification and disclosure of impurities and leakage are sound. P–E data are inconsistent (I-1); device testing lacks poling control, blank, load sweep and replicates; Raman tabulation disagrees with the spectra; calculations have no method; magnetization units appear mislabelled; no supplement is available.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. Raw I(t) and V(t) with specimen area and thickness, and PUND.
2. PDMS blank; the same devices unpoled and poled in both directions; reversed leads.
3. Local strain mapping at HFO/BaTiO3 boundaries with a physical-mixture control.
4. Load sweeps on at least three devices per material.
5. Raman raw data and fit table; computational details; corrected Table 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: HoFeO3-BaTiO3 (HFO-BTO) nanofiber heterostructures prepared by alternating… | established in part |
| B-01: Rietveld-refined X-ray diffraction, high-resolution transmission electron… | not established |
| C-01: the heterostructure retains a polarization comparable to that of BaTiO3 (16.39… | contradicted |
| C-02: its switching-current maximum moves to a higher field (~7 vs ~3.5 kV cm−1) | established |
| C-03: consistent with strain-stabilized ferroelectric domains | not established |
| D-01: The HFO-BTO device delivers open-circuit voltage peaks of about +6 V and −8 V | established |
| D-03: a power density of 24.31 µW cm⁻³ at a 4.7 MΩ load | established in part |
| D-04: This is 2.4 times the value for an identically fabricated BaTiO3 device (10.00… | established in part |
| E-01: the device produces a hybrid output: the piezoelectric response of the strained… | not established |
| E-03: These results link interface-driven lattice distortion to improved… | not established |
| F-04: identify all-oxide nanofiber heterostructures as a promising route to lead-free… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HoFeO3-BaTiO3 (HFO-BTO) nanofiber heterostructures prepared by alternating… | 2 | Partially Supported | Major | Medium |
| A-02 | The BTO fibers index fully to tetragonal BaTiO3 (P4mm, No. 99). | 1 | Supported | none | Medium |
| A-03 | No additional phases from reaction between the two oxides (e.g. Ba-Fe-O or… | 1 | Supported | none | Medium |
| A-04 | the BTO reflections of the heterostructure show no resolvable shift (≤0.02°)… | 1 | Supported | none | Medium |
| A-05 | The fibers are polycrystalline, composed of grains of ~4-9 nm (crystalline… | 2 | Contradicted | Minor | Medium |
| A-06 | grains indexed to HoFeO3 ((220), (400)) and BaTiO3 ((002), (100), (200)) occur… | 2 | Partially Supported | Minor | Medium |
| A-07 | SAED patterns (Figure 3a3, b3, c3, c4) confirm the crystallinity of all samples. | 1 | Supported | none | High |
| A-08 | average diameters of ~670 nm (HFO), ~345 nm (BTO), and ~150 nm (HFO-BTO)… | 1 | Cannot Evaluate | Minor | High |
| B-01 | Rietveld-refined X-ray diffraction, high-resolution transmission electron… | 2 | Unsupported | Critical | High |
| B-02 | Relative to the single-phase references, the heterostructure spectrum shows… | 1 | Partially Supported | Minor | High |
| B-03 | The A1(TO3) Ti-O stretching mode shifts from ~521 cm−1 in BTO to ~524 cm−1 in… | 2 | Unsupported | Major | High |
| B-04 | All vibrational modes observed in the HFO-BTO heterostructure can be assigned… | 2 | Unsupported | Major | High |
| B-05 | At the heterointerface, the valence charge density around the Ti and O sites is… | 2 | Cannot Evaluate | Major | High |
| B-06 | a stronger interfacial Ti-O overlap is expected to increase the Ti4+… | 2 | Unsupported | Major | Medium |
| B-07 | The high-field magnetization of the heterostructure is ~23% of that of pure HFO… | 1 | Partially Supported | Minor | High |
| B-08 | The BTO fibers show a small, saturating signal (~0.1 emu cm−3 at 300 K),… | 1 | Partially Supported | Minor | Medium |
| B-09 | indicating that interfacial strain modifies the FeO6 distortion and spin… | 2 | Unsupported | Minor | High |
| B-10 | the HoFeO3 FeO6 framework survives electrospinning and co-annealing with BTO… | 1 | Supported | none | Medium |
| C-01 | the heterostructure retains a polarization comparable to that of BaTiO3 (16.39… | 2 | Contradicted | Critical | High |
| C-02 | its switching-current maximum moves to a higher field (~7 vs ~3.5 kV cm−1) | 1 | Supported | none | Medium |
| C-03 | consistent with strain-stabilized ferroelectric domains | 2 | Unsupported | Critical | High |
| C-04 | The zero-field polarizations should therefore be read as upper bounds that… | 1 | Supported | none | High |
| C-05 | HoFeO3 is centrosymmetric at room temperature, yet it shows an apparent… | 1 | Partially Supported | Minor | Medium |
| D-01 | The HFO-BTO device delivers open-circuit voltage peaks of about +6 V and −8 V | 1 | Supported | none | Medium |
| D-02 | the device delivers open-circuit voltage peaks of about 14 V | 1 | Contradicted | Minor | High |
| D-03 | a power density of 24.31 µW cm⁻³ at a 4.7 MΩ load | 2 | Partially Supported | Major | Medium |
| D-04 | This is 2.4 times the value for an identically fabricated BaTiO3 device (10.00… | 2 | Partially Supported | Major | High |
| D-05 | The voltage output is uniform from cycle to cycle over the recorded interval… | 1 | Supported | none | High |
| D-06 | showing alternating HFO/BTO nanofiber layers embedded in PDMS between… | 1 | Contradicted | Minor | High |
| E-01 | the device produces a hybrid output: the piezoelectric response of the strained… | 2 | Unsupported | Critical | High |
| E-02 | this value approximates the non-piezoelectric contribution, which is only ~11%… | 2 | Unsupported | Major | High |
| E-03 | These results link interface-driven lattice distortion to improved… | 2 | Unsupported | Critical | High |
| E-04 | Its higher power output (Figure 7b, c) is therefore attributed mainly to the… | 2 | Unsupported | Major | High |
| E-05 | a harder polarization resists back-switching and depolarization under repeated… | 2 | Unsupported | Major | High |
| E-06 | inside the devices, the fibers experience a much smaller local field and are… | 1 | Supported | none | High |
| F-01 | Piezoelectric nanogenerators (PENGs) are an attractive platform for… | 1 | Supported | none | Medium |
| F-02 | BaTiO3/PVDF electrospun nanofibers Vertical… | 1 | Contradicted | Minor | High |
| F-03 | High-ε BaTiO3 NPs in sponge PDMS | 1 | Partially Supported | Minor | Medium |
| F-04 | identify all-oxide nanofiber heterostructures as a promising route to lead-free… | 2 | Partially Supported | Major | Medium |
| F-05 | interface-engineered oxide nanofibers with intrinsic anisotropy that… | 2 | Unsupported | Minor | High |
| F-06 | All data supporting the conclusions of this article are disclosed within the… | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. S. Athira et al., ACS Appl. Mater. Interfaces 14, 44239 (2022) | abstract | confirmed |
| C-002 | J. Chen et al., ACS Appl. Mater. Interfaces 8, 736 (2016) | abstract | confirmed |
| C-003 | J. Yan and Y. G. Jeong, ACS Appl. Mater. Interfaces 8, 15700 (2016) | abstract | confirmed |
| C-004 | G. Suo et al., ACS Appl. Mater. Interfaces 8, 34335 (2016) | abstract | confirmed |
| C-005 | C. Shi et al., Phys. Rev. B 98, 085421 (2018) | abstract | confirmed |
| C-006 | M. C. Weber et al., Phys. Rev. B 94, 214103 (2016) | full_text | confirmed |
| C-007 | L. Pintilie and M. Alexe, Appl. Phys. Lett. 87, 112903 (2005) | abstract | confirmed |
| C-008 | K. I. Park et al., Nano Lett. 10, 4939 (2010) | abstract | confirmed |
| C-009 | K. J. Choi et al., Science 306, 1005 (2004) | abstract | confirmed |
| C-010 | J. H. Haeni et al., Nature 430, 758 (2004) | metadata | unverified |
| C-011 | D. H. Kim, B. Dudem, J. S. Yu, ACS Appl. Energy Mater. 2, 3705 (2019), as cited in the paper [30] | none | unverified |
| C-012 | J. Seong et al., Nano Energy 122, 109264 (2024) | metadata | unverified |
| C-013 | S. Z. Hussain et al., Small 21, e2504626 (2025) | metadata | unverified |
| C-014 | G. Arlt, D. Hennings, G. de With, J. Appl. Phys. 58, 1619 (1985) | abstract | confirmed |
| C-016 | J. F. Scott, J. Phys.: Condens. Matter 20, 021001 (2008) | abstract | corrected |
| C-017 | R. E. Cohen, Nature 358, 136 (1992) | metadata | unverified |

## Appendix C: Limits of this review

- No Supplementary Information or raw data; Figure S1 not seen.
- Most outside sources were read at abstract level. Haeni, Cohen, Seong, Hussain and reference [30] are unverified.
- Figure values were read from embedded images; uncertainties are reading uncertainties.
- The 18 nm size bound assumes the quoted FWHM is for Cu Kα line broadening and K = 0.9.
- The effective impedance of the voltage measurement is unknown.
