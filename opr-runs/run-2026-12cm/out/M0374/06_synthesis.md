# Review of "Self-similarity between blends of polyvinyl butyral: examples from rheology, water transport, and bubbling behaviour"

| | |
|---|---|
| Paper | arXiv:2611.38900v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the journal version, doi:10.1140/epje/s10189-026-00653-0). Publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares two commercial plasticized PVB sheets, a softer one (C-PVB, RB41) and a stiffer one (S-PVB, DG41), in shear rheology, water sorption, water diffusion and bubble growth on heating, and reports that each property of one can be scaled onto the other, with hydrogen bonds as a plausible reason. The measured differences are clear, and the sorption isotherms superpose well with one factor and the diffusivities to within about 20 %. The other collapses are approximate or cover a limited range. The bubbling analysis is the weakest part: the shift formula is not a physical relation, the growth-rate law is not derived, and the inset offered as the superposition plots bubble area against an undefined modulus. The single most important point: the data show that empirical factors bring the two materials close, but not that a common hydrogen-bond mechanism or the stated bubbling argument explains why.

**In plain language.** Two versions of the plastic film used in safety glass, differing in how much softener they contain, behave differently. The authors show that simple rescaling makes many of their curves nearly coincide. That works well for water uptake and less well elsewhere. The explanations offered for why, and for when bubbles appear, are not yet established by the measurements.

## 2. What the paper establishes

- The stiffer S-PVB has a higher plateau modulus and a lower crossover frequency (B-01, B-04), and its van Gurp-Palmen plots show where time-temperature superposition starts to fail, which the paper reports itself (B-05).
- S-PVB takes up somewhat more water and diffuses it about two to three times more slowly (G-01, E-02). D falls with humidity (E-01), and the isotherms are fitted by a clustering model (D-03).
- One factor of 1.08 superposes the two sorption isotherms (D-07).
- On identical ramps S-PVB starts bubbling at a higher temperature and shows less growth by the end of the ramp; both are fluid by then (F-01, F-03, F-04).
- The two sheets differ in plasticizer level (A-01); the protocol for rheology is described (A-04).
- Methods done well: raw storage-modulus data are shown, shifting is done by a least-squares routine, the validity test for superposition is plotted, and the two-interface limitation of the imaging is stated.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The rheology collapses, and "all properties overlap", are approximate and range-limited (C-01, C-03, G-02)

The abstract says all properties form overlapping curves. In the Fig. 7 inset the shifted shift factors still differ by up to about 0.3 decades (a factor of 2), mostly in mid-range, not at low temperature as written. In Fig. 8B the G'' curves separate above about 2 rad/s and differ by about 2.5 at 10 rad/s, inside the range called a perfect overlap. Sorption superposes well (D-07), and diffusion does to within about ±20 % (E-03). Residual plots over a stated range would settle each.

#### I-2: The bubbling shift is not derived (F-07, F-06)

ΔTB = ΔTβR × βR/βD multiplies a 5 K offset by a ratio of rates and gives 15 K. A rate ratio converts into a temperature offset through the temperature sensitivity of the rate, not by multiplication; with ΔTβR = 0 the formula gives no shift for any rate ratio. A rough reviewer estimate from that route (assumed Ed = 20-42 kJ/mol and a modulus slope read from the related preprint arXiv:2412.04617) gives about 10-13 K, so the order of magnitude is plausible but the agreement does not test the argument. The statement that diffusion and softness are "principally responsible" also rests on assumed equal activation energy and heat of solution, and leaves out air, which the same group's preprint treats as competing with water.

#### I-3: The growth-rate law has no shown basis (F-05)

κ ∼ KD/ΓG is stated, not derived. The abstract of [50] reports a threshold of 5G/2 and diffusion-controlled growth, with no 1/G rate; [51] gives a cavitation threshold pressure. A derivation, or a test that varies one factor, would resolve it.

#### I-4: The superposition inset does not show the described shift (F-08)

The caption and text say C-PVB is translated by ΔTB. The top inset of Fig. 12 has "G [Pa]" on its abscissa, from 10^7 down to 10^1, which the main text does not define at this point (the unavailable SI, said on p.9 to give G(t), may) and which reaches far below the measured moduli. The main panel itself does support an offset near 15 K for A/A0 up to 1.13, the largest value S-PVB reaches. Showing A/A0 against T − ΔTB and defining G would settle it.

#### I-5: Water uptake difference is what dilution predicts (D-06)

Uptake is per total sheet mass. With 27 and 17 wt% plasticizer, a non-sorbing plasticizer alone gives S/C = 0.83/0.73 = 1.14; the paper finds 1.08. Per mass of resin the softer sheet takes up as much or slightly more. The data therefore give no support to plasticizer deactivating hydroxyl sites, unless the plasticizer itself takes up substantial water, which was not measured. This holds whether 27 and 17 wt% are fractions of the sheet or additions per resin mass. The levels are from a source not opened (A-02).

#### I-6: The interconversion expressions are incomplete (G-03)

The sorption and diffusion expressions are usable, and the modulus expressions work over the terminal and plateau range (the caption's "TS|C" is evidently a typo for Tg|C + 50 K). The bubbling relation is not derived (I-2), so the set does not cover all the properties on an established footing.

#### I-7: Hydrogen bonds are not tested (G-04)

The paper states that topology, density and free volume change too and cannot be separated, then concludes that the findings "support" hydrogen bonds as plausible. Consistency is shown; support over the alternatives is not. Nothing measured probes hydrogen bonds or varies hydroxyl content. Dilution, a free-volume or Tg shift and entanglement density remain open. Bond-population measurements or a hydroxyl-content series would discriminate.

## 4. Minor and cosmetic points

- Plasticizer levels and C-PVB water data rest on sources not read (A-02, A-03).
- Terminal slopes are about 0.55-0.66, not yet 0.5 (B-02); no change in the G'-G'' gap is visible at matched crossover (B-03); the G' gap narrows with temperature only at high frequency (B-06).
- Departure from universal WLF constants does not by itself show a fundamentally distinct temperature dependence (B-07).
- The S-PVB reptation time is longer by several times (about 3 at the crossover, up to about 7 at fixed modulus); an order of magnitude is not shown (B-08).
- Hydrogen-bond "signatures" come from a model copolymer and are not unique (B-09).
- S-PVB's excess uptake is about 10 % at all activities, including low ones (D-01); the isotherm is not linear up to 0.5 (D-02).
- Cluster sizes differ by under 1 % at equal activity (D-04). The printed ks*, kp* put into eq. 5 give 1.00, not the plotted 1.1-2.3; the footnote saying the variable does not matter is wrong for eq. 5, while Fig. 10 itself is consistent (D-05).
- The quoted S-PVB onset (110 °C) matches Fig. 12; the C-PVB curve rises clearly from about 100 °C rather than 90-95 °C, and its end ratio reads 1.57, not 1.52 (F-02).
- The quoted Me,app values (4.3 and 7.9 kg/mol, ratio 1.84) do not match the quoted moduli, which give 4.6 and 6.0 kg/mol at 333 K, nor the βR = 1.3 used. The collapse and ΔTB use 1.3, so correcting the values leaves the conclusions standing; with 1.84, ΔTB would be 21 K (C-02).
- Typos: the second Me,app is labelled S; "G'|D" for "G'|C"; "Aanton Paar"; reference [2] repeats an author.

## 6. References

[51] was read in full (arXiv version) and supports an interface-dependent cavitation constant, not a rate law. [36] (abstract) supports the 0.5 scaling in a different polymer. [24], [50] (abstracts) could not settle the use made of them. [30] and [34], sole sources of Tg and plasticizer levels, could not be opened, and [30] is listed without title or venue. The authors' related preprint arXiv:2412.04617, not cited, bears on Fig. 12.

## 7. Methods

Rheology is carefully set up and its superposition checked, but cross-material collapses lack residuals. The water comparison mixes new and published data, without uncertainties or specimen thickness. Bubble error bars are spatial, from one sample per material as far as stated. Data are on request only; the supplement is not in the arXiv version.

## 8. What would settle the open questions

No Critical finding. Most decisive first:

1. A/A0 against T − ΔTB with replicate ramps, and the definition of G (F-08).
2. Isotherms per resin mass, both sheets on one protocol, with measured plasticizer fractions (A-02, A-03, D-06).
3. Residuals and tan δ for the rheology collapse, with the shift values (C-01, C-03).
4. A derivation of κ and of ΔTB with measured Ed and G(T), including air; bubbling at dry and matched water content (F-05 to F-07).
5. Corrected Me,app values and the temperature used (C-02); φs-fitted ENSIC constants (D-05).
6. A hydroxyl-content series or FTIR bond populations (G-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: same monomers, different plasticizer | established |
| C-01: shift factors collapse | established in part |
| C-03: G', G'' collapse | established in part |
| D-07: isotherms collapse | established |
| E-03: diffusivities collapse | established |
| F-03: higher onset, smaller bubbles | established |
| F-07: predicted 15 K shift | established in part |
| F-08: bubbling superposition | established in part |
| G-01: markedly different properties | established |
| G-02: all properties overlap | established in part |
| G-03: analytical interconversion | established in part |
| G-04: hydrogen bonds support | established in part |
| F-06: diffusion and softness principally responsible | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same monomers, different plasticizer level | 1 | Supported | none | Medium |
| A-02 | Plasticizer contents 27 and 17 wt% | 1 | Cannot Evaluate | Minor | High |
| A-03 | C-PVB water data come from ref. 24 | 1 | Cannot Evaluate | Minor | High |
| A-04 | Rheology preparation and protocol | 1 | Supported | none | Medium |
| B-01 | Three viscoelastic regimes | 1 | Supported | none | High |
| B-02 | Terminal slopes approach 0.5 | 1 | Partially Supported | Minor | Medium |
| B-03 | G'-G'' gap shrinks with less plasticizer | 2 | Unsupported | Minor | Medium |
| B-04 | Crossover frequency and plateau modulus shift | 1 | Supported | none | Medium |
| B-05 | Van Gurp-Palmen shift breaks TTS | 1 | Supported | none | Medium |
| B-06 | Narrower G' gap at 140 °C | 2 | Partially Supported | Minor | Medium |
| B-07 | Temperature dependence unlike apolar polymers | 2 | Partially Supported | Minor | Medium |
| B-08 | Reptation time differs by up to 10x | 2 | Partially Supported | Minor | Medium |
| B-09 | Terminal features are hydrogen-bond signatures | 2 | Partially Supported | Minor | Medium |
| C-01 | Shift factors collapse by a temperature translation | 2 | Partially Supported | Major | Medium |
| C-02 | Apparent entanglement molecular weights | 2 | Contradicted | Minor | High |
| C-03 | G' and G'' collapse over six decades | 2 | Partially Supported | Major | Medium |
| D-01 | S-PVB absorbs more water, diverging with activity | 1 | Partially Supported | Minor | High |
| D-02 | Linear Henry regime up to a ≈ 0.5 | 1 | Contradicted | Minor | High |
| D-03 | ENSIC fit implies water clustering | 2 | Supported | none | Medium |
| D-04 | Mean cluster size smaller in S-PVB | 2 | Partially Supported | Minor | High |
| D-05 | Fitting variable does not affect conclusions | 1 | Partially Supported | Minor | High |
| D-06 | Plasticizer deactivates VOH sorption sites | 2 | Unsupported | Major | High |
| D-07 | Sorption isotherms collapse with β*A = 1.08 | 2 | Supported | none | Medium |
| E-01 | D falls exponentially with activity | 1 | Supported | none | Medium |
| E-02 | S-PVB diffusivity lower everywhere | 1 | Supported | none | High |
| E-03 | Diffusivities collapse with βD = 0.44 | 2 | Supported | none | Medium |
| F-01 | Plateau then rapid growth | 1 | Supported | none | High |
| F-02 | Bubbling temperatures 90-95 and 110 °C | 2 | Partially Supported | Minor | Medium |
| F-03 | Higher onset and smaller bubbles in S-PVB | 1 | Supported | none | Medium |
| F-04 | Both in melt state before bubbling | 1 | Supported | none | Medium |
| F-05 | Growth rate κ ∼ KD/ΓG | 2 | Unsupported | Major | Medium |
| F-06 | Diffusion and softness principally responsible | 2 | Partially Supported | Major | Medium |
| F-07 | Predicted shift of about 15 K | 2 | Partially Supported | Major | High |
| F-08 | Bubbling curves superimpose after the shift | 2 | Partially Supported | Major | Medium |
| G-01 | Markedly different properties | 1 | Supported | none | Medium |
| G-02 | All properties overlap when scaled | 2 | Partially Supported | Major | High |
| G-03 | Analytical interconversion expressions | 2 | Partially Supported | Major | Medium |
| G-04 | Hydrogen bonds as the explanation | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [24] Arauz-Moreno et al. 2023 | abstract | confirmed |
| C-002 | [36] Shabbir et al. 2015 | abstract | confirmed |
| C-003 | [50] Gent and Tompkins 1969 | abstract | confirmed |
| C-004 | [51] Henzel et al. 2022 | full_text | confirmed |
| C-005 | [15] Elziere et al. 2019 | abstract | corrected |
| C-006 | [37] Lv et al. 2023 | abstract | confirmed |
| C-007 | [30] Stevels and D'Haene 2020 | none | unverified |
| C-008 | [34] Stevels 2024 | none | unverified |
| C-009 | [9] Van Gurp and Palmen 1998 | none | unverified |
| C-010 | [42] Favre et al. 1996 | metadata | unverified |
| C-011 | JCGM 100:2008 | none | unverified |
| C-012 | Wilkinson et al. 2016 (FAIR) | abstract | confirmed |
| C-014 | arXiv:2412.04617 | full_text | confirmed |
| C-015 | arXiv:2502.18399 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information (rheology comparison, bubbling set-up, G(t) and Maxwell fit) was not available: not in the arXiv files, and the publisher's hosts were blocked or returned an error. It may define the G of Fig. 12.
- The published journal version was not compared with arXiv v1.
- Open copies of [15], [24], [31], [36] exist but their hosts are blocked by this session's network policy; [30] and [34] were not reached.
- Checklist and methods benchmarks C-009 to C-011 were not opened; those points are reviewer judgement.
- [24] was read as an abstract only, so the C-PVB data and model constants are unchecked.
- Values read from plots carry the stated reading uncertainties; no raw data were available.
- The related preprints were read only in the parts relevant to Fig. 12 and sample composition.
