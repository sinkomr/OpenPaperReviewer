# Review of "Quantized Transport through a Supermoiré Chern Mosaic"

| | |
|---|---|
| Paper | arXiv:2608.26252v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a C = −6 Chern gap emanating from charge neutrality in magic-angle helical trilayer graphene, and argues from Hofstadter and orbital-Zeeman calculations that a magnetic field makes the Chern numbers match across the two supermoiré domain types, so that the domain-wall network gaps. The state itself and the Chern-number bookkeeping of the model hold. Three points need narrowing. The Hall resistance is not within 2% of −h/6e² once antisymmetrized in field: the paper's own Fig. S7D is 2.8 to 4.2% off between 3 and 8 T. The temperature series and Arrhenius fits are marked at filling factors where the C = −6 line does not fall. And the gap is shown for the probed current path of one device, not shown to extend across both domain types. The most important reason for caution is that the evidence for a *global* gap rests on one contact configuration, with no test of the ordinary alternative that one domain type dominates that path.

**In plain language.** The authors made a three-layer graphene stack that should contain a patchwork of regions with conducting seams between them, yet in a magnetic field it behaves almost like one uniform quantum Hall-type insulator. The effect is there. The precision quoted is better than the fully processed data show, some supporting temperature data are labelled with densities that do not match, and the explanation, that every region and seam has become insulating, is plausible but not directly tested.

## 2. What the paper establishes

- A Rxx minimum follows a Středa line of slope C = −6 from neutrality, with Rxx ≈ 100 Ω above 5 T and Ryx near −h/6e² (B-01, B-03, B-04). The same line appears at 4.6 K, 300 mK and 37 mK.
- Cooling does not improve quantization (C-01). Symmetrization changes Rxx by little (first part of C-03).
- At finite displacement field, C = −10 and −14 states also emanate from neutrality with Hall values near h/Ce² (C-06). A C = −6 feature recurs, without quantization, in a second device (C-07).
- The premise (a domain mosaic with opposite valley Chern numbers) is supported by cited theory and imaging (A-01, A-05), and the same device earlier showed an anomalous Hall effect consistent with a network (A-02). A separate sample shows strained stripe-like modulations (A-04).
- Within single-particle models near 1.8°, a field-driven valley-selective transition exists (D-01), above which both domains have equal Chern numbers per flavor (D-02, E-03), over a range of angles (D-03).
- Done well: both raw and (anti)symmetrized data are shown, low-temperature data with negative Rxx are not hidden, other devices with poorer behaviour are reported, and the model's sensitivity to twist angle is shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 2% Hall quantization holds only for part of the raw data (B-02, C-03, C-04)

Raw Ryx (Fig. 2C) is at most about 2.4% from −h/6e², and within 2% above about 5.3 T. After antisymmetrization in field, which removes longitudinal admixture, Fig. S7D reads −0.171 to −0.174 h/e² from 3 to 8 T, 2.8 to 4.2% off and outside the ±2% band drawn there. Sec. S5 gives "1.4% to 2.9% deviations from quantization", but those numbers are the raw-to-antisymmetrized difference (60 to 125 Ω) divided by h/6e² (C-03). The remaining offset is ascribed to preamplifier and demodulation gain drift citing Ref. [60] (C-04); that work, as read in its preprint and published abstract, is about voltmeter input impedance producing a spurious Rxx [C-006], and no gain error budget is given. The narrower statement that stands is: quantized to within about 4%, consistent with C = −6. **To resolve:** a reference resistor through the same chain, and antisymmetrized Ryx with its error budget.

![Antisymmetrized Hall resistance along the C = −6 gap lies below the ±2% band](figures/fig_s7d_antisym_hall.png)

*What to look at: the blue curve runs below the gray ±2% window around −h/6e². From Fig. S7D of Xia et al., arXiv:2608.26252v1; cropped, not otherwise changed.*

#### I-2: The activation data are marked off the C = −6 line (B-05, B-06)

With 4n_s = 7.45×10¹² cm⁻², C = −6 falls at ν = −0.23 at 3 T and −0.43 at 5.5 T, as Fig. 2A shows. Fig. 2D, E and Fig. S6 mark and fit ν = −0.13 and −0.83, and the caption says these are where C = −6 is expected. One charge-neutrality offset cannot reconcile both. The quoted gaps (1.17 and 4.86 meV) are therefore not shown to belong to the C = −6 state, and their comparison with theory (D-04, Minor) falls with them. The 3 T fit also spans only half a decade in Rxx. This may be an axis or labelling error with sound underlying data; the paper does not let a reader tell. The Středa line and the low Rxx do not depend on these fits. **To resolve:** the fan from the same cool-down with extraction densities marked, and refitted gaps. Relatedly, the upper ν axis of Fig. 2B, C disagrees with Fig. 2A (B-07, Minor).

#### I-3: A gap across both domain types is inferred, not tested (E-01, E-02, E-04)

The data show a C = −6 gap along the probed path of one device in one contact configuration. No second contact pair, nonlocal measurement or image shows that this path crosses both domain types. A small uniform heterostrain can turn a whole device into one domain type [C-003], strain reshapes domains [C-005], and some network geometries give quantized values [C-001]. The other devices repeat the C = −6 feature but with Rxx of kΩ and no quantization (device 3 reads Ryx = −0.16 h/e² on a very faint dip), so they support a gap in domains and not the absence of conducting walls (E-02). The earlier anomalous Hall effect on this device (A-02) is the best evidence that domains are present, but the paper itself notes the structure can change between cool-downs. The narrower statement that stands: transport is consistent with a globally gapped mosaic. **To resolve:** all contact pairs and nonlocal resistance, with local imaging of the transport device.

## 4. Minor and cosmetic points

- Ref. [14] shows geometry- and lead-dependent network resistances, some quantized; it does not state a fine-tuning requirement (A-03).
- The strain correction to θ is not an order of magnitude below 0.02° at the upper end (0.7%) of the quoted strain range (A-06).
- The upper filling axis of Fig. 2B, C has about twice the slope of Fig. 2A (B-07).
- "Likely dominated by bulk conduction" is not tested (C-02); 300 mK and 37 mK deviations are larger than "similar" suggests (C-05).
- Poor quantization from ν = −4 is attributed to twist disorder in the main text and offered as evidence for domain walls in Sec. S8 (C-08).
- Calculated versus measured gaps (D-04) depends on I-2.
- The cited work shows twins and quantization separately in the Bi2Te3 family, not in the same samples (E-05).
- Cosmetic, without separate claims: energy axes of Figs. S13 and S16–S21 read eV for meV; Fig. S22 shows an unexplained "Device 4"; the data deposit [54] has no identifier; the ±0.02 on the Středa slope omits calibration (B-03).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supporting their use: [1], [3], [4] (preprint), [5] (preprint), [36]. In part: [14] (geometry dependence, not fine tuning), [37] (twins, abstract), [38] (quantization, not twins). Not supporting: [60], as read in its preprint and published abstract. Not verified: [39] (abstract only; it does not settle the point) and the background references.

## 7. Methods

Quantization is quoted without instrument calibration or uncertainty. Density labels in Figs. 2B–E are inconsistent with the fan. Device 1 is shown in one contact configuration, and Rxx < 0 at low temperature shows that admixture can be large. The calculations give parameters and show twist-angle sensitivity; Chern numbers of Hofstadter gaps are assigned by tracing Středa lines, not from eigenstates, and theory code is on request. Data are said to be deposited but no identifier is given.

## 8. What would settle the open questions

1. Rxx, Ryx at ±B and nonlocal resistance on all contact pairs of device 1 (I-1, I-3).
2. A calibration of the measurement chain and an error budget for Ryx (I-1).
3. Neutrality point and gate calibration of the temperature-series cool-down, with corrected axes and refitted gaps (I-2).
4. Local imaging of the transport device, or a second device with low Rxx (I-3).

No finding is Critical. Items 1 to 3 would resolve most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: domain mosaic with gapless network | established |
| B-01: C = −6 gap from neutrality | established |
| B-02: Hall resistance within 2% | established in part |
| D-01: field-driven valley-selective transition (model) | established |
| D-02: matched Chern numbers per flavor above it | established |
| E-01: quantized transport attests to a global gap | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Domain mosaic and gapless network | 1 | Supported | none | High |
| A-02 | Earlier AHE on this device | 1 | Supported | none | Medium |
| A-03 | Network quantization needs fine tuning | 2 | Partially Supported | Minor | Medium |
| A-04 | TFM image of distorted supermoiré | 2 | Supported | none | Medium |
| A-05 | Strain keeps domain Chern numbers | 1 | Supported | none | Medium |
| A-06 | Strain correction to twist angle | 1 | Partially Supported | Minor | High |
| B-01 | C = −6 state from neutrality | 2 | Supported | none | High |
| B-02 | Hall quantization to 2% | 2 | Partially Supported | Major | High |
| B-03 | Středa slope | 1 | Supported | none | Medium |
| B-04 | Values along the gap, raw data | 1 | Supported | none | Medium |
| B-05 | Position of C = −6 in D and E | 1 | Contradicted | Major | High |
| B-06 | Arrhenius gaps | 2 | Unsupported | Major | High |
| B-07 | Upper ν axis of Fig. 2B, C | 1 | Partially Supported | Minor | High |
| C-01 | No improvement on cooling | 1 | Supported | none | High |
| C-02 | Cause of residual deviations | 2 | Unsupported | Minor | Medium |
| C-03 | Size of symmetrization correction | 2 | Contradicted | Major | High |
| C-04 | Offset ascribed to gain drift | 2 | Unsupported | Major | Medium |
| C-05 | 300 mK quantization level | 1 | Partially Supported | Minor | High |
| C-06 | C = −10, −14 at finite D | 2 | Supported | none | High |
| C-07 | C = −6 feature in device 2 | 2 | Supported | none | Medium |
| C-08 | Domain walls inferred from ν = −4 | 2 | Unsupported | Minor | Medium |
| D-01 | Field-driven valley-selective transition | 2 | Supported | none | Medium |
| D-02 | Matched Chern numbers per flavor | 2 | Supported | none | High |
| D-03 | Angle range of the gap | 1 | Supported | none | Medium |
| D-04 | Calculated against measured gaps | 1 | Unsupported | Minor | High |
| E-01 | Global gap across the mosaic | 3 | Partially Supported | Major | Medium |
| E-02 | Argument against a fine-tuned network | 2 | Partially Supported | Major | Medium |
| E-03 | Remote gap closes at walls | 2 | Supported | none | Medium |
| E-04 | State realizes global gap with mosaic | 3 | Partially Supported | Major | Medium |
| E-05 | Twin-domain analogy | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bhattacharjee et al., arXiv:2604.08654 | full_text | confirmed |
| C-002 | Xia et al., Nature Physics 21, 239 (preprint read) | full_text | confirmed |
| C-003 | Devakul et al., Sci. Adv. 9, eadi6063 (preprint read) | full_text | confirmed |
| C-004 | Kwan et al., PRB 109, 125141 (preprint read) | full_text | confirmed |
| C-005 | Hoke et al., arXiv:2410.16269 | full_text | confirmed |
| C-006 | Fischer and Grayson, arXiv:cond-mat/0411518 | full_text | confirmed |
| C-007 | Han et al., Nat. Nanotechnol. (preprint read) | full_text | confirmed |
| C-008 | Fox et al., PRB 98, 075145 (preprint read) | full_text | confirmed |
| C-009 | He, Kou, Wang, PSS RRL 7, 50 (2013) | abstract | unverified |
| C-010 | Kriegner et al., J. Appl. Cryst. 50, 369 (2017) | abstract | confirmed |

"Full text" for preprints means the copy was opened and the relevant sections read or searched.

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; preprints were read. The finding against Ref. [60] (C-04) rests on its preprint and published abstract.
- Only the abstracts of Refs. [37] and [39] were read; background references were checked at most as records.
- The data and code repositories were not opened, so no value was recomputed from raw data; plotted values were read from rendered figures (typical uncertainty ±0.0004 h/e² for Figs. 2C and S7D).
- Ref. [5] may describe measurement details not repeated in this paper; only the parts named above were read.
- The Hofstadter and orbital-Zeeman calculations were not reproduced.
