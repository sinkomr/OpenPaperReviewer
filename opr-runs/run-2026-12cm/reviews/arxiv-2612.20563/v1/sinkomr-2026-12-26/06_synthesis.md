# Review of "Spin coherence of boron-vacancy centers in atomically-thin hexagonal boron nitride"

| | |
|---|---|
| Paper | arXiv:2612.20563v1 |
| Notices on the paper | none found (arXiv record read 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures spin-echo, decoupled coherence and relaxation times of boron-vacancy (V_B^-) ensembles in thick and few-layer hBN from two neutron doses. The echo data hold up: the four T2 values reproduce from the plotted points, thinning does not shorten the weak-field echo T2 in the low-dose pair, and it doubles it in the high-dose pair. The two general statements are broader than this. "Does not compromise spin coherence" holds for the weak-field echo only, because the thin flake's T1 (about 1.3 µs, much shorter than in thick flakes, as the paper says) then limits coherence under decoupling. "Negligible" surface decoherence amounts to an upper limit of roughly 2 µs^-1, about 0.4 of the nuclear-spin rate of 4.5 µs^-1, from one thin flake per crystal; the paper states no limit.

**In plain language.** The study asks whether a tiny magnetic sensor inside a very thin crystal loses its "memory" faster because the surface is close. For one common test it does not, and in a heavily irradiated sample thinning even helps. But another property of the thin crystal gets much worse, which caps how long the memory can be stretched with more advanced tricks.

## 2. What the paper establishes

- Optically detected resonances with the expected 15N hyperfine structure persist in few-layer flakes (A-02; in narrower form A-01, A-03).
- The stretched-exponential T2 values are reproduced by an independent refit: 194(11), 180(20), 92(7) and 177(9) ns (B-01, C-01, C-03).
- In the S1 thick flake, electron spins add little to the nuclear-bath rate (B-02).
- In the S2 pair, thinning gives about twofold longer T2, through a smaller electron-spin contribution (C-03, C-05). The cluster-expansion curves predict a reduction of the right size from a density matched to the thick flake only (C-07, C-08).
- CPMG reaches about 1.35 µs of free-evolution time at 50 pulses in a few-layer flake (D-01, E-02); T1 there is 1.27 µs (D-03), in line with earlier thin-flake work (D-04).
- No earlier few-layer T2 measurement was found (E-01). The high-field outlook matches the cited calculations (E-03), and the surface explanation is worded tentatively (B-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "coherence is not compromised" result is specific to the weak-field echo (B-03)

The echo T2 at weak field sits near the nuclear-bath limit, so it cannot register slower processes. A few-layer S2 flake has T1 = 1.27 µs (Fig. 4d), which the paper calls much shorter than in bulk-like flakes and identifies as what caps T2 under decoupling (p. 5). Earlier work by the same laboratory found T1 falling from about 13 µs to about 1 µs on thinning [C-001]; the authors' dose study gives about 7.4 µs for a 20 nm flake at the S2 dose [C-002] (a different data set, so the factor of about six is indicative). No T1 or CPMG data are shown for the thick flakes here.

The authors could reply that they define coherence as the echo T2 (pp. 1–2) and that they report the short T1 openly (p. 5), with the conclusion noting that high-field operation would need low temperature to raise T1. The echo statement stands on that reading. The conclusion still says coherence "is preserved" in thin flakes, without restricting it to the weak-field echo or tying the T1 limit to thinning, so the general wording needs the restriction. What would resolve it: T1 and CPMG on thick and thin flakes of one crystal, or wording limited to the weak-field Hahn echo.

#### I-2: Surface decoherence is bounded, not shown to be negligible (B-04)

From Fig. 3a, the thin-minus-thick rate in S1 is 1/180 − 1/194 ns = 0.4 ± 0.7 µs^-1, so anything up to about 1.8 µs^-1 (2σ) is allowed. The S2 thin flake gives a second bound that depends on the assumed nuclear rate: since Γ2,e cannot be negative, Γ2,s ≤ 1/177 − 1/220 ns = 1.1 ± 0.3 µs^-1, or about 1.7 µs^-1 at 2σ (2.1 µs^-1 if the nuclear rate is (240 ns)^-1). The authors could reply that both thin flakes therefore sit close to the nuclear floor. That shows surface dephasing is smaller than the nuclear rate, but up to about 0.4 of it is still allowed, and the paper states no limit. Eq. (1) has no lifetime term, although 1/(2·T1) can reach about 0.4 µs^-1 in a thin flake, and p. 5 lists thermally activated surface magnetic noise (at GHz frequencies, which the echo does not probe) as one possible cause of the short T1. A surface rate near 1 µs^-1 would matter in the high-field regime the conclusion proposes, where the nuclear rate is predicted to fall [C-003]. What would resolve it: a thickness series with several flakes, and a stated upper limit.

## 4. Minor and cosmetic points

- **T1 uncertainty (D-05, contradicted).** Text and Fig. 4d give 1.27(1) µs; the band in Fig. 4c is ±0.10 µs and a refit gives ±0.08–0.10 µs.
- **CPMG time axis (D-01, a note).** The first point is at 8 ns × N, shorter per interval than the ~10 ns π pulse, so pulse time is excluded: about 0.5 µs at N = 50 and 1 µs at N = 100.
- **Saturation (D-02).** Consistent with a T1 limit [C-005][C-006], but the N = 100 point (1.4 ± 0.5 µs) does not resolve it, and the contrast loss is not shown.
- **Few-layer Γ2,e (C-04).** (900 ns)^-1 assumes exactly 220 ns for the nuclear limit; at 194 ns it becomes (2 µs)^-1. The reduction itself survives (factor at least about 4.5 for 200–240 ns assumptions). The bulk-like interval recomputes as (158+22−20 ns)^-1; the paper quotes (160+20−30 ns)^-1.
- **Finite-bath explanation (C-09).** The unchanged defect density is expected, not measured; a changed charge state or density near surfaces is not excluded.
- **Onset thickness (C-06).** In Fig. 3d the rate at 2r3D is already only 55–62% of the thick-slab value.
- **Layer number (A-01).** 4–7 layers here; the group earlier gave 3–5 for the same 3 nm [C-001].
- **"Fully preserved" (A-03).** No thick-flake contrast or linewidth is shown for comparison.
- Stretch exponents, measurement field, flake numbers and thick-flake thickness are not stated.
- Refs. [11] and [19] are the same article; "closed to" (p. 3) should read "close to"; "latice" (p. 2).

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. [18], [37], [45], [27] and [34] support their use (preprint versions read). Ref. [28] supports in part: it gives the low-field nuclear limit as about 200 to 220 ns, without an uncertainty. Ref. [40] supports in part: it states that hBN is expected to be free of traps. 45 of 46 records checked match; [13] differs only in year; [47] was not checked.

## 7. Methods

The echo measurement is sound and reproducible from the figures, and the two-dose design is a useful internal contrast. The gaps are one flake per condition with unstated thicknesses, a nuclear rate taken as exact, no upper limit on the surface rate, no thick-flake T1 or CPMG, an unstated pulse-time convention, and no supplementary information or data statement although an SI is cited three times.

## 8. What would settle the open questions

1. T1, echo and CPMG on several thick and few-layer flakes of each crystal, with thicknesses (resolves I-1 and I-2; the smallest decisive set).
2. A stated upper limit on Γ2,s, ideally where the nuclear rate is suppressed.
3. The nuclear rate for h10B15N at the measurement field, with its uncertainty propagated.
4. CPMG contrast and T2 at more N, with the time convention stated.
5. The SI, simulation inputs and data; the corrected T1 uncertainty.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: thinning does not compromise coherence | established in part |
| B-04: surface proximity has negligible impact | established in part |
| C-03: twofold longer T2 in the S2 thin flake | established |
| C-05: thinning can enhance coherence via electron-spin suppression | established |
| D-01: CPMG reaches about 1.3 µs | established |
| E-02: microsecond coherence near the surface | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 4–7 layers | 1 | Partially Supported | Minor | Medium |
| A-02 | 15N hyperfine structure | 1 | Supported | | High |
| A-03 | optical response fully preserved | 2 | Partially Supported | Minor | High |
| B-01 | S1 T2 values | 1 | Supported | | High |
| B-02 | electron spins negligible in S1 | 2 | Supported | | Medium |
| B-03 | coherence not compromised | 2 | Partially Supported | Major | Medium |
| B-04 | surface impact negligible | 2 | Partially Supported | Major | Medium |
| B-05 | smooth surface explanation | 1 | Supported | | Medium |
| C-01 | S2 thick T2 | 1 | Supported | | High |
| C-02 | irradiation defects cause it | 1 | Supported | | Medium |
| C-03 | twofold longer T2 | 2 | Supported | | Medium |
| C-04 | extracted Γ2,e values | 2 | Partially Supported | Minor | High |
| C-05 | thinning enhances coherence | 2 | Supported | | Medium |
| C-06 | onset below 2r3D | 2 | Partially Supported | Minor | High |
| C-07 | nuclear rate unchanged above monolayer | 1 | Supported | | Medium |
| C-08 | simulation agrees with measurement | 2 | Supported | | Medium |
| C-09 | finite-volume explanation | 2 | Partially Supported | Minor | Medium |
| D-01 | CPMG 1.3 µs | 2 | Supported | | Medium |
| D-02 | saturation set by T1 | 2 | Partially Supported | Minor | Medium |
| D-03 | T1 = 1.27 µs | 1 | Supported | | High |
| D-04 | earlier T1 work | 1 | Supported | | High |
| D-05 | T1 uncertainty 0.01 µs | 1 | Contradicted | Minor | High |
| E-01 | few-layer T2 unexplored | 2 | Supported | | Medium |
| E-02 | microsecond coherence near surface | 2 | Supported | | Medium |
| E-03 | high-field prediction | 1 | Supported | | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Durand et al. 2023 [18] | full_text (preprint) | confirmed |
| C-002 | Lacaze et al. 2026 [37] | full_text | confirmed |
| C-003 | Tárkányi and Ivády [28] | full_text (preprint) | confirmed |
| C-004 | Haykal et al. 2022 [25] | full_text (preprint) | confirmed |
| C-005 | Rizzato et al. 2023 [27] | full_text (preprint) | confirmed |
| C-006 | Bar-Gill et al. 2013 | full_text (preprint) | confirmed |
| C-007 | Florez and Suárez Morell [45] | full_text | confirmed |
| C-008 | Lee et al. [29] | full_text (preprint) | confirmed |
| C-009 | Romach et al. 2015 [34] | full_text (preprint) | confirmed |
| C-010 | Dean et al. 2010 [40] | full_text (preprint) | confirmed |
| C-011 | Clua-Provost et al. 2023 [31] | full_text (preprint) | confirmed |
| C-012 | Robertson et al. 2023 [14] | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- The supplementary information cited in the paper was not supplied; the arXiv record lists no ancillary files and no published version was found. Simulation details were not checked.
- Published versions were not opened where a preprint is noted; only passages bearing on the cited use were read.
- Most references were checked for their records only; [47] not at all. Refs. [30], [38], [39], [41], [42] were not opened, and no finding rests on them.
- No raw data: refits use marker positions from the figure's vector graphics and the plotted error bars.
- The novelty check (E-01) rests on two web searches.
