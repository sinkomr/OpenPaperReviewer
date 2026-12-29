# Review of "Field-direction dependent quasiparticle excitations originating from the gap anisotropy in the Kagome superconductor CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2612.19532v1 |
| Notices on the paper | none found (arXiv landing page opened) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the specific heat of a CsV3Sb5 crystal oscillates six-fold as a magnetic field is rotated in the kagome plane, and reads this as a highly anisotropic, node-like superconducting gap on the vanadium bands. The oscillation itself is well shown. Its link to gap anisotropy is plausible and stands in a weaker form. The main reason for the narrowing is the field-temperature map: the large negative amplitudes that carry the high-field "sign reversal" lie on the upper-critical-field line, where an anisotropy of Hc2 (measured earlier by the same method) produces a signal of that size, and that contribution is not separated; its sign depends on an axis ordering on which the two studies disagree. The one sign reversal clearly inside the superconducting state is small and at 0.1 T. No finding is Critical; eight are Major.

**In plain language.** The experiment sees a small, regular six-fold ripple in how much heat the superconductor can absorb as a magnet is turned around it. That ripple is real and suggests the superconducting "glue" is stronger in some directions than in others. How much stronger, which directions are weakest, and which electrons are involved are not settled by these measurements.

## 2. What the paper establishes

- A six-fold oscillation of the specific heat in the superconducting state, repeated over many fields at 0.3 K (C-01).
- It is not a constant instrumental background: the 4.2 T, 0.60 K and 2.7 K records disfavour that (C-02).
- At 0.1 T the amplitude changes from positive at 0.3 K to small negative values above about 0.7 K, over many repeated points (C-04).
- Hc2 anisotropy alone does not explain the low-field signal (D-01).
- The zero-field specific heat jump is about 1.0 γTc and the data satisfy entropy balance; Ce/T is far above the isotropic BCS curve at low temperature (B-01, B-02).
- Out-of-plane field alignment is documented (A-02). If nodes or deep minima exist, calling them accidental is reasonable (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The high-field sign reversal is entangled with Hc2 anisotropy (C-06, D-02, D-06)

In Fig. 4(a), circles away from the Hc2 curve at 0.5 T and above are positive or within about 0.02 mJ/K² mol of zero (read from circle colours). Values of -0.09 to -0.2 or beyond lie on the curve. The authors' earlier study analysed C(φ) measured in the middle of the transition, at matching conditions such as 1.6 K and 2.2 T, as Hc2 anisotropy, with amplitudes of the size of those circles [C-001]. With Hc2 larger along a, as Fig. 4(a) draws it, that signal is negative, as observed; the direct Hc2 data of the earlier study have the opposite ordering (A-03). Studies of CeCoIn5 and Sr2RuO4 set sign changes near Hc2 apart from the quasiparticle effect [C-005, C-008].

![Fig. 4(a) of the paper: map of the six-fold amplitude](figures/fig4a_crop.png)

*What to look at: the dark blue circles sit on the green Hc2 line; the interior is red to white. From Fig. 4(a) of Obata et al., arXiv:2612.19532v1; cropped.*

The Supplemental Material dismisses Hc2 anisotropy because A6(H) is not linear in H. That rules it out as the only source, not as a part. With |H6/H0| of about 0.5% (measured at 0.5 to 2.2 K, assumed to hold at 0.3 K) and the SM's own expression, the Hc2 term has a magnitude of about 0.055 at 2 T and 0.10 at 3.5 T, against observed 0.128 and 0.077; its sign follows the unresolved ordering. The claimed evidence for vertical node-like structures therefore rests mainly on the 0.1 T reversal, whose negative values (0.01-0.05) are close to the stated ±0.02 reproducibility.

**What would resolve it:** compute the Hc2 term from measured H6(T) and dC/dH, subtract it, and show A6 with errors versus T at several fields, away from Tc(H).

#### I-2: Node-like and highly anisotropic are not quantified (D-04, D-05)

No calculation is fitted to A6(T,H), and no bound on the minimum gap is derived. Gaps with deep finite minima also give oscillations, differing from nodes mainly toward zero field [C-006]; an isotropic gap with anisotropic Fermi velocity can give oscillations at intermediate fields [C-006], although persistence down to 0.1 T disfavours that. Penetration-depth studies report nodeless gaps [C-014, C-015] and ARPES a tiny gap or possible node [C-002]. The supported statement: the low-energy excitations have six-fold anisotropy, most naturally from gap anisotropy with deep minima.

**What would resolve it:** lower temperatures and fields, and microscopic calculations for nodes and finite minima on this Fermi surface.

#### I-3: The node direction and temperature regime are not fixed by these data (D-07)

The paper prefers nodes along a, with 0.3 K already in the "inverse" regime, because ARPES puts the gap minimum there [C-002]. That needs a further sign change below 0.3 K that is not observed. In d-wave theory and in CeCoIn5 the first reversal sits near 0.1-0.2 Tc and the reversed region extends above it [C-003, C-004, C-005]; a positive value at 0.11 Tc turning negative near 0.25 Tc looks more like the paper's first reading (nodes along a*), for those model Fermi surfaces. The constant sign with field at 0.3 K counts somewhat the other way (D-08). There is also a conflict over axes: Fig. 4(a) draws Hc2 larger along a, while the earlier study finds it larger along a* (A-03). If the axes themselves are swapped relative to the ARPES convention, the comparison reverses.

**What would resolve it:** data well below 0.3 K, a calculation for this Fermi surface, and a stated, diffraction-checked axis convention.

#### I-4: The specific heat does not assign the anisotropy to the V bands (E-01, E-02)

The assignment comes from ARPES [C-002]; the calorimetry sums over bands. ARPES does show band-dependent anisotropy, but the supporting sorting of other probes by band does not add to it: one reference finds s-wave behaviour with Sb NQR [C-010] while another of the paper's references finds line nodes with the same probe [C-011].

**What would resolve it:** a multiband calculation of C(φ) using the ARPES gaps and band masses.

## 4. Minor and cosmetic points

- A-01: Laue, CDW and volume-fraction data for the measured crystal are not shown.
- A-03: Hc2 ordering along a and a* in Fig. 4(a) is opposite to ref. [39] (arXiv version read).
- B-03, B-04: the line-node curve has systematic residuals; √H behaviour does not exclude small or multiple gaps. Two-gap s-wave fits exist [C-015].
- Fig. S2 normal-state C/T (≈37.5 mJ/K² mol at 0.2 K) differs from γ in Fig. S1 (≈22.6) with no explanation; how Ce was obtained is not stated.
- D-08: the constant sign of A6(H) at 0.3 K is weak, model-dependent support for the inverse regime.
- B-05: specific heat is bulk sensitive but not free of impurity effects.
- C-03: the two-fold term is not small at 2 T (about 0.14 against A6 = 0.128).
- C-05: values are 2-4 asymptotic errors, not "much larger", and similar to the reproducibility.
- D-03: the statement about an isotropic gap omits Fermi-velocity anisotropy.
- E-03: the two-component argument of [39] also requires a symmetry lowering.
- E-05: a nodal-quasiparticle heat-capacity oscillation was already reported in hexagonal UPd2Al3, the paper's ref. [50] [C-007]. The narrower six-fold statement may hold.
- E-06: no pairing state is clearly excluded.
- SM p. 12: the amplitude A6,Hc2 is written without its minus sign; "Tayler" for Taylor.
- Fig. S3 shows 0.072 at 0.2 T, Fig. 2 gives 0.081 ± 0.011 (within error).

## 6. References

[39] supports the method but orders Hc2 differently. [7] is reported correctly. [44], [45], [3] support the possibility of a reversal but not the paper's choice of regime. [50] runs against the abstract's priority wording. [14], [49], [33] support their use; [29] supports its use (s-wave from Sb NQR); [31], [32], [34] support it in part. Records of the references with DOIs match; ref. 23 carries a publisher correction (background use).

## 7. Methods

Alignment and nulls are sound. A two-axis vector magnet, repeated fields at 0.3 K and entropy balance are strengths. Gaps: fit coefficients and subtractions are not reported; errors are asymptotic only; the Hc2 contribution is not separated; no model is compared with A6(T,H); one crystal; no data statement.

## 8. What would settle the open questions

1. Fix the a/a* axis ordering, subtract the measured Hc2-anisotropy term and redraw the sign map (I-1).
2. Temperature sweeps below 0.3 K at low field (I-3).
3. Microscopic C(φ,T,H) calculations for nodes and finite minima on the ARPES Fermi surface (I-2, I-4).
4. State how the Hc2-line points were measured.
5. Release the angle sweeps and all fit coefficients; repeat on a second crystal.

No finding is Critical. Items 1-3 address the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: six-fold oscillation observed | established |
| D-04: it originates from node-like gap anisotropy | established in part |
| D-05: highly anisotropic bulk gap | established in part |
| D-06: sign change is strong evidence for vertical structures | established in part |
| E-01: at least on the heavy V bands | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample quality | 1 | Cannot Evaluate | Minor | High |
| A-02 | out-of-plane alignment | 1 | Supported | none | Medium |
| A-03 | ordering of Hc2 along a and a* | 1 | Contradicted | Minor | Medium |
| B-01 | size of the jump | 1 | Supported | none | High |
| B-02 | non-exponential Ce/T | 1 | Supported | none | Medium |
| B-03 | line-node fit | 2 | Partially Supported | Minor | High |
| B-04 | √H behaviour as support for line nodes | 2 | Partially Supported | Minor | Medium |
| B-05 | freedom from surface and impurity effects | 1 | Partially Supported | Minor | High |
| C-01 | six-fold oscillation observed | 2 | Supported | none | High |
| C-02 | intrinsic to the superconducting state | 1 | Supported | none | Medium |
| C-03 | the two-fold component is small | 1 | Contradicted | Minor | High |
| C-04 | temperature dependence at 0.1 T | 2 | Supported | none | Medium |
| C-05 | values much larger than fit errors | 1 | Partially Supported | Minor | High |
| C-06 | sign reversal at higher fields | 2 | Partially Supported | Major | Medium |
| D-01 | Hc2 anisotropy is not the sole origin | 2 | Supported | none | Medium |
| D-02 | the oscillation is unrelated to Hc2 anisotropy | 2 | Unsupported | Major | Medium |
| D-03 | an isotropic gap would give no oscillation | 2 | Partially Supported | Minor | Medium |
| D-04 | node-like gap anisotropy is the origin | 2 | Partially Supported | Major | Medium |
| D-05 | the gap is highly anisotropic | 2 | Partially Supported | Major | Medium |
| D-06 | sign change as strong evidence for vertical structures | 2 | Partially Supported | Major | Medium |
| D-07 | nodes along a, with 0.3 K in the inverse regime | 2 | Partially Supported | Major | Medium |
| D-08 | no sign change in H supports the inverse regime | 2 | Partially Supported | Minor | Medium |
| E-01 | anisotropy on the heavy V bands | 2 | Partially Supported | Major | Medium |
| E-02 | band selectivity inferred from the sorting of probes | 2 | Partially Supported | Major | Medium |
| E-03 | two-component order parameter | 2 | Partially Supported | Minor | Medium |
| E-04 | the node-like structure is accidental | 2 | Supported | none | Medium |
| E-05 | first observation in a hexagonal superconductor | 2 | Contradicted | Minor | High |
| E-06 | constraints on the mechanism | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fukushima et al. (ref. 39), arXiv v1; published Nat. Commun. 15, 2888 not reachable (arXiv:2303.11072 https://arxiv.org/pdf/2303.11072v1) | full_text | corrected |
| C-002 | Mine et al. (ref. 7) (arXiv:2404.18472 https://arxiv.org/pdf/2404.18472v3) | full_text | confirmed |
| C-003 | Vorontsov & Vekhter, PRL 96, 237001 (ref. 44) (arXiv:cond-mat/0601126) | full_text | confirmed |
| C-004 | Vorontsov & Vekhter, PRB 75, 224501 (ref. 45) (arXiv:cond-mat/0702225) | full_text | confirmed |
| C-005 | An et al., PRL 104, 037002 (ref. 3) (arXiv:0911.3443) | full_text | confirmed |
| C-006 | Miranović, Ichioka, Machida, Nakai, "How to detect gap nodes of a superconductor by angle-resolved specific heat experiment?" (arXiv:cond-mat/0409371) | full_text | confirmed |
| C-007 | Shimizu et al., PRL 117, 037001 (ref. 50) (doi:10.1103/PhysRevLett.117.037001 (abstract via https://api.openalex.org/works/doi:10.1103/PhysRevLett.117.037001)) | abstract | confirmed |
| C-008 | Kittaka et al., JPSJ 87, 093703 (ref. 14) (arXiv:1807.08909) | abstract | confirmed |
| C-009 | Kittaka et al., JPSJ 82, 024707 (ref. 49) (arXiv:1212.3038) | abstract | confirmed |
| C-010 | Mu et al. (ref. 29) (arXiv:2104.06698) | full_text | corrected |
| C-011 | Feng et al. (ref. 33) (arXiv:2504.01763) | abstract | confirmed |
| C-012 | Hossain et al. (ref. 34) (arXiv:2411.15333) | abstract | confirmed |
| C-013 | Zhao et al. (ref. 31) (arXiv:2102.08356) | abstract | confirmed |
| C-014 | Roppongi et al. (ref. 32) (arXiv:2206.02580) | abstract | confirmed |
| C-015 | Duan et al., "Nodeless superconductivity in the kagome metal CsV3Sb5" (arXiv:2103.11796) | abstract | confirmed |

## Appendix C: Limits of this review

- Values read from plots and circle colours carry reading uncertainty (about ±0.01 mJ/K² mol for colours); no numerical data are available.
- The published version of ref. [39] could not be opened; the arXiv v1 was used, and it may differ.
- Refs. [3] (An) and [44], [45] were read as arXiv versions. Several literature sources were read only as abstracts.
- The sign of the Hc2-anisotropy contribution is not settled: Fig. 4(a) and ref. [39] order Hc2(a) and Hc2(a*) oppositely, and ref. [39]'s own calorimetric axis is ambiguous in sign.
- Ref. [10] was not checked. Record lookups for refs. [3] and [12] were confirmed by Crossref search only.
- The Hc2-term estimate assumes the Hc2 anisotropy measured above 0.5 K also holds at 0.3 K, and a universal g(H/Hc2), as the paper itself assumes.
- Theory comparisons use d-wave, mostly four-fold, models.
- No exhaustive search for earlier six-fold specific-heat oscillations was made.
