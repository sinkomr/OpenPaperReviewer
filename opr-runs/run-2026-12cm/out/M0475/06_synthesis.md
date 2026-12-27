# Review of "Molecular engineering for crack-free transfer of single-crystalline oxide membranes onto silicon"

| | |
|---|---|
| Paper | arXiv:2611.25246v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that lowering the molecular weight of a poly(propylene carbonate) (PPC) support by glycolysis reduces water blistering during wet release of SrTiO3 membranes, lowers residue, and gives intact SrTiO3 and La0.7Sr0.3MnO3 membranes on Si. The polymer series and its bulk and surface properties are well mapped, and the transferred membranes shown are of good structural quality. The explanation offered, that higher interfacial energy holds the support to the oxide, is not established: adhesion is never measured, and the paper's own Owens-Wendt model, evaluated for an interface in water, gives weaker adhesion for the more polar polymer. The blister trend rests on one unquantified image per molecular weight, the residue result covers only part of the SFG spectrum, and the decisive transfer comparison changes more than molecular weight.

**In plain language.** The authors made a plastic film used to lift very thin crystal sheets off their growth base, and found that a version with shorter molecules left fewer water bubbles and a cleaner, unbroken sheet in their examples. Their explanation of why it works has not been tested, and a standard estimate from their own measurements points the other way. More repeats and direct measurements of how strongly the film sticks under water would settle it.

## 2. What the paper establishes

- Cracks and blisters are absent at 30 min and present by 60 min, and both are severe at 300 min (A-02, A-03).
- Depolymerization gives a series from about 15 to 183 kDa with Tg and Young's modulus as plotted (B-02, B-04, B-05).
- The PPC surface energy in air rises from about 27.7 to 34.4 mJ/m², almost entirely through the polar term (B-06, B-07).
- Young's modulus does not explain the blistering trend (C-02).
- A 15 kDa support gave a visibly intact SrTiO3 membrane of about 7.5 mm after 200 min in water (E-01), with sharp XRD peaks, flat cross-sections, an ordered plan-view lattice and near-bulk optical constants (E-04, E-06, E-07).
- An intact LSMO membrane that is ferromagnetic and metallic on Si (F-01, F-03, F-04, F-05).
- The time-to-dissolve statement for Sr3Al2O6 agrees with the source (A-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The interfacial-energy mechanism is not established (C-04, C-03)

No adhesion energy between PPC and SrTiO3 is measured, dry or wet. The evidence is contact angles of PPC in air and an argument that stiffness cannot explain the trend. Blisters grow with water at the interface, where the relevant quantity is the work of adhesion in water, W = γ(PPC-water) + γ(STO-water) − γ(PPC-STO). Using the Owens-Wendt form of the paper's equation (2), with water components 21.8 (dispersive) and 51.0 (polar) mJ/m²,

W = 2[(√γ1d − √21.8)(√γ2d − √21.8) + (√γ1p − √51.0)(√γ2p − √51.0)]

where 1 is PPC and 2 the oxide. PPC values obtained from the paper's totals and water angles are (26.7, 1.0) for high Mn and (26.4, 8.0) for 15 kDa. The paper reports no surface-energy components for STO (only a water angle is described for it), so they are swept:

| Oxide (dispersive, polar), mJ/m² | Adhesion in air, high → 15 kDa | Adhesion in water, high → 15 kDa |
|---|---|---|
| 20, 10 | 52.5 → 63.8 | 48.7 → 34.1 |
| 30, 5 | 61.1 → 68.9 | 61.1 → 43.1 |
| 30, 20 | 65.5 → 81.6 | 33.6 → 23.8 |
| 30, 40 | 69.3 → 92.1 | 10.8 → 7.8 |
| 45, 10 | 75.6 → 86.8 | 50.9 → 36.2 |

The fall holds for oxide polar components clearly below that of water. This is a model estimate, not a measurement: the geometric-mean rule is approximate, and the buried interface may differ from the air surface. It does show that higher polarity in air does not by itself imply better adhesion in water. The authors' best reply is that suppression sets in at 57 kDa, where surface energy rises and modulus barely changes (pp. 7-8). That is a correlation over one image per molecular weight, along a series in which other properties also change; specific bonding of hydroxyl ends to the oxide, which the model would miss, is not measured either. Viscoelasticity near Tg, water permeability, osmotically active residues (which drive osmotic blisters) and film thickness are untested alternatives. The empirical benefit of low-Mn PPC can survive; the stated cause, which the Discussion calls a key design parameter, does not yet. The attribution of polarity to hydroxyl end groups (B-08, Minor) is also unmeasured.

**Would resolve it:** wet and dry blister-test or peel energies on SrTiO3 across Mn.

### 3.2 Major

#### I-2: The blister trend is not quantified (C-01)

Fig. 2E has one field per molecular weight and no counts, sizes or repeats. The 57 and 15 kDa fields clearly carry fewer and smaller blisters than the 74 kDa field; the 183 kDa field is a degraded film without comparable domes, so a progressive decrease in size is not visible. **Would resolve it:** size and density distributions on several films per Mn.

#### I-3: The residue reduction is shown only in part (D-01)

In Fig. 2F the SSP CH2/CH3 symmetric and CH bands fall from 116 to 39 to 20 kDa, but the band near 2930 cm⁻¹ does not fall and the PPP band near 2945 cm⁻¹ is nearly the same for 116 and 39 kDa. Replicate spectra are mentioned, but there is no blank, no film count, no second method, the substrate is sapphire, and the 15 kDa and as-received polymers used in the transfers are absent. **Would resolve it:** XPS or AFM on transferred SrTiO3.

#### I-4: The transfer demonstrations do not isolate molecular weight (E-02, G-01, G-02)

Fig. 3A-B compares 15 kDa PPC with as-received PPC, which also has plasticizer, a modulus of about 50-280 MPa (against 800 MPa) and a different Tg. No slowly dissolving sacrificial layer was used: SAO-427 was left in water for 200 min, which emulates an etch of about 3 h but not the longer ones reported for buried Sr3Al2O6 (up to about a day, ref. 24). One membrane is shown per material, yield is not stated, and the LSMO transfer has no process description or control. The narrower statement that stands: in the examples shown, a 15 kDa support gave intact membranes. **Would resolve it:** purified high-Mn against 15 kDa PPC, with yield over several transfers, including an SAO-326 layer.

## 4. Minor and cosmetic points

- A-01: the Sr4Al2O7 lattice constants are DFT-simulated values from ref. 23; ref. 43 reports a Ba aluminate (a = 11.31, b = 11.70, c = 27.19 Å).
- B-03: the depolymerized series reaches about 264 °C, not 270 °C, which is an as-received batch.
- B-01, D-02, F-02: evidence is in supplementary items not posted with v1.
- B-08: end-group attribution without end-group data.
- E-03: XRD cannot show "complete removal" of amorphous residue.
- E-05: XRR and my fit of its minima give about 13 nm; the STEM cross-sections in Fig. 3F-G give about 10-11 nm (and the Fig. 3G scale bar differs from its lattice spacing by about 10%).
- E-08: a linear ε2 plot does not fix Eg ≈ 3.2 eV or bound sub-gap absorption.
- Water contact angle is 98.0° on p. 7 and 97.5° on p. 8.
- "The same approach offer" (p. 5); LSMO growth conditions are missing from Methods.

## 6. References

Refs. 23, 24 and 45 support their use; 44 and 42 support it in part (a different system or regime). Ref. 43 does not support the quoted lattice constants. Ref. 21 supports its use (abstract). Ref. 52 could not be checked for the bulk moment: only the abstract was open, so the 3.5-3.6 µB/Mn comparison (F-03) rests on an unverified source.

## 7. Methods

The polymer synthesis, property series and the set of structural and functional probes are sound. The gaps are replication and quantification of damage, a one-variable transfer control, adhesion measured in water, an independent residue measurement, LSMO process details, uncertainties and a data statement.

## 8. What would settle the open questions

1. Wet and dry adhesion energy of PPC on SrTiO3 across Mn (I-1; with item 2 this is the smallest set for the Critical finding).
2. Water permeability, residual-solute content and rheology of the same batches (I-1).
3. Quantified blisters and cracked area on several films per Mn (I-2, I-4).
4. Transfers with purified 183 kDa and 15 kDa PPC, including SAO-326 and LSMO, with yield (I-4).
5. XPS or AFM residue measurement with blank (I-3).
6. Post the supplement; state which specimen each thickness comes from; give as-grown LSMO data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: interfacial-energy strategy gives crack-free cm membranes | established in part |
| A-03: blistering as origin of cracking | established |
| B-06: surface energy rises at low Mn | established |
| C-01: blisters decrease with lower Mn | established in part |
| C-04: interfacial energy is the dominant factor | not established |
| D-01: less organic residue | established in part |
| E-01: intact cm-scale membrane with 15 kDa PPC | established |
| E-07: bulk-like optical properties | established |
| F-01: crack-free LSMO on Si | established |
| F-04: LSMO ferromagnetic and metallic | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sacrificial-layer lattice constants | 1 | Partially Supported | Minor | High |
| A-02 | Blisters and first cracks at 60 min | 1 | Supported | none | Medium |
| A-03 | Blistering as origin of cracking | 2 | Supported | none | Medium |
| A-04 | SAO-326 takes hours | 1 | Supported | none | High |
| B-01 | Washing raises Mn | 1 | Cannot Evaluate | Minor | High |
| B-02 | Molecular-weight series | 1 | Supported | none | Medium |
| B-03 | Decomposition temperature range | 1 | Partially Supported | Minor | High |
| B-04 | Glass transition | 1 | Supported | none | Medium |
| B-05 | Young's modulus | 1 | Supported | none | High |
| B-06 | Contact angle and surface energy | 1 | Supported | none | Medium |
| B-07 | Polar component drives the change | 2 | Supported | none | High |
| B-08 | Hydroxyl end groups as the cause | 2 | Unsupported | Minor | Medium |
| C-01 | Blisters decrease with lower Mn | 2 | Partially Supported | Major | Medium |
| C-02 | Modulus alone does not explain it | 2 | Supported | none | Medium |
| C-03 | Polarity raises resistance to delamination | 2 | Unsupported | Major | Medium |
| C-04 | Interfacial energy as dominant factor | 2 | Unsupported | Critical | Medium |
| D-01 | Less residue at low Mn | 2 | Partially Supported | Major | Medium |
| D-02 | Orientation does not explain it | 2 | Cannot Evaluate | Minor | High |
| E-01 | Intact membrane with 15 kDa PPC | 2 | Supported | none | Medium |
| E-02 | Blister suppression enables crack-free transfer with slow layers | 2 | Partially Supported | Major | Medium |
| E-03 | XRD after transfer | 1 | Partially Supported | Minor | High |
| E-04 | Rocking curve | 1 | Supported | none | Medium |
| E-05 | Membrane thickness and roughness | 1 | Partially Supported | Minor | Medium |
| E-06 | Flatness in cross-section | 1 | Supported | none | Medium |
| E-07 | Bulk-like optical properties | 1 | Supported | none | Medium |
| E-08 | Edge at 3.2 eV, no sub-gap absorption | 1 | Partially Supported | Minor | Medium |
| F-01 | Crack-free LSMO on Si | 1 | Supported | none | Medium |
| F-02 | LSMO XRD and XRR | 1 | Cannot Evaluate | Minor | High |
| F-03 | Saturation moment | 1 | Supported | none | Medium |
| F-04 | Ferromagnetism and metallicity kept | 1 | Supported | none | Medium |
| F-05 | Origin of the resistivity maximum | 1 | Supported | none | Medium |
| G-01 | Strategy giving crack-free cm-scale membranes | 2 | Partially Supported | Major | Medium |
| G-02 | General applicability | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2024 (ref. 23), read as arXiv:2307.14966v2 | full_text | confirmed |
| C-002 | Kahlenberg 2001 (ref. 43) | abstract | confirmed |
| C-003 | Effendy et al. 2021 (ref. 44), read as arXiv:2106.13371v1 | full_text | confirmed |
| C-004 | Berkelaar et al. 2015 (ref. 45) | abstract | confirmed |
| C-005 | Lu et al. 2016 (ref. 24), accepted manuscript | full_text | confirmed |
| C-006 | Kinoshita et al. 2019 (ref. 42), read as arXiv:1904.12170v1 | full_text | confirmed |
| C-007 | Urushibara et al. 1995 (ref. 52) | abstract | unverified |
| C-008 | Moon et al. 2026 (ref. 21) | abstract | confirmed |

## Appendix C: Limits of this review

- Figures S1-S8 and tables S1-S3 were not available; B-01, D-02, F-02 cannot be judged, and several verdicts could change with them.
- Refs. 21, 43, 45 and 52 were read as abstracts only; the bulk moment quoted from ref. 52 was not verified.
- Other references were checked at most for their bibliographic record; several without identifiers were not checked.
- Values read from figures carry the stated reading uncertainties; thickness from images depends on their scale bars.
- The adhesion estimate is a model with swept oxide parameters.
- No raw data are available.
- No STO surface-energy components are reported in the main text, so the wet-adhesion sign rests on a sweep over assumed values.
