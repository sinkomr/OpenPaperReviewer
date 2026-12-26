# Review of "Grain Boundary Engineering Effect on Vortex Matter in Superconducting Films"

| | |
|---|---|
| Paper | arXiv:2608.25268v1 |
| Notices on the paper | none found (arXiv record checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares one NbTiN film sputtered at 5 mTorr with one at 7 mTorr and attributes their differences to grain-boundary coupling, seen in transport, magnetization and MFM vortex images. The plain observations hold: the 5 mTorr film has a two-step resistive transition under field, the 7 mTorr film has a (111) texture, a single step and a clearly larger Jc, and at low field its vortices look more evenly spaced. Much of the interpretation is not yet established. The most serious single error is that the quoted µ0Hc2(0) = 9.13 T of the 5 mTorr film does not follow from its own data by the stated criterion, which give about 19 T. Beyond that, flux-jump instability is not excluded as a cause of the second magnetization peak, much of the vortex-order contrast at higher field could come from position errors in noisier images, and composition was not measured.

**In plain language.** Two superconducting films made at different gas pressures behave differently. One carries clearly more current. The claim that the difference is caused by how well the crystal grains connect is plausible but not yet shown, and one of the key numbers appears to be wrong.

## 2. What the paper establishes

- A double resistive transition under field at 5 mTorr and a single one at 7 mTorr (B-01, B-05), with sharp zero-field transitions (B-04).
- A (111)/(200) mixed pattern against a (111)-only pattern (A-03, A-04).
- Larger Jc at 7 mTorr (C-06), wider loops with a low-temperature second maximum (C-01), and weaker irreversibility at 5 mTorr (C-04); broad fp(h) curves (C-08).
- From the extracted positions: larger dcenter, a stronger first g(r) peak and a somewhat higher ψ6 at 7 mTorr (D-03, D-06, D-07), and a narrower interaction-energy distribution (E-04). A recomputation from the plotted positions reproduces the London-model result.
- The films are thick compared with the 2D pinning crossover (E-01). Background on boundary weak links is sound (F-03).
- Done well: the M–H loops are shown, the London approximation and the assumed λ(0) and Tf are stated as limitations, and the text does not claim to image individual boundaries.
- The stated sixfold fractions match Fig. 4f (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 5 mTorr Hc2 contradicts the film's own transition onsets (B-06, B-08)

The text takes Hc2 from the onset line (R/Rn = 0.90). In Fig. 1d the 5 mTorr onset at 9 T is near 9.3 K, so WHH gives 0.693 × 13.96 K × 9 T/(13.96 − 9.3) K ≈ 19 T (18–20 T), not 9.13 T. The quoted value matches what the zero-resistance line would give (about 9 T). The 7 mTorr onsets give 17–19 T. The onsets at 1–2 T in Fig. 1c show no shallower slope near Tc, and a full WHH curve through the 9 T onset gives about 20 T. So the stated differences in Hc2, ξ and field-suppression rate disappear or reverse. Resolve by tabulating Hc2(T) with the fit for both films.

#### I-2: Grain-boundary coupling is not isolated as the cause (A-01, A-02, F-01, F-02)

One film per pressure; no composition, grain size or boundary characterization. The (111) peaks are offset by 0.3 ± 0.1° (about 0.9 % in spacing) while substrate lines coincide, so composition or strain may differ. The causal chain from pressure to coupling to transport to vortex arrangement, and the proposed control knob, are an association in two films. Resolve with composition analysis, microscopy and a replicated pressure series.

#### I-3: Weak-link reading of the two-step transition lacks its discriminating test (B-02)

The shape is consistent with a Josephson network, but no excitation-current dependence is shown [C-002], and inhomogeneity with two Hc2(T) is not excluded.

#### I-4: The second magnetization peak is not separated from a flux-jump effect (C-02)

The maxima appear only at 2–4 K (about 6, 3 and 0.6 T), sit in noisy traces, and the low-field Jc of that film is lower at 2 K than at 5 K. Thermomagnetic avalanches in nitride films also occur only below a threshold temperature, between two threshold fields, and show as noisy magnetization [C-003, C-004]. Against this reading, the avalanche windows reported there end at a few mT to tens of mT, far below the fields here. It is a possibility to test, not a demonstrated cause; it would be ruled out if the maxima persist unchanged at much lower sweep rate and in a narrow patterned piece.

#### I-5: The vortex-order contrast is not separated from image quality (D-01, D-02, D-08)

The 5 mTorr images at 50–80 Oe are streaked and poorly resolved, and the extraction procedure is in the Supporting Information, which was not available. At 10–20 Oe the sixfold fraction and ⟨|ψ6|⟩ are the same in both films. In a test on the 7 mTorr 80 Oe positions, errors of 0.10–0.15 µm take the sixfold fraction from 0.51 to 0.43–0.36 and the energy spread from 0.49 to 0.95–1.4 ε0; misplacing 10–20 % of vortices, without unphysically close pairs, gives 0.45–0.44 and 1.1–1.35 ε0. The 5 mTorr values are 0.45 and 1.56 ε0. This does not show the 5 mTorr positions are wrong; it shows the contrast needs an error estimate. Visible clumping at 10 Oe, and the large-scale variation in Fig. 5c if detection is uniform across the image, are less affected. Resolve with repeat scans, several areas and matched noise.

#### I-6: Summary comparisons go beyond the results (B-09, C-12)

The regimes are said to differ in Hc2 (see I-1) and qualitatively in vortex geometry (see I-5). The abstract presents δl-type pinning as a feature of the 7 mTorr film, but both films are δl-leaning and the difference in ν (1.5, 1.8) is about its uncertainty.

## 4. Minor and cosmetic points

- B-03: ref. 4, as read in preprint, shows no two-step transition (cosmetic).
- C-03: the higher high-field current holds; its link to the second maximum is one co-occurrence.
- E-05: boundary origin of the heterogeneity is not discriminated, as the paper largely says.
- B-07: 16 T is about right; the plotted onsets suggest 17–19 T.
- C-05: sample dimensions for Bean are missing.
- C-07: Jc does not fall with temperature below about 5 K at 7 mTorr.
- C-09: the 0.62 component matches the fp maximum, but the fp temperature is unstated, so no tie to the magnetization maximum.
- C-10, C-11: Bsb extraction not shown; the Fig. 2f curves are reference forms, not the fits.
- D-04: the 60° fraction differs by 1–3 points and reverses at 30 Oe.
- E-02: sensitivity analysis is in unsupplied material.
- E-03: λ(0) = 310 nm could not be traced to ref. 43; check it.
- E-06: the 7 mTorr distribution is narrower but its centre is not closer to its ideal line; the inset quantity is undefined.
- The curves called normalized R–T are plotted in ohms.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Records of 40 references with DOIs match apart from two formalities; no notices found. Ref. 4 supports boundary Jc suppression but not the two-step signature [C-001]. Ref. 26 supports the Bsb forms [C-006]; ref. 7 supports boundary pinning [C-008]; ref. 14 supports MFM pinning assessment but not the neighbour-sum descriptor [C-007]. Refs. 6, 15, 39 and 43 could not be read in full (C-015, C-012, C-010, C-009).

## 7. Methods

Sound: matched growth conditions apart from pressure, wide temperature and field coverage, hundreds of vortices per image, stated model limitations. Gaps: no composition or microstructure; no current dependence; no instability check; no vortex-extraction accuracy in the main text; no replication; data on request only.

## 8. What would settle the open questions

1. Re-extract Hc2(T) for both films by one criterion (no new measurement needed).
2. Repeat MFM scans on several areas with matched noise, and publish images with positions.
3. M–H at varied sweep rate and sample width at 2–4 K.
4. R(T,H) at several currents.
5. Composition, microscopy and a replicated pressure series.

No finding is rated Critical; items 1–3 are the most decisive.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: pressure tunes GB coupling | established in part |
| B-02: two-step transition signals weak links | established in part |
| B-09: films differ in Tc, Hc2, Jc and vortex geometry | established in part |
| C-02: 7 mTorr film has a second magnetization peak | established in part |
| C-12: δl response consistent with improved coupling | established in part |
| D-02: cluster-like against uniform vortices | established in part |
| D-08: more ordered vortices after improving connectivity | established in part |
| F-01: connectivity, transport and vortex organization connected | established in part |
| F-02: practical parameter for field tolerance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sputtering pressure tunes GB coupling | 2 | Partially Supported | Major | Medium |
| A-02 | Identical thickness and composition | 1 | Unsupported | Major | Medium |
| A-03 | 5 mTorr orientation | 1 | Supported | none | Medium |
| A-04 | 7 mTorr (111) texture | 1 | Supported | none | High |
| B-01 | Two-step transition in the 5 mTorr film | 1 | Supported | none | High |
| B-02 | Two-step transition signals intergranular weak links | 1 | Partially Supported | Major | Medium |
| B-03 | Two-step transition as an established signature | 1 | Partially Supported | Cosmetic | Medium |
| B-04 | Sharp zero-field transitions | 1 | Supported | none | High |
| B-05 | Single-step transition at 7 mTorr | 1 | Supported | none | High |
| B-06 | µ0Hc2(0) = 9.13 T for the 5 mTorr film | 1 | Contradicted | Major | High |
| B-07 | µ0Hc2(0) = 16 T for the 7 mTorr film | 1 | Partially Supported | Minor | Medium |
| B-08 | Distinct length scales and field-suppression rates | 1 | Contradicted | Major | High |
| B-09 | Regimes differ in Tc, Hc2, Jc and geometry | 2 | Partially Supported | Major | High |
| C-01 | Wider loops and a second maximum | 1 | Supported | none | High |
| C-02 | Second magnetization peak as a property of better coupling | 2 | Partially Supported | Major | Medium |
| C-03 | SMP linked to improved connectivity | 2 | Partially Supported | Minor | Medium |
| C-04 | Weaker response at 5 mTorr | 1 | Supported | none | Medium |
| C-05 | Jc from the extended Bean expression | 1 | Partially Supported | Minor | High |
| C-06 | Larger Jc at 7 mTorr | 1 | Supported | none | High |
| C-07 | Jc falls with temperature in both films | 1 | Contradicted | Minor | High |
| C-08 | fp(h) not described by one component | 1 | Supported | none | Medium |
| C-09 | Second component and the SMP | 1 | Partially Supported | Minor | High |
| C-10 | Both films closer to δl | 2 | Partially Supported | Minor | Medium |
| C-11 | 7 mTorr closer to δl reflects coherent current | 2 | Unsupported | Minor | Medium |
| C-12 | δl response consistent with improved coupling | 2 | Partially Supported | Major | Medium |
| D-01 | Triangulations from extracted positions | 1 | Cannot Evaluate | Major | Medium |
| D-02 | Cluster-like against uniform vortex configurations | 2 | Partially Supported | Major | Medium |
| D-03 | Larger dcenter at 7 mTorr | 1 | Supported | none | Medium |
| D-04 | Higher 60° fraction | 1 | Partially Supported | Minor | Medium |
| D-05 | Sixfold fraction 40 % against 50 % | 1 | Supported | none | High |
| D-06 | Sharper first g(r) feature | 1 | Supported | none | High |
| D-07 | Higher mean ψ6 | 1 | Supported | none | High |
| D-08 | More ordered configuration after improving connectivity | 2 | Partially Supported | Major | Medium |
| E-01 | Films are above the 2D collective-pinning crossover | 1 | Supported | none | Medium |
| E-02 | Sensitivity analysis | 1 | Cannot Evaluate | Minor | High |
| E-03 | λ(0) = 310 nm from the literature | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Stronger spatial fluctuations at 5 mTorr | 1 | Supported | none | High |
| E-05 | Consistent with a GB-related pinning landscape | 2 | Partially Supported | Minor | Medium |
| E-06 | 7 mTorr energies closer to the ideal lattice | 1 | Partially Supported | Minor | High |
| F-01 | Connection between connectivity, transport and vortex organization | 2 | Partially Supported | Major | Medium |
| F-02 | Practical parameter for field tolerance | 2 | Partially Supported | Major | Medium |
| F-03 | Single misoriented GB can act as a weak link | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al. (2009) | full_text | confirmed |
| C-002 | da Luz (cond-mat/0604460) | full_text | confirmed |
| C-003 | Yurchenko et al. (2007) | full_text | confirmed |
| C-004 | Yurchenko et al. (1211.3787) | full_text | confirmed |
| C-005 | Taylanov (1111.1416) | full_text | corrected |
| C-006 | Qin et al. (2002) | full_text | confirmed |
| C-007 | Shapoval et al. (2011) | full_text | confirmed |
| C-008 | Hovhannisyan et al. (2025) | full_text | confirmed |
| C-009 | Lee et al. (2024) | metadata | unverified |
| C-010 | Gurevich (2007) | abstract | confirmed |
| C-011 | Yin et al. (2025) | abstract | confirmed |
| C-012 | dos Santos et al. (2003) | metadata | unverified |
| C-013 | Zhang et al. (2024) | abstract | confirmed |
| C-015 | Volodin et al. (2002) | metadata | unverified |

## Appendix C: Limits of this review

- Supporting Information not available.
- Refs. 6, 15, 43 reached only as records, ref. 39 and 40 only as abstracts; other background references not opened. Refs. 4, 7, 14, 26 read as preprints.
- Values from figures were digitized from embedded images; vortex positions from Fig. 5 only (80 Oe). The raw MFM data were not available.
- Ad hoc item P-18 rests on unverified judgement.
