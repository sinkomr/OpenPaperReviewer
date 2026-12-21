# Review of "Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms"

| | |
|---|---|
| Paper | arXiv:2609.08734, v1 (8 Sep 2026); English translation of Acta Phys. Sin. 75, 070709 (2026), doi:10.7498/aps.75.20251794 |
| Notices on the paper | none found on the arXiv listing or in the Crossref record of the published version; the journal's own page could not be opened |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Seven of the eight outside sources were opened in this run (three in full text, four as abstracts) and reopened in the verification phase; six are confirmed, and for one (C-002) a statement this review had attached to its abstract was corrected. One, the paper's reference [56] (C-006), could not be opened and is unverified; claim D-05 is Cannot Evaluate for that reason, and no other verdict rests on it.

## 1. Summary

The paper reports the Seebeck coefficient, electrical conductivity (ZEM-3) and thermal conductivity (TDTR) of four sputtered Sn-S films, 82 to 813 nm thick, from 300 to 600 K, computes ZT, and concludes that making SnS "low-dimensional" raises its thermoelectric performance above bulk through quantum confinement, energy filtering and extra phonon scattering. The measurements themselves are presented consistently: quoted numbers match the figures, and the power factor and ZT can be recomputed from the plotted S, σ and κ. The conclusions drawn from them do not hold as written. The single most important reason is that the paper's only controlled variable, film thickness, points the other way: as the films get thinner, the Seebeck coefficient, the power factor and (from 500 K) ZT all go down, and the best films are the two thickest, which the paper itself describes as bulk-like. The comparison that is meant to show films beating bulk is with a literature curve the paper calls "undoped bulk SnS" but whose source describes hole-doped crystals; and the film ZT divides an in-plane power factor by a through-plane thermal conductivity in an anisotropic compound, with no error bars. None of the three proposed mechanisms is tested by a measurement.

**In plain language.** The authors made four thin films of tin sulfide and measured how well they turn heat into electricity. They say thinner is better and explain it with three nanoscale effects. Their own graphs show the thinnest film doing worst and the thickest two doing best, and the "bulk" material they compare against is a specially doped crystal, not ordinary bulk material. The measurements may be useful, but the explanation and the headline comparison are not established.

## 2. What the paper establishes

- Four sputtered films containing Sn and S, with thicknesses of about 82, 199, 616 and 813 nm, were made and imaged in cross-section (A-05, A-06; A-04 in part). The SEM images carry scale bars and show the Al transducer layer.
- All films are p-type, with Seebeck coefficients of 266 to 406 μV/K that rise with temperature and with thickness; the maximum is 406 μV/K for the 616 nm film at 600 K (B-01, B-05, B-07, B-11).
- The electrical conductivity of every film falls with temperature and lies below the literature comparison curve; the quoted conductivity and power-factor values match the figures and the power factors are reproduced from S and σ (C-01, C-03, C-05, C-06). The fall of σ as roughly T^-1.1 to T^-1.5 is consistent with phonon-limited mobility (C-04, in part).
- The fitted thermal conductivity of every film falls roughly as 1/T, as expected for phonon-phonon scattering (D-04), and the electronic share of it is small and nearly the same for all films (D-01). The 82 and 199 nm films have fitted κ below the comparison curve beyond the error bars (D-02, in part).
- The plotted ZT is the correct arithmetic result of the plotted S, σ and κ (E-01, in part) and rises strongly with temperature for every film (E-02, in part).
- Methods done well: raw TDTR traces are shown with their fits (Fig. 6), κ carries error bars (Fig. 7), a literature reference curve is drawn on every transport figure, and the same four samples and values are used consistently throughout.

## 3. Main problems

### 3.1 Critical

#### I-1: Reduced thickness is not shown to improve performance, and within the series it makes it worse (F-01, D-07, C-08)

The headline conclusion is that "low-dimensionalization effectively boosts the thermoelectric performance of SnS" (F-01). The thickness series is the only place where the paper varies dimension with everything else nominally fixed, and there the trend is the reverse. From 813 nm to 82 nm the Seebeck coefficient falls (314 to 266 μV/K at 300 K, Fig. 3), the power factor falls at every temperature (34.5 to 23.3 μW cm⁻¹ K⁻² at 300 K; 21.0 to 13.8 at 600 K, Fig. 5), and from 500 K the ZT of both thinner films (0.62 to 0.83) is below that of both thicker ones (0.90 to 1.02, Fig. 8). The paper states that thinning lowers κ while "electrical performance is not compromised to the same extent" (D-07); Figs. 5 and 7 show the opposite for the thinnest film: from 813 to 82 nm the power factor drops 32 to 46 % and κ 17 to 29 % across the seven temperatures, and the 82 nm film's ZT is below the 813 nm film's at every one. (The 199 nm film keeps pace with the thick films below 500 K and falls behind from 500 K. Measured against the literature curve instead of within the series, the 82 nm film's κ is reduced slightly more than its power factor; that comparison is the subject of I-3.) The statement that the Seebeck gain "achieved through low-dimensionalization" outweighs the conductivity loss (C-08) has the same problem: the thinnest film has the lowest Seebeck coefficient and the lowest power factor. The paper itself describes the two best films as having transport that "more closely resemble[s]" bulk (p. 8). The remaining evidence, the comparison with a literature bulk curve, does not isolate dimensionality (I-3). What would resolve it: bulk SnS made from the sputtering target and measured with the same instruments and directions, compared with the films at matched carrier concentration.

#### I-2: None of the three proposed mechanisms is tested (F-02, B-03, B-04, B-08)

The enhancement is "primarily attributed to the quantum confinement effect, energy filtering effect, and intensified phonon scattering" (F-02). The paper contains no measurement aimed at any of them: no Hall carrier concentration or mobility, no barrier height, no band-structure or optical data, no grain sizes, no separated interface conductance.

- Quantum confinement (B-04). The paper's own reference [18], read in full [C-003], states that the power factor is enhanced "when L is smaller than Λ", the thermal de Broglie wavelength (4.5 to 32 nm in its examples), and that for larger L the bulk may be better. For the 82 nm film the lowest subband energy is under 0.3 meV (spacing to the next subband under 0.9 meV) against a thermal energy of 26 meV. The films are 9 to 190 times too thick, and the Seebeck coefficient rises with thickness, opposite to a confinement effect.
- Energy filtering (B-03, B-08). The higher Seebeck coefficient relative to the reference is what a lower carrier concentration than a hole-doped crystal would give [C-001]. The conductivity of every film falls with temperature like phonon-limited transport, not the thermally activated transport of grain-boundary barriers. The paper attributes the rise of S with temperature to grain boundaries (B-08, restated in Conclusion 2), but the crystal reference curve in the same figure rises more steeply (+52 % against +14 to +28 %).
- Phonon scattering. See I-5. In addition, the two films that carry the headline ZT have κ within error bars of the comparison curve, so their advantage in Fig. 8 comes from the power factor, not from reduced κ.

What would resolve it: Hall data with a Pisarenko comparison against bulk SnS; a stated size estimate against the de Broglie wavelength; thermal resistance against thickness with fitted interface conductances.

### 3.2 Major

#### I-3: The "bulk" reference is a hole-doped crystal, and only two of four films clearly exceed it (E-03, B-02, C-07)

Every comparison curve is taken from reference [32] and described as "undoped bulk SnS" or "traditional bulk materials". The abstract of [32] describes "hole-doped tin sulfide (SnS) crystals" [C-001], and the curve's power factor at 300 K, (211 μV/K)² × 6.9×10⁴ S/m = 30.7 μW cm⁻¹ K⁻², matches the "~30" that abstract gives for them. The reference is therefore an optimized doped single crystal. Against it: the 616 and 813 nm films have plotted ZT 12 to 27 % higher below 500 K and 27 to 54 % higher from 500 K; the 82 nm film is within 2 to 7 % at five of seven temperatures, inside the κ error bar alone, and its power factor is below the curve at every temperature; the 199 nm power factor is below the curve at three of seven temperatures although the text says it is "generally higher" (C-07). "All four … markedly superior" (E-03) is not what Fig. 8 shows. The higher Seebeck coefficient of the films (B-02) is as expected for a lower carrier concentration than the doped reference. The film values are also exceptional in their own right: power factors of 30 to 35 μW cm⁻¹ K⁻² at 300 K in undoped sputtered films equal or exceed the hole-doped crystals of [C-001], and ZT of 0.8 to 1.0 at 550 to 600 K is above the "high ZT of 0.6" that the abstract of [8] gives for doped SnS, an abstract whose other values are quoted at 873 K [C-002]. The paper does not remark on this or test the ordinary explanations (substrate conduction, geometry factors, composition). Only the abstract of [32] was accessible, so the crystal direction of the digitized curves is not known. What would resolve it: a bulk reference of the same doping state measured the same way, S and σ with uncertainties on repeat samples, a bare-substrate run and Hall data.

#### I-4: ZT combines in-plane electrical data with through-plane thermal data, and has no uncertainty (E-01, E-02, E-04)

The ZEM-3 measures S and σ along the film; TDTR with the Al transducer on top of the film (Fig. 1) measures heat flow through it, the signal being "most sensitive to the thermal properties in the through-plane direction" [C-005]. The paper states neither direction. SnS is anisotropic: "The cross-plane lattice thermal conductivity κL is 40-60% lower than the in-plane values" [C-004]. The plotted ZT is therefore a figure of merit only if the films are isotropic, which is not shown (no diffraction data; the thick films are columnar). Depending on texture it could over- or under-state the in-plane ZT by up to about a factor of two (E-01). Separately, Fig. 8 has no error bars. With 7 to 10 % on κ, and 5 % assumed on S (which enters squared) and on σ, 13 to 15 % on ZT is a reasonable minimum: smaller than the thick-thin difference at 500 and 550 K, comparable to it at 600 K and larger than the differences below 450 K (E-02). The quoted "ZT value of 1.01 at 550 K" (E-04) is reproduced from Figs. 5 and 7 but is one point on one sample, 1.0 ± 0.13 or more, sitting on a one-point rise of the power factor; the 813 nm film reads 0.91 at the same temperature. What would resolve it: in-plane κ on the same films or evidence of random orientation, error bars on ZT, and a second sample per thickness.

#### I-5: The thickness dependence of κ is not separated from interface resistance, and its mean-free-path premise is unverified (D-03, D-05, D-06)

The paper attributes the lower κ of thinner films to a phonon size effect (D-03, D-06), using mean free paths of "10—300 nm" with "peaks … between 50 and 150 nm" from reference [56] (D-05). Two things stand in the way. First, the TDTR model inputs and the Al/SnS and SnS/substrate interface conductances are not reported. A thickness-independent film conductivity plus one constant series resistance reproduces every reported value within 0.1 W m⁻¹ K⁻¹ at six of the seven temperatures (within 0.22 at 350 K): at 300 K, κ₀ = 3.0 W m⁻¹ K⁻¹ and R = 1.3×10⁻⁸ m² K W⁻¹ return 2.04, 2.52, 2.84, 2.88 against the reported 2.1, 2.5, 2.8, 2.9 (`05_methods.md`, Topic 3). That resistance corresponds to an ordinary interface conductance of about 80 MW m⁻² K⁻¹. This does not show the fits omitted an interface; it shows the data cannot tell the two readings apart until the paper says how interfaces were treated. Second, [56] could not be opened [C-006], so D-05 cannot be evaluated; the one first-principles study of bulk SnS that was read reports that "heat is mainly carried by phonons with MFPs ranging from 1 to 30 nm", with a median near 5 nm [C-004], about ten times shorter than the paper's range. On those numbers an 82 nm boundary spacing would lower κ by a few percent, not the 23 to 36 % observed. Film microstructure also changes with thickness (granular thin films, columnar thick ones in Fig. 1). What would resolve it: fitted interface conductances per film, a plot of d/κ against thickness, and the bulk-SnS accumulation curve of [56] quoted with its figure.

#### I-6: The films are not shown to be single-phase SnS (A-04)

The title and every conclusion refer to SnS films. The evidence is an EDS map of one film showing that Sn and S are present (Fig. 2). There is no diffraction or Raman data, no Sn:S ratio, no substrate and no deposition conditions. Given the exceptional electrical values (I-3) and the anisotropy issue (I-4), phase, stoichiometry and texture are not details. What would resolve it: XRD or Raman and quantified composition for all four films, with the deposition conditions and substrate.

## 4. Minor and cosmetic points

- B-09 (Contradicted, Minor): the text says the 82 nm film's rise of S "slows down" and the 199 nm film declines "after 550 K". In Fig. 3 the 82 nm film's last step is its largest (+13 μV/K), and the 199 nm film dips at 550 K and then rises to its maximum at 600 K.
- B-10 (Unsupported, Minor): the bipolar and weakened-filtering explanation is for a decline that is not in the data; for the 1.2 eV gap given in the abstract of [8] [C-002], intrinsic carriers at 600 K are about four orders of magnitude fewer than the holes.
- B-06 (Unsupported, Minor): the carrier-concentration explanation of the thickness trend of S is plausible but no carrier concentration was measured; Eq. (4) is the degenerate-limit formula and is applied to films with S above 260 μV/K.
- C-02 (Unsupported, Minor): "mobility … far lower than that of the bulk" is not measured; the films' S and σ together suggest lower carrier concentration instead.
- C-04 (Partially Supported, Minor): phonon-limited mobility fits σ(T), but mobility was not measured, and this picture sits uneasily with grain-boundary barriers invoked elsewhere.
- C-09 (Partially Supported, Minor): the power-factor "recovery" is one point in two of the four films (+6 % and +11 %) with no uncertainties.
- D-02 (Partially Supported, Minor): "significantly lower than the bulk value" holds for the 82 and 199 nm films only; the paper's later text agrees.
- E-05 (Partially Supported, Minor): ZT rises mainly through the explicit factor T; κ falling faster than PF adds only 8 to 26 %.
- A-08 (Partially Supported, Minor): good fits do not by themselves confirm the extracted κ; in Fig. 6 some traces nearly coincide while fitted κ differs by 43 %.
- A-02 (Unsupported, Minor): the statement that bulk SnS is limited by point defects and band structure has no reference or data.
- A-03 (Partially Supported, Minor): the cited theory supports low-dimensional enhancement only below the de Broglie wavelength.
- F-03 (Unsupported, Minor): the significance statement is too general to test, and the paper contains no theory of its own.
- A-01 (Partially Supported, Cosmetic): SnS is called "narrow-bandgap"; the paper's reference [8] calls its 1.2 eV gap "relatively wide".
- Labelling and citation form: the thickest film is called "800 nm" twice; the first-page footnote prints the DOI with three extra digits; reference [45] is cited with article number 47 (record: 78) and concerns "cold metals" [C-008]; references [6] and [7] carry the wrong year; reference [1] was not found in Crossref.

## 5. Concerns raised at intake

None: this is a standard review, and no concerns were given.

## 6. References

- [32] He et al. (C-001, abstract): supports in part. It supplies bulk SnS crystal data, but for hole-doped crystals, not "undoped bulk SnS" (`04_references/ref_32.md`).
- [18] Hung et al. (C-003, full text): supports in part. Enhancement by confinement only for sizes below the thermal de Broglie wavelength; for larger sizes the bulk may be better (`ref_18.md`).
- [56] Li and Yang (C-006): could not access. Record confirmed only (`ref_56.md`).
- [8] Tan et al. (C-002, abstract): supports its use for A-01; also gives the 1.2 eV gap, described as relatively wide (`ref_08.md`).
- [9] Zhu et al. (C-007, abstract): a study of SnTe nano-films; the abstract does not mention energy filtering, for which the paper cites it. Not read in full.
- Brought in by this review: Guo et al. (C-004, full text) for SnS anisotropy and phonon mean free paths; Jiang, Qian and Yang (C-005, full text) for TDTR practice (`ref_guo2015.md`, `ref_jiang2018.md`).
- Several references are attached to statements about SnS but, by their record titles, concern other systems ([31] YbB6; [41] WS2; [44] CaMg2Bi2; [54] one- and two-dimensional lattices; [55] 2D Si and Ge; [57] GaP nanowires; [59] graphene nanotubes). None is the sole support of a headline claim; they were not opened.

## 7. Methods

1. Film preparation and characterization: gap. Clear SEM cross-sections; no phase, stoichiometry, texture, substrate or deposition data.
2. ZEM-3 measurements: gap, with sound points. PF is reproducible from S and σ, and σ is independent of thickness as film conduction should be; no uncertainties, repeats, substrate blank or Hall data for values that are exceptional.
3. TDTR: gap. Raw traces and error bars are shown; model inputs and interface conductances are not, and a constant-κ-plus-interface model fits the thickness series.
4. ZT: gap. Correct arithmetic on quantities measured along different directions, without propagated uncertainty.
5. Bulk comparison: gap. The reference is a hole-doped crystal from the literature.
6. Replication and uncertainty: gap. One sample per thickness; single-point features interpreted.
7. Consistency: sound for the numbers; three statements in the text do not match the figures.
8. Availability: gap. No data or analysis inputs.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Critical findings.

1. A bulk SnS reference of the same doping state (ideally from the sputtering target), measured with the same instruments and along the same directions as the films.
2. Hall carrier concentration and mobility for each film, with a Pisarenko comparison against that reference.
3. A stated estimate of the carrier de Broglie wavelength and of grain size against film thickness, in place of the appeal to quantum confinement.
4. In-plane thermal conductivity of the films, or diffraction evidence of random orientation, so that ZT uses one direction.
5. TDTR model inputs, fitted interface conductances and a plot of d/κ against thickness.
6. XRD or Raman and quantified composition for all four films; substrate and deposition conditions; a bare-substrate electrical run.
7. Error bars on S, σ, PF and ZT, from at least two samples per thickness with heating and cooling runs.
8. The source sample and crystal direction of the curves taken from [32], and the bulk-SnS mean-free-path result of [56] with its figure number.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: SnS films of four thicknesses were prepared by magnetron sputtering | established in part |
| E-02: ZT depends strongly on film thickness and temperature | established in part |
| E-03: all four films are markedly superior to bulk SnS | established in part |
| F-01: low-dimensionalization boosts the thermoelectric performance of SnS | not established |
| F-02: the enhancement is due to quantum confinement, energy filtering and intensified phonon scattering | not established |

Verdict counts over 43 claims: 13 Supported, 14 Partially Supported, 13 Unsupported, 2 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SnS as a narrow-gap thermoelectric candidate | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | Bulk SnS limited by point defects and band structure | 1 | Unsupported | Minor | Medium |
| A-03 | Low-dimensional engineering as a pivotal strategy | 1 | Partially Supported | Minor | Medium |
| A-04 | SnS films of four thicknesses were prepared by sputtering | 1 | Partially Supported | Major | Medium |
| A-05 | Film thicknesses | 1 | Supported | none | High |
| A-06 | EDS shows Sn and S | 1 | Supported | none | High |
| A-07 | Measurement methods | 1 | Supported | none | High |
| A-08 | TDTR fits confirm the model and the extracted values | 2 | Partially Supported | Minor | Medium |
| B-01 | Positive Seebeck coefficient, p-type | 1 | Supported | none | High |
| B-02 | Films have higher Seebeck coefficient than undoped bulk SnS | 2 | Partially Supported | Major | Medium |
| B-03 | Enhancement attributed to energy filtering | 2 | Unsupported | Major | Medium |
| B-04 | Quantum confinement enhances the Seebeck coefficient | 3 | Unsupported | Major | Medium |
| B-05 | Seebeck coefficient increases with thickness | 1 | Supported | none | High |
| B-06 | Thickness trend explained by carrier concentration | 2 | Unsupported | Minor | Medium |
| B-07 | Seebeck coefficient rises with temperature | 1 | Supported | none | High |
| B-08 | The rise with temperature is caused by grain-boundary energy filtering | 2 | Unsupported | Major | Medium |
| B-09 | High-temperature slowing and decline of the Seebeck coefficient | 1 | Contradicted | Minor | High |
| B-10 | Weakened filtering and bipolar conduction cause the decline | 2 | Unsupported | Minor | Medium |
| B-11 | Maximum Seebeck coefficient | 1 | Supported | none | High |
| C-01 | Film conductivity below the bulk curve | 1 | Supported | none | High |
| C-02 | Lower conductivity caused by far lower mobility | 2 | Unsupported | Minor | Medium |
| C-03 | Conductivity falls with temperature | 1 | Supported | none | High |
| C-04 | The fall is caused by phonon scattering of carriers | 2 | Partially Supported | Minor | Medium |
| C-05 | Conductivity values for the 616 and 199 nm films | 1 | Supported | none | High |
| C-06 | Power-factor values | 1 | Supported | none | High |
| C-07 | Power factor of three films above bulk | 3 | Partially Supported | Major | Medium |
| C-08 | Seebeck gain from low-dimensionalization outweighs conductivity loss | 2 | Unsupported | Major | Medium |
| C-09 | Non-monotonic power factor from competition of S and σ | 1 | Partially Supported | Minor | Medium |
| D-01 | Electronic thermal conductivity is small | 1 | Supported | none | Medium |
| D-02 | Film κ below bulk and decreasing with thickness | 2 | Partially Supported | Minor | High |
| D-03 | The thickness dependence is a phonon size effect | 2 | Unsupported | Major | Medium |
| D-04 | κ falls with temperature because of phonon-phonon scattering | 1 | Supported | none | Medium |
| D-05 | Phonon mean free paths in SnS | 2 | Cannot Evaluate | Major | Low |
| D-06 | The 82 nm film truncates the dominant phonons | 2 | Unsupported | Major | Medium |
| D-07 | Power factor compromised less than thermal conductivity by thinning | 2 | Contradicted | Major | Medium |
| E-01 | ZT calculated from the measured transport data | 2 | Partially Supported | Major | Medium |
| E-02 | ZT depends strongly on thickness and temperature | 2 | Partially Supported | Major | Medium |
| E-03 | All four films markedly superior to bulk SnS | 3 | Partially Supported | Major | Medium |
| E-04 | ZT of 1.01 at 550 K, 1.5 times bulk | 3 | Partially Supported | Major | Medium |
| E-05 | ZT rises because κ falls faster than PF | 1 | Partially Supported | Minor | High |
| F-01 | Low-dimensionalization boosts the thermoelectric performance of SnS | 2 | Unsupported | Critical | Medium |
| F-02 | Enhancement attributed to quantum confinement, energy filtering and phonon scattering | 3 | Unsupported | Critical | Medium |
| F-03 | Significance of the work | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. He et al., High thermoelectric performance in low-cost SnS0.91Se0.09 crystals, Science 365, 1418 (2019), doi:10.1126/science.aax5123 (paper ref. [32]) | abstract | confirmed |
| C-002 | Q. Tan et al., Thermoelectrics with earth abundant elements: low thermal conductivity and high thermopower in doped SnS, J. Mater. Chem. A 2, 17302 (2014), doi:10.1039/C4TA04462B (paper ref. [8]) | abstract | corrected |
| C-003 | N. T. Hung et al., Quantum Effects in the Thermoelectric Power Factor of Low-Dimensional Semiconductors, Phys. Rev. Lett. 117, 036602 (2016), arXiv:1604.04353 (paper ref. [18]) | full_text | confirmed |
| C-004 | R. Guo, X. Wang, Y. Kuang and B. Huang, First-principles study of anisotropic thermoelectric transport properties of IV-VI semiconductor compounds SnSe and SnS, Phys. Rev. B 92, 115202 (2015), arXiv:1505.02601 | full_text | confirmed |
| C-005 | P. Jiang, X. Qian and R. Yang, Tutorial: Time-domain thermoreflectance (TDTR) for thermal property characterization of bulk and thin film materials, J. Appl. Phys. 124, 161103 (2018), arXiv:1807.01258 | full_text | confirmed |
| C-006 | W. T. Li and C. X. Yang, Suppressed thermal conductivity of bilayer SnS: A comparative study among the monolayer, bilayer and bulk SnS, Physica E 145, 115521 (2023), doi:10.1016/j.physe.2022.115521 (paper ref. [56]) | metadata | unverified |
| C-007 | J. Zhu et al., Thermoelectric performance of SnTe nano-films depending on thickness, doping concentration and temperature, Mater. Res. Lett. 12, 140 (2024), doi:10.1080/21663831.2024.2307372 (paper ref. [9]) | abstract | confirmed |
| C-008 | L. Zhang and F. Liu, High-throughput approach to explore cold metals for electronic and thermoelectric devices, npj Comput. Mater. 10, 78 (2024), doi:10.1038/s41524-024-01267-w (paper ref. [45]) | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher sites were blocked by the network policy of the session this review ran in. Reference [32] (the source of every bulk comparison curve) and reference [8] were read as abstracts only; the sample, doping level and crystal direction behind the digitized "He et al." curves could not be checked against the source's figures.
- Reference [56], the source of the paper's phonon mean-free-path numbers, could not be opened at all (record only). Claim D-05 is Cannot Evaluate for that reason.
- The journal landing page of the published (Chinese) version could not be opened, so any notice or supplementary file posted only there was not seen. The arXiv listing has no ancillary files and the paper refers to no supplementary material.
- The review is of the English translation on arXiv; the Chinese original was not compared.
- References [9] and [45] were read as abstracts; the other references of the paper were checked as bibliographic records only (55 of 58 with a DOI match; [1] not found).
- No benchmark source was opened for checklist items P-28 (phase identification), P-29 (Hall data) and P-30 (substrate conduction); they are the reviewer's judgement of standard practice.
- Figure values were read from 200 ppi bitmaps embedded in the PDF, with the reading uncertainties stated in `00_extraction.md`. No underlying data are available.
- The estimates in B-04, B-10, C-02, D-01, D-03 and D-06 are the reviewer's own order-of-magnitude calculations with the assumptions stated in each block (effective masses, single parabolic band, Lorenz number, simple series models). They are not measurements.
- No person has checked this review.
