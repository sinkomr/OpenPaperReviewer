# Review of "Interface and film engineering for improved spin-charge interconversion in sputtered GeTe nanodevices"

| | |
|---|---|
| Paper | arXiv:2611.31816, v1 |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds 100–250 nm CoFe/(Ti)/GeTe/TiN spin-orbit readout devices from wafer-scale sputtered GeTe and reports room-temperature transverse signals that grow from about 3 mΩ (no Ti) to about 10–13 mΩ (2 nm Ti) to about 20–24 mΩ (Ti and a second growth recipe, GeTe2). The measurements, the device statistics and the structural imaging largely hold. What does not hold is the abstract's comparison with platinum: the cited work [38] reports 30–32 mΩ for CoFe/Pt devices about 100 nm wide with similar thicknesses, which is more than the best GeTe device (E-02). Beyond that, the paper does not show that GeTe is the layer doing the conversion (no GeTe-free control; the Onsager check cannot exclude spurious Hall signals), nor that the two improvements act through "interface quality" and "crystallinity" rather than other differences between the stacks.

**In plain language.** The authors made very small devices from a material (GeTe) deposited by an industrial process, and showed that a magnet on top produces a small voltage that flips when the magnet flips, as needed for future low-power logic. Adding a thin titanium layer and using a better-oriented film made the signal about six times larger. The paper says the result beats platinum, the usual reference material, but the platinum study it cites reports larger signals at the same size. It is also not fully shown that the signal comes from the GeTe rather than from the other layers.

## 2. What the paper establishes

- Wafer-scale sputtered GeTe on TiN survives a two-step nanofabrication process: STEM/EDX of a 250 nm device shows a continuous GeTe layer without cracks, a continuous Ti interlayer, no Co/Fe detected in GeTe, and a residual Sb layer at the top (B-01, B-03, B-05, B-08).
- The films are rhombohedral α-GeTe (A-02); GeTe1 contains tilted crystallites that GeTe2 lacks (A-04); the transport parameters in Table 1 are internally consistent (A-07).
- Room-temperature, magnetization-reversible transverse signals with trace/retrace hysteresis are measured, with means of 3.2 ± 0.8 mΩ (N = 5), 9.8 ± 2.5 mΩ (N = 4) and 19.8 ± 4.8 mΩ (N = 3) at 100 nm; all devices are plotted and the means recompute from Fig. 4d (C-03, C-04, C-05). The increases with the Ti layer and with GeTe2 are clear (Welch t ≈ 5.1 and 3.3) (C-07, D-02), and signals are larger at 100 nm than at 250 nm (C-07).
- The extraction of 2ΔRxy is insensitive to the large baseline offsets, as the cited literature also shows (C-02).
- The paper is candid about its limits: it states that SHE and Rashba-Edelstein contributions cannot be separated (D-07), that the output is several orders of magnitude below the 100 mV cascading target (E-04), and that ferroelectric switching was not achieved in these devices (C-11).

## 3. Main problems

### 3.1 Critical

**The comparison with platinum does not hold (E-02; also limits E-03, D-06).** The abstract and p. 8 state that the signals exceed "values reported for platinum at comparable device size [38]", without quoting a Pt value. The cited work (C-001, full text of the arXiv version) lists room-temperature CoFe/Pt devices with tPt = 10 nm and tCoFe = 19 nm giving 30.6 ± 3.1 mΩ at wPt = 95 nm and 32.0 ± 0.6 mΩ at wPt = 110 nm, and 300 mΩ at 65 nm; its abstract reports "a large spin Hall signal of 0.3 Ω at room temperature". The present best 100 nm device is 24.3 mΩ and the GeTe2 mean is 19.8 mΩ (Table 2). At about 250 nm the GeTe2 devices (about 12–13 mΩ) are comparable to, not larger than, Pt devices of similar width in [38] (9–14 mΩ). Resolution: a table placing the present devices beside the cited Pt devices (width, thicknesses, 2ΔR), or Pt control devices from the same process; and the abstract corrected.

### 3.2 Major

**Origin of the signal not isolated (C-10, C-08, C-09).** The reciprocity check in S2 is offered as confirming "a genuine interconversion signal", but reciprocity holds for any linear transverse response, and the AHE in this geometry has the same symmetry as the ISHE ([35], C-004). The AHE simulation (Fig. S7b) gives about 2.3 mΩ at 100 nm, which is 12–24% of the Ti-device signals but about 70% of sample 1's; its FM thickness and inputs are unstated, and Fig. S7c gives a value about four times lower. No device without GeTe, no GeTe-thickness series and no temperature dependence is shown, while TiN dominates the stack conductance (S1), CoFe touches GeTe and TiN at the sidewall (Fig. S8), and residual Sb2Te3 (B-08) and Ti ([47], C-009) are themselves candidate converters. The strongest reading is room-temperature signals consistent with spin-charge interconversion in the stack, with GeTe as the plausible but unproven source. Calling the devices "FESO devices" outruns the result, since ferroelectric control was not demonstrated (C-11).

**Mechanism of the Ti improvement untested (D-01, B-06, B-07).** Only a Ti device was imaged, so the absence of intermixing without Ti is not shown; no interface resistance is measured; [32] (C-003) concerns FM/Pt interfaces without Ti. Ti's own orbital Hall response (C-009) and changes in current distribution are not excluded.

**"Improved crystalline quality" and the GeTe2 enhancement (A-05, A-06, D-03).** The structural evidence is a symmetric XRD scan showing better c-axis texture in GeTe2 on films whose thickness and substrate are not stated. The films are said to differ in composition (not reported), and GeTe2 has a 3.3× lower mobility and 3.1× higher resistivity. In this geometry the output scales with layer resistivities ([38], C-001), so a resistivity or composition difference could produce the doubling. Taking the S4 angles with the Table 1 resistivities, the implied spin Hall conductivity falls from GeTe1 to GeTe2 (about 630 to 405 (ħ/e) S cm−1). The narrower statement that holds is that the GeTe2 recipe doubles the output.

**Headline numbers mix typical and best devices (C-06).** "From 3 mΩ to 24 mΩ" pairs a typical sample-1 value with the best sample-3 device; the means give 3.2 → 19.8 mΩ (×6.2, not ×8).

**"Viable material platform" and "key levers" (E-03, D-04).** Integration and measurable signals are shown; viability for spin logic is not, by the paper's own requirement (E-04), and the levers are shown as "Ti layer" and "growth recipe", not as "interface quality" and "crystallinity".

## 4. Minor and cosmetic points

- A-09: S1 measures the whole TiN/GeTe/SbTe stack and says so; it does not show metallic transport in GeTe, and the main text calls the quantity resistivity.
- A-08: the transport values are said to be consistent with [30], but no values are given and the abstract of [30] has none (Cannot Evaluate).
- B-02: only 250 nm devices are imaged; the 100 nm width is nominal.
- B-04: yield 5% → 15% given without counts; CoFe thickness is described inconsistently (Table 2: 20 nm; S2: 10 nm with a 20 nm Ti cap; S3: "a thick CoFe layer").
- B-01: "Ti (or TiOx)" without saying which samples had which.
- C-07: Fig. 4d's caption lists 250 nm data for all three samples; sample 1 has none.
- C-12: the shunting explanation for the failed poling is a hypothesis with a schematic.
- D-05: θSHE = 15% and 30% use the best devices, a λ from [S2] whose abstract does not mention it (C-006), unstated FEM inputs and no uncertainty.
- D-06: "large" signals, given E-02 and E-04.
- E-05: "simple, reproducible and directly transferable" is not shown (yield, recipe undisclosed, no transfer).
- Reference [14] is dated 2023 in the paper; the record gives 2024.
- No data or code availability statement; growth recipes deferred to a future publication.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [38] (C-001, full text): supports the baseline and size-scaling uses; contradicts the Pt comparison (ref_38.md).
- [31] (C-002, full text): supports in part. A Ti(Ox) barrier mattered for intermixing in Sb2Te3 at 10 K, not GeTe (ref_31.md).
- [32] (C-003, full text): supports in part. It gives a general interface-resistance mechanism for FM/Pt; no Ti (ref_32.md).
- [30] (C-005, abstract) and [S2] (C-006, abstract): could not access the specific values the paper takes from them (ref_30.md, ref_S2.md).
- [35] (C-004), [24] (C-007), [15] (C-008), [47] (C-009) were opened for checklist and alternative-explanation points.

## 7. Methods

Sound: Raman and Hall analysis; device-level statistics with all devices plotted; STEM/EDX of a device cross-section; the 2ΔR definition. Gaps: no composition or recipe for the two films and characterization on films other than the device films (Topic 1); no no-Ti STEM comparison (Topic 2); no GeTe-free control and an incomplete treatment of spurious Hall signals (Topic 3); unquantified current distribution through TiN and the sidewall (Topic 4); best-device headline values and undisclosed fabrication runs (Topic 5); FEM without parameters or uncertainties (Topic 6); a Pt benchmark not stated and not matching the cited work (Topic 7); no data availability (Topic 8).

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** A side-by-side table of the present devices and the Pt devices of [38] (or Pt devices made in the same process), with widths, thicknesses and 2ΔR; then the abstract's comparison restated accordingly.
2. Control devices without GeTe (CoFe/Ti/TiN), and a GeTe thickness series, measured identically.
3. STEM-EDX of a no-Ti device and interface resistance-area products for a Ti-thickness series.
4. Composition, XRD/rocking curves and resistivity of the 10 nm device films for both recipes, fed into the FEM with stated parameters.
5. Abstract values as means ± s.d.; device counts, yield and number of fabrication runs per condition.
6. FEM parameter table, AHE estimate for each stack's actual geometry, and θ extraction on the means with λ varied.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-10: RT spin-charge interconversion in FESO nanodevices of sputtered GeTe | established in part |
| C-06: output increased from 3 mΩ to 24 mΩ | established in part |
| A-06: GeTe2 films of improved crystalline quality | established in part |
| D-04: interface quality and crystallinity are key levers | established in part |
| E-01: first nanofabricated devices based on sputtered GeTe | established |
| E-02: signals exceed Pt at comparable device size | contradicted |
| E-03: sputtered GeTe is a viable spin-logic platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sputter growth on TiN, 200 mm wafers | 1 | Supported | none | High |
| A-02 | Raman shows α-GeTe modes | 1 | Supported | none | High |
| A-03 | HAADF off-centring in reference film | 1 | Supported | none | Medium |
| A-04 | XRD shoulders: tilted domains in GeTe1 | 2 | Supported | none | Medium |
| A-05 | Domain orientation is the main difference | 2 | Partially Supported | Major | Medium |
| A-06 | GeTe2 of improved crystalline quality | 2 | Partially Supported | Major | Medium |
| A-07 | Similar n, threefold mobility difference | 1 | Supported | none | High |
| A-08 | Values consistent with [30] | 1 | Cannot Evaluate | Minor | Low |
| A-09 | R(T) shows metallic GeTe | 1 | Unsupported | Minor | High |
| B-01 | Cap removal, Ti(Ox)/CoFe deposition | 1 | Supported | none | High |
| B-02 | Feature sizes down to 100 nm | 1 | Partially Supported | Minor | Medium |
| B-03 | No significant cracking | 1 | Supported | none | Medium |
| B-04 | Yield 5% to 15% | 1 | Unsupported | Minor | High |
| B-05 | No detectable intermixing | 1 | Supported | none | Medium |
| B-06 | Ti suppresses intermixing | 2 | Partially Supported | Major | Medium |
| B-07 | Ti favours spin injection | 2 | Unsupported | Minor | Medium |
| B-08 | Residual Sb2Te3 | 1 | Supported | none | High |
| C-01 | Lock-in method | 1 | Supported | none | High |
| C-02 | Baseline does not affect 2ΔR | 1 | Supported | none | Medium |
| C-03 | Samples 1, 2: 3 and 13 mΩ | 1 | Supported | none | Medium |
| C-04 | Sample 3: 24 mΩ | 1 | Supported | none | Medium |
| C-05 | Table 2 means and s.d. | 1 | Supported | none | High |
| C-06 | Output 3 → 24 mΩ | 2 | Partially Supported | Major | High |
| C-07 | Systematic increase; 100 > 250 nm | 1 | Supported | none | Medium |
| C-08 | Reciprocity confirms genuine signal | 2 | Unsupported | Major | High |
| C-09 | AHE only a small part | 2 | Partially Supported | Minor | Medium |
| C-10 | RT SCI in FESO GeTe nanodevices | 2 | Partially Supported | Major | Medium |
| C-11 | Ferroelectric switching not achieved | 1 | Supported | none | Medium |
| C-12 | Owing to current shunting | 1 | Unsupported | Minor | Medium |
| D-01 | Ti improvement: intermixing/impedance | 2 | Unsupported | Major | Medium |
| D-02 | Correlation with GeTe2 | 1 | Supported | none | Medium |
| D-03 | Structural difference plays major role | 2 | Partially Supported | Major | Medium |
| D-04 | Interface and crystallinity key levers | 2 | Partially Supported | Major | Medium |
| D-05 | θSHE 15% and 30% | 2 | Unsupported | Minor | Medium |
| D-06 | Role of scaling, growth, barrier evidenced | 2 | Partially Supported | Minor | Medium |
| D-07 | SHE vs REE not separable | 1 | Supported | none | High |
| E-01 | First sputtered-GeTe nanodevices | 2 | Supported | none | Low |
| E-02 | Larger than Pt at comparable size | 2 | Contradicted | Critical | High |
| E-03 | Viable spin-logic platform | 2 | Partially Supported | Major | Medium |
| E-04 | 100 Ω needed, orders above measured | 1 | Supported | none | High |
| E-05 | Process simple, reproducible, transferable | 2 | Unsupported | Minor | Medium |
| E-06 | GeTe established ferroelectric Rashba SC | 1 | Supported | none | Medium |

Totals: 21 Supported, 11 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pham et al., Nat. Electron. 3, 309 (2020) [38] | full_text | confirmed |
| C-002 | Teresi et al., Adv. Funct. Mater. 33, 2303878 (2023) [31] | full_text | confirmed |
| C-003 | Pham et al., Phys. Rev. B 103, L201403 (2021) [32] | full_text | confirmed |
| C-004 | Groen et al., Phys. Rev. Applied 15, 044010 (2021) [35] | full_text | confirmed |
| C-005 | Lagrave et al., Adv. Sci. (2026) e75711 [30] | abstract | confirmed |
| C-006 | Yang et al., Phys. Rev. Lett. 131, 186703 (2023) [S2] | abstract | confirmed |
| C-007 | Varotto et al., Nat. Electron. 4, 740 (2021) [24] | abstract | confirmed |
| C-008 | Manipatruni et al., Nature 565, 35 (2019) [15] | abstract | confirmed |
| C-009 | Choi et al., Nature 619, 52 (2023) [47] | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of [30] and [S2] were not reached; the transport comparison (A-08) and the λ = 9 nm value (D-05) are unchecked. C-005 and C-006 are confirmed only for what their abstracts say.
- C-001 to C-004 were read in their arXiv versions, not the published versions.
- The other references were checked as bibliographic records only (verify_citations.py: 48 of 49 match; [14] year mismatch); [3], [5] have no identifier.
- No raw data were available; values in Fig. 4d were read from the plot at 300 dpi.
- The novelty claim (E-01) rests on a short web search.
- The run was automated and done in a single agent (no sub-agent tool was available).
