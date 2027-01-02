# Review of "Electric-field-tuned consecutive topological phase transitions between distinct correlated insulators in moiré MoTe2/WSe2 heterobilayer"

| | |
|---|---|
| Paper | arXiv:2602.15466v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the published version, Phys. Rev. Lett. 136, 096503) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an electric field takes a MoTe2/WSe2 moiré bilayer at one hole per moiré cell from a Mott insulator to a quantum anomalous Hall (QAH) insulator and then to a valley-coherent antiferromagnetic insulator, with a field-induced return to a Chern state. The new insulating state, its negative Curie-Weiss temperature, the absence of net spontaneous magnetization and the high-field quantized Hall response above B* are shown. The stronger descriptions are not: valley coherence and long-range order are inferred, the continuous gap collapse at the second boundary uses previously published data from another device placed on the field axis without a stated rule, and the text puts an Rxx crossing at B* that the figure shows near 3 T. The most important reason for narrowing the conclusions is that the second transition's charge gap and criticality are not established in one device.

**In plain language.** A voltage across two atom-thin layers switches the material between different insulating states. The data show a new insulator at high voltage. They do not yet show exactly how its tiny magnets are arranged, or that the change into it is perfectly smooth. One sentence about the magnetic-field data does not match the plotted curves.

## 2. What the paper establishes

- The standing claims (B-01, B-03, B-04, E-01, G-01, G-02): an insulator, a QAH regime and a second insulator appear in sequence; θ is negative, positive, negative.
- G-04, C-06, C-10, C-12, C-13, C-15: layer-resolved MCD shows spontaneous polarization only around the QAH state and a field-induced feature in the high-field insulator that the other three states lack, a useful internal control.
- D-01, D-03: Rxy reaches h/e² and Rxx falls by about four to five orders of magnitude at high field.
- A-01 to A-03, B-05, B-06, B-08, C-01, C-08, E-02, E-05, F-05: supporting statements that hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Rxx crossing is near 3 T, not at B* (D-05, D-06)

The text says the magnetoresistance isotherms cross at B* so that Rxx is temperature independent there, and infers a continuous field-induced transition. In Fig. 3(b) the isotherms cross at ±3.0 ± 0.3 T at about 11 kΩ. At ±1.3 T (the drawn B* lines) the 0.3 and 1.7 K curves are near 4×10^5 and 9×10^4 Ω and the 4-10 K curves near 1.2×10^4 Ω. The Rxy traces of Fig. 3(a) do cross near the drawn lines. Resolution: correct the statement and, if continuity is claimed, scale about a stated field.

![Fig. 3(b) with the crossing marked](figures/fig3b_crossing.png)

*What to look at: red lines mark the crossing, black lines the drawn B*. From Fig. 3(b) of Chang et al., arXiv:2602.15466v1; cropped, enlarged, red lines and label added.*

#### I-2: The gap collapse at Ec and the VC-AFM transition rest on earlier data from another device, aligned by an unstated shift (E-03, G-03)

The Δc points of Fig. 4 match those of Fig. 3c of Li et al. [C-001], taken on a second device (numbered 6 there; the Fig. 4 caption says it is the device of the earlier capacitance study). There the gap closes at 0.674 V/nm on that device's axis and at 0.700 V/nm after that study's stated alignment; here it closes at 0.704 V/nm, next to the transport crossing at 0.7045. No alignment is described and no capacitance data exist above Ec. Continuous closure in that device stands, and Xia et al. [C-004] see a similar closure; its coincidence with this boundary, and reopening into VC-AFM, are not independently shown. The abstract's VC-AFM sentence (G-03) also bundles valley coherence (I-5) and a critical metal (I-3); what stands is an insulator with antiferromagnetic exchange and no net spontaneous moment. Resolution: same-device compressibility through Ec.

![Gap data compared](figures/gap_data.png)

*Redrawn by the reviewer from values read off Fig. 4 of Chang et al. (arXiv:2602.15466v1) and Fig. 3c of Li et al. (arXiv:2107.01796); E positions assume even spacing.*

#### I-3: The QAH window and the critical metal are not delimited (B-02, B-09)

Rxx falls strongly only between about 0.690 and 0.697 V/nm. From 0.697 to 0.704 it is 11-12 kΩ at 1.6 K with weak temperature dependence, which is not the behaviour of a QAH insulator; Li et al. [C-001] called this kind of state a metal. An isotherm crossing near 0.7045 is seen, but without scaling or an extrapolation below 1.6 K a single critical point is not distinguished from a metallic interval. Resolution: Rxx and Rxy versus E at 0.3 K and scaling.

#### I-4: Long-range antiferromagnetic order is not shown (C-14, D-08)

A rounded χ maximum and a smooth rise of Rxx show growing antiferromagnetic correlations, not an ordering temperature or thermodynamic transition; 2D XY and Heisenberg systems have no conventional order at finite temperature [C-011, C-015]. Resolution: a probe of static order.

#### I-5: Valley coherence is inferred by elimination (F-01, F-02)

No measurement is sensitive to in-plane (intervalley) order. Zero spontaneous MCD also follows from domains below the optical spot, slow fluctuations or no static order. The proposal is plausible (the Kane-Mele-Hubbard model has an easy-plane instability [C-010]) but untested. Resolution: spatial or time-resolved MCD and a coherence-sensitive probe.

#### I-6: The Kane-Mele-Hubbard description is not tested (G-05)

The paper compares no data with a model calculation, and the neighbouring QAH state is not what valley-polarized versions predict [C-002]. The transitions stand; the model identification is a candidate. Resolution: a model calculation compared with the sequence and spin configurations.

#### I-7: Priority for an AFM-FM transition rests on order that is not shown (G-06)

The paper grants that field or gate control from ferromagnetism to antiferromagnetic exchange is known [15,26,43] and claims novelty for an AFM-FM transition. Anderson et al. [C-003] already report switching by electric field alone from a ferromagnetic moiré insulator to antiferromagnetic exchange. The difference would be antiferromagnetic order, which is not established here (I-4). Resolution: show static order, or restate the sentence.

## 4. Minor and cosmetic points

- Fig. 4 caption (cosmetic, outside any registered claim): the capacitance device is called "device 2"; [26] calls it device 6.
- B-07 (Minor, Unsupported): A hedged expectation carried over from [26]; no new evidence for first-order character.
- B-10 (Minor, Cannot Evaluate): Fig. S6 was not available.
- C-02 (Minor, Partially Supported): The layer behind the Mott-state data is unclear: Fig. 2(b) is labelled WSe2, which the text says holds no holes there, yet the curve saturates like the hole-doped ones. Stating the layer and window resolves it.
- C-03 (Minor, Partially Supported): The plotted fit curve corresponds to about -3.4 K; the negative sign holds.
- C-04 (Minor, Partially Supported): The curve is linear only at small field and saturates by 3-4 T.
- C-05 (Minor, Partially Supported): 1.65 K is only a factor 2-3 below |theta|; frustration is plausible but not isolated.
- C-07 (Minor, Partially Supported): The plotted fit diverges near 4.7 K, and Fig. 4 gives about 4.6 K.
- C-09 (Minor, Contradicted): Fig. 2(b) shows about 70 % of saturation at 1 T and saturation near 3-4 T.
- C-11 (Minor, Cannot Evaluate): Only one field in the AF state is shown; Fig. S2 was not available.
- D-02 (Minor, Partially Supported): Low-temperature Rxy is noise-dominated below B*, and the drawn lines sit near 1.3 T.
- D-04 (Minor, Partially Supported): Rxy is quantized only above about 5 T at 0.3 K, while at B* Rxx is above 10^5 Ω and no Streda dispersion is shown.
- D-07 (Minor, Cannot Evaluate): Fig. S3 was not available.
- D-09 (Minor, Cannot Evaluate): Figs. S2 and S4 were not available.
- E-04 (Minor, Cannot Evaluate): The activation fits (Fig. S5) were not available; an insulator is seen but the gap values cannot be checked.
- E-06 (Minor, Partially Supported): Compressibility covers only fields up to Ec, comes from another device and is previously published data.
- F-03 (Minor, Partially Supported): Textbook for a bipartite antiferromagnet, but the two cited papers do not show it.
- F-04 (Minor, Unsupported): Offered as a proposal; the experiment does not select it.
- F-06 (Minor, Contradicted): A BKT transition does not produce long-range order.
- F-07 (Minor, Partially Supported): Simple easy-plane canting gives a linear M(B), not the slope change at B* (reviewer's textbook reasoning, not checked against a source).
- F-08 (Minor, Partially Supported): With the stated inputs the Zeeman energy is 0.49-0.69 meV.
- F-09 (Minor, Unsupported): The mechanism is asserted by analogy; no estimate for this bilayer is given.
- G-07 (Cosmetic, Partially Supported): [43] shows it; [15] is a filling-tuned Mott study, not an FM-to-Mott transition.
- The reference to the supplement is a placeholder "[url]"; no data statement.
- Rxx of the QAH state at 5 K differs by about a factor of two between Fig. 1(g) and Fig. 2(c).

## 6. References

[26] supports the first transition and supplies Δc, but places a metal just above the QAH window. [37] supports the QAH optics. [43] supports one statement and already reports part of what the novelty sentence claims. [34] and [15] support in part. [39] and [47] could not be judged from abstracts for the honeycomb Néel comparison; [47]'s spin liquid was not confirmed by later larger simulations [C-009]. [24], cited for the honeycomb picture, and [36], [53], [54] were not assessed.

## 7. Methods

Sound: dense field and temperature sampling, layer-resolved optics in four states, clear high-field quantization. Gaps: no scaling at the critical point; spectral window, fit ranges and uncertainties unstated; device alignment for the gap undisclosed; supplement unavailable; one device per measurement type.

## 8. What would settle the open questions

No finding is Critical. The smallest set for the Major findings, most decisive first:

1. Compressibility through and above Ec on the transport device.
2. Rxx and Rxy versus E at 0.3 K with scaling across the second boundary.
3. Correct the B* crossing statement; show (ν,B) Landau fans.
4. Spatially or time-resolved MCD on both layers and a coherence-sensitive probe.
5. State the layer and window for χ, with fit ranges and errors.
6. Restate the novelty sentence against [43].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Insulator above 0.705 V/nm | established |
| E-01: Sign sequence of theta | established |
| E-03: Continuous gap collapse at Ec | established in part |
| G-01: Two consecutive transitions | established |
| G-02: Mott to ferromagnetic QAH | established |
| G-03: Transition into VC-AFM | established in part |
| G-04: Metamagnetic transition and Chern response | established |
| G-05: Tunable Kane-Mele-Hubbard platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Moiré density | 1 | Supported | none | High |
| A-02 | Layer character of the bands | 1 | Supported | none | High |
| A-03 | Topology on either side of inversion | 1 | Supported | none | High |
| A-04 | Same devices as the earlier study | 1 | Supported | none | Medium |
| B-01 | Insulator below 0.68 V/nm | 1 | Supported | none | High |
| B-02 | Extent of the QAH insulator | 2 | Partially Supported | Major | High |
| B-03 | Quantized Hall resistance | 2 | Supported | none | High |
| B-04 | Insulator above 0.705 V/nm | 2 | Supported | none | High |
| B-05 | No crossing at the first boundary | 1 | Supported | none | Medium |
| B-06 | Transition without gap closure (prior work) | 2 | Supported | none | High |
| B-07 | First transition is weakly first order | 2 | Unsupported | Minor | Medium |
| B-08 | Isotherm crossing at the second boundary | 2 | Supported | none | Medium |
| B-09 | Critical metallic state | 3 | Partially Supported | Major | Medium |
| B-10 | No hysteresis supports continuity | 2 | Cannot Evaluate | Minor | High |
| C-01 | Layer doping | 1 | Supported | none | High |
| C-02 | What the integrated WSe2 MCD measures | 2 | Partially Supported | Minor | Medium |
| C-03 | Mott Curie-Weiss temperature | 2 | Partially Supported | Minor | Medium |
| C-04 | Linear paramagnetic response | 1 | Partially Supported | Minor | High |
| C-05 | Frustration explains the paramagnetism | 2 | Partially Supported | Minor | Medium |
| C-06 | Spontaneous polarization in QAH | 2 | Supported | none | High |
| C-07 | Ferromagnetic Curie-Weiss temperature | 2 | Partially Supported | Minor | High |
| C-08 | Ferromagnetism vanishes at the critical state | 2 | Supported | none | Medium |
| C-09 | Saturation field of the critical state | 1 | Contradicted | Minor | High |
| C-10 | Spectral shift at B* | 2 | Supported | none | High |
| C-11 | B* rises with E | 2 | Cannot Evaluate | Minor | High |
| C-12 | Suppressed slope below B* | 2 | Supported | none | High |
| C-13 | AF Curie-Weiss temperature | 2 | Supported | none | High |
| C-14 | Susceptibility peak as Néel temperature | 3 | Partially Supported | Major | Medium |
| C-15 | Resistance rise below TN | 1 | Supported | none | High |
| D-01 | Quantized Hall resistance at high field | 2 | Supported | none | High |
| D-02 | Slope change at B* | 2 | Partially Supported | Minor | Medium |
| D-03 | Suppression of Rxx | 2 | Supported | none | High |
| D-04 | Metamagnetic transition to Chern insulator | 3 | Partially Supported | Minor | High |
| D-05 | Rxx temperature-independent at B* | 2 | Contradicted | Major | High |
| D-06 | Continuous field-induced transition | 3 | Unsupported | Major | High |
| D-07 | Kink and shift weaken on warming | 2 | Cannot Evaluate | Minor | High |
| D-08 | Thermodynamic phase transition | 3 | Partially Supported | Major | Medium |
| D-09 | B* tracks |theta| | 2 | Cannot Evaluate | Minor | High |
| E-01 | Sign sequence of theta | 2 | Supported | none | Medium |
| E-02 | Spontaneous polarization only in QAH | 2 | Supported | none | Medium |
| E-03 | Continuous gap collapse at Ec | 3 | Partially Supported | Major | High |
| E-04 | Gap reopens above Ec | 2 | Cannot Evaluate | Minor | High |
| E-05 | Smooth gap at the first boundary | 1 | Supported | none | High |
| E-06 | Three probes determine the diagram | 2 | Partially Supported | Minor | High |
| F-01 | Zero MCD rules out out-of-plane Néel | 3 | Partially Supported | Major | Medium |
| F-02 | The AF state must be valley-coherent | 3 | Unsupported | Major | Medium |
| F-03 | Collinear order on the honeycomb | 1 | Partially Supported | Minor | Medium |
| F-04 | Proposed Néel structure | 3 | Unsupported | Minor | Medium |
| F-05 | Broad peak and BKT | 2 | Supported | none | Medium |
| F-06 | Long-range order below BKT | 2 | Contradicted | Minor | Medium |
| F-07 | Canting explains the transition at B* | 3 | Partially Supported | Minor | Medium |
| F-08 | Zeeman and exchange scales | 2 | Partially Supported | Minor | High |
| F-09 | Polaron shift from spin-dependent tunnelling | 2 | Unsupported | Minor | Low |
| G-01 | Two consecutive transitions | 3 | Supported | none | Medium |
| G-02 | Mott to ferromagnetic QAH | 2 | Supported | none | Medium |
| G-03 | Transition into VC-AFM | 3 | Partially Supported | Major | High |
| G-04 | Metamagnetic transition and Chern response | 3 | Supported | none | Medium |
| G-05 | Tunable Kane-Mele-Hubbard platform | 2 | Partially Supported | Major | Medium |
| G-06 | No earlier pure E-field AFM-FM transition | 3 | Unsupported | Major | Medium |
| G-07 | Cited precedents for FM to AFM-Mott | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Quantum anomalous Hall effect from intertwined moiré bands, Nature 600, 641 (2021) | full_text | confirmed |
| C-002 | Tao et al., Phys. Rev. X 14, 011004 (2024) | full_text | confirmed |
| C-003 | Anderson et al., Science 381, 325 (2023) | full_text | confirmed |
| C-004 | Xia et al., Optical readout of the chemical potential of two-dimensional electrons, Nat. Photonics 18, 344 (2024) | full_text | confirmed |
| C-005 | T. Devakul and L. Fu, Quantum anomalous Hall effect from inverted charge transfer gap (2021) | abstract | confirmed |
| C-006 | Tang et al., Simulation of Hubbard model physics in WSe2/WS2 moiré superlattices, Nature 579, 353 (2020) | abstract | confirmed |
| C-007 | N. Read and S. Sachdev, Large-N expansion for frustrated quantum antiferromagnets, Phys. Rev. Lett. 66, 1773 (1991) | abstract | confirmed |
| C-008 | Meng et al., Quantum spin liquid emerging in two-dimensional correlated Dirac fermions, Nature 464, 847 (2010) | abstract | confirmed |
| C-009 | Sorella et al., Absence of a Spin Liquid Phase in the Hubbard Model on the Honeycomb Lattice (2012) | abstract | confirmed |
| C-010 | S. Rachel and K. Le Hur, Topological insulators and Mott physics from the Hubbard interaction, Phys. Rev. B 82, 075106 (2010) | abstract | confirmed |
| C-011 | J. M. Kosterlitz and D. J. Thouless, Ordering, metastability and phase transitions in two-dimensional systems, J. Phys. C 6, 1181 (1973) | abstract | confirmed |
| C-014 | S. L. Sondhi et al., Continuous quantum phase transitions, Rev. Mod. Phys. 69, 315 (1997) | abstract | confirmed |
| C-015 | N. D. Mermin and H. Wagner, Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models, Phys. Rev. Lett. 17, 1133 (1966) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary figures S1-S6 and methods were not available; the publisher version (PRL) and its supplement were not opened, so this review applies to arXiv v1 only.
- Values were read from figures; uncertainties are reading estimates. The match of the Δc data is a visual comparison of the two figures.
- Sources were read as preprints (C-001 to C-004 in full) or abstracts as listed; [24], [36], [40], [45], [46], [48]-[54] were not assessed for content (48 abstract only).
- Phase 7 was done by a separate agent using the same model; no human check.
