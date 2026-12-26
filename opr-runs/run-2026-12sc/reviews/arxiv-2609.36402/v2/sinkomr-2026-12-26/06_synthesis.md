# Review of "Enhanced Critical Currents and Irreversibility Fields in YBa2Cu4O8 Films through Ca-Substitution"

| | |
|---|---|
| Paper | arXiv:2609.36402, v2 |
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

The paper reports magnetization, creep, resistivity and microscopy on five flux-grown (Y1-xCax)Ba2Cu4O8 films, x = 0 to 0.10. The measurements show that Tc rises with x, that the 10 % film carries more current than the undoped one (2.4 times at 40 K and 0.03 T, about 10 times at 6 T) and that its irreversibility line sits higher. Several broader statements are weaker than written. There is one film per composition, thickness varies from 15.7 to 45.9 um with the undoped film thickest, and the paper does not discuss this. Creep at 15 K is faster than in the undoped film at 2.5 and 5 % Ca. The dislocation-pinning reading of the B^-0.5 law leans on work in which the defects lie along the field, whereas here the imaged faults lie across it. The depairing current and the correlations built on it rest on a long extrapolation of Hc2. No finding is rated Critical; the most important single limit is that the series cannot separate Ca content from film-to-film differences.

**In plain language.** The researchers added calcium to a superconducting film and found that the version with the most calcium carries more electric current. That comparison is measured. But each recipe was made only once and the films differ a lot in thickness, so how much of the gain is due to calcium is not fully pinned down. Some of the explanations offered for the gain are not yet tested.

## 2. What the paper establishes

- **Tc rises with Ca** (A-02), and with it the hole concentration, in the direction of optimal doping (A-01).
- **The 10 % film's Jc exceeds the undoped film's** by the quoted factors at 40 K (B-01). The Bean-model values reproduce from the loops and Table S1.
- **Jc(B) follows a similar power law in all five films**, exponent 0.43-0.49 (B-04), and the scaled pinning force is alike below its peak (B-08).
- **Planar Y-125-like faults with curved terminations** are imaged in the 7.5 % film (C-01).
- **Creep rate falls with field at 1.8 K** in all five films (D-03), and YGd123 creeps more slowly at 1 T (D-07).
- **Irreversibility and Hc2 lines of the 10 % film sit at higher T/Tc** than those of the undoped film (E-01).
- **Also supported:** the reported trend of the glassy exponent (D-05) and the Honset/HS,min ordering (D-06).

Methods done well: raw and background-subtracted loops, relaxation traces and fixed-field temperature sweeps are shown; film dimensions and their uncertainties are tabulated; an irreversibility criterion with its uncertainty band is stated; project data are deposited in a repository.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One film per composition, with thickness varying by a factor of 2.9 (B-02, F-04)

Table S1 gives thicknesses of 45.9, 15.7, 32.6, 26.2 and 23.6 um for x = 0 to 0.10. Jc can depend on thickness in REBCO films [C-007], although not always strongly [C-015], and neither study covers this range. Between the two films compared, a thickness^-1/2 law would by itself give a factor 1.39; the observed factors at 1.8 K are 1.59 (0.03 T) and 1.86 (1 T). That is an illustration of the size of the unknown, not a correction. Thickness alone does not explain the 40 K trend: at 0.03 T Jc rises at every step in x although thickness does not fall in step (Fig. 3c). The factor of 10 at 40 K and 6 T is much harder to explain this way and fits the higher Tc and irreversibility line. The 2.5 % film, the thinnest, lies above the undoped and 5 % films at 1.8 K. Normal-state resistivity also differs between films (Fig. S1). What stands: the 10 % film performs better than the undoped film. Films of matched thickness, or replicates, would settle how much is Ca.

#### I-2: The pinning mechanism is not identified (B-05, B-06, B-07)

An exponent near 0.5 is read as dislocation pinning and as consistent with the Y-125 faults. The cited results have the pinning defects along the field: a pinning force varying as H^0.5 with the field along the dislocations of a grain boundary, H close to c [C-004], and a vortex parallel to a planar defect [C-005]. Here H is also along c, but the imaged faults lie in the ab plane, across it. Strong pinning by sparse defects also gives a similar power law [C-006]. The paper's own Fig. 3e shows the pinning-force curves shifting with x above the peak, which the text attributes to more planar defects, while the abstract says the dominant mechanism is unaltered. What stands: the exponent does not change much with x, and faults that could pin exist in the film imaged. Angle-dependent Jc and defect counts at x = 0 and 0.10 would test the reading.

#### I-3: Ca does not slow creep at all levels (D-01)

Read from Fig. 4b,d at 15 K, for x = 0, 0.025, 0.05, 0.075, 0.10:

| Field | S(0 %) | S(2.5 %) | S(5 %) | S(7.5 %) | S(10 %) |
|---|---|---|---|---|---|
| 1 T | 0.045 | 0.056 | 0.049 | 0.043 | 0.042 |
| 3 T | 0.035 | 0.043 | 0.042 | 0.034 | 0.032 |

The statement holds for 10 % Ca, and for 7.5 % mainly at higher temperatures, not for Ca substitution in general. With one film each, the differences of a few thousandths at 15 K have no stated uncertainty.

#### I-4: Jd and the correlations rest on extrapolated and borrowed inputs (F-01, F-03; F-02 is Minor)

Hc2(0) of 17.8 to 54.2 T comes from data to at most 9 T that reach down only to about 0.75-0.87 Tc (Fig. S3). Of the factor 1.85 in Jd between x = 0 and 0.10, the coherence length taken from that extrapolation supplies 1.75 and the penetration depth 1.06. The penetration depth is a straight line through two powder values; 157 nm matches a different paper [C-001] from the one cited [C-002]. Gamma is measured at 0.96 Tc2 only, and the 2.5 % point in Fig. 6b appears to lie beyond the temperature range of its 1 T data. The measured doubling of Jc(1 T, 4.2 K) stands, and so does the direction of the Jd rise; its size is not established, and the S-Gi relation in particular depends on these inputs.

## 4. Minor and cosmetic points

- **A-03 (Minor).** The p values in Table I follow only if Tc,max = 87.5 K, the 10 % film's own Tc, so p = 0.160 is set by construction. The text also says more Ca may be needed to reach optimal doping.
- **B-03 (Minor).** The range of Jc factors over the doped films is 1.09-1.64, not 1.08-1.59.
- **C-02, C-03 (Minor).** That Ca favours fault formation, and that the fault segments are efficient isotropic pins, are proposals; only one composition was imaged and no angular data are given.
- **D-02 (Minor).** That 2.5 % creeps fastest and 10 % slowest throughout the range is contradicted by Fig. 4b,d and Fig. S9.
- **G-01 (Cosmetic).** Ref. [26] is an iron-arsenide study [C-011]; [27] and [46] are the same work.
- **G-02 (Cosmetic).** mu = 1/7 is labelled "small bundle"; it should presumably be the single-vortex value.
- **D-04 (Minor).** The text says the predicted Uc proportional to B^3/2 agrees with the exponent nu "we extract", but no nu appears in the paper. From 0.3 to 6 T that law rises 89-fold, while T/S at 1.8 K rises about 2.1-fold in the undoped film. T/S is not U0 alone, so this does not refute the model; U0(B) has to be extracted and shown. The abstract and conclusions do not rely on the explanation.
- **F-02 (Minor).** Jd probably rises with Ca, by a factor that is not established; the conclusions call it an estimate.
- **D-07 (note).** The "about 5 %" excess over YGd123 at 3 T reads closer to 10 % from Fig. 4c.

## 6. References

Sources [41], [30] and [48] support their use. [26] does not. [57] supports only a narrower statement (different geometry); [29] and [94] support in part at abstract level. [31], [45], [46], [52] and [58] could not be judged: either not opened or the accessible text does not settle the point. The penetration depth of 157 nm is found in Khasanov, Karpinski and Keller (J. Phys.: Condens. Matter 17, 2453), not in the preprint of the cited Phys. Rev. B paper. The paper does not cite van der Beek and Konczykowski on strong pinning in cuprate films [C-006].

## 7. Methods

Magnetometry and the Bean analysis are sound and reproduce from the tabulated dimensions; dimension uncertainties are not carried into ratios. The creep protocol is conventional, with no uncertainties and a fitted time offset. The Hc2 extrapolation and the borrowed penetration depth are the weakest inputs. Microscopy identifies faults in one film and cannot show a trend with x. Composition is nominal and no diffraction data on phase purity or epitaxy are shown. The deposited data were not opened.

## 8. What would settle the open questions

No finding is Critical. In order of effect:

1. Jc and S for at least two films per composition, or at matched thickness, for x = 0 and 0.10.
2. Angle-dependent Jc, with defect counts in the undoped and 10 % films.
3. Hc2 to lower T/Tc (or slopes for several criteria), and a measured or bounded lambda, with uncertainties carried into Jd and Gi.
4. A plot of U0(B) with its fitted exponent.
5. Measured Ca content, XRD, and a stated Tc,max.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ca raises the hole concentration toward optimal doping | established |
| A-02: Tc rises with Ca | established |
| B-01: Jc ratios at 40 K | established |
| B-02: Ca substitution causes the Jc increase | established in part |
| B-04: Exponent near one half in all films | established |
| B-05: Pinning mechanism unchanged by Ca | established in part |
| B-07: Field dependence consistent with Y-125 intergrowth pinning | established in part |
| C-01: Y-125 intergrowths with partial dislocation loops | established |
| D-01: Ca slows creep above about 15 K | established in part |
| D-03: S falls with field at low temperature | established |
| E-01: Ca shifts irreversibility and Hc2 lines | established |
| F-03: Jc–Jd and S–Gi correlations | established in part |
| F-04: Ca substitution is an effective route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ca raises the hole concentration toward optimal doping | 1 | Supported |  | Medium |
| A-02 | Tc rises with Ca | 1 | Supported |  | High |
| A-03 | Hole concentrations p from Tc | 2 | Unsupported | Minor | High |
| B-01 | Jc ratios at 40 K | 2 | Supported |  | High |
| B-02 | Ca substitution causes the Jc increase | 2 | Partially Supported | Major | Medium |
| B-03 | Jd and Jc factors agree | 2 | Partially Supported | Minor | High |
| B-04 | Exponent near one half in all films | 2 | Supported |  | Medium |
| B-05 | Pinning mechanism unchanged by Ca | 2 | Partially Supported | Major | Medium |
| B-06 | Exponent implies dislocation pinning | 2 | Unsupported | Major | Medium |
| B-07 | Field dependence consistent with Y-125 intergrowth pinning | 2 | Partially Supported | Major | Medium |
| B-08 | Pinning force curves versus Dew-Hughes models | 1 | Supported |  | Medium |
| C-01 | Y-125 intergrowths with partial dislocation loops | 2 | Supported |  | Medium |
| C-02 | Ca favours fault formation | 2 | Unsupported | Minor | High |
| C-03 | Fault segments are efficient isotropic pins | 2 | Unsupported | Minor | Medium |
| D-01 | Ca slows creep above about 15 K | 2 | Partially Supported | Major | High |
| D-02 | 2.5 % creeps fastest, 10 % slowest everywhere | 1 | Contradicted | Minor | High |
| D-03 | S falls with field at low temperature | 2 | Supported |  | High |
| D-04 | Lattice stiffening explains the field trend | 2 | Unsupported | Minor | Medium |
| D-05 | Glassy exponent and bundle size | 2 | Supported |  | Medium |
| D-06 | Honset/HS,min ratios | 2 | Supported |  | Medium |
| D-07 | Creep in YCa124 faster than YGd123 at 1 T | 1 | Supported |  | High |
| E-01 | Ca shifts irreversibility and Hc2 lines | 2 | Supported |  | Medium |
| F-01 | Upper critical field at zero temperature | 2 | Unsupported | Major | Medium |
| F-02 | Depairing current density rises with Ca | 2 | Partially Supported | Minor | Medium |
| F-03 | Jc–Jd and S–Gi correlations | 2 | Partially Supported | Major | Medium |
| F-04 | Ca substitution is an effective route | 2 | Partially Supported | Major | Medium |
| G-01 | Ca-Y124 powder studies citation | 1 | Partially Supported | Cosmetic | High |
| G-02 | Predicted glassy exponents | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Khasanov, J. Karpinski, H. Keller, Pressure effect on the in-plane magnetic penetration depth in YBa2Cu4O8, J. Phys.: Condens. Matter 17, 2453 (2005) | full_text | confirmed |
| C-002 | R. Khasanov, T. Schneider, H. Keller, Pressure effects on the superconducting properties of YBa2Cu4O8, Phys. Rev. B 72, 014524 (2005) | full_text | confirmed |
| C-003 | A. Shengelaya et al., Muon-spin-rotation measurements of the penetration depth in the YBa2Cu4O8 family of superconductors, Phys. Rev. B 58, 3457 (1998) | abstract | confirmed |
| C-004 | A. Díaz, L. Mechin, P. Berghuis, J. E. Evetts, Evidence for vortex pinning by dislocations in YBa2Cu3O7−δ low-angle grain boundaries, Phys. Rev. Lett. 80, 3855 (1998) | abstract | confirmed |
| C-005 | A. Gurevich, L. D. Cooley, Anisotropic flux pinning in a network of planar defects, Phys. Rev. B 50, 13563 (1994) | abstract | confirmed |
| C-006 | C. J. van der Beek et al., Strong pinning in high-temperature superconducting films, Phys. Rev. B 66, 024523 (2002) | full_text | confirmed |
| C-007 | O. Polat et al., Thickness dependence of magnetic relaxation and E-J characteristics in superconducting (Gd-Y)-Ba-Cu-O films with strong vortex pinning, Phys. Rev. B 84, 024519 (2011) | abstract | confirmed |
| C-008 | S. Eley, M. Miura, B. Maiorov, L. Civale, Universal lower limit on vortex creep in superconductors, Nat. Mater. 16, 409 (2017) | full_text | confirmed |
| C-009 | M. Miura et al., Thermodynamic approach for enhancing superconducting critical current performance, NPG Asia Mater. 14, 85 (2022) | full_text | confirmed |
| C-010 | H. Zhang et al., Synthesis of high-oxidation Y-Ba-Cu-O phases in superoxygenated thin films, Phys. Rev. Mater. 2, 033803 (2018) | full_text | confirmed |
| C-011 | H. Yang, H. Luo, Z. Wang, H.-H. Wen, Fishtail effect and the vortex phase diagram of single crystal Ba0.6K0.4Fe2As2, Appl. Phys. Lett. 93, 142506 (2008) | full_text | confirmed |
| C-012 | M. Mali, J. Roos, D. Brinkmann, NMR and NQR study of Ca-substituted superconducting YBa2Cu4O8, Phys. Rev. B 53, 3550 (1996) | abstract | confirmed |
| C-013 | S. Funaki, F. Nakayama, Y. Yamada, Fabrication of Ca-doped REBa2Cu4O8 films by the molten hydroxide method, Physics Procedia 27, 284 (2012) | abstract | confirmed |
| C-014 | M. R. Presland et al., General trends in oxygen stoichiometry effects on Tc in Bi and Tl superconductors, Physica C 176, 95 (1991) | metadata | unverified |
| C-015 | S. I. Kim et al., Mechanisms of weak thickness dependence of the critical current density in strong-pinning ex situ metal-organic-deposition-route YBa2Cu3O7−x coated conductors, arXiv:cond-mat/0605613 (2006) | full_text | confirmed |

## Appendix C: Limits of this review

- The deposited data (Mendeley) were not opened; the host was blocked. All values were read from the PDF figures.
- Presland et al. was confirmed only as a record. Shengelaya, Díaz, Gurevich-Cooley, Polat, Mali and Funaki were read as abstracts only.
- Both Khasanov papers, van der Beek, Eley, Miura 2022, Zhang, Yang and Kim were read as arXiv preprints, not published versions.
- References [22], [24], [34], [43], [49], [56], [60], [79] and [84] were not read; the records of [24], [49], [56] and [84] were not checked.
- Values read from figures carry reading errors of about the marker size.
- Microscopy images were judged at the resolution of the PDF.
- No outside source was checked for the validity of the WHH model in these films.
