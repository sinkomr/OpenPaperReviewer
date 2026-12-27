# Review of "Effect of Buried-Interface Preparation for Nb Superconducting Resonators on InP"

| | |
|---|---|
| Paper | arXiv:2609.13673v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares Nb on InP after no oxide removal, in-situ Ar+ milling and ammonium-sulfide passivation. The materials observations largely hold: milling roughens InP and broadens the interface, passivation leaves a flat interface with little O, and neither treatment raised the internal quality factor. The interpretation is weaker than written. There is one film and one chip per preparation; the passivated film differs in O and C through its whole thickness, not only at the interface; and the passivated resonator surfaces went through bake, photoresist and developer before Nb, so they are not shown to be the interfaces that were analysed. The most important reason for caution is this last one: the link between the materials results and the microwave results is not established.

**In plain language.** The authors tried three ways of cleaning a chip surface before coating it with a superconducting metal. The two cleaning methods changed what the materials look like but did not make the test circuits lose less energy. The study cannot say where the energy is being lost. It also cannot be sure that the surfaces examined under the microscope match those in the test circuits.

## 2. What the paper establishes

- Ar+ milling produces pyramidal InP roughness and a much broader Nb–InP transition (A-02).
- The passivated film has a planar interface, far sharper than the milled one and about as sharp as the untreated one (A-08, B-06), with little O and C (A-06).
- In the films measured: grain size and roughness differ clearly (B-01, B-02); the milled film has amorphous, O-containing channels that the passivated film lacks (B-07, B-08); resistance ratios are as quoted (C-03, C-04).
- The single-photon Qi values are read correctly from the data (D-02, D-03), and neither treatment improved Qi on these chips (D-06, E-07).

Done well: two independent substrate indicators for the SIMS interface bounds, with P-based values given alongside In-based ones; a disclosed image-analysis pipeline applied identically to all three films; an explicit account of why one resonance was fitted by a different method (D-12).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The treatment is not separated from the deposition run (A-07, C-02)

Between 100 and 200 s of sputtering the passivated film shows about 80 to 300 times less 18O and 20 to 65 times less C than the as-received film (Fig. 2c against 2a), and its Tc is about 1 K higher. In the as-received film 18O falls towards the substrate, so the substrate oxide is not evidently the source of the film's O. A substrate treatment has no evident way to set the O content far above the interface in a room-temperature deposition; grain-boundary transport or air uptake into a porous film are possible alternatives. The paper does not say whether the films were co-deposited, and there is no etch-only control. The lower interfacial O of the passivated film is shown; that sulfur passivation causes it, and the higher Tc, is not isolated. **Resolve by** co-depositing untreated, HF-only and HF+S substrates and repeating.

#### I-2: The statements on O after milling go beyond the data (A-01, B-04)

The 0.54 O:In ratio is integrated over surface, film and interface. In the raw profiles the 18O intensity at the interface after milling (about 250–380 a.u. at 200–240 s) is not lower than in the as-received film (about 40–320 a.u.); matrix effects and broadening prevent a direct comparison either way. The EDS value of 0.8 comes from independently rescaled maps the paper calls non-quantitative. The continuous O line of Fig. 4c is absent in Fig. 4g, and O is clearly concentrated in through-film channels, but milling is not shown to increase O incorporation overall, and O taken up from air cannot be excluded. **Resolve by** interface-window O quantification on a common calibrated scale and capped films.

#### I-3: The passivated resonator interfaces are not the ones characterized (D-01)

App. E.3 and Fig. S8 show passivation, then a 110 °C bake, photoresist, exposure and TMAH development, then Nb. App. E.3 concludes that Qi differences can be attributed to the sulfur-treated surface. The nominal recipe is shared, but developer may remove or oxidize the sulfur layer and act differently on each surface (hypothesis). **Resolve by** STEM or SIMS on a measured resonator chip.

#### I-4: One chip per condition cannot support the comparisons as worded (D-05, D-10)

At low power the as-received resonator is highest in each position (129/122/108 thousand against 93/97/56 passivated and 84/40/80 milled). "Comparable" is not defined, and chip-to-chip scatter is unmeasured, although even single-resonator values can vary widely [C-011]. The milled chip is below the control at all three positions, but that milling degrades performance rests on this one chip; its lowest resonator (4.0e4) has an asymmetric line shape the paper itself attributes to parasitic reflections, and only one milled resonator was measured near one photon (D-04). What stands: neither treatment improved Qi here, and milling damaged the structure. **Resolve by** several chips per preparation.

#### I-5: The loss channel is not identified (D-07, D-09)

No reference substrate or package, temperature sweep, TLS fit or participation estimate is given. At one photon 1/Qi of resonator A is 7.8e-6 (as-received), 10.8e-6 (passivated) and 11.9e-6 (milled). Between low and high power 15–41 % of the loss disappears (lower limits on the saturable share), most for the milled chip. So the chips differ noticeably (preparation is not separated from chip scatter), most of the loss is power-independent, and substrate, quasiparticle and package loss are untested candidates. **Resolve by** the same Nb process on a low-loss non-piezoelectric substrate in the same package, Qi(T), and TLS fits.

#### I-6: The argument that excludes sulfur loss does not work (E-04)

Finding "S" in all samples does not show equal amounts at the interface. The interface S peak is about 2–3 times larger in the passivated film. The integrated channel follows O in the untreated films and may contain 16O2 (hypothesis; A-09). The sentence should be withdrawn or replaced by a measured interfacial sulfur density on resonator chips.

## 4. Minor and cosmetic points

- A-03: nm widths use one sputter rate from a 130 nm thickness, without uncertainties.
- A-04: 25 nm + 19 nm adds widths linearly; in quadrature it gives 31 nm, not 44 nm.
- A-09: state the mass used for S and the mass resolution.
- B-09: the 130 nm thickness cannot be checked. Scale bars give about 152 nm in Fig. 4a and 112 nm in Fig. 5a (±8 nm) for the same as-received film, and no AFM step data are shown. Please check the calibrations.
- B-03, B-05: single-image, threshold-dependent metrics.
- C-01: the stated 0.2 K resolution is not visible in Fig. 6a.
- D-04: milled resonators B and C have no data near one photon (lowest about 250 and 25).
- D-08: "weak" power dependence is a 15–41 % effect.
- E-01: ref. 25 gives no InP value and no 10 µs estimate [C-001].
- E-03: the monolayer result of ref. 41 used heated, illuminated (NH4)2S [C-004].
- E-05: the passivated interface is not sharper than the untreated one.
- E-06: the added-loss-channel idea is untested; the paper calls its piezoelectric form speculative.
- Grain numbers differ between text and table (17.4/17.3 nm, 439/440).

## 6. References

References opened support their use except: ref. 25 does not give the 10 µs InP figure (supports the GaAs observation only); ref. 41 used a different passivation process; ref. 29 supports sputter roughening but under other conditions. Ref. 46 carries a publisher correction of 6 December 2024, which was not read. Refs. 1–10, 12–19, 21, 23, 24, 26, 28, 30–40 and 42–44 were checked as records only.

## 7. Methods

SIMS with two indicators and STEM/4D-STEM with described processing give a consistent qualitative picture. Gaps: no replicates or etch-only control; characterized films not matched to resonators; SIMS mass assignment; independently rescaled EDS maps; no TLS extraction, temperature dependence or reference device; missing table of fr, Qc and Qi; data on request only.

## 8. What would settle the open questions

1. STEM or SIMS on measured resonator chips (I-3).
2. Co-deposited untreated, HF-only, HF+S and milled substrates, several chips each (I-1, I-4).
3. TLS fits, Qi(T), and a reference substrate in the same package (I-5).
4. Interfacial O and 34S areal densities (I-2, I-6).
5. Thickness calibration and AFM step data (B-09).

There are no Critical findings; items 1–3 are the smallest set that would address the Major ones about microwave loss.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: milling reduces O at the MS interface | established in part |
| A-02: milling roughens InP and thickens the interface | established |
| A-07: S-passivation suppresses interfacial O more effectively | established in part |
| A-08: sharper, smoother interface than milled | established |
| B-04: milling promotes O incorporation through defects | established in part |
| C-02: higher Tc and less damage with passivation | established in part |
| D-02: single-photon Qi values | established |
| D-05: microwave response comparable | established in part |
| D-07: not primarily limited by buried-interface dielectric loss | established in part |
| D-09: dominant loss likely substrate, quasiparticle or package | established in part |
| D-10: aggressive oxide removal damages and degrades | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Milling reduces O at the buried interface | 1 | Partially Supported | Major | Medium |
| A-02 | Milling roughens InP and broadens the interface | 1 | Supported |  | High |
| A-03 | Interface widths in s and nm | 1 | Partially Supported | Minor | High |
| A-04 | 25 nm + 19 nm ≈ 46 nm | 1 | Partially Supported | Minor | Medium |
| A-05 | Milled O:In and C:In | 2 | Supported |  | Medium |
| A-06 | S-passivated O and C at 0.03 | 2 | Supported |  | Medium |
| A-07 | S-passivation suppresses interfacial O | 2 | Partially Supported | Major | Medium |
| A-08 | Sharper and smoother than milled | 1 | Supported |  | High |
| A-09 | S:In ratios as a sulfur signal | 2 | Partially Supported | Minor | Low |
| B-01 | Grain sizes | 1 | Supported |  | High |
| B-02 | RMS roughness | 1 | Supported |  | High |
| B-03 | Milling promotes grain growth; passivation limits it | 2 | Partially Supported | Minor | Medium |
| B-04 | Milling promotes O incorporation through extended defects | 2 | Partially Supported | Major | Medium |
| B-05 | Area fractions | 2 | Partially Supported | Minor | Medium |
| B-06 | Passivated interface planar | 1 | Supported |  | High |
| B-07 | Fine-grained as-received film | 1 | Supported |  | Medium |
| B-08 | Passivation confines the amorphous component | 2 | Supported |  | Medium |
| B-09 | Nb thickness 130 nm | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Tc values | 2 | Partially Supported | Minor | Medium |
| C-02 | Passivation yields higher Tc and less damage | 2 | Partially Supported | Major | Medium |
| C-03 | Resistance ratios | 1 | Supported |  | High |
| C-04 | Higher ratio means less scattering | 1 | Supported |  | High |
| D-01 | Lithography is not a variable | 2 | Unsupported | Major | High |
| D-02 | Single-photon Qi values | 1 | Supported |  | High |
| D-03 | Passivated resonators | 1 | Supported |  | High |
| D-04 | Milled resonators at lowest power | 1 | Partially Supported | Minor | High |
| D-05 | Comparable microwave response | 2 | Partially Supported | Major | Medium |
| D-06 | No simple improvement | 1 | Supported |  | High |
| D-07 | Not primarily limited by the buried interface | 2 | Partially Supported | Major | Medium |
| D-08 | Weak power dependence, not strongly TLS-limited | 2 | Partially Supported | Minor | Medium |
| D-09 | Dominant loss is substrate, quasiparticle or package | 2 | Partially Supported | Major | Medium |
| D-10 | Aggressive oxide removal degrades performance | 2 | Partially Supported | Major | Medium |
| D-11 | Power calibration | 1 | Supported |  | Medium |
| D-12 | CPZM fit of the asymmetric resonance | 1 | Supported |  | Medium |
| E-01 | 10 µs ceiling from ref. 25 | 1 | Unsupported | Minor | High |
| E-02 | 4e4 on InAs/InP | 1 | Supported |  | High |
| E-03 | Monolayer from "this treatment" | 1 | Partially Supported | Minor | Medium |
| E-04 | Sulfur in all samples, so sulfur TLS is not the cause | 2 | Unsupported | Major | High |
| E-05 | Cleaner, sharper interface and better transport | 2 | Partially Supported | Minor | High |
| E-06 | Removing oxide may expose another loss channel | 2 | Unsupported | Minor | Medium |
| E-07 | Evaluate by microwave loss directly | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scigliuzzo et al. 2020 | full_text | confirmed |
| C-002 | Strickland et al. 2024 | full_text | confirmed |
| C-003 | Lee et al. 2019 | full_text | confirmed |
| C-004 | Tao et al. 1992 | abstract | confirmed |
| C-005 | Pearton et al. 1990 | abstract | confirmed |
| C-006 | Frost et al. 2000 | abstract | confirmed |
| C-007 | Purkayastha et al. 2026 | full_text | confirmed |
| C-008 | Deng et al. 2013 | abstract | confirmed |
| C-009 | Baity et al. 2024 | full_text | confirmed |
| C-011 | McRae et al. 2020 | full_text | confirmed |
| C-012 | Murthy et al. 2022 | full_text | confirmed |
| C-013 | Tian et al. 2014 (paper ref. 30) | metadata | unverified |
| C-014 | Kittiwatanakul et al. 2018 (ref. 32) | metadata | unverified |
| C-015 | Gao et al. 2021/2022 (ref. 33) | metadata | unverified |
| C-016 | Quirk et al. 2024 (ref. 39) | metadata | unverified |
| C-017 | Lee et al. 2026 (ref. 40) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values read from figures carry about ±5 to ±15 %.
- Paywalled sources (C-004 to C-006) read as abstracts only; the correction to ref. 46 not read; most background references checked as records only.
- Recalled and not checked against a source: the 16O2 and 32S masses (A-09) and the bulk Nb Tc of about 9.25 K (C-02). No finding's verdict rests on them alone.
- Paper refs. 30, 32, 33, 39 and 40, cited for claims judged here, were not opened.
- Figures were read by one AI model; scale-bar thickness measurements (B-09) should be repeated by a person.
