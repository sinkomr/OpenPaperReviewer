# Review of "Interplay of Oxygen Incorporation and Crystalline Coherence in Governing the Magnetic, Electronic and Thermoelectric Properties of Epitaxial LaCoO3 Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.03451, v1 (submitted 2 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows ~30 nm LaCoO3 films on SrTiO3 by MBE under four oxidation conditions. It reports that plasma-assisted oxidation contracts the out-of-plane lattice, raises Ms to ≈1.1 μB/u.c. and lowers room-temperature resistivity by more than an order of magnitude. A 400 W film with the same lattice parameter but a broader rocking curve has weaker magnetism and higher resistivity, and from this the paper argues that crystalline coherence is a second, complementary control parameter. The measurements hold up: the lattice parameters, rocking-curve widths, magnetisation values and resistivity ratios recompute and agree across figures. The interpretations go further than the data. Oxygen content was never measured. Each causal statement rests on one pair of single films. The paper's own SI orders lattice-oxygen content LCO_200 > LCO_400 > LCO_0, the same order as the properties, and reads magnetism and transport as revealing oxygen trends. That leaves oxygen as an open explanation for the very difference attributed to coherence. The "thermoelectric" quantities are computed from resistivity with an assumed mobility and are not measured.

**In plain language.** The authors made three good-quality cobalt-oxide films with different amounts of oxygen supplied during growth, and measured their structure, magnetism and electrical resistance. Supplying more reactive oxygen made the crystal slightly more compact, more magnetic and much more conductive, and these measurements are sound. They then argue that a slightly less well-aligned crystal explains why one film is less magnetic and less conductive than another. With only one film per condition and no direct oxygen measurement, a small oxygen difference could explain it just as well. The thermoelectric numbers are calculated from the resistance, not measured.

## 2. What the paper establishes

- **Clean structural series.** Three epitaxial, coherently strained (001) perovskite films are separated from a non-perovskite low-pressure film (A-03, B-04). The cOOP values (3.786, 3.766, 3.768 Å) and unit-cell volumes recompute from the raw scans (B-01, B-07). LCO_200 and LCO_400 are indistinguishable in c (B-02), while LCO_400's rocking curve is broader (B-03). The average lattice and the mosaic spread thus vary independently across the set (F-10), which is the design feature the paper builds on.
- **Surface quality.** RHEED, AFM and XRR agree on increasingly smooth surfaces with plasma (A-04).
- **Chemical state.** Co is predominantly Co3+ by XPS, with no Co2+ shake-up (B-08). Near-surface La/Co is comparable across the films (part of A-01).
- **Magnetism.** All three perovskite films are ferromagnetic with an onset near 85 K (C-01). Ms is ≈1.1, 0.8 and 0.65 μB/u.c. for LCO_200, LCO_400 and LCO_0, and coercive fields follow the reverse order for LCO_200 < LCO_400 < LCO_0 (C-03, C-04). The two unit systems (μB/u.c. and emu/cm3) agree. The hedged exclusion of a dominant surface ferromagnetism is reasonable (C-08).
- **Transport.** ρ(300 K) falls by more than an order of magnitude from LCO_0 to LCO_200 (D-01). LCO_400 is ~7.6 times above LCO_200 (D-02). All films are thermally activated (D-05). The setup's range and the PPMS limitations are argued correctly (D-03). The LCO_0 trend is consistent with hole compensation by vacancies (D-07, B-05 as worded).
- **Transparency of derived numbers.** SI section V and Table S2 are detailed enough that every hSPH, S and PF value recomputes exactly (E-01, E-02).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright: each has a narrower form that the data support.

### 3.2 Major

**(a) The coherence attribution is not separated from an oxygen difference or other plasma effects (F-02, F-03, F-04, F-06, F-07, F-09).** The central new claim rests on LCO_200 vs LCO_400: equal c within ± 0.002 Å, FWHM 0.07° vs 0.10°, Ms 1.1 vs 0.8 μB/u.c., ρ 4.2 × 10^3 vs 3.2 × 10^4 Ω·cm. The paper states that c "does not allow a clear distinction of their oxygen contents based on XRD alone" (p. 5). The SI's O 1s analysis gives the ordering LCO_200 > LCO_400 > LCO_0 (SI p. 16), and both the SI and the main text say that oxygen variations are "more sensitively captured" or "more correctly revealed" by magnetism and transport (p. 7; SI p. 16). Taken at its word, the paper therefore offers oxygen as the explanation for the LCO_200/LCO_400 difference that the abstract attributes to coherence. Other unexcluded explanations are plasma-induced point defects at 400 W, sample-to-sample variation (one film per condition), and contact differences in a two-electrode measurement. Mosaicity was not varied on its own; it appeared together with a change in plasma power. "Domain-wall pinning and carrier scattering" are untested. LCO_0 has the highest coercivity at the lowest mosaicity, and pinning does not explain a lower saturation moment (F-03). The Conclusions' "demonstrate" and "resolves the apparent discrepancy" (F-07) overstate this. *What would resolve it:* oxidising anneals of LCO_200 and LCO_400 that equalise oxygen without changing the rocking-curve width, replicate films, and a series that varies mosaicity at fixed oxidation.

**(b) "Increased oxygen incorporation" is inferred, not measured (B-06, C-06, F-01, A-01).** The abstract states as fact that oxygen incorporation contracts c and strengthens ferromagnetism. The evidence is the plasma-on contraction plus a surface-sensitive O 1s trend that the authors themselves decline to quantify. The ferromagnetism statement holds only for LCO_0 vs LCO_200, since LCO_400 had atomic oxygen and a lower Ms. LCO_0 also differs from LCO_200 in RHEED and XRD intensity, so the pair is not clean. The constant-cation claim rests on surface XPS. The author contributions mention ICP-MS and the acknowledgements mention RBS and SEM-EDX, but no results are given (A-01). *What would resolve it:* the RBS/ICP-MS cation ratios, and a reversible oxidising/reducing anneal on one film showing c, Ms and ρ moving together.

**(c) The thermoelectric content is computed, not measured (E-05, E-03, E-04).** S is obtained from ρ through hSPH = 1/(ρeμ) with a fixed literature mobility (from bulk ceramics; ref. 32) and Heikes' formula. hSPH, S and PF are therefore each a function of ρ alone, and Fig. 8 re-plots Fig. 7a. The orderings "as expected for a p-type system" follow from the formulas (E-03). The inference that LCO_400 has lower mobility (E-04) restates its higher ρ and contradicts the fixed-μ premise. The bulk benchmark (612 vs 637 μV/K) is a weak test, because S depends on ln μ: a tenfold error in μ shifts S by only ~200 μV/K (E-02). The author contributions state that Seebeck measurements were performed, but none are reported. The title's "Thermoelectric Properties" rests on these calculations. *What would resolve it:* report the measured Seebeck coefficients for each film, or recast the section as an estimate.

## 4. Minor and cosmetic points

- C-05: the cited ref. 1 reports Msat ≈ 0.3 μB/Co (and Hc ≈ 5 kOe) for stoichiometric LCO on SrTiO3. That is not "closely matching" 1.1 μB/u.c. [C-001].
- D-08: by the R² printed in Fig. S7, SPH is not the best fit for LCO_0 (VRH 0.76 > SPH 0.74) and ties VRH for LCO_400.
- D-06: the LCO_400 activation energy is 0.40 eV from the Fig. S7 values but ~0.436 eV in Fig. S8. Its Arrhenius and SPH values differ by 0.095 eV instead of ~kBT, and its Arrhenius panel uses a different 1/T range. The Fig. S8 caption describes two point series, but one is shown. The Ea differences lie within the stated error bars.
- D-01: raw conductances (Fig. S6) give an 18-fold ratio, against 25 from Table S2. The electrode geometry and per-film thicknesses needed to reconcile them are not given.
- D-04: ohmicity is shown only over ±20 mV, in a two-electrode pressed-contact geometry.
- C-01/C-04: Tc is drawn at the literature value, not determined. Background subtraction and volume normalisation for Ms are not described. The low-field kinks in the LCO_0 and LCO_400 loops are not discussed.
- B-03: the FWHM values have no uncertainty or substrate reference.
- A-04: LCO_400 AFM was imaged at 1 μm, the others at 500 nm.
- E-06: ref. 36's abstract describes "incoherent growth" on MgO, while the paper calls the films "epitaxial". The PF value could not be read.
- F-05, F-08: the bandwidth framework and the "broadly applicable" expectation are untested, as the paper partly acknowledges.
- The setup range is quoted "for a 35 nm-thick film" while the films are ~30 nm. Ref. 20, the apparatus, is an SSRN preprint without identifier.

## 6. References

- Ref. 1 (Russell et al., Chem. Mater. 2026), abstract read: **Contradicts** the paper's use. It reports Msat ≈ 0.3 μB/Co for LCO on SrTiO3 [C-001].
- Ref. 14 (Li et al., Adv. Funct. Mater. 2024), abstract read: **Could not access** for the point at issue. The abstract covers 1–10 u.c. films, not ~30 nm volume ferromagnetism [C-002].
- Ref. 18 (Maignan et al., EPJB 2004), abstract read: **Could not access**. The abstract supports applying Heikes' formula to near-Co3+ LCO, but does not give the ρ and S values used [C-003].
- Ref. 32 (Wang et al., Inorg. Chem. 2010), abstract read: **Could not access**. It is a bulk polycrystalline La1−x(Ca,Sr)xCoO3 study; the mobility value was not seen [C-004].
- Ref. 36 (Viskadourakis et al., JAP 2019), abstract read: **Could not access** for the PF value. The films are incoherently grown on MgO [C-005].
- All 40 references with identifiers in the main and SI lists have bibliographic records that match (checked with `verify_citations.py`). None carries a notice.

## 7. Methods

- **Sound:** high-resolution XRD with RSMs (Topic 3, for c and strain); a consistent magnetisation unit system; raw I–V and fit panels shown; a fully documented, recomputable derived-quantity pipeline.
- **Gaps:** one film per condition with no uncertainties on the key differences (Topic 1). Oxygen never measured and bulk cation data not reported (Topic 2). FWHM without uncertainty (Topic 3). Background and normalisation not described for SQUID (Topic 4). Two-electrode transport with an unstated geometry factor, and inconsistent Ea for LCO_400 (Topic 5). Thermoelectric quantities derived from ρ alone (Topic 6). SI/main-text contradiction on the LCO_200/LCO_400 interpretation (Topic 7). Data only on request (Topic 8).

## 8. What would settle the open questions

No finding is Critical, so no minimal set for Critical findings is marked. Most decisive first:

1. Oxidising (and reducing) anneals of LCO_200 and LCO_400, with c, FWHM, Ms and ρ re-measured. If the differences vanish when oxygen is equalised and FWHM is unchanged, oxygen is the cause; if they persist, coherence is implicated (F-02, F-04, F-06, F-07, F-09).
2. Replicate films for each condition, to give between-sample spread on FWHM, Ms and ρ (F-02, C-06).
3. The RBS/ICP-MS La/Co ratios already mentioned in the paper (A-01, B-06).
4. The Seebeck measurements listed in the author contributions, which would also fix carrier density and mobility separately via Heikes' formula (E-03, E-04, E-05, F-03).
5. A film series with deliberately varied mosaicity at fixed oxidation (F-06).
6. The electrode geometry and per-film thicknesses; a consistent refit of LCO_400 Ea (D-01, D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: constant cation stoichiometry maintained | established in part |
| B-06: increased oxygen incorporation contracts c | established in part |
| C-03: Ms ≈ 1.1 (LCO_200), 0.65, 0.8 μB/u.c. | established |
| C-06: oxygen incorporation strengthens FM up to ≈1.1 μB/u.c. | established in part |
| D-01: resistivity reduced >10× (≈25-fold) | established |
| E-05: power factor increases >10× with oxygen incorporation | established in part |
| F-01: O-deficiency expansion accompanied by weaker FM, higher ρ | established in part |
| F-02: reduced coherence suppresses magnetism and transport at fixed lattice | established in part |
| F-03: consistent with domain-wall pinning and carrier scattering | established in part |
| F-06: oxygen and coherence as complementary degrees of freedom | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Constant cation stoichiometry | 1 | Partially Supported | Major | Medium |
| A-02 | Same growth parameters | 1 | Supported | — | High |
| A-03 | Single-orientation perovskite | 1 | Supported | — | High |
| A-04 | Smooth LCO_400 surface | 1 | Supported | — | High |
| B-01 | cOOP values | 1 | Supported | — | High |
| B-02 | LCO_200 ≈ LCO_400 in cOOP | 1 | Supported | — | Medium |
| B-03 | FWHM 0.07/0.07/0.10° | 2 | Supported | — | Medium |
| B-04 | Coherent strain, slight relaxation | 1 | Supported | — | Medium |
| B-05 | LCO_0 suggests more O deficiency | 2 | Supported | — | Medium |
| B-06 | O incorporation contracts c | 2 | Partially Supported | Major | Medium |
| B-07 | Unit-cell volumes | 1 | Supported | — | High |
| B-08 | Co3+, no Co2+ | 1 | Supported | — | Medium |
| C-01 | FM near 85 K | 1 | Supported | — | Medium |
| C-02 | LCO_poly no transition | 1 | Supported | — | High |
| C-03 | Ms 1.1 / 0.65 / 0.8 | 2 | Supported | — | Medium |
| C-04 | Coercive-field ordering | 1 | Supported | — | Medium |
| C-05 | Ms matches literature | 1 | Contradicted | Minor | Medium |
| C-06 | O incorporation strengthens FM | 2 | Partially Supported | Major | Medium |
| C-07 | Vacancies suppress super-exchange | 2 | Partially Supported | Minor | Medium |
| C-08 | Surface FM unlikely dominant | 2 | Supported | — | Medium |
| D-01 | ρ reduced ~25-fold | 1 | Supported | — | Medium |
| D-02 | LCO_200/400 ρ differ ~×8 | 1 | Supported | — | Medium |
| D-03 | Setup range | 1 | Supported | — | Medium |
| D-04 | Ohmic contacts | 1 | Partially Supported | Minor | High |
| D-05 | Thermally activated ρ | 1 | Supported | — | High |
| D-08 | SPH best linearity | 1 | Contradicted | Minor | High |
| D-06 | Ea values | 1 | Partially Supported | Minor | High |
| D-07 | Vacancies compensate holes | 2 | Supported | — | Medium |
| E-01 | Fixed-μ Heikes method | 2 | Supported | — | High |
| E-02 | Bulk benchmark 612 vs 637 | 2 | Supported | — | Medium |
| E-03 | hSPH/S order as p-type | 1 | Partially Supported | Minor | High |
| E-04 | LCO_400 lower mobility | 2 | Unsupported | Minor | High |
| E-05 | PF rises >10× | 2 | Partially Supported | Major | High |
| E-06 | Sr-LSCO PF ≈ 1 | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Bulk S and ρ | 1 | Cannot Evaluate | Minor | Low |
| F-01 | O deficiency → weaker FM, higher ρ | 2 | Partially Supported | Major | Medium |
| F-02 | Reduced coherence suppresses FM and transport | 2 | Partially Supported | Major | Medium |
| F-03 | Domain-wall pinning and scattering | 2 | Partially Supported | Major | Medium |
| F-04 | Oxygen and coherence roles | 2 | Partially Supported | Major | Medium |
| F-05 | Bandwidth framework | 2 | Unsupported | Minor | High |
| F-06 | Complementary degrees of freedom | 2 | Partially Supported | Major | Medium |
| F-07 | Demonstrates; resolves discrepancy | 2 | Unsupported | Major | Medium |
| F-08 | Broadly applicable | 1 | Unsupported | Minor | High |
| F-09 | Ms, ρ capture O variations | 2 | Unsupported | Major | High |
| F-10 | c and FWHM distinct | 1 | Supported | — | High |

Verdict counts: 23 Supported, 13 Partially Supported, 5 Unsupported, 2 Contradicted, 2 Cannot Evaluate (45 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Russell et al., Chem. Mater. 38, 2904 (2026), doi:10.1021/acs.chemmater.5c03290 | abstract | confirmed |
| C-002 | Y. Li et al., Adv. Funct. Mater. 34, 2406037 (2024), doi:10.1002/adfm.202406037 | abstract | confirmed |
| C-003 | A. Maignan, D. Flahaut, S. Hébert, Eur. Phys. J. B 39, 145 (2004), doi:10.1140/epjb/e2004-00179-8 | abstract | confirmed |
| C-004 | Y. Wang et al., Inorg. Chem. 49, 3216 (2010), doi:10.1021/ic902072v | abstract | confirmed |
| C-005 | Z. Viskadourakis et al., J. Appl. Phys. 125, 055102 (2019), doi:10.1063/1.5054734 | abstract | confirmed |
| C-006 | T. Zhu et al., arXiv:2612.03451v1 (2026), abstract page of the reviewed paper | full_text | confirmed |
| C-007 | T. Huang et al., Adv. Electron. Mater. 9, 2201245 (2023), doi:10.1002/aelm.202201245 | metadata | unverified |

"Confirmed" here means the source supports what this review says about it; for C-002 to C-005 that is a narrower statement than the paper's use, as Section 6 explains. Citation verification is **partial**: C-007 is unverified, and the full texts of C-001 to C-005 were not reachable.

## Appendix C: Limits of this review

- Full texts of refs 1, 14, 18, 32 and 36 were not reachable. Publisher sites returned bot challenges, and repository hosts (hal.science, PMC) were outside this session's network allowlist. Only abstracts were read, so the C-05 verdict rests on an abstract, and E-06/E-07 are Cannot Evaluate.
- Refs 7–9, 10, 13, 15–17, 21–25 and 26–31 were checked as bibliographic records only, not read.
- No raw data were available (data on request). All values were read from figures and tables of the PDF.
- The ICP-MS, SEM-EDX, RBS and Seebeck results mentioned in the paper's author contributions and acknowledgements are not in the paper or the SI, and were not available.
- Values read from plots (2θ positions, coercive fields, Ea in Fig. S8) carry reading uncertainty of a few percent.
- The run used no sub-agents. One agent did every phase, so Phase 7 verification was not done by a fresh agent; see 07_verification.md.
- No person checked this review.

## Citation verification

Citation verification: partial. Seven sources are cited by the review. Six were opened (five at abstract level, the paper's own arXiv page in full), and one (C-007) is unverified metadata only. All 40 bibliographic records of the paper's references with identifiers were checked against Crossref by `scripts/verify_citations.py`: 39 matched automatically, and 1 (ref. 8) matched by hand after an accent-encoding mismatch.
