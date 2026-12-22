# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595, v2 (18 Nov 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies Si/Co/Ir/Co trilayers with an uncapped top Co layer. It claims that the native oxide on top makes the two Co layers magnetically unequal, causes them to switch separately, and pins the upper one at low temperature. The oxide itself is well supported in the one stack where it was measured, and the magnetization steps are convincingly shown to be field-driven switching and not superparamagnetic blocking. The causal claims about the oxide are not established. The most important reason is internal: coercivity and loop shift are read where the total magnetization crosses zero, and with the paper's own layer thicknesses that point is set by the bottom layer, which 5 nm of iridium separates from the oxide. No stack without an oxide was measured for comparison.

**In plain language.** The authors made thin magnetic sandwiches whose top surface rusts in air. They see that some of these sandwiches flip their magnetism in two stages, and that one of them is unusually hard to flip when cold. They say the rust layer causes both. The measurements show the flipping clearly, but they do not show that the rust is the cause, because no rust-free sample was tested and the numbers point to the layer that the rust does not touch.

## 2. What the paper establishes

- **The surface oxide of the 10 nm stack** (B-01, B-03, B-04). About 70% of the surface Co signal is oxidized. The overlayer estimate reproduces: 1.96 nm of oxide from 1.11 nm of Co. The etch profile agrees.
- **Field-driven switching** (D-03). Loops stay open or square up to 380 K, the field-cooled magnetization is flat, and coercivities reach 200 Oe near the steps. Together these exclude superparamagnetic blocking as the origin of the steps.
- **The basic magnetic data** (C-01, C-02, E-01, E-03). M_S rises with thickness, the fitted bulk value of 1422 emu/cc matches cobalt, the 4 nm stack has a coercivity of about 1.1 kOe at 175 K, and its loop is shifted by some tens of oersted.
- **Two steps in the 4 and 6 nm stacks**, of comparable size (part of D-05).
- **Structure** (A-01, A-03, A-04, A-07). The films are nanocrystalline, with a crystallite size that changes too little to explain the coercivity (E-02).
- **Decoupling by 5 nm of Ir** (D-01), **the openness of the step assignment** (D-08), **bias set by remanence as a known effect** (E-08), and **the advice to use capped references** (F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The exchange-bias attribution conflicts with the paper's own layer model (E-06)

The paper reads coercivity and shift at M = 0 and assigns both to the top Co layer, pinned by the oxide. Table 1 gives the 4 nm stack 2.2 nm of magnetic Co on top and 3.3 nm at the bottom. If the layers are decoupled, as the paper states, the total changes sign only when the larger, bottom layer reverses, whichever layer goes first. That layer does not touch the oxide. The paper uses the same argument to say that the 2 nm stack is not pinned (p. 10). A pinned top layer beside a free bottom one would also give a stepped loop at 175 K; Fig. 6a shows one smooth reversal near 1.1 kOe. The weak magnetostatic coupling the paper allows for (p. 4) would be some tens of oersted by our estimate, too little to tie the bottom layer to a pinned top one.

If instead the bottom layer has lost more Co than the top one, the claimed asymmetry (I-3) is reversed. The two claims cannot both hold.

Three further points weaken the attribution. There is no loop below 175 K and none after field cooling. Published blocking temperatures for similar thin CoO on Co are about 130 K (native oxide, C-008) and 186 K (C-007), so 175 K is a poor place to look for strong pinning. The text calls the attribution tentative (p. 8); the abstract and conclusion do not.

What would resolve it: loops of the 4 nm stack after cooling in positive and negative field, from 10 to 200 K, beside a capped 4 nm stack.

#### I-2: No control shows that the oxide causes the switching behaviour (D-07, F-01)

Every stack has the oxide. The two layers also differ because one grows on Si and the other on Ir, and nothing separates this from the oxide. The conclusion tells other groups to check such features against capped references; this study has none. The title, abstract and conclusion nevertheless state the cause as shown.

What would resolve it: the same thickness series capped in situ, with the same measurements.

### 3.2 Major

#### I-3: The 1.1 nm asymmetry and the dead-layer budget do not follow from the data (C-06, C-04, C-05, B-05, A-08, A-05)

- The fit gives a loss of 1.54 nm per nominal Co layer, so 3.1 nm per stack. The paper quotes 2.6 nm, because it takes δ from an equation without an oxide term and then adds the oxide (C-04).
- The loss is not constant. Table 1 gives 2.4, 3.1, 3.9 and 2.4 nm for the 2, 4, 6 and 10 nm stacks. The text compares only the 2 and 10 nm stacks (C-05).
- The magnetization gives one total per stack, so it cannot test whether every stack has the same oxide (B-05).
- The Si/Co interface is taken as loss-free, though the introduction expects intermixing there, and a dead layer of about 0.4 nm is reported for Co on Si(111) (C-010) (A-08).
- By XRR the 2 and 4 nm stacks are 2.1 and 3.1 nm thicker than nominal. Oxidation explains 0.9 nm (A-05).

What stands: the oxide removes about 1.1 nm of Co from the top of the 10 nm stack. The net difference between the layers was not measured. Polarized neutron reflectometry, or a capped series, would settle it.

#### I-4: The two steps are not tied to the two layers, and their sequence is not explained (D-05, D-06)

Two populations of comparable moment switch separately; that they are the two layers is plausible but untested. The step separation is 30 K at 4 nm, 65 K at 6 nm and zero at 10 nm. An influence that weakens as the layers thicken should shrink steadily. There is one stack per thickness, so sample variation is not excluded. Single-layer controls (Si/Co/Ir and Si/Ir/Co) and a replicate would settle it.

#### I-5: The dilution estimate uses a stack that is not in the paper (E-07)

The estimate of 14 and 7 Oe for the 6 and 10 nm stacks scales from a "3 nm stack" that appears in no sample list, table or data figure. Scaling from the 4 nm stack gives 25 and 13 Oe, against +7 and −10 Oe measured, with offsets of up to about 20 Oe. The only quantitative test of the mechanism therefore neither supports nor excludes it. The Fig. 12 panel for 4 nm also says "as for 3nm".

## 4. Minor and cosmetic points

- C-03: the 0.01 nm rise of δ with temperature is far below the 0.4 nm scatter of the fit.
- C-07: 0.15 nm of remaining Co in the 2 nm stack is a small difference of uncertain estimates.
- C-01: M_S of the 4 nm stack at 175 K is 863 emu/cc in Table 1 and about 811 in Fig. 7a.
- B-02: the depth profile covers the 10 nm stack only and stops before the Si interface.
- D-02: the 6 nm stack shows a broad rise, not sharp steps.
- D-04: the lower step of the 4 nm stack is 29 K from the coercivity crossing, not within 20 K.
- E-04: the 2 nm loop is too noisy near M = 0 to resolve a shift of 55 Oe.
- E-05: offsets at 380 K differ between samples, which a common magnet remanence does not explain.
- E-09: the blocking temperature range is only the gap between two measuring temperatures.
- A-06: Fig. 4 as labelled gives the grain sizes the other way round from the text.
- A-02: the Ir lines in Fig. 1 are drawn about 1° below the caption values.
- The abstract says 1–2 nm of Co remain in the 4 nm stack; Table 1 says 2.2 nm.
- Fig. 1's caption omits the incidence angle, and Fig. 12's caption describes a dashed line that is not drawn.

## 5. Concerns raised at intake

None: standard review.

## 6. References

All 20 references looked up match their records, with no notices.

- **Support their use:** [71] (bias set by remanence) and [75] (lower ordering temperature in thin CoO, abstract only).
- **Does not support its use:** [70], which reports bias from an unmagnetized state in a bulk alloy. The sentence is still supported by [71].
- **Could not be read:** [59], the review cited for the basics of exchange bias; [48], cited for the Co 2p assignment; and [14], cited for the dead-layer equation. No verdict rests on them.
- **Not cited, and relevant:** C-008, a sputtered Co film oxidized in air with bias below about 130 K; C-007, bias against Co thickness in CoO/Co; C-010, the dead layer at Co/Si(111).

## 7. Methods

- **Sound:** the XPS estimate for the 10 nm stack; the use of field-cooled curves, loops and H_C(T) together to exclude blocking; the bulk moment as a check on calibration.
- **Gaps:** layer attribution from a total-moment loop (Topic 1); a dead-layer equation that does not match the stack (Topic 2); no field-cooled loops and one temperature below 250 K (Topic 3); no capped or single-layer control and no replicate (Topic 4). Uncertainties are given only for the XRR thicknesses.

## 8. What would settle the open questions

1. **Capped and uncapped stacks from the same deposition**, at least at 4 nm, with the same loops and M(T). Resolves I-2 and most of I-1. *(smallest set)*
2. **Field-cooled loops in both directions**, 10-250 K, on the 4 nm stack. Resolves I-1. *(smallest set)*
3. Single-layer controls, Si/Co/Ir and Si/Ir/Co, for the two steps (I-4).
4. Polarized neutron reflectometry, or moment per area against fitted XRR thickness (I-3).
5. A corrected dead-layer equation and all four stacks in the comparison (I-3); no new measurement needed.
6. The dilution estimate redone from the 4 nm stack (I-5); no new measurement needed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: about 1.1 nm of Co forms about 2 nm of CoO-rich oxide | established |
| D-03: steps are switching, not superparamagnetic blocking | established |
| C-06: top layer magnetically about 1.1 nm thinner | established in part |
| D-05: 4 and 6 nm stacks switch their layers separately | established in part |
| D-07: the oxide governs the reversal | not established |
| E-06: the oxide pins the Co beneath it at 4 nm | not established |
| F-01: a native oxide produces two-step switching and exchange bias | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | diffraction feature | 1 | Supported | — | High |
| A-02 | marker lines in Fig. 1 | 1 | Contradicted | Cosmetic | High |
| A-03 | crystallite size | 1 | Supported | — | High |
| A-04 | XRR thickness against nominal | 1 | Supported | — | High |
| A-05 | cause of the XRR excess | 2 | Unsupported | Major | Medium |
| A-06 | grain sizes | 1 | Contradicted | Minor | High |
| A-07 | no secondary phase | 1 | Supported | — | High |
| A-08 | Si/Co interface taken as sharp | 2 | Unsupported | Major | High |
| B-01 | oxide share at the surface | 1 | Supported | — | High |
| B-02 | oxidation confined to the surface | 2 | Partially Supported | Minor | High |
| B-03 | oxide and consumed Co thickness | 2 | Supported | — | Medium |
| B-04 | chemical identity of the oxide | 2 | Supported | — | Medium |
| B-05 | same oxide on every stack | 2 | Unsupported | Major | High |
| C-01 | M_S against thickness | 1 | Supported | — | High |
| C-02 | M_0 agrees with bulk | 1 | Supported | — | High |
| C-03 | temperature trend of the dead layer | 2 | Unsupported | Minor | High |
| C-04 | total inactive Co | 2 | Contradicted | Major | High |
| C-05 | constant inactive thickness | 2 | Contradicted | Major | High |
| C-06 | magnetic asymmetry of 1.1 nm | 2 | Partially Supported | Major | High |
| C-07 | top layer of the 2 nm stack | 2 | Partially Supported | Minor | Medium |
| D-01 | layers decoupled by Ir | 1 | Supported | — | Medium |
| D-02 | sharp steps | 1 | Partially Supported | Minor | High |
| D-03 | switching, not blocking | 2 | Supported | — | High |
| D-04 | coercivity crossing against steps | 1 | Partially Supported | Minor | High |
| D-05 | separate switching of the two layers | 2 | Partially Supported | Major | Medium |
| D-06 | layer picture explains the sequence | 2 | Unsupported | Major | Medium |
| D-07 | oxide governs the reversal | 2 | Unsupported | Critical | High |
| D-08 | steps not assigned to layers | 1 | Supported | — | High |
| E-01 | coercivity peak at 4 nm | 1 | Supported | — | High |
| E-02 | grain size not the cause | 2 | Supported | — | Medium |
| E-03 | shift of the 4 nm loop | 2 | Supported | — | Medium |
| E-04 | shift of the 2 nm loop | 2 | Unsupported | Minor | High |
| E-05 | high-temperature offsets | 1 | Unsupported | Minor | Medium |
| E-06 | oxide pins the top Co | 2 | Unsupported | Critical | High |
| E-07 | dilution estimate | 2 | Contradicted | Major | High |
| E-08 | bias set by remanence | 1 | Supported | — | High |
| E-09 | blocking temperature range | 2 | Partially Supported | Minor | Medium |
| F-01 | closing statement | 2 | Unsupported | Critical | High |
| F-02 | advice to use capped references | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. S. P. Parkin, Systematic variation of the strength and oscillation period of indirect magnetic exchange coupling through the 3d, 4d, and 5d transition metals, Phys. Rev. Lett. 67, 3598 (1991) | abstract | confirmed |
| C-002 | B. R. Strohmeier, An ESCA method for determining the oxide thickness on aluminum alloys, Surf. Interface Anal. 15, 51 (1990) | abstract | confirmed |
| C-004 | T. Ambrose and C. L. Chien, Finite-Size Effects and Uncompensated Magnetization in Thin Antiferromagnetic CoO Layers, Phys. Rev. Lett. 76, 1743 (1996) | abstract | confirmed |
| C-005 | B. M. Wang et al., Large Exchange Bias after Zero-Field Cooling from an Unmagnetized State, Phys. Rev. Lett. 106, 077203 (2011) | full_text | confirmed |
| C-006 | L. Bufaiçal and E. M. Bittar, Essential aspects of the spontaneous exchange bias effect, J. Magn. Magn. Mater. 599, 172109 (2024) | full_text | confirmed |
| C-007 | F. Radu et al., Interfacial domain formation during magnetization reversal in exchange biased CoO/Co bilayers, arXiv:cond-mat/0204607 (2002) | full_text | confirmed |
| C-008 | W.-T. Lee et al., Ferromagnetic Domain Distribution in Thin Films During Magnetization Reversal, arXiv:cond-mat/0105040 (2001) | full_text | confirmed |
| C-009 | M. Perzanowski et al., Magnetization Reversal Mechanism in Exchange-Biased Spring-like Thin-Film Composite, ACS Appl. Mater. Interfaces 12, 39926 (2020) | full_text | confirmed |
| C-010 | J. S. Tsay et al., Magnetic properties of ultrathin Co films on Si(111) and CoSi2 surfaces, J. Appl. Phys. 85, 4967 (1999) | abstract | confirmed |
| C-011 | J. Nogués and I. K. Schuller, Exchange bias, J. Magn. Magn. Mater. 192, 203 (1999) | metadata | unverified |
| C-012 | M. C. Biesinger et al., Resolving surface chemical states in XPS analysis of first row transition metals, oxides and hydroxides: Cr, Mn, Fe, Co and Ni, Appl. Surf. Sci. 257, 2717 (2011) | metadata | unverified |
| C-013 | D. Singh and M. Senthil Kumar, Study of magnetic anisotropy in Si/Ni multilayers by static and dynamic magnetization processes, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists, and the raw data were not available.
- References [59], [48], [14] and [76] were reached only as records. Several others were read as abstracts.
- Values from figures were read from enlarged crops; the uncertainties given are reading uncertainties.
- Sources C-007 to C-010 give context. The Critical findings rest on the paper's own numbers.
- The argument about the M = 0 crossing assumes, as the paper does, that the layers are decoupled and have the thicknesses in Table 1. The estimate of the residual magnetostatic coupling uses an assumed roughness.
