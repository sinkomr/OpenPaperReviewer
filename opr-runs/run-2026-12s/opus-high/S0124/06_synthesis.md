# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595v2 (18 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies uncapped Si/Co(tCo)/Ir(5 nm)/Co(tCo) trilayers (tCo = 2, 4, 6, 10 nm). It argues that a native CoO-rich oxide on the top layer makes the two Co layers magnetically inequivalent and governs their reversal: two-step zero-field-cooled (ZFC) switching in the 4 and 6 nm stacks, and a coercivity above 1 kOe with a ≈ 50 Oe loop shift in the 4 nm stack below ≈ 250 K. The measurements themselves hold up: the ZFC steps, their temperatures, the absence of a superparamagnetic signature, the 175 K coercivity and shift of the 4 nm stack, and a ≈ 2 nm surface oxide on the 10 nm stack are all shown, and the derived numbers mostly recompute. What does not hold is the chain linking them to the oxide. The 1.1 nm layer asymmetry is not measured; it rests on an oxide measured on one stack and on assuming, against the paper's own Introduction, a magnetically sharp Si/Co interface. The inactive-Co bookkeeping gives 2.4–3.9 nm per stack rather than a constant 2.6 nm. No measurement resolves the two layers, and the 175 K loops show most of each stack's moment reversing in one step. The 1/t "dilution" test is computed against a nonexistent 3 nm stack and, once corrected, no longer supports the 6 nm case. The single most important reason is that no stack without the oxide (a capped reference) and no layer-resolved measurement was made, so the oxide's causal role is inferred rather than tested.

**In plain language.** The authors made pairs of thin cobalt films separated by iridium, left the top film exposed to air, and found that the magnetism switches in steps and shows a small "bias" at low temperature. They attribute these effects to a thin rusty (oxide) skin on the top film. The measurements of the effects look sound, but the paper never makes the same films with a protective cap, nor measures the two cobalt films separately, so it cannot show that the oxide is the cause. Some of the numbers used to argue for the oxide picture also do not add up when recomputed.

## 2. What the paper establishes

- **Structure (A-01–A-04, A-07, A-08).** The films are nanocrystalline with a composite Ir(111)/Co(100) diffraction feature; reflection positions, the 2% and 0.2% d-spacing coincidences, the XRR slopes and L0 ≈ 5.8 nm all recompute (M-1). The Scherrer size is correctly presented as an effective lower bound.
- **Surface oxide on the 10 nm stack (B-01, B-02, B-03, B-05, B-07).** XPS shows a Co²⁺-rich layer confined to the first etch step (≈ 2.5 nm). The overlayer estimate reproduces: 1.96 nm of oxide from 1.11 nm of Co, using the Co density ratio 1.76 (M-2). Reasonable inputs give roughly 1.6–2.3 nm and 0.8–1.3 nm.
- **Magnetic volume (C-01–C-04, C-07, C-12).** MS values and their temperature dependence are consistent across Fig. 6, Fig. 7a and Table 1 for the 2, 6 and 10 nm stacks. The fitted M0 = 1427 ± 100 emu cm⁻³ agrees with bulk Co, which supports a reduced active volume rather than a reduced moment per atom. The 2 and 10 nm stacks lack ≈ 2.4 nm of magnetic Co.
- **Switching (D-01–D-03, D-05–D-08, D-12, D-13).** ZFC magnetisation measured in 200 Oe rises onto a flat FCW branch in one step (2, 10 nm) or two (4, 6 nm), with maxima at 171–248 K. The flat FCW branch and the absence of a ZFC maximum support field-driven reversal of continuous ferromagnetic films over superparamagnetic blocking. The ZFC rises begin where the loop coercivity still exceeds 200 Oe, which is what thermally activated reversal at a sub-coercive field looks like. The paper correctly states that it cannot assign steps to layers.
- **Exchange-bias signatures in the 4 nm stack (E-01, E-02, E-06, E-07, E-11).** At 175 K the 4 nm stack has HC ≈ 1.13 kOe and a +48 Oe shift; both are gone by 250 K, bracketing an antiferromagnetic blocking temperature between 175 and 250 K, below bulk TN of CoO, as expected for thin CoO [C-003]. Grain size, which varies by ≈ 30%, does not drive the fivefold HC variation.
- **The paper's own recommendation (F-06)** — check such features against capped references — is sound.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 1.1 nm layer asymmetry is assumed, not measured (B-04, B-06, C-08, C-09, F-01)

The asymmetry on which the whole interpretation rests is tox from an overlayer estimate on the 10 nm stack (B-03), transferred to all stacks (B-04) and equated with the top–bottom difference by assuming that only the oxide distinguishes the layers (C-08). Two assumptions are untested. First, a similar oxide on every stack: XPS was done on one stack, and the magnetometric "test" (C-07) uses only the 2 and 10 nm stacks. The 4 and 6 nm stacks, which carry the two-step and exchange-bias results, lack 3.1 and 3.9 nm of magnetic Co instead of 2.6 nm (Table 1; M-3). Second, a sharp Si/Co interface (p. 4), which contradicts the paper's own Introduction: "the bottom layer grows on HF-etched Si, where Co–Si intermixing is expected [20]" (p. 1). No Si/Co measurement is shown. If the bottom layer also lost ≈ δ there, the asymmetry would fall to ≈ 0.35 nm. The claim that the oxide makes the layers inequivalent (F-01) also has no control: the Introduction already lists template differences (HF-etched Si vs polycrystalline Ir) that make the layers inequivalent with or without an oxide. *Resolve with:* XPS on all stacks; a measurement through the Si/Co interface; a capped series; or a depth-resolved magnetic probe of one stack.

#### I-2: The inactive-Co bookkeeping does not give a constant 2.6 nm (C-06, C-11)

The paper's M0 equals bulk only if MS is normalised to the total Co volume 2tCo. With that normalisation, Eq. (2) means each stack lacks 4δ ≈ 3.0–3.2 nm, including the oxide-consumed Co. Writing tin = 2δ + tox = 2.6 nm counts tox in place of half the fitted dead layer. Fig. 7b's caption says the fits used tox, but Eq. (2) has no tox term (M-3). Per stack the missing Co is 2.4, 3.1, 3.9 and 2.4 nm, and the fit residuals are systematic, so the thickness is neither constant nor 2.6 nm across the series. It is temperature-independent to ≈ 0.15 nm. The 4 nm stack's MS(175 K) also differs between Table 1 (863) and Fig. 7a (≈ 814). *Resolve with:* the normalisation volume, sample areas and moment uncertainties; the fit actually used; per-stack inactive thicknesses with uncertainties.

#### I-3: Separate switching of the two layers is not shown (D-10, F-02)

The evidence for "4 and 6 nm stacks switch their layers separately" is two maxima in d(MZFC − MFCW)/dT. No measurement resolves the layers: there are no loops between 175 and 250 K, no minor loops and no single-layer references. The loops at 175 K, the only ones below 250 K, show ≈ 80% of the moment of the 4 nm stack reversing in one continuous step between about −0.5 and −1.5 kOe, and ≈ 85% of the 6 nm stack's at ≈ 0.4 kOe (Fig. 6a, read at 800 dpi and re-read at 600 dpi in Phase 7; M-4). A step as broad as the 4 nm one could hide two close coercivities, so the 6 nm loop is the sharper test. For the 6 nm stack, the layer said to switch at 181 K would need HC ≈ 200 Oe at 175 K, six kelvin lower. Two magnetic populations of another kind (interface phases, grain populations, a two-domain remanent state after uncontrolled ZFC) would also give two steps. The explanation of the reversal (F-02) fits the number of steps per stack, but the 10 nm case needs an extra untested assumption (D-11), and the 175 K loops and the corrected dilution test (I-5) do not support it. *Resolve with:* M–H loops of the 4 and 6 nm stacks between their two ZFC steps (e.g. 210–230 K for 4 nm), showing two coercivities with the predicted moment fractions; minor loops.

#### I-4: Pinning of the top layer by the oxide does not account for the 4 nm loop (E-04, E-05)

At 175 K the 4 nm stack's HC ≈ 1.13 kOe and +48 Oe shift, both gone by 250 K, are the signature of FM/AFM coupling, and the native CoO is the plausible antiferromagnet. But the oxide touches only the top layer, which in the paper's model holds ≈ 40% of the stack's magnetic Co, while ≈ 80% of the moment reverses at fields beyond 0.8 kOe (Fig. 6a). So at least half of the bottom layer, 5 nm of Ir from the oxide, is also hard at 175 K. Either something other than the oxide hardens it, or the layers reverse together, which contradicts I-3's separate-switching picture. Further: the shift is measured at one temperature, after zero-field cooling only, with no field-cooled loops, no training test and no repeat; the largest shift in the series (−55 Oe) is in the 2 nm stack, whose origin the paper leaves open; and the ≤ 20 Oe offsets attributed to the magnet are not calibrated (E-03). The abstract's "when 1–2 nm remain" differs from Table 1's 2.2 nm. The size is plausible: J ≈ H·M·t ≈ 0.015 erg cm⁻² for the top layer alone, well below the ~2 erg cm⁻² of Co/CoO at 77 K [C-007]. *Resolve with:* field-cooled loops (±6 kOe through 291 K) at several temperatures below 175 K, and loops of a capped 4 nm stack and of single-layer references at 175 K.

#### I-5: The dilution test uses a nonexistent 3 nm stack and, corrected, no longer supports the 6 nm case (E-09, F-03)

"The top layers of the 6 and 10 nm stacks are 3.5 and 7 times thicker than that of the 3 nm stack" (pp. 9–10): no 3 nm stack was made, and the ratios and the predicted 14 and 7 Oe are those of a 3 nm stack's 1.15 nm top layer. Against the 4 nm stack's 2.2 nm (Table 1) the ratios are 1.9 and 3.7, predicting ≈ 25 and ≈ 13 Oe. The 25 Oe prediction lies above the paper's ≤ 20 Oe offset band, and the 6 nm stack shows +7 Oe (Fig. 11). Fig. 12's "as for 3nm" label repeats the slip. Since the 4 nm reference shift carries the same offset uncertainty, the corrected prediction is ≈ 15–35 Oe, so the test is inconclusive rather than a clear failure; but it no longer shows the 6 nm shift to be "within the field offset". "In thicker layers the pinning is diluted" (F-03) thus names a mechanism that its own quantitative test, corrected, does not support. "At 2 nm almost no metallic Co is left to pin" rests on the unmeasured 0.15 nm top layer (C-10), in the stack that shows the largest shift. *Resolve with:* the comparison redone with measured thicknesses and uncertainties, and field-cooled shifts for all stacks.

#### I-6: The general conclusion is causal without a control (F-05)

"A native oxide produces layer asymmetry, two-step switching, and low-temperature exchange bias" generalises three conclusions that are each only partly established (I-1, I-3, I-4), with no stack lacking the oxide. The Conclusion's own "can create" is the defensible form, and its recommendation to compare with capped references (F-06) applies to this paper as well. *Resolve with:* a capped reference series measured identically.

## 4. Minor and cosmetic points

- A-05: the XRR excess of +2.1 and +3.1 nm (2 and 4 nm stacks) is larger than oxide expansion (≈ 0.9 nm) can explain, while the 10 nm stack is 0.4 nm below nominal; it is not carried into the MS normalisation.
- A-06 (Cosmetic): Fig. 4 caption pairs histogram (c) with the 6 nm image, but (c) shows the 3.3 nm median the text gives for 2 nm; σ = 0.2 vs fit w = 0.29; 2.5 vs 2.6 nm for the Co film.
- C-05: the reported increase of δ by 0.010 nm is ≈ 1/20 of its refitted standard error (≈ 0.18 nm).
- C-10, E-10: the 2 nm stack's 0.15 nm top layer and the "≈ 10% of the moment" follow from inputs that each carry a few tenths of a nanometre (tox 0.8–1.3 nm gives 0.45 to −0.05 nm).
- D-04: attribution of HC's thickness dependence to the interfaces rests on one film per thickness.
- D-09: the 200 Oe crossings are interpolated across 75 K from two points; the paper's values correspond to interpolating ln HC; linear interpolation moves them by 3–11 K and puts the 10 nm stack 22 K from its step.
- D-11: the merging of the 10 nm steps as "bulk-like" layers is untested.
- E-03: the ≤ 20 Oe offsets attributed to the magnet's remanent field are uncalibrated and vary in sign between stacks.
- E-08: the 1/t ordering holds qualitatively (4 > 6, 10 nm), not quantitatively (I-5).
- F-04: "oxidation stays at the top surface" across the series is measured on one stack.
- Not tied to a claim: the GIXRD incidence angle is missing from the Fig. 1 caption; "Fig. 3(ii)" should be Fig. 3b; δ denotes both the XRR refraction correction and the dead layer; refs. [36], [37] have empty year fields; [17], [56], [72] lack page or article numbers; the 6 nm stack's lower ZFC step is broad (≈ 150–210 K), not sharp; loops after ZFC from 300 K (9 K above bulk TN) vs M(T) from 380 K is an undiscussed protocol difference.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given (intake question not asked because the run was automated).

## 6. References

Seven references were deep-dived (04_references). [46] Strohmeier (abstract): supports the overlayer method as used, within its stated thickness range [C-001]. [47] Tanuma et al. (abstract): supports in part, since it tabulates IMFPs for elemental Co but not CoO, and the 1.2 nm value was not visible [C-002]. [75] Ambrose and Chien (abstract): supports in part, since it shows finite-size reduction of TN in thin CoO layers in CoO/SiO₂, not the exchange-bias blocking temperature [C-003]. [33] Parkin (abstract): supports in part, since it shows oscillatory interlayer coupling with a ≈ 1 nm period through transition metals; Ir specifics were not visible [C-004]. [59] Nogués and Schuller, [76] Demirci et al. and [20] Roy et al. could not be accessed beyond their records [C-009, C-010, C-011]; no verdict rests on them. Also opened: [70] Wang et al. (abstract), which reports exchange bias after zero-field cooling in bulk Ni–Mn–In by a different mechanism [C-005]; [66] Bruvera et al. (abstract), which validates the derivative method for nanoparticle blocking temperatures [C-006]; [60] Meiklejohn and Bean (abstract) [C-007]; [45] Herzer (abstract) [C-008]; [39] Langford and Wilson (abstract, read in Phase 7), which treats the Scherrer size as an apparent size [C-012]; and JCGM 100:2008 (abstract only) for the general requirement of stated uncertainties [C-013]. All 71 references with a findable DOI match their Crossref records, and none carries a notice; [5], [24], [38], [51] and the ICDD cards [36], [37] were not checked.

## 7. Methods

- M-1 Structure: sound for its purpose; XRR anomalies at 2 and 4 nm unexplained; Fig. 4 labels inconsistent.
- M-2 XPS: method sound and reproducible with the density factor; inputs and uncertainty unstated; one stack only; Si/Co interface not probed.
- M-3 Dead layer: M0 reproduces; δ's uncertainty (≈ ±0.18 nm) not given; systematic residuals; the 2.6 nm combination conflicts with the fit (I-2).
- M-4 M–H loops: HC and ΔHEB extraction reproduces; only one temperature below 250 K; no field-cooled loops or field calibration; the 175 K loop shapes bear on I-3 and I-4.
- M-5 ZFC/FCW: derivative used appropriately to locate steps; initial remanent state undescribed; M in arbitrary units.
- M-6 Controls: no capped stack, no single-layer references, one film per thickness — the gap behind I-1, I-3, I-4 and I-6.
- M-7 Consistency: most values agree across text, table and figures; exceptions listed in Section 4 and I-2, I-5.
- M-8 Availability: data on request only.

## 8. What would settle the open questions

1. **A capped reference series** (same stacks with a 2–3 nm protective cap), measured identically: tests whether the oxide causes the asymmetry, the two-step switching and the 175 K enhancement and shift (I-1, I-3, I-4, I-6).
2. **M–H loops between 175 and 250 K in 5–10 K steps for the 4 and 6 nm stacks**, with minor loops: shows whether two coercivities with the predicted moment fractions exist (I-3), and locates the blocking temperature (I-4).
3. **Field-cooled loops (±6 kOe through 291 K) below 175 K** for the 2 and 4 nm stacks, with training: establishes exchange bias and its sign (I-4).
4. **XPS on the 2, 4 and 6 nm stacks, and a profile through the Si/Co interface** (Si 2p, O 1s): tests B-04 and B-06 (I-1).
5. **The MS normalisation volume, sample areas and moment uncertainties, and the fit actually used for Fig. 7b**: settles I-2.
6. **Single-layer Si/Co(t) and Ir/Co(t)/oxide reference films**: separates the layers' contributions (I-1, I-4).

No finding is Critical, so no set is needed to resolve Critical findings; items 1 and 2 together would address most of the Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: XPS shows oxidation confined to the top surface | established |
| B-03: ≈ 1.1 nm of Co forms a ≈ 2 nm CoO-rich layer | established |
| C-06: 2.6 nm of inactive Co in each stack | established in part |
| C-09: top layer magnetically ≈ 1.1 nm thinner than bottom | established in part |
| C-11: nearly constant, temperature-independent inactive thickness | established in part |
| D-05: ZFC magnetisation rises in sharp steps between 171 and 248 K | established |
| D-08: thermally activated switching of continuous layers, not superparamagnetic blocking | established |
| D-10: 4 and 6 nm stacks switch their layers separately | established in part |
| E-01: +50 Oe loop shift of the 4 nm stack at 175 K | established |
| E-04: loop shifts arise from top-Co/oxide exchange coupling | established in part |
| E-05: oxide pins the metallic top Co, giving HC > 1 kOe and ≈ 50 Oe shifts | established in part |
| F-01: the oxide makes the layers magnetically inequivalent | established in part |
| F-02: the asymmetry explains the reversal | established in part |
| F-03: pinning diluted in thicker layers; none left at 2 nm | established in part |
| F-05: a native oxide produces asymmetry, two-step switching and exchange bias | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composite 48° feature | 1 | Supported | none | High |
| A-02 | Scherrer size 4.9–6.6 nm | 1 | Supported | none | High |
| A-03 | D is an effective value and a lower bound | 1 | Supported | none | High |
| A-04 | XRR thickness vs nominal | 1 | Supported | none | High |
| A-05 | Deviations from oxidation and roughness | 1 | Unsupported | Minor | Medium |
| A-06 | TEM grain sizes | 1 | Partially Supported | Cosmetic | High |
| A-07 | No crystalline secondary phase | 1 | Supported | none | High |
| A-08 | Sizes comparable to L0 ≈ 6 nm | 1 | Supported | none | High |
| B-01 | 70% oxidised Co signal at the surface | 1 | Supported | none | High |
| B-02 | Oxidation confined to the top surface | 1 | Supported | none | Medium |
| B-03 | ≈ 1.1 nm Co → ≈ 2 nm CoO-rich layer | 2 | Supported | none | Medium |
| B-04 | All stacks carry a similar oxide | 2 | Unsupported | Major | Medium |
| B-05 | Co²⁺-rich layer above metallic Co | 1 | Supported | none | High |
| B-06 | Si/Co interface taken as sharp | 2 | Unsupported | Major | High |
| B-07 | Co/Ir interfacial broadening | 1 | Supported | none | High |
| C-01 | MS rises from ≈ 550 to ≈ 1250 emu cm⁻³ | 1 | Supported | none | High |
| C-02 | Temperature variation of MS | 1 | Supported | none | High |
| C-03 | Thin or discontinuous Co in the 2 nm stack | 1 | Supported | none | Medium |
| C-04 | M0 = 1422 emu cm⁻³, consistent with bulk Co | 1 | Supported | none | High |
| C-05 | Systematic increase of δ from 0.768 to 0.778 nm | 1 | Unsupported | Minor | High |
| C-06 | 2.6 nm of inactive Co in each stack | 2 | Partially Supported | Major | Medium |
| C-07 | 2 and 10 nm stacks lack ≈ 2.6 nm | 2 | Supported | none | High |
| C-08 | Top layer loses 1.85 nm, bottom 0.75 nm | 2 | Unsupported | Major | Medium |
| C-09 | Top layer magnetically ≈ 1.1 nm thinner | 2 | Partially Supported | Major | Medium |
| C-10 | 2 nm stack top layer ≈ 0.15 nm | 2 | Unsupported | Minor | Medium |
| C-11 | Nearly constant, temperature-independent inactive thickness | 2 | Partially Supported | Major | Medium |
| C-12 | Reduced active volume rather than reduced moment per atom | 1 | Supported | none | Medium |
| D-01 | 5 nm Ir decouples the layers to first order | 1 | Supported | none | Medium |
| D-02 | HC at 175 and 250 K | 1 | Supported | none | High |
| D-03 | HC falls with T, consistent with thermal activation | 1 | Supported | none | High |
| D-04 | Thickness dependence of HC from the interfaces | 2 | Partially Supported | Minor | Medium |
| D-05 | ZFC magnetisation rises in sharp steps between 171 and 248 K | 1 | Supported | none | High |
| D-06 | Single steps for 2 and 10 nm, two for 4 and 6 nm | 1 | Supported | none | High |
| D-07 | Flat FCW branch argues against superparamagnetism | 1 | Supported | none | High |
| D-08 | Thermally activated switching of continuous layers, not blocking | 2 | Supported | none | Medium |
| D-09 | HC reaches 200 Oe at 241, 235, 216 and 187 K, within 20 K of the steps | 1 | Partially Supported | Minor | High |
| D-10 | The 4 and 6 nm stacks switch their two layers separately | 2 | Partially Supported | Major | Medium |
| D-11 | 10 nm layers behave as bulk-like Co and their steps merge | 2 | Unsupported | Minor | Medium |
| D-12 | Steps cannot be assigned to layers from these data | 1 | Supported | none | High |
| D-13 | Lower steps fall from 248 to 171 K with thickness | 1 | Supported | none | High |
| E-01 | +50 Oe shift of the 4 nm loop at 175 K | 2 | Supported | none | Medium |
| E-02 | −55 Oe (2 nm), < 10 Oe (6, 10 nm); ≤ 20 Oe by 250 K | 1 | Supported | none | High |
| E-03 | Offsets ≤ 20 Oe attributed to the magnet's remanent field | 1 | Unsupported | Minor | Medium |
| E-04 | Loop shifts arise from top-Co/oxide exchange coupling | 2 | Partially Supported | Major | Medium |
| E-05 | Oxide pins the metallic Co beneath it, giving HC > 1 kOe and ≈ 50 Oe shifts | 2 | Partially Supported | Major | Medium |
| E-06 | Remanent Co magnetisation can set the bias direction after ZFC | 1 | Supported | none | Medium |
| E-07 | Blocking temperature 175–250 K, below bulk TN, as expected for ≈ 2 nm CoO | 1 | Supported | none | Medium |
| E-08 | Pinning ∝ 1/t, therefore strongest at 4 nm | 2 | Partially Supported | Minor | Medium |
| E-09 | 6 and 10 nm top layers 3.5 and 7 times thicker; expected shifts 14 and 7 Oe | 2 | Contradicted | Major | High |
| E-10 | 2 nm clusters carry only ≈ 10% of the moment | 1 | Unsupported | Minor | Medium |
| E-11 | Grain size plays at most a secondary role | 1 | Supported | none | Medium |
| F-01 | The oxide makes the nominally identical layers magnetically inequivalent | 2 | Partially Supported | Major | Medium |
| F-02 | The asymmetry explains the reversal | 2 | Partially Supported | Major | Medium |
| F-03 | Pinning diluted in thicker layers; almost none left at 2 nm | 2 | Partially Supported | Major | Medium |
| F-04 | Structure changes little; oxidation stays at the top surface | 1 | Partially Supported | Minor | Medium |
| F-05 | A native oxide produces layer asymmetry, two-step switching and low-temperature exchange bias | 2 | Partially Supported | Major | Medium |
| F-06 | Such features should be checked against capped references | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Strohmeier, Surf. Interface Anal. 15, 51 (1990) [46] | abstract | confirmed |
| C-002 | Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) [47] | abstract | confirmed |
| C-003 | Ambrose and Chien, Phys. Rev. Lett. 76, 1743 (1996) [75] | abstract | confirmed |
| C-004 | Parkin, Phys. Rev. Lett. 67, 3598 (1991) [33] | abstract | confirmed |
| C-005 | Wang et al., Phys. Rev. Lett. 106, 077203 (2011) [70] | abstract | confirmed |
| C-006 | Bruvera et al., J. Appl. Phys. 118, 184304 (2015) [66] | abstract | confirmed |
| C-007 | Meiklejohn and Bean, Phys. Rev. 105, 904 (1957) [60] | abstract | confirmed |
| C-008 | Herzer, IEEE Trans. Magn. 26, 1397 (1990) [45] | abstract | confirmed |
| C-009 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 (1999) [59] | metadata | unverified |
| C-010 | Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2012) [76] | metadata | unverified |
| C-011 | Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) [20] | metadata | unverified |
| C-012 | Langford and Wilson, J. Appl. Crystallogr. 11, 102 (1978) [39] | abstract | confirmed |
| C-013 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | abstract | confirmed |

(Statuses as finalized in Phase 7; see 07_verification.md and citations.json. Statements resting on C-009, C-010 and C-011 remain unverified: the 1/t-scaling and exchange-bias-practice references in E-08, E-04 and M-4, and the Co–Si intermixing expectation in B-06, which rests on the paper's own Introduction rather than on [20].)

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- Publisher pages for APS, Springer and Elsevier, and the BIPM site, could not be reached from this session (HTTP 403 or host not allowed). An attempt to fetch the Springer and Elsevier abstract pages through a separate fetching agent was refused by the tool's permission system and was not repeated. Abstracts were read where Crossref or OpenAlex held them; [59], [76] and [20] were reached only as records (re-checked in Phase 7), and no verdict rests on them; [39] and the GUM were reached at abstract level in Phase 7 through OpenAlex.
- No raw data were available; all magnetic values were read from the published figures (Fig. 7a ±5 emu cm⁻³, Fig. 11 ±2 Oe, Fig. 6a ±0.03 kOe and ±20 emu cm⁻³). The loop-shape findings in I-3 and I-4 depend on these readings; the raw loops would settle them.
- The MS normalisation volume is not stated; I-2 assumes the total Co volume, the only normalisation that reproduces the paper's M0 ≈ bulk.
- References without a findable identifier ([5], [24], [36]–[38], [51]) were not record-checked.
- No person has checked this review.
