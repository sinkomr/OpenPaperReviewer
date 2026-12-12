# Review of "Interplay of field-induced magnetic phases and magneto-transport properties in the kagome antiferromagnet TbTi3Bi4"

| | |
|---|---|
| Paper | arXiv:2611.38990, version v1 (supplementary material: arXiv ancillary file, Figs. S1–S6) |
| Notices on the paper | none found; a journal version (J. Phys.: Condens. Matter, doi:10.1088/1361-648x/aec82c, 2026-12-10) exists and was not compared |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 9 of the 11 sources used by this review were opened and confirmed; 2 (C-008, C-011) are bibliographic records only and are marked unverified where they are used. No verdict of Contradicted and no Critical severity rests on them.

## 1. Summary

The paper reports magnetization, ac susceptibility, specific heat, resistivity, magnetoresistance and Hall data on single crystals of the Ising-like kagome antiferromagnet TbTi3Bi4, and claims that its two field-induced metamagnetic transitions (MMTs) along [100] are "fundamentally distinct": only the second (1/3 → 2/3 plateau) shows frequency-dependent ac susceptibility, which the authors call slow spin relaxation, and a peak in the Hall resistivity at the same field is said to corroborate this and to point to a domain-wall or spin-texture contribution to the anomalous Hall effect. The static phase diagram, the first-order character of the MMTs, the MR and Hall anomalies at the transitions, and the contrast between a frequency-independent χ″ peak at 1.5 T and a frequency-shifting one at 2.7 T, reproduced on two crystals, all hold. What does not hold is the step from that contrast to a different mechanism (D-07, D-08), the critical-slowing-down parameters (D-04, D-05), and the transport side of the headline: the Hall peak is produced in the paper's own model from the size and sign of the M and ρ steps, with no domain-wall term and with hand-set, nearly cancelling coefficients, so it neither confirms the slow dynamics (E-08) nor shows a domain-wall origin (E-07). The single most important reason is that the ac and Hall data meet only in being "at the second MMT"; nothing links them.

**In plain language.** In a magnetic metal whose magnetization rises in two sudden steps as the field is increased, the authors find that only the second step responds sluggishly to an oscillating field. That observation is solid within the narrow range of frequencies measured. Their further claims, that the two steps are fundamentally different and that an electrical (Hall) signal at the second step confirms it and comes from magnetic domain walls, go beyond the data: the Hall signal can be explained by the size of the step alone, and no domain walls were observed.

## 2. What the paper establishes

- **Static phases.** Along [100] two first-order MMTs to a 1/3 and a 2/3 plateau and to saturation, with hysteresis in field and temperature, near-linear magnetization along [010] and [001], TN ≈ 20.4 K and the full R ln 13 magnetic entropy (C-01, C-02, C-03, C-05, C-06, C-09, C-12, B-01). These reproduce [11]–[13] (C-04), which the paper cites.
- **ac susceptibility contrast.** With a dc field of 1.5 T the χ″ peaks do not move over 13–603 Hz (D-02); at 2.7 T the lower χ″ peak moves from ≈ 6.3 to 7.5 K over the same window while an internal peak in the same trace does not (D-03), and both results are reproduced on a crystal from an independent batch (D-10). This is the paper's new and well-documented observation, and the internal control is a good design.
- **Transport at the MMTs.** Hysteretic MR jumps at both transitions (E-01), an odd-in-field Hall spike near ±3 T at 2–6 K (E-04), R0 of the right magnitude (E-05), positive, non-saturating MR for H ∥ [010] (F-01), violation of Kohler's rule and collapse under extended Kohler scaling (F-02, F-03). Together they show a strong coupling of the field-induced phases to transport (G-02).
- **Novelty.** None of the opened prior TbTi3Bi4 studies ([11]–[13], [15]) report frequency-dependent ac susceptibility at the MMTs (G-01).

## 3. Main problems

### 3.1 Critical

#### E-07: the domain-wall or spin-texture origin of the anomalous Hall response is not tested

Claims: E-07 (headline; Abs-7), with E-06 and E-09. The paper states that the Hall response "likely has a significant extrinsic, domain-wall-related or spin texture related component" (Sec. 3.5, p. 9). The two arguments offered are the coincidence of the Hall spike with the field of the slow ac dynamics, and the analogy to GdTi3Bi4 [58]. No domain imaging, sample-size dependence or Hall relaxation measurement is made. The model used for the Hall data (E-06) contains no domain-wall term: its α term is ordinary skew scattering, and if the model reproduces the spike, it shows that no extra term is needed. The SM places σyy in the "intrinsic or scattering-independent regime", in tension with "significant extrinsic". In [58] (C-004, opened), the spikes appear only in micron-sized flakes of a different compound, while bulk crystals show jumps, and domain walls were imaged there at both MMTs. [13] (C-003, opened) had already proposed domain walls for the TbTi3Bi4 spikes, without imaging. Resolution: MFM or Kerr imaging across the second MMT, and the Hall spike measured on samples of different size, as in [58].

### 3.2 Major

#### D-07, D-08: "fundamentally distinct" transitions rest on one frequency window

The contrast in D-02/D-03 is real, but it is a peak shift over 13–603 Hz in temperature sweeps at two fixed fields. The first MMT also shows a χ″ peak, i.e. dissipation (D-01, D-08), so non-equilibrium dynamics are not absent there; it may simply relax outside the window. No χ(H) at fixed temperature, no amplitude dependence and no dc relaxation compare the two boundaries directly (Topic 2 in 05_methods.md). The established statement is narrower: different low-frequency ac dynamics at the two boundaries, in two crystals. In addition, the 2.7 T and 2.8 T dM/dT traces of Fig. 4(d) are identical point for point although the M(T) data of Fig. 2(d) differ (D-09), which needs explaining. Resolution: χ(f, H) over a wider window (e.g. 0.1 Hz–10 kHz) through both MMTs at the same temperatures, with dc relaxation after field steps.

#### D-04, D-05: the critical-slowing-down parameters are not meaningful (Minor, but they carry the "slow relaxation" wording)

Fitting the paper's own Fig. 4(e) points gives Tf/Tg − 1 = 0.93–1.30, far from the critical region; Tg = 3.2 K is given without uncertainty, so the quoted uncertainties omit its correlation with τ0 and zν, and τ0 = 5.4 ms lies far outside the 10⁻¹³–10⁻⁷ s ranges compiled in [48] (C-005), which also warns that the parameters depend on the choice of Tg. An Arrhenius fit of the same points gives Ea/kB ≈ 149 K and τ0 ≈ 4×10⁻¹³ s, an ordinary attempt time; the Mydosh parameter is Ω ≈ 0.11. Slow (ms) relaxation follows from the peak shift itself; the "large τ0" is a fit artefact (Topic 3).

#### E-06: the Hall model reproduces the spike only through hand-set, nearly cancelling terms

The model ρA = (αρ + βρ²)M uses separately measured M (MPMS) and ρ (PPMS) with α and β set by hand. Recomputed with Msat = 39.7 emu/g, the α and β terms in the field-polarized state are +0.116 and −0.113 µΩ cm, nearly cancelling; the spike of ≈ −0.13 µΩ cm appears only in the narrow field interval where M has saturated but ρ has not yet dropped, so it depends on the field alignment of the two instruments. The model's ρA in the polarized state (≈ 0.003 µΩ cm) is far below the ≈ 0.055 µΩ cm implied by the SM's σA ≈ 2300 S/cm, and [13] (C-003) reports anomalous Hall conductivities of 6.7×10⁴–1.5×10⁵ Ω⁻¹ cm⁻¹, about 30–65 times the SM value. The established statement: a conventional AHE form can produce a spike of the observed size given these steps. Resolution: a fit with free α, β and reported uncertainties, on M and ρ measured in the same mount.

#### E-08, G-03: the Hall peak does not independently confirm the slow dynamics

The Hall spike is a dc field sweep at 2 K; the ac shift is in temperature sweeps at 2.7 T around 6–7.5 K. The second MMT also has the larger magnetization jump (≈ 5.3 against ≈ 2.7 µB/f.u.) and a larger, opposite-signed resistivity jump, and in the paper's own model (E-06) those steps generate the spike without reference to dynamics. The first MMT shows a hysteretic Hall slope change, not a spike. Hence E-08 holds only as a coincidence in field, and the headline G-03 ("detectable through the coupling between magnetic and transport properties") holds only in the narrower form of D-07 (G-03 is blocked by E-08 for its transport part; G-04 and G-05 fail for the same reason). Resolution: Hall resistivity versus sweep rate and its time relaxation at ~2.9 T, at 6–7 K where ac shows slow dynamics.

## 4. Minor and cosmetic points

- A-02: (00l) XRD only fixes the plate normal; single-crystal character rests on Laue and anisotropy. A-01: the competing phase Tb2−xTi6+xBi9 reported in [12] (C-002) is not excluded explicitly.
- B-02: the weak upturn below 7 K has no Cp or ρ anomaly; [12] places a second transition at 3 K, not discussed.
- B-03: the anisotropy ratio ≈ 0.85 at 2 K is ≈ 0.83 also at 25–80 K above TN, so it does not indicate moment orientation.
- B-04, B-05: n > 2 and the quasi-linear ρ above TN are shown; the magnon and electron–phonon origins are not tested; ρxx has n ≈ 1.63 above TN.
- C-04: differences from [11]–[13] in TN, the second transition and saturation moment are not discussed. C-07: competing interactions are inferred, not analysed.
- C-08: Cp and M(T) boundaries are offset by 1–2.5 K in opposite directions, consistent with ~0.1–0.2 T field offset; no Cp anomaly at the 1/3→2/3 boundary at 2.7 T.
- C-10: γT is 1.6–3.2% of Cp over 80–200 K, below the stated ±4% accuracy, so γ ≈ 30 mJ/mol K² is not determined. C-11: the R ln 3 above TN is not visible in Fig. 5(b).
- D-06: domain or phase-front dynamics is consistent; spin textures have no evidence. D-11: at 2.8 T the amplitude, not clearly the peak position, depends on frequency.
- E-02: Fig. 6(a) shows ≈ 10–12% MR on the 1/3 plateau, not 15%. E-03: Fermi-surface reconstruction is not excluded.
- F-03, F-04, F-05: the carrier-density meaning of the extended Kohler factor, non-compensation from m ≈ 1, and the origin of the non-linear Hall above TN are not tested.
- References: [50] gives PRB 94, 064418, which is Qian et al. on Cu2OSeO3 (C-011, record only); [39] has a diacritic error in the author name.
- Data: no numerical data are deposited; uncertainties are not given for most derived quantities (Topic 7).

## 6. References

Seven deep-dives were made (04_references/). [11] (C-001) supports R ln 13 and the plateau sequence; [12] (C-002) and [13] (C-003) support the static phases and transport anomalies and show that the MR, Hall spike and a domain-wall interpretation were already reported for TbTi3Bi4; [58] (C-004) supports its use only in part, since its spikes are in flakes of GdTi3Bi4 and domain walls appear at both MMTs; [48] (C-005) supports the fitting forms but its benchmarks put the paper's τ0 far out of range; [56] and [57] (C-006, C-007) support the AHE decomposition in part, with stated caveats about multiband extraction. [39] (C-008) could not be opened. Uncited relevant point: [13] already attributes the TbTi3Bi4 Hall spikes to domain walls and reports a much larger AHC.

## 7. Methods

Samples: flux growth and EDX are standard; the competing phase is not checked by powder XRD (Topic 1). ac protocol: frequency window, ac amplitude and the internal control peak are good practice; amplitude dependence and χ(H) are missing (Topic 2). τ fit: see 3.2 (Topic 3). Cross-instrument consistency: Cp, MPMS and PPMS boundaries differ by up to 0.2 T-equivalent (Topic 4). Hall decomposition: antisymmetrization is implied by the odd field dependence but not stated; model coefficients are hand-set (Topic 5). Specific heat: the Debye–Einstein fit and the R ln 13 entropy are sound; γ is not resolved (Topic 6). Data and uncertainty: no deposited data, few error bars (Topic 7).

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** MFM or Kerr imaging across the second MMT, and the Hall spike on samples of different size or thickness (E-07).
2. χ(f, H) over 0.1 Hz–10 kHz through both MMTs at 2–8 K, with ac-amplitude dependence and dc relaxation after field steps (D-07, D-08, G-03).
3. Hall resistivity versus field-sweep rate and its relaxation after stopping at ~2.9 T, at 6–7 K (E-08).
4. A fit of the Hall data with free α and β and their uncertainties, on M and ρ measured in the same mount (E-06).
5. An Arrhenius or Vogel–Fulcher fit, and the power-law fit with Tg uncertainty and the covariance reported (D-04, D-05).
6. The separately derived 2.7 T and 2.8 T dM/dT curves (D-09), and deposition of the numerical data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: two step-like MMTs and a 1/3 plateau for H ∥ [100] | established |
| D-02: no frequency dependence at 1.5 T | established |
| D-03: frequency-dependent χ″ peak at 2.7 T | established |
| D-07: the two MMTs are fundamentally distinct | established in part |
| D-08: only the second MMT shows slow dynamics | established in part |
| E-01: hysteretic MR jumps at the MMTs | established |
| E-04: Hall peak near the second MMT | established |
| E-06: AHE model reproduces the Hall peak | established in part |
| E-07: domain-wall or spin-texture AHE component | not established |
| E-08: Hall peak confirms the distinct second MMT | established in part |
| F-01: positive non-saturating MR for H ∥ [010] | established |
| F-02: Kohler's rule violated | established |
| F-03: extended Kohler scaling holds | established |
| G-02: strong coupling of magnetic phases and transport | established |
| G-03: similar steps of distinct character, detectable in transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals are TbTi3Bi4 | 1 | Supported | — | Medium |
| A-02 | (00l) XRD confirms single crystal | 1 | Partially Supported | Minor | High |
| B-01 | TN ≈ 20.4 K | 1 | Supported | — | High |
| B-02 | Upturn below 7 K: different order | 2 | Unsupported | Minor | Medium |
| B-03 | ρ anisotropy 0.85 indicates moment orientation | 1 | Unsupported | Minor | Medium |
| B-04 | n > 2 below TN: magnon scattering | 1 | Partially Supported | Minor | Medium |
| B-05 | Quasi-linear ρ above TN: electron–phonon | 1 | Partially Supported | Minor | Medium |
| C-01 | Two MMTs and 1/3 plateau for H∥[100] | 1 | Supported | — | High |
| C-02 | Near-linear M for [010], [001] | 1 | Supported | — | High |
| C-03 | MMTs are first order | 1 | Supported | — | High |
| C-04 | Agrees with [11–15]; easy axis [100] | 1 | Supported | — | High |
| C-05 | PM→1/3 directly between 2 and 2.6 T | 2 | Supported | — | Medium |
| C-06 | FCC/FCW hysteresis: first order | 1 | Supported | — | High |
| C-07 | Rich phases from anisotropy and competing interactions | 2 | Partially Supported | Minor | Medium |
| C-08 | Cp peaks match the M(T) phases | 1 | Partially Supported | Minor | Medium |
| C-09 | Cp reaches Dulong–Petit at 200 K | 1 | Supported | — | High |
| C-10 | γ ≈ 30 mJ/mol K² | 1 | Unsupported | Minor | High |
| C-11 | R ln 3 from short-range order above TN | 2 | Unsupported | Minor | Medium |
| C-12 | Smag recovers R ln 13 | 1 | Supported | — | Medium |
| D-01 | χ″ peak: dissipation at TN | 1 | Supported | — | Medium |
| D-02 | No frequency dependence at 1.5 T | 2 | Supported | — | High |
| D-03 | Frequency-dependent peak at 2.7 T | 2 | Supported | — | High |
| D-04 | Critical-slowing-down fit, zν and τ0 | 2 | Partially Supported | Minor | High |
| D-05 | Large τ0: slow relaxation | 2 | Partially Supported | Minor | High |
| D-06 | Origin: domains or spin textures | 2 | Partially Supported | Minor | Medium |
| D-07 | Two MMTs fundamentally distinct | 2 | Partially Supported | Major | Medium |
| D-08 | Only second MMT has slow dynamics | 2 | Partially Supported | Major | Medium |
| D-09 | Transitions also seen in dM/dT | 1 | Partially Supported | Minor | High |
| D-10 | Reproduced on a second crystal | 1 | Supported | — | High |
| D-11 | Frequency dependence at 2.8 T | 2 | Partially Supported | Minor | Medium |
| E-01 | Hysteretic MR jumps at MMTs | 1 | Supported | — | High |
| E-02 | MR +15% then −45% | 1 | Partially Supported | Minor | Medium |
| E-03 | MR: spin-disorder scattering | 1 | Partially Supported | Minor | Medium |
| E-04 | Hall peak near second MMT | 1 | Supported | — | High |
| E-05 | R0 ≈ 6.8×10⁻¹⁰ Ω m/T | 1 | Supported | — | Medium |
| E-06 | AHE model reproduces the peak | 2 | Partially Supported | Major | Medium |
| E-07 | AHE domain-wall/texture related | 2 | Unsupported | Critical | Medium |
| E-08 | Hall peak confirms distinct second MMT | 2 | Partially Supported | Major | Medium |
| E-09 | [58] linked GdTi3Bi4 peaks to domain walls | 1 | Supported | — | High |
| F-01 | Positive non-saturating MR for [010] | 1 | Supported | — | High |
| F-02 | Kohler rule violated | 1 | Supported | — | Medium |
| F-03 | Extended Kohler scaling holds | 1 | Supported | — | Medium |
| F-04 | m ≈ 1: non-compensated carriers | 1 | Partially Supported | Minor | Medium |
| F-05 | Non-linear Hall above TN | 1 | Partially Supported | Minor | Medium |
| G-01 | Dynamics of MMTs not studied before | 1 | Supported | — | Medium |
| G-02 | Strong magnetism–transport coupling | 1 | Supported | — | High |
| G-03 | Similar steps, distinct character, detectable in transport | 2 | Partially Supported | Major | Medium |
| G-04 | Only combined probes reveal the difference | 2 | Unsupported | Minor | High |
| G-05 | Promising centrosymmetric frustrated metal | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guo et al., PRB 110, 064416 (2024) [11] | full_text | confirmed |
| C-002 | Ortiz et al., Chem. Mater. 36, 8002 (2024) [12] | full_text | confirmed |
| C-003 | Cheng et al., Nat. Mater. (2026) [13] | full_text | confirmed |
| C-004 | Cheng et al., arXiv:2409.01365 [58] | full_text | confirmed |
| C-005 | Roy-Chowdhury et al., AIP Adv. 13, 115020 (2023) [48] | full_text | confirmed |
| C-006 | Liu et al., Sci. Rep. 7, 515 (2017) [57] | full_text | confirmed |
| C-007 | Shang et al., PRB 103, L020405 (2021) [56] | full_text | confirmed |
| C-008 | Bałanda, Acta Phys. Pol. A 124, 964 (2013) [39] | metadata | unverified |
| C-009 | Xu et al., PRX 11, 041029 (2021) [62] | abstract | confirmed |
| C-010 | Zhang et al., PRX 15, 031012 (2025) [15] | full_text | confirmed |
| C-011 | Qian et al., PRB 94, 064418 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- C-008 ([39]) could not be opened; the checklist item on ac-amplitude dependence (P-44) that names it as a benchmark is unverified. C-011 is a bibliographic record used only to show the [50] mismatch.
- Preprint versions were read for [11], [12], [13], [48], [56], [15]; the published versions were not compared.
- The journal version of this paper (JPCM, 2026) was not opened; this review is of arXiv v1.
- Books cited by the paper were not checked; references [14] and others not listed in Appendix B were triaged by metadata only (01_checklist_and_references.md).
- No numerical data are available; all recomputations use values read from the figures and are approximate.
- The whole method ran in a single agent (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
