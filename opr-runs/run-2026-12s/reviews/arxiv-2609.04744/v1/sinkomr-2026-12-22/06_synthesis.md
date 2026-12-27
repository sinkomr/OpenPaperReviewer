# Review of "Orientation selection and superconducting properties of epitaxial Al on ferromagnetic semiconductor (In,Fe)As"

| | |
|---|---|
| Paper | arXiv:2609.04744, v1 |
| Notices on the paper | none found on the arXiv page; a journal version exists (doi:10.1063/5.0358453) and was not reviewed |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |


This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 20 nm Al films grown in situ on strained (In,Fe)As at three buffer compositions, with structure, superconducting transport and magnetoresistance. The growth results and the basic superconductivity stand: the Al is oriented, the dominant orientation differs between the end compositions, all films superconduct, and Tc and Bc order monotonically across the three. The explanations offered are not established. The low-temperature turn-down in Bc is near the resolution in most series, and its attribution to magnetic coupling is an untested possibility: there is no non-magnetic control, the coercive field of (In,Fe)As is unchanged from 0.68 to 0.4 K while Bc turns down only below 0.4 K, the stray-field estimate assumes a uniform layer, and no calculation links an exchange field to the observed shifts. The thickness scaling used to size that field is also wrong (1/d, not 1/d^2). The grain-size model said to describe Tc misses the data in the paper's own Fig. 3(d).

**In plain language.** The authors grew thin aluminium films on a magnetic semiconductor, and the films become superconducting. The superconductivity weakens slightly at the very lowest temperatures, and the paper suggests the magnet underneath may be responsible. That remains a guess to be tested: the effect is small in most measurements and no comparison film without a magnet was measured.

## 2. What the paper establishes

- Three heterostructures were grown with tunable (In,Fe)As strain (A-01, A-02); the tabulated strains recompute from the diffraction values.
- The Al is oriented: (111) for #10 and #15, (110) for #19 (A-04, A-05). This departs from a cited lattice-constant rule, which predicts (110) for all three (A-07, A-08).
- RMS roughness and grain size rise from #10 to #19; an autocorrelation of the published images reproduces the ordering (A-11).
- All three films superconduct with field-suppressible zero resistance (B-01, B-02, D-01); Tc and Bc fall from #10 to #19 (B-04), and Tc varies monotonically with morphology and grain size (B-05).
- The reference (In,Fe)As layer shows low-field positive maxima and shifted hysteretic peaks below 1 K (C-02).
- The cited Al/EuS work does report tesla-scale exchange fields (C-06).
- Good practice: the full R(B) curves behind every Bc point are shown (Fig. S1), and the stray field at the centre of a uniformly magnetized slab is computed and reproduces.
- D-04 is established background.

## 3. Main problems

No finding is rated Critical.

### 3.1 Major

#### I-1: The magnetic-proximity reading of the Bc turn-down is untested (C-09, C-05)

- **Timing.** The (In,Fe)As coercive field rises between 1.7 and 0.68 K and is 100 mT (+/-25) at both 0.68 and 0.4 K (Fig. 4b). Bc turns down only between 0.4 and 0.3 K; (In,Fe)As was not measured at 0.3 K.
- **Controls.** No Al film on an Fe-free layer is measured. Magnetotransport exists only for a #10-type layer, while the largest in-plane turn-down is in #15.
- **Stray field (C-05).** The sub-microtesla result holds for a uniformly magnetized slab. Domains or the Fe-rich regions named in the supplement can give much larger local fields (order-of-magnitude judgement).
- **Thickness scaling (C-07, Minor).** Eq. (2) contains G_s, which is proportional to 1/d_s, so the field scales as 1/d_s. The source of the equation states this [C-001], as does the Al/EuS experiment [C-002]. Calculation: scaling 4.4 T at 2.4 nm [C-003] to 20 nm gives 0.53 T, against 63 mT with the 1/d^2 rule. The correction raises the estimate, so it does not count against the reading by itself.
- **Magnitude (C-08, Minor).** (Calculation.) Against a Pauli limit near 2.6 T, a uniform spin-only field added to 0.37 T changes pair breaking by about 1 % for 0.05-0.1 T and about 10 % for 0.53 T, while the drops reach 10 %. The unknown interface mixing conductance decides which, so the size is neither shown to fit nor excluded. This assumes weak spin-orbit scattering; no estimate in the paper links field to Bc shift.

The paper words the reading as "may", calls it semi-quantitative and asks for further work (p. 8, Conclusion). For that reason it is rated Major, not Critical: it survives as a candidate explanation, and the data do not yet link it to the Al. Resolution: Al on Fe-free InAs measured the same way, plus tunneling spectroscopy or field-history dependence.

#### I-2: The turn-down itself is near the resolution in most series (B-06)

Bc(0.3 K) is below Bc(0.4 K) in all six series, by 4, 41 and 2 mT in-plane and 0.3, 0.65 and 0.5 mT perpendicular (read from Fig. 2). Only #15 in-plane clearly exceeds the field spacing. Nothing turns down between 0.5 and 0.4 K. There are no repeats or uncertainties and the sweep protocol is not given. What survives: Bc stops rising at the lowest temperatures and falls short of curves fitted at higher temperature.

#### I-3: The grain-size model does not reproduce the Tc variation (B-10, B-11)

In Fig. 3(d) the curve predicts ln(Tc) differing by about 0.04 between #10 and #19; the data differ by about 0.18. No choice of bulk Tc0 changes the difference. The films' grains are also larger than any in the comparison data [C-004]. The direction of the trend agrees; the size does not. Strain, orientation or interface effects are untested alternatives.

#### I-4: "Single-crystalline" overstates the structure (A-03)

The text itself describes domains with in-plane rotational mismatch and grains of 34-59 nm. Oriented, multi-domain films are what is shown; phi scans or pole figures would define the in-plane epitaxy.

#### I-5: The design guideline rests on unexplained trends (D-02)

One growth per composition, with orientation mechanism, Tc mechanism and magnetic coupling all open. The recipe and the observed values are usable starting data.

## 4. Minor and cosmetic points

- B-03: the quadratic formula is a low-temperature bulk expression; its fits give Tc from perpendicular data about 0.13 K below Table 2.
- B-07: Ms and coercive field quoted from earlier work could not be checked (abstract only). B-08: similar 5 K magnetism does not exclude low-temperature differences.
- A-06: the electron diffraction cited as confirmation is not shown.
- A-09, A-10: the Fe-surfactant and surface-chemistry ideas are untested hypotheses.
- C-03, C-04: magnetization changes are inferred from transport; the easy-axis change is a hypothesis.
- C-01 (cosmetic): data start at 400 mK, not 300 mK.
- D-03: interface transparency is expected by analogy, not measured.
- Fig. 3 caption numbers ([36], [34,35]) should be [40], [38,39].
- Al(220) is at 65.1 degrees for Cu K-alpha1, not 65.4.
- Supplement section 3 says the Bc decrease reaches about 100 mT; the largest shortfall seen in Fig. 2 is about 55 mT against the fit and 41 mT point to point.
- Normal-state resistances differ between Fig. 2(a) and Fig. S1 without explanation.

## 6. References

[50] (the source of Eq. 2) contradicts the 1/d^2 use; [46] supports tesla fields and 1/d scaling; [47] and [26] support their use; [40] supports the grain-size trend but not agreement for these films; [27] could not be judged for Ms and coercive field. Only [47] and [50] were read in full; [26], [40], [46] and [27] as abstracts.

## 7. Methods

Sound: out-of-plane XRD and strain extraction, HRTEM of the end samples, roughness and grain ordering, raw R(B) disclosure, uniform-slab arithmetic. Gaps: in-plane epitaxy not measured; no uncertainties or repeats; fit range and sweep protocol unstated; no non-magnetic control; no magnetometry below 1 K; thickness scaling wrong.

## 8. What would settle the open questions

1. Al grown the same way on Fe-free InAs/(In,Al)As, Bc(T) down to base temperature (smallest set for I-1, with item 2).
2. Repeated Bc(T) with several points below 0.5 K, both sweep directions, stated remanence handling.
3. Tunneling spectroscopy for Zeeman splitting, and a Bc(T) model with that field.
4. Grain-size uncertainty and a wider range at fixed strain.
5. Phi scans or pole figures, and the TED pattern.
6. Replicate growths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: epitaxial single-crystalline Al | established in part |
| A-04: orientation (110) to (111) | established |
| B-05: Tc varies with morphology and grain size | established |
| B-06: Bc turn-down below 0.5 K | established in part |
| B-11: Tc trend explained by grain size | established in part |
| C-09: turn-down from magnetic proximity | established in part: only as an untested candidate |
| D-01: superconductivity directly on (In,Fe)As | established |
| D-02: design guideline | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three heterostructures grown | 1 | Supported | none | High |
| A-02 | Strain tuned by buffer | 1 | Supported | none | High |
| A-03 | Epitaxial single-crystalline Al | 2 | Partially Supported | Major | High |
| A-04 | Orientation (110) to (111) | 2 | Supported | none | Medium |
| A-05 | XRD assignment of Al peak | 1 | Supported | none | High |
| A-06 | Moiré from rotated domains, TED | 1 | Cannot Evaluate | Minor | High |
| A-07 | Wang et al. 5.98 A rule | 1 | Supported | none | Medium |
| A-08 | Trend opposite to Wang | 2 | Supported | none | Medium |
| A-09 | Fe as surfactant | 2 | Unsupported | Minor | High |
| A-10 | Orientation mechanism | 2 | Unsupported | Minor | Medium |
| A-11 | Roughness and grain size rise | 1 | Supported | none | Medium |
| B-01 | Zero resistance below 1.1-1.4 K | 1 | Supported | none | High |
| B-02 | Field suppresses superconductivity | 1 | Supported | none | High |
| B-03 | Quadratic BCS fit | 1 | Partially Supported | Minor | Medium |
| B-04 | Bc, Tc rise with lattice constant | 1 | Supported | none | High |
| B-05 | Tc tracks morphology and grain size | 1 | Supported | none | Medium |
| B-06 | Bc downturn below 0.5 K | 2 | Partially Supported | Major | Medium |
| B-07 | Ms, Hc from ref. 27 | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Ferromagnetism not the cause | 2 | Partially Supported | Minor | Medium |
| B-09 | Grain-size enhancement known | 1 | Supported | none | Medium |
| B-10 | Eq. (1) describes the data | 2 | Contradicted | Major | High |
| B-11 | Tc trend explained by grain size | 2 | Partially Supported | Major | High |
| C-01 | Negative hysteretic MR | 1 | Partially Supported | Cosmetic | High |
| C-02 | MR peaks split below 1 K | 1 | Supported | none | High |
| C-03 | Magnetization process changes | 2 | Partially Supported | Minor | Medium |
| C-04 | Easy-axis reorientation | 3 | Unsupported | Minor | High |
| C-05 | Stray field too small | 2 | Partially Supported | Major | Medium |
| C-06 | Al/EuS exchange fields | 1 | Supported | none | High |
| C-07 | 1/d^2 exchange estimate | 2 | Contradicted | Minor | High |
| C-08 | Exchange size matches Bc drop | 3 | Unsupported | Minor | Medium |
| C-09 | Bc drop from magnetic proximity | 3 | Partially Supported | Major | Medium |
| D-01 | Al superconducts on (In,Fe)As | 1 | Supported | none | High |
| D-02 | Design guideline | 2 | Partially Supported | Major | Medium |
| D-03 | Transparent interface expected | 2 | Unsupported | Minor | Medium |
| D-04 | S/F platform (background) | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cottet 2007 | full text | confirmed |
| C-002 | Hao et al. 1991 | abstract | confirmed |
| C-003 | Xiong et al. 2011 | full text | confirmed |
| C-004 | Pettit and Silcox 1976 | abstract | confirmed |
| C-005 | Wang et al. 2020 | abstract | confirmed |
| C-006 | Sarney et al. 2018 | abstract | confirmed |
| C-007 | Hara et al. 2025 | abstract | confirmed |
| C-008 | Vurgaftman et al. 2001 | none | unverified |

## Appendix C: Limits of this review

- Values read from figures carry reading uncertainties of about +/-4 mT (Fig. 2b), +/-0.15 mT (Fig. 2c) and +/-0.01 (Fig. 3d); raw data were not available.
- Several sources were read only as abstracts; [34], [35], [38], [39] and the general references were not opened.
- The InAs elastic constants used to cross-check strain are recalled (C-008).
- The journal version was not compared.
- Novelty claims were not searched exhaustively.
