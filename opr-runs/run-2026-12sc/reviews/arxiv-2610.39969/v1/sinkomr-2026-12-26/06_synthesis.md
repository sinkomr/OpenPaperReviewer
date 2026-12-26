# Review of "Selective effects of selenium substitution on superconductivity and magnetic memory in 4Hb-TaS2"

| | |
|---|---|
| Paper | arXiv:2610.39969v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning SQUID and transport measurements on 4Hb-TaS2 with Se substitution. Three results hold: Tc changes by less than 10% across the series, a crystal grown without Se shows trained spontaneous vortices, and two Se-rich crystals show far weaker vortex memory. The main problem is the onset temperature T*: the paper quotes 3.5-4 K at 5% Se and calls T* unchanged, but by its own erasure criterion Fig. S4b does not show the memory gone there: 6 of 11 vortices remain at 3.95 K, and some appear to persist to about 5 K. Two further conclusions outrun the data: that 5% is the limit of detectable memory (the 20% test was too weak to see a 5%-level signal), and that the response is a disorder effect on the manifestation of an unchanged hidden state.

**In plain language.** This material can "remember" a magnetic field it was cooled in. The paper shows that adding selenium weakens that memory strongly while leaving superconductivity almost alone, and that selenium is not needed for the memory. It has not shown that the temperature at which the memory disappears stays the same, or why selenium weakens it.

## 2. What the paper establishes

- Tc stays within 10% across nominal 0-20% Se, from five crystals per composition (A-02); Se content follows the nominal value (A-01).
- The nominally Se-free crystal shows 121 trained spontaneous vortices against 0 and 1 in untrained zero-field cooldowns of the same area, so Se is not needed (B-01, D-01). The control in the same area is a sound design.
- The 5% crystal's memory is about 0.15% (B-06), and the x = 0.2 crystal shows none at 0.69 G (B-07); both are far weaker than the Se-free and 1% crystals (B-05).
- The Se-free T* is a sharp step at 3.6 K (C-01).
- RRR does not change within scatter between 0 and 5% while the memory falls about 90-fold (D-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 5% data do not show erasure at 3.5-4 K, so "T* unchanged" is established only for 0-1% (C-02, C-03, D-03, D-06)

In Fig. S4b the vortex count falls gradually: 11 at 2.8 K, 5.5 at 3.6 K, 6 at 3.95 K, 3.5-4 from 4.3 to 5.3 K, 2-2.5 up to 6.35 K, and zero only in one of two points at 6.35 K. Map 3 (4.3 K) still shows vortices. The paper's criterion for T* is that the memory is erased. About half is lost by 3.6-4 K, but 6 remain at 3.95 K. The counts of 3.5-4 at 4.3-5.3 K are only marginally above a background of order 2, so the upper end is uncertain. The 5% data therefore suggest a broadened or raised onset. Reading 3.5-4 K as the half-way point would match the counts, but the paper's criterion is erasure to almost no vortices. The paper says the value is inaccurate and, on p. 10, that T* is unchanged "where it can be determined"; p. 8 and Fig. 3d still use it. The statements that T* is unchanged, that the hidden-memory phase is robust, and that Se acts on manifestation and not on the temperature scale rest on this value.

![Vortex count against cycle temperature at 5% Se](figures/figS4b.png)

*What to look at: counts remain well above zero to the right of the dashed 3.6 K line. From Fig. S4(a, b) of Gur et al., arXiv:2610.39969v1, CC BY 4.0; cropped.*

Would resolve it: repeat at 5% over a larger area with the background measured, training from well above 6 K, with one stated T* criterion.

#### I-2: The 20% measurement cannot set a threshold at 5% (B-08)

The x = 0.2 crystal was trained at 0.69 G, against 13.3 G at 5%. Expected spontaneous vortices at the 5% strength: 0.00146 × 0.69 G × 37830 µm² / 20.7 G µm² = 1.8. Counted: 4 trained, against 6 and 4 untrained (Fig. 1g, i, k). The upper limit is of order 0.3%, twice the 5% value. No 10% crystal was measured. Would resolve it: train x = 0.2 and 10% crystals at 13.3 G.

#### I-3: The effect is tied to Se, not shown to be disorder (A-05, D-04)

No measure of disorder varies with the memory: RRR is flat to 5% (Fig. S2), and the paper itself argues against a simple increase of transport scattering. Other work reports that Se changes the filling of the 1T-layer flat band [C-003], the Hall response and the CDW [C-002, C-014]. None of these was measured on these crystals. Would resolve it: characterize the SQUID crystals, or add disorder without chemistry (electron irradiation).

#### I-4: A weaker hidden state and a weaker manifestation are not separated (D-02)

Only spontaneous vortices are measured. The one property offered for the hidden state, T*, is not established at 5% (I-1). A probe of the normal-state order across the series (muon spin rotation, polar Kerr) would separate the two.

## 4. Minor and cosmetic points

- RRR is about a third lower at 20% (A-03); low RRR is not by itself a measured scattering regime, and Se-free crystals with RRR 66 are reported elsewhere [C-002] (A-04).
- Fig. 2 and Fig. S2 give different Tc at 1% and 5% (A-06).
- Proportionality of vortex number to training field is shown at most approximately, for 5% only (B-02). The 13.7% average has no n or spread (B-03). "Stronger than at 1%" compares across studies within the protocol spread (B-04).
- The two-stage scenario is compatible but not discriminated (D-05); pinning was not measured (D-07); the CDW explanation omits a filling change (D-08); only Se-induced disorder scenarios are disfavoured (D-09).
- Ref. [14] covers 0-2% Se, not the same series (E-03). Ref. [19] is a 4Hb series listed under 1T (E-05). Ref. [21] does not link disorder (E-06). Refs. [22, 23] do not show disorder-enhanced ferromagnetism; [23] reports the opposite (E-07).
- The series changes scattering little, so robust Tc is a weak test of pairing symmetry (E-10).
- Wording and labels: "Panel f" in the Fig. 1 caption appears to mean panel k; "images 2d and 2f" appears to mean 1d and 1f; dark vortices under positive training field in Figs. S3d, S4c are unexplained; the Fig. S4b caption says remnant field but plots vortex count; "5% Se" means x = 0.05 per formula unit, which is 2.5% of chalcogen sites.

## 6. References

Refs. [8] and [15] support their uses. [14] supports in part. [17] could not be confirmed: the preprint reports no Se dependence and the published version was not opened; the fact cited is reported by [C-002] and [C-014]. [19] does not support the compound it is grouped under. [21] supports in part. [22] does not support, and [23] contradicts, the sentence on disorder-enhanced ferromagnetism; the half about diluted semiconductors has support in Berciu and Bhatt [C-015]. Ref. [8] carries an author correction on duplicated Extended Data images (known from a search summary), which, going by that summary, does not touch the values used here. Ref. [26] cites the erratum; the result is in Phys. Rev. Lett. 80, 161. The paper does not discuss that ref. [15] finds its Se-free crystals are not bulk superconductors.

## 7. Methods

Sound: same-area untrained controls; five-crystal transport averages; a sharp, well-sampled T* at 0%. Gaps: different training fields and temperatures between compositions; no counting rule or background per area for small counts; number of SQUID crystals not stated; no Tc criterion, RRR definition or volume fraction; no measure of what Se changes; data on request only.

## 8. What would settle the open questions

No finding is Critical. In order:

1. Repeat the 5% T* measurement with larger counts and measured background (I-1).
2. Train x = 0.2 and 10% crystals at 13.3 G (I-2).
3. Measure filling, CDW and disorder on the SQUID crystals; irradiation study (I-3).
4. A normal-state probe of the hidden order across the series (I-4).
5. A table of crystals, counts and Tc criterion; deposit the maps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Tc robust to Se | established |
| A-05: Controlled perturbation of the disorder landscape | established in part |
| B-01: Memory in the Se-free crystal | established |
| B-05: Memory strongly suppressed at higher Se | established |
| C-03: T* unchanged by Se | established in part |
| D-01: Se not needed for the memory | established |
| D-02: Se weakens the manifestation, not the hidden state | established in part |
| D-03: Separation of superconducting and hidden-memory phases | established in part |
| D-04: Disorder-sensitive vortex response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition verification | 1 | Supported | none | High |
| A-02 | Tc robust to Se | 2 | Supported | none | Medium |
| A-03 | RRR weakly changing | 1 | Partially Supported | Minor | High |
| A-04 | Strong scattering even without Se | 2 | Partially Supported | Minor | Medium |
| A-05 | Controlled perturbation of the disorder landscape | 2 | Partially Supported | Major | Medium |
| A-06 | Tc drop of 0.2 K between 1 and 5% | 1 | Partially Supported | Minor | High |
| B-01 | Memory in the Se-free crystal | 2 | Supported | none | High |
| B-02 | Memory strength independent of training field | 2 | Partially Supported | Minor | Medium |
| B-03 | Average memory strength 13.7% | 1 | Partially Supported | Minor | Medium |
| B-04 | Stronger memory without Se than at 1% | 2 | Unsupported | Minor | Medium |
| B-05 | Memory strongly suppressed at higher Se | 2 | Supported | none | Medium |
| B-06 | Memory of 0.15% at 5% | 2 | Supported | none | Medium |
| B-07 | No memory seen at x = 0.2 | 2 | Supported | none | High |
| B-08 | 5% as the limit of detectable memory | 2 | Unsupported | Major | High |
| C-01 | T* = 3.6 K without Se | 1 | Supported | none | High |
| C-02 | T* of 3.5-4 K at 5% Se | 2 | Contradicted | Major | Medium |
| C-03 | T* unchanged by Se | 2 | Partially Supported | Major | Medium |
| D-01 | Se not needed for the memory | 2 | Supported | none | High |
| D-02 | Se weakens the manifestation, not the hidden state | 2 | Partially Supported | Major | Medium |
| D-03 | Separation of superconducting and hidden-memory phases | 2 | Partially Supported | Major | Medium |
| D-04 | Disorder-sensitive vortex response | 2 | Partially Supported | Major | Medium |
| D-05 | Two-stage scenario | 2 | Partially Supported | Minor | Medium |
| D-06 | Se acts on manifestation, not the temperature scale | 2 | Unsupported | Major | Medium |
| D-07 | Not enhanced pinning | 1 | Partially Supported | Minor | Medium |
| D-08 | CDW and electronic landscape as origin | 2 | Partially Supported | Minor | Medium |
| D-09 | Scenarios disfavoured | 2 | Partially Supported | Minor | Medium |
| D-10 | Not a simple increase of transport scattering | 2 | Supported | none | Medium |
| E-01 | TRSB superconductivity | 1 | Supported | none | Medium |
| E-02 | Memory up to T* | 1 | Supported | none | High |
| E-03 | STM on the same Se series | 1 | Partially Supported | Minor | High |
| E-04 | CDW suppressed by Se | 1 | Supported | none | Medium |
| E-05 | CDW and SC correlations cited | 1 | Partially Supported | Minor | High |
| E-06 | Monolayer 2H-TaS2 | 1 | Partially Supported | Minor | High |
| E-07 | Disorder enhancing magnetic ordering | 1 | Unsupported | Minor | High |
| E-08 | Positional disorder in magnetic semiconductors | 1 | Supported | none | Medium |
| E-09 | Disorder response of superconductors | 1 | Supported | none | Medium |
| E-10 | Robust Tc is notable for a non-s-wave state | 2 | Partially Supported | Minor | Medium |
| E-11 | Proposed disorder-induced delocalisation | 1 | Supported | none | High |
| E-12 | Original memory crystals held Se | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. Persky et al., doi:10.1038/s41586-022-04855-2 | full_text | confirmed |
| C-002 | L. Chen et al., arXiv:2606.07509 | full_text | confirmed |
| C-003 | J. C. Souza et al., arXiv:2605.22522 | full_text | confirmed |
| C-004 | F. Z. Yang et al., doi:10.1103/PhysRevB.111.L041101 | full_text | confirmed |
| C-005 | L. Li et al., doi:10.1038/s41535-017-0016-9 | abstract | confirmed |
| C-006 | Y. Liu et al., doi:10.1063/1.4805003 | abstract | confirmed |
| C-007 | Y. Liu et al., doi:10.1063/1.4863311 | abstract | confirmed |
| C-008 | R. Ang et al., doi:10.1103/PhysRevB.88.115145 | abstract | confirmed |
| C-009 | A. Ribak et al., doi:10.1126/sciadv.aax9480 | abstract | confirmed |
| C-010 | I. Silber et al., doi:10.1038/s41467-024-45169-3 | abstract | confirmed |
| C-011 | Y. Yang et al., doi:10.1103/PhysRevB.98.035203 | full_text | confirmed |
| C-012 | J. Gutiérrez et al., doi:10.1103/PhysRevB.73.054433 | abstract | confirmed |
| C-013 | D. J. Priour, doi:10.1103/PhysRevLett.95.037201 | full_text | confirmed |
| C-014 | Y. Geng et al., arXiv:2406.06104 | full_text | confirmed |
| C-015 | M. Berciu, doi:10.1103/PhysRevLett.87.107203 | abstract | confirmed |
| C-016 | A. P. Mackenzie et al., doi:10.1103/PhysRevLett.80.161 | abstract | confirmed |
| C-017 | R. Prozorov et al., doi:10.1103/PhysRevX.4.041032 | full_text | confirmed |
| C-018 | S. Seo et al., doi:10.1038/ncomms7433 | abstract | confirmed |
| C-019 | E. Persky et al., doi:10.1038/s41586-023-06196-0 | metadata | unverified |
| C-020 | J. A. Wilson et al., doi:10.1080/00018737500101391 | metadata | unverified |
| C-021 | K. T. Law et al., doi:10.1073/pnas.1706769114 | metadata | unverified |
| C-022 | W.-Y. He et al., doi:10.1103/PhysRevLett.121.046401 | metadata | unverified |
| C-023 | S. Nagata et al., doi:10.1016/0022-3697(92)90242-6 | metadata | unverified |
| C-024 | A. Almoalem et al., arXiv:2208.13798 | metadata | unverified |
| C-025 | E. J. König et al., doi:10.1103/PhysRevResearch.6.L012058 | metadata | unverified |
| C-026 | C. Liu et al., doi:10.1103/PhysRevB.110.024502 | metadata | unverified |
| C-027 | S.-Z. Lin, doi:10.1103/PhysRevResearch.6.023224 | metadata | unverified |
| C-028 | R. L. Luo et al., arXiv:2208.03995 | metadata | unverified |
| C-029 | B. A. Levitan et al., arXiv:2412.15203 | metadata | unverified |
| C-030 | P. W. Anderson, doi:10.1016/0022-3697(59)90036-8 | metadata | unverified |
| C-031 | A. V. Balatsky et al., doi:10.1103/RevModPhys.78.373 | metadata | unverified |
| C-032 | B. W. Gardner et al., doi:10.1063/1.1364668 | metadata | unverified |
| C-033 | M. E. Huber et al., doi:10.1063/1.2932341 | metadata | unverified |
| C-034 | J. A. Bert et al., doi:10.1038/nphys2079 | metadata | unverified |
| C-035 | J. A. Bert et al., doi:10.1103/PhysRevB.86.060503 | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [7], [16], [18], [19], [20], [23] and several others were read as abstracts only; [8], [17], [21], [22] as preprints.
- The published text of [17] was not opened, and the Nature correction notice page was unreachable.
- Refs. [1-5], [9-13], [24], [25], [30-33] were checked as records at most; no finding rests on them.
- Vortex counts and plotted values were read from rendered figures; raw data are not available.
- Fig. S4b was not reanalysed beyond reading the points.
