# Review of "Modulation of the Nernst Thermoelectrics by Regulating the Anomalous Hall and Nernst Angles"

| | |
|---|---|
| Paper | arXiv:2607.00401v1 (published as Adv. Sci. 12, 2411702 (2025), doi:10.1002/advs.202411702) |
| Notices on the paper | none found (arXiv listing; Crossref record of the published article) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures resistivity, Hall, Seebeck and Nernst coefficients on Co3−xFexSn2S2 (x = 0 to 0.20) and reports that the anomalous Nernst conductivity (ANC, α_yx) rises from 1.59 to 2.9 A m⁻¹ K⁻¹ at x = 0.15 because Fe reverses the sign of the anomalous Nernst angle so that it adds to the Hall angle. The sign reversal, the larger α_yx in these crystals and an approximately T ln T form from 40 to 140 K are shown by the data, as is the decomposition of α_yx into Hall and Nernst terms. The claim of a scheme for optimizing Nernst thermoelectrics holds only for the conductivity α_yx: on the paper's own figures the Nernst voltage per kelvin and the power factor S_yx²/ρ fall with doping. The intrinsic-origin argument is not established: the quantitative agreement claimed with calculations does not hold, and the scattering contribution to α_yx is not separated.

**In plain language.** Some magnets produce a sideways voltage when heated from one side. The authors add a little iron to one such magnet and find that a derived quantity describing this effect gets larger. The voltage itself, which is what a device would use, gets smaller. The explanation offered, that it all follows from the material's electronic structure, has not been tested well enough.

## 2. What the paper establishes

- The Nernst signal of these crystals reverses sign between x = 0.05 and 0.10, with temperature-dependent crossings at x = 0.05 and 0.20, shown directly in field loops (A-05, A-06).
- α_yx equals a Peltier factor times the sum of the two angle tangents; this is an identity, written out with its prefactor on p. 8 (C-01).
- A large anomalous Hall response, consistent across figures (A-04), and transition temperatures in line with earlier work (A-01).
- The decomposition of α_yx into Hall and Nernst terms adds up; at x = 0 they oppose, at x ≥ 0.10 they add (B-04, C-07).
- α_yx stays large over a wider temperature range with doping (B-02).
- α/T is close to linear in ln T from 40 to 140 K in all five samples, on my refit of Fig. 2a (D-03).
- The Mott-relation curve matches the calculated AHC (D-07). The disagreement with an earlier Fe-doping study is reported (A-08).
- Sound practice: one crystal used for all four coefficients, field swept both ways, component terms and raw loops shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Optimizing Nernst thermoelectrics" is shown for α_yx only; the Nernst signal falls (E-04, E-05)

A Nernst device in open circuit delivers E_y = S_yx ∇_x T. From Fig. 1f the largest |S_yx| is 2.85 µV/K (x = 0, 80 K) and 1.8 µV/K (x = 0.15, 40 K). With ρ_xx from Fig. 1c (read, ±10 µΩ cm), S_yx²/ρ is about 6.6 × 10⁻⁶ W m⁻¹ K⁻² against at most 1.6 × 10⁻⁶: about four times lower. Since S_yx ≈ ρ_xx α_yx − S_xx tanθ_H (in the paper's sign convention), a larger α_yx need not mean a larger S_yx: at x = 0.15 and 80 K, 6.6 µV/K minus 5.2 µV/K leaves about 1.4 µV/K. Thermal conductivity was not measured; for x = 0.15 to match x = 0 at 80 K it would have to be about eight times lower. The statement of "great potential for optimizing the transverse thermoelectric merit" is not supported: no κ or zT is given, and the measured parts of the merit move the wrong way (E-05). The abstract's scheme holds for raising α_yx (E-04).

![Fig. 1f: anomalous Nernst signal against temperature for five Fe contents](figures/fig1f_nernst_signal.png)

*What to look at: the largest magnitude belongs to x = 0 (light blue). From Fig. 1f of Lyu et al., arXiv:2607.00401; CC BY 4.0; cropped and enlarged.*

#### I-2: The 82 % enhancement rests on one crystal per composition (B-01)

The arithmetic is right for 1.59; the text and Fig. 3a also give 1.63 (78 %). There are no uncertainties. Other undoped crystals reach about 1.9 (Guin et al.) and 1.6–2.55 (Ding et al., five crystals), so the baseline is at the low end [C-001, C-002]. (A published value near 11, Yang et al., is disputed by Ding et al. as an arithmetic error [C-003, C-001].) What stands: in this batch the largest |α_yx| rises from about 1.6 to 2.9.

#### I-3: The angle-tuning rule rests on one series, and the survey behind it cannot be traced (C-06, C-08, E-02)

α_yx = σ_xx S_xx (tanθ_H + tanθ_N) follows from the definitions (C-01, Supported as an identity). The prefactor differs between crystals (about 11 to 17 A m⁻¹ K⁻¹ at 150 K), so making the signs agree does not by itself fix the size of α_yx. Fe changes the prefactor and both angles at once; x = 0.20 has the same signs and a similar sum as x = 0.15 and a smaller maximum (C-08). The Nernst-angle reversal is measured, but "intrinsically" is untested, and another group's Fe-doped crystals keep the Nernst sign [C-004] (C-06). Fig. 5 shows opposite signs in 8 of 13 literature entries without stating temperatures or how differing sign conventions were unified (E-02).

#### I-4: The intrinsic origin and the chemical-potential mechanism are not established (D-05, D-06, D-08, D-09, D-10)

- The logarithmic form is compatible with intrinsic origin but does not exclude other terms; no dependence on scattering is tested (D-05).
- In Fig. 3c the doped data reach about +6 × 10⁻² A m⁻¹ K⁻² at 40 K against calculated curves within ±3.1 × 10⁻², with slopes up to five times steeper: "strikingly consistent in magnitude" is contradicted (D-06).
- In Fig. 3e the hole-side calculated α at 50 K peaks near 1.45 A m⁻¹ K⁻¹; Fig. 3f has 2.72 at x = 0.15. No energy within ±0.5 eV gives +2.7. At x = 0 the calculated temperature trend is opposite to the measured one (D-08).
- α_yx is never split into intrinsic and extrinsic parts, although the paper's own split of the AHC finds extrinsic terms dominant, and the Hall term is about 80 % of α_yx at x = 0.15, 80 K (D-09).
- No µ is calculated or measured for any x (D-10).

![Fig. 3c and 3d: measured and calculated alpha over T, and the Mott-relation curve](figures/fig3cd_theory.png)

*What to look at: in panel c (left) the doped data lie far above the calculated lines (filled squares). From Fig. 3c,d of Lyu et al., arXiv:2607.00401; CC BY 4.0; rotated and cropped.*

Resolution: µ(x) fixed independently (ARPES or quantum oscillations), calculated curves at those values, and crystals of different disorder at fixed x.

#### I-5: Two general statements lack support (D-12, E-06)

"Intrinsic ANC … more robust than AHC" under chemical-potential shifts is undefined, and on its plain reading the data show the opposite sensitivity: α_yx reverses with doping while the AHC does not; the intrinsic part of α_yx that the sentence names is never separated (D-12). "Broadly applicable, regardless of" mechanism is asserted from one series (E-06).

## 4. Minor and cosmetic points

- The single-Weyl-node picture of Fig. 4e identifies no node or Δ. Weyl points of undoped Co3Sn2S2 are reported about 60 meV above E_F [C-004, C-005], so hole doping cannot carry E_F from above those nodes to below them. The paper calls the model a simplified representation (p. 8) and its Conclusion does not rest on it (D-11).
- p. 8 says tanθ_N changes from negative to positive and tanθ_H is positive; Fig. 4c,d and the caption show the reverse (C-04, C-05). The published text keeps both.
- "All" α/T curves follow −ln T: x = 0 has a positive slope (D-04).
- Extrinsic AHC does not rise gradually; it falls at x = 0.15 (D-01). x = 0.20 is not separated (D-02).
- The intro's 3–4 A m⁻¹ K⁻¹ is not what Refs. [5, 8, 9] report (B-05). Ref. [8] reports disorder raising the Nernst signal, not the ANC (B-06).
- Sondheimer cancellation is between the Peltier and Hall angles (C-02).
- The x = 0 curve differs from Ref. [8] by up to about 1.1 A m⁻¹ K⁻¹ (A-07).
- The optimum at x = 0.15 is not resolved from crystal scatter (B-03). The sum of angles does not grow monotonically (C-03).
- Negative S_xx does not show that electrons are the majority (A-02); |S_xx| at 300 K does not rise monotonically (A-03).
- Fig. 5's Co2MnGa Nernst angle (≈ 0.6) is about three times the cited value (0.2) (E-03).
- The AHC formula's prefactor should be e²/ħ (D-13). SI Eq. (S4) has a sign error. Figures label S_xy where the text says S_yx.
- Ref. [22] duplicates [23] and is not an ARPES paper. The Fig. 5 caption carries an editing note in Chinese and the label "YbMnB2" (the published version removes the note).

## 6. References

Of the sources checked: the Fe-doping study [31] and the effective-model paper [37] (for the model rule) are used fairly. Ref. [8] supports the shape of the x = 0 curve but not the 3–4 value or the disorder statement. Refs. [5] and [9] do not give 3–4. Ref. [17] supports a logarithmic form at chosen µ, not agreement with the doped data. Ref. [36] describes a different pair of angles. Refs. [10] and [40] give angle values different from some Fig. 5 bars. Ref. [9]'s peak of about 11 A m⁻¹ K⁻¹ is disputed by Ref. [8] as having added the two terms of α instead of subtracting them. No MnBi angle values were found in the preprint of Ref. [16]. Most other references were checked only as records.

## 7. Methods

Sound: one crystal for all coefficients, both field polarities, raw loops in the SI, decomposition that adds up. Gaps: no uncertainties or replicates; contact geometry not given; fit ranges and parameters not given; no µ(x) for the calculation; text, caption and source mismatches; no data statement in the preprint (the published version offers data on request); the arXiv version lacks the SI it cites.

## 8. What would settle the open questions

There are no Critical findings; in order of weight:

1. Report S_yx, S_yx²/ρ and κ (zT_N) against x (I-1).
2. Measure two or three crystals each at x = 0 and 0.15, with propagated uncertainties (I-2).
3. Separate intrinsic and extrinsic α_yx using crystals of varied disorder at fixed x (I-4).
4. Fix µ(x) independently and overlay calculated on measured α(T) (I-4).
5. Test the angle rule on a second series chosen in advance (I-3, I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: maximum ANC up 82.4 % | established in part |
| C-01: ANC directly related to the sum of angles | established |
| C-06: Hall sign stable, Nernst sign intrinsically tunable | established in part |
| C-08: ANC optimized by aligning the angles | established in part |
| D-03: T ln T form, 40–140 K | established |
| D-05: intrinsic origin suggested | established in part |
| D-09: ANC mainly intrinsic | established in part |
| D-10: Fe lowers µ, reversing the Nernst angle | established in part |
| E-02: opposite signs common | established in part |
| E-04: scheme for Nernst thermoelectrics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Curie temperatures agree with earlier work | 1 | Supported |  | High |
| A-02 | Negative Seebeck coefficient means electrons dominate | 1 | Partially Supported | Minor | Medium |
| A-03 | Seebeck coefficient enhanced near room temperature with Fe | 1 | Partially Supported | Minor | High |
| A-04 | Large anomalous Hall response | 1 | Supported |  | High |
| A-05 | Nernst signal changes sign with Fe content | 2 | Supported |  | High |
| A-06 | Sign change with temperature at x = 0.05 and 0.20 | 2 | Supported |  | High |
| A-07 | Undoped result consistent with Ref. [8] | 1 | Partially Supported | Minor | High |
| A-08 | Disagreement with Liu et al. on Fe doping | 1 | Supported |  | High |
| B-01 | Maximum ANC enhanced by 82.4 % | 2 | Partially Supported | Major | High |
| B-02 | ANC stays large over a wider temperature range | 1 | Supported |  | High |
| B-03 | Optimum at x = 0.15 | 2 | Partially Supported | Minor | Medium |
| B-04 | Second term turns positive and raises the total | 1 | Supported |  | High |
| B-05 | Literature value 3–4 A m⁻¹ K⁻¹ for Co3Sn2S2 | 1 | Contradicted | Minor | High |
| B-06 | Ding et al. found disorder raises the intrinsic ANC | 1 | Contradicted | Minor | High |
| C-01 | ANC magnitude directly related to the sum of the angles | 2 | Supported |  | Medium |
| C-02 | Sondheimer cancellation | 1 | Contradicted | Minor | High |
| C-03 | The sum is small when undoped and grows with Fe | 1 | Partially Supported | Minor | High |
| C-04 | Nernst angle goes from negative to positive | 1 | Contradicted | Minor | High |
| C-05 | Hall angle consistently positive | 1 | Contradicted | Minor | High |
| C-06 | Hall-angle sign stable, Nernst-angle sign intrinsically tunable | 2 | Partially Supported | Major | High |
| C-07 | Opposite signs cancel in the undoped crystal | 1 | Supported |  | High |
| C-08 | Optimizing the ANC by making the angles act together | 2 | Partially Supported | Major | Medium |
| D-01 | Extrinsic AHC increases gradually | 1 | Contradicted | Minor | High |
| D-02 | Extrinsic part dominant for x ≥ 0.1 | 2 | Partially Supported | Minor | Medium |
| D-03 | T ln T form from 40 to 140 K in all samples | 2 | Supported |  | High |
| D-04 | All curves follow −ln T | 1 | Contradicted | Minor | High |
| D-05 | The scaling suggests an intrinsic origin | 2 | Partially Supported | Major | Medium |
| D-06 | Ref. [17] calculations strikingly consistent with the data | 2 | Contradicted | Major | Medium |
| D-07 | Mott-relation α/T changes sign as µ is lowered | 1 | Supported |  | High |
| D-08 | Experiment highly consistent with the calculated ANC | 2 | Contradicted | Major | High |
| D-09 | ANC confirmed to be mainly intrinsic | 2 | Partially Supported | Major | Medium |
| D-10 | Fe hole doping lowers µ, reversing the Nernst angle | 2 | Partially Supported | Major | Medium |
| D-11 | Effective Weyl node: Δ and Berry curvature change sign | 2 | Unsupported | Minor | Medium |
| D-12 | Intrinsic ANC more robust than AHC against µ shifts | 2 | Unsupported | Major | Medium |
| D-13 | AHC formula | 1 | Contradicted | Cosmetic | High |
| E-01 | Methods to optimize the Nernst effect remain limited | 1 | Supported |  | Medium |
| E-02 | Opposite signs of the two angles are widespread | 2 | Partially Supported | Major | Medium |
| E-03 | Fig. 5 shows the literature angles | 1 | Contradicted | Minor | Medium |
| E-04 | A scheme for optimizing Nernst thermoelectrics | 2 | Partially Supported | Major | High |
| E-05 | Great potential for transverse thermoelectric merit | 2 | Unsupported | Major | High |
| E-06 | Method broadly applicable whatever the mechanism | 2 | Unsupported | Major | High |
| E-07 | Nernst measurements could help uncover topology | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al., PRX 9, 041061 (2019), read as arXiv:1907.05565v1 | full_text | confirmed |
| C-002 | Guin et al., Adv. Mater. 31, 1806622 (2019), arXiv:2003.11327v1 | full_text | confirmed |
| C-003 | Yang et al., PRMaterials 4, 024202 (2020), arXiv:1811.03485v2 | full_text | confirmed |
| C-004 | Liu et al., JPCM 35, 375501 (2023), arXiv:2303.08715v2 | full_text | confirmed |
| C-005 | Minami et al., PRB 102, 205128 (2020), arXiv:2008.12737v1 | full_text | confirmed |
| C-006 | Shen et al., AFM 30, 2000830 (2020), arXiv:2007.08268 | full_text | confirmed |
| C-007 | Wang et al., PRB 64, 224519 (2001), arXiv:cond-mat/0108242 | full_text | confirmed |
| C-008 | Sakai et al., Nat. Phys. 14, 1119 (2018), arXiv:1807.04761v1 | full_text | confirmed |
| C-009 | Xu et al., Nano Lett. 19, 8250 (2019), arXiv:1910.13617v1 | full_text | confirmed |
| C-010 | Zhang et al., arXiv:2409.09709v1 | full_text | confirmed |
| C-011 | Asaba et al., Sci. Adv. 7, eabf1467 (2021), arXiv:2104.09060v1 | full_text | confirmed |
| C-012 | He et al., Joule 5, 3057 (2021), arXiv:2009.02211v3 | full_text | unverified |
| C-013 | Lyu et al., Adv. Sci. 12, 2411702 (2025): published version and Supporting Information | full_text | confirmed |
| C-014 | Correction to Ref. [42], doi:10.1002/adma.202312411 (record only) | metadata | unverified |
| C-015 | Yin et al., Nat. Phys. 15, 443 (2019), Ref. [22]; abstract of arXiv:1901.04822 | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from embedded images; Fig. 2 was digitized. Reading uncertainties are about ±0.05 A m⁻¹ K⁻¹, ±0.1 µV/K and ±10 µΩ cm. No raw data were available.
- The Supporting Information is that of the published version, which may differ from what accompanied the preprint.
- The cited sources were read as preprints (Ref. [22] as an abstract only); their published versions were not opened. The published version of the reviewed paper itself was read.
- Fig. 5's relative signs were not traced to all its sources, and its MnBi values were not checked.
- Most background references were checked for their record only. Refs. [32], [33] (TYJ) and [35] (Sondheimer) were not opened.
- I did not rerun the DFT. The Fig. 5 values were checked only against Refs. [10], [12], [40] (and [16] was searched).
- The arXiv abstract page was read through a fetch helper that paraphrased the abstract; the PDF abstract was used.
