# Review of "Evidence for an Intrinsic Full Superconducting Gap with Finite In-Gap Spectral Weight in Kagome CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2612.16812, version v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification: partial | 15 of 17 outside sources opened and confirmed; 2 checked at record level only (C-014, C-015) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 5 mK scanning tunneling spectra of CsV3Sb5. Crystals from a very clean batch (RRR 323) show a flat-bottomed gap with a coherence peak at 0.29 meV and a residual zero-bias conductance of 4.5%; the gap is unchanged at isolated Sb-site defects; a crystal from a dirtier batch shows a rounder gap with 17% residual conductance at the same peak energy. A separate Fourier analysis finds no 4×4 descendant charge order of a proposed pair-density wave in one field of view, with stated detection thresholds. The core observations hold, the nodeless reading is well supported once the cited bulk measurements are included, and the PDW null result is carefully quantified and modestly worded. What is not established is the step from a two-batch comparison to "intrinsic": the batches differ in growth recipe and the lower-RRR crystal never reaches zero resistance. The paper also does not show whether the line shapes depend on the tip or region, and it leaves the origin of the 4.5% residual weight open, which the title's wording does not reflect.

**In plain language.** The authors measured, with a very cold and sensitive microscope, how much energy is needed to break the electron pairs in a kagome superconductor. In the cleanest crystals the energy gap has a flat bottom, which means it closes nowhere. That agrees with several bulk measurements. A dirtier crystal looked more like a gap that closes in places, so the authors argue that earlier signs of such closing may come from dirt. That argument is plausible, but it rests on one comparison of two crystals grown differently. A search for a proposed exotic modulated state found nothing above stated limits.

## 2. What the paper establishes

- **The clean-batch gap shape (B-02, B-03, B-04, B-05).** Fig. 2(d) and, independently, the eleven traces of Fig. 2(f) show a flat bottom over about ±0.08 mV at 4–5% of the −1 mV conductance, steep edges and a 0.29 meV coherence peak. On the states that dominate tunneling at the Sb surface, this is a gap without nodes, with a minimum of order 0.1 meV.
- **Robustness at isolated defects (C-01, C-02, C-04, C-05).** The gap and peak energy are unchanged at two isolated SbV-site defects, with no in-gap states, in agreement with earlier work on nonmagnetic defects [C-001]. The weakening of the 0.47 meV shoulder there is reasonably read as a tunneling-matrix-element effect, and the paper words it as such.
- **Support for a nodeless gap (D-05, F-01, F-02).** Read together with the bulk probes the paper cites, which were opened in this run (penetration depth [C-003], irradiation [C-007], μSR [C-010, C-011], critical current [C-012], scanning SQUID [C-013]), the high-RRR spectra add local evidence for a nodeless gap.
- **The lower-RRR spectrum (D-01, D-02, D-04).** The rounder gap with 17% ZBC keeps the same peak energy (0.58 vs 0.57 meV separation) and loses the shoulder, shown directly by the overlay in Fig. 2(e).
- **The PDW test (E-01, E-02, E-04 to E-08, E-10 to E-12).** The wave-vector families are correct, the noise and injection procedure for detection thresholds is described in full and is unusually careful, and the conclusion is limited to "STM contrast, not the underlying order". The null result holds as worded.
- **Sample characterization (A-01 to A-04, A-06).** Resistivity curves with ratios at four reference temperatures; vacancy densities differ by about an order of magnitude. Every number checked agrees between abstract, text, captions and End Matter (Methods Topic 6).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**"Intrinsic" rests on one two-batch comparison whose confounds are untested (D-03, D-06, D-10, B-06).** The argument that V-shaped spectra and residual quasiparticles "need not imply intrinsic gap nodes" depends on the line-shape difference between the batches being a property of the samples. Three things are not addressed by measurement:
- (i) Tip or region dependence: Xu et al. [C-001] observed U- and V-shaped gaps in one crystal "in regions with similar STM topography" and suggested tip matrix-element effects. The paper used several tips but does not say whether both batches were measured with the same tip (D-03).
- (ii) Batch differences other than vacancy density: the two batches come from different growth recipes, and composition was not measured. The lower-RRR crystal shows no zero resistance down to 2 K (A-03, Fig. 5(b) inset), which suggests inhomogeneous superconductivity. Bulk irradiation work finds that added nonmagnetic disorder keeps the gap open and makes it more isotropic [C-007], so nonmagnetic vacancies alone would not be expected to fill the gap. The mechanism is therefore unidentified, which the paper acknowledges in its Discussion ("Third…") but not in "shows why" (D-06).
- (iii) Representativeness: one spectrum per batch is shown, and the number of regions and tips and the spread of ZBC are not reported (B-06).

The extension to thermal conductivity [C-006] is an analogy. The title's "Intrinsic … with Finite In-Gap Spectral Weight" can be read as calling the residual weight intrinsic, but the paper says that this weight may come from residual scattering among other origins (D-07, D-10). The narrower statement that stands: in the cleanest crystals, STM finds a gap without nodes on the states it probes, with a 4.5% residual of undetermined origin; and a V-shaped spectrum in a lower-RRR crystal shows that such line shapes alone do not establish nodes.

**Surface and orbital selectivity limits what STM alone says about nodes (B-03, D-05, D-10).** The paper argues that tunneling on the Sb surface is dominated by Sb pz states (p. 2). ARPES finds an isotropic gap on the Sb 5p sheet and more than 80% anisotropy on a V 3d sheet [C-008]. A flat-bottomed STM spectrum therefore does not by itself exclude a deep minimum on a weakly tunneling sheet, and such a minimum could contribute to the 4.5% residual. The bulk probes cover this for the nodeless conclusion (D-05 is Supported on that basis). The paper should still state the limitation, and a bulk probe on the high-RRR batch would tie the cleanest crystals to the bulk result.

## 4. Minor and cosmetic points

- B-01: the "better than 20 µeV" resolution is stated without calibration; other dilution-refrigerator STM studies of this material report effective temperatures of 170–520 mK [C-001, C-005]. It does not affect the conclusions.
- A-05: the Fig. 1(d) overlay shows the regular hexagon-centre sites, not an isolated defect; the SbV-vacancy identity follows [C-001] and is not shown here.
- C-03: shoulder amplitudes are not plotted against position; the "≈ 1 nm" extent equals the 0.75 nm sampling step.
- C-06, C-07: the Cs-adatom comparison is described but not shown.
- E-03: maps at ±0.15 mV use Vrms = 100 µV (peak ≈ 141 µV), so they integrate up to the coherence-peak energy; "inside the gap" is nominal.
- E-05: the 1/4 QBragg amplitudes in both conductance maps sit at about 93% of their noise levels, near an isotropic ring in the Fourier image; worth a sentence.
- E-06: per-channel thresholds are not tabulated.
- E-09: the cited PDW report [C-002] rested on gap-magnitude and coherence-peak modulations, not on a Fourier peak alone; this paper does not analyse gap maps.
- D-08 (cosmetic): [40] reports an isotropic gap on one set of sheets [C-005], not variation across sheets; the statement rests on [35] [C-008].
- No uncertainties on any quantity; no normal-state spectrum for normalization; no data or code availability statement (Methods Topics 1, 5, 7).

## 5. Concerns raised at intake

Not applicable (standard review; no concerns were given).

## 6. References

Eight references were read in depth (04_references/). [30] Xu et al. supports its uses; its observation of both line shapes in one crystal is the main outside challenge to the sample-dependence argument [C-001]. [31] Chen et al. supports in part: its PDW evidence includes gap and coherence-peak modulations that the present test does not measure [C-002]. [27] Grant et al. supports the ξab value and the nodeless reading and shows a full bulk gap in RRR ≈ 48 crystals [C-003]. [41] Jin et al. supports the wave-vector families and the energy dependence [C-004]. [40] Greenberg et al. supports the PDW statements but not the sheet-variation statement [C-005]. [33] Zhao et al. reports the residual κ0/T in crystals more resistive than either batch here [C-006]. [29] Roppongi et al. supports the irradiation statement [C-007]. [35] Mine et al. (abstract) supports sheet-dependent anisotropy [C-008]. All 46 bibliographic records match; one background reference ([18]) carries an erratum that no claim relies on.

## 7. Methods

- Tunneling spectroscopy: acquisition sound, with a 5 µV modulation; the resolution is uncalibrated, normalization is at −1 mV, there are no gap-model fits, and tip independence is not documented (Topic 1).
- Samples: growth routes are well reported and the RRR curves are shown; composition was not measured, RRR was not measured on the STM specimens, and the lower-RRR crystal has an incomplete transition (Topic 2).
- Defects: the line cut is clear; site registry, spatial extent and the Cs comparison are not fully shown (Topic 3).
- Mapping and PDW null: the threshold procedure is careful; there is a single field of view, a large modulation and no gap maps (Topic 4).
- Uncertainties: none are reported, although processing is described explicitly (Topic 5).
- Internal consistency is good (Topic 6). No data or code availability statement (Topic 7).

## 8. What would settle the open questions

1. Spectra of both batches with the same tip (and several tips per batch), with ZBC histograms per sample and region (settles D-03, B-06; the main Major finding).
2. ZBC correlated with local defect density within and across batches, and composition and RRR or Tc measured on the STM specimens (D-06, D-10).
3. A bulk gap probe (penetration depth or κ0/T) on the high-RRR batch (D-05, D-10).
4. Dynes-broadened fits of isotropic, anisotropic and nodal gaps to Fig. 2(d,e), with a normal-state spectrum for normalization (B-03).
5. An effective-temperature calibration of the instrument (B-01).
6. Gap maps Δ(r) and small-modulation conductance maps through the gap edge, in a second field of view (E-03, E-07, E-09).

No Critical findings; items 1–2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: flat U-shaped gap, ZBC 4.5% | established |
| B-03: fully open gap | established |
| C-01: gap remains open at isolated SbV vacancies | established |
| D-01: lower-RRR spectrum V-shaped, ZBC 17% | established |
| D-02: same 0.29 meV peak, shoulder absent | established |
| D-05: observations support a nodeless gap in clean CsV3Sb5 | established |
| D-06: low-energy quasiparticles need not imply intrinsic nodes | established in part |
| D-10: title, intrinsic full gap with finite in-gap weight | established in part |
| E-06: detection thresholds 0.3–0.6 × 2×2 CDW | established |
| E-07: no descendant 4×4 order in topograph or ±0.15 mV maps | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RRR 323 and 43 | 1 | Supported | none | High |
| A-02 | TCDW 95 K, zero ρ below 2.9 K | 1 | Supported | none | High |
| A-03 | lower-RRR ρ finite to 2 K | 1 | Supported | none | High |
| A-04 | Sb surface with 2×2 and 4a0 | 1 | Supported | none | High |
| A-05 | dark depressions are SbV vacancies | 2 | Partially Supported | Minor | Medium |
| A-06 | vacancy densities 0.3% vs 3.2% | 1 | Supported | none | Medium |
| B-01 | resolution better than 20 µeV | 2 | Unsupported | Minor | High |
| B-02 | U-shaped gap, ZBC 4.5% | 2 | Supported | none | High |
| B-03 | fully open gap | 2 | Supported | none | Medium |
| B-04 | peak 0.29 meV, shoulder 0.47 meV | 1 | Supported | none | High |
| B-05 | shoulder excess ≈ 3% | 1 | Supported | none | Medium |
| B-06 | reproduced in every sample and region | 2 | Partially Supported | Major | Medium |
| C-01 | gap open at vacancies | 2 | Supported | none | High |
| C-02 | peak 0.26–0.30 meV, +10% height | 1 | Supported | none | Medium |
| C-03 | shoulder falls fivefold within ≈ 1 nm | 2 | Partially Supported | Minor | Medium |
| C-04 | extent ≪ ξab ≈ 20 nm | 1 | Supported | none | High |
| C-05 | reduced SbV pz tunneling | 2 | Supported | none | Medium |
| C-06 | Cs adatoms do not alter gap | 1 | Unsupported | Minor | High |
| C-07 | no in-gap states from Cs or SbV | 2 | Partially Supported | Minor | High |
| D-01 | lower-RRR V-shaped, ZBC 17% | 1 | Supported | none | Medium |
| D-02 | same 0.29 meV peak, no shoulder | 1 | Supported | none | High |
| D-03 | V shape is sample dependent | 2 | Partially Supported | Major | Medium |
| D-04 | peak separations 0.57, 0.58 meV | 1 | Supported | none | High |
| D-05 | support for nodeless gap | 2 | Supported | none | Medium |
| D-06 | need not imply intrinsic nodes | 2 | Partially Supported | Major | Medium |
| D-07 | residual origin undetermined | 1 | Supported | none | High |
| D-08 | gaps vary across sheets [35, 40] | 1 | Partially Supported | Cosmetic | Medium |
| D-09 | shoulder origin undetermined | 1 | Supported | none | High |
| D-10 | title | 2 | Partially Supported | Major | Medium |
| E-01 | 2×2 CDW cannot diagnose PDW | 1 | Supported | none | High |
| E-02 | harmonics at 1/4, 3/4, √3/4 QBragg | 1 | Supported | none | High |
| E-03 | −0.15 mV map inside the gap | 1 | Partially Supported | Minor | High |
| E-04 | 2×2 amplitude 0.7–0.8%, 10% | 1 | Supported | none | Medium |
| E-05 | fitted amplitudes below noise | 2 | Supported | none | High |
| E-06 | thresholds 0.3–0.6 | 2 | Supported | none | Medium |
| E-07 | no descendant 4×4 order | 2 | Supported | none | Medium |
| E-08 | thresholds do not bound static order | 1 | Supported | none | High |
| E-09 | 3/4 peak alone does not establish PDW | 2 | Partially Supported | Minor | Medium |
| E-10 | Greenberg peaks follow averaged DOS | 1 | Supported | none | High |
| E-11 | Jin Fig. 3(d) energy dependence | 1 | Supported | none | High |
| E-12 | 4a0 origin not established | 1 | Supported | none | High |
| F-01 | bulk probes support nodeless gap | 1 | Supported | none | Medium |
| F-02 | irradiation leaves gap open | 1 | Supported | none | High |
| F-03 | Xu et al. both line shapes, no in-gap states | 1 | Supported | none | High |
| F-04 | PDW signatures near 3/4 QBragg | 1 | Supported | none | Medium |

Counts: 33 Supported, 10 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., PRL 127, 187004 (2021) | full_text | confirmed |
| C-002 | Chen et al., Nature 599, 222 (2021) | full_text | confirmed |
| C-003 | Grant et al., JPCM 37, 065601 (2025) | full_text | confirmed |
| C-004 | Jin et al., PRL 129, 167001 (2022) | full_text | confirmed |
| C-005 | Greenberg et al., arXiv:2607.27148 (2026) | full_text | confirmed |
| C-006 | Zhao et al., CPL 41, 127303 (2024) | full_text | confirmed |
| C-007 | Roppongi et al., Nat. Commun. 14, 667 (2023) | full_text | confirmed |
| C-008 | Mine et al., Commun. Mater. 6, 276 (2025) | abstract | confirmed |
| C-009 | Zhong et al., Nature 617, 488 (2023) | abstract | confirmed |
| C-010 | Gupta et al., npj Quantum Mater. 7, 49 (2022) | abstract | confirmed |
| C-011 | Shan et al., PRR 4, 033145 (2022) | abstract | confirmed |
| C-012 | Zhang et al., Nano Lett. 23, 872 (2023) | abstract | confirmed |
| C-013 | Kaczmarek et al., PRM 9, 074802 (2025) | abstract | confirmed |
| C-014 | Mu et al., CPL 38, 077402 (2021) | metadata | unverified |
| C-015 | Duan et al., SCPMA 64, 107462 (2021) | metadata | unverified |
| C-016 | Li et al., PRX 13, 031030 (2023) | abstract | confirmed |
| C-017 | Macdonald et al., Nanotechnology 27, 414004 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; data described but not shown (other samples and regions, the Cs comparison, shoulder amplitude vs position, per-case thresholds, the +0.15 mV map) could not be examined.
- Full texts were read as arXiv preprints; the published versions were not compared.
- [22] and [23] were checked at record level only (C-014, C-015); F-01 does not depend on them.
- [35] and the other bulk-probe sources (C-008 to C-013, C-016, C-017) were read at abstract level.
- Values read from figures (ZBC, peak heights, Fig. 4(d) amplitudes, resistivities) are estimates from 300–400 dpi renderings.
- Phases 3 and 7 were run by the same agent; no sub-agent or fresh-context verifier was available in this run.
