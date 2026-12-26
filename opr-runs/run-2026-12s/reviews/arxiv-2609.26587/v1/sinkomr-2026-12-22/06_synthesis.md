# Review of "Crystal Electric Field Analysis on the Magnetic Properties of Ferromagnetic CeRu2Ge2 Single Crystal"

| | |
|---|---|
| Paper | arXiv:2609.26587v1 |
| Notices on the paper | none on the arXiv listing; publisher page of the listed journal version (Phys. Rev. B 114, 214405) not reachable |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews the arXiv version, not the journal version.

## 1. Summary

The paper reports magnetization, resistivity, magnetoresistance and heat capacity of a CeRu2Ge2 crystal and a crystal-field (CEF) fit. The ferromagnetic transition at 7.5 K, the strong [001] easy-axis anisotropy and the positive magnetoresistance at 2 K are directly measured and stand. The quantitative CEF account does not: the paper's own parameters give an easy-axis moment of 1.69 µB (1.76-1.80 µB as plotted) against 1.99 µB measured, and several times too little along [100]. The attribution of the positive magnetoresistance to a magnon gap also does not follow from the fitted numbers.

**In plain language.** The measurements show a magnet that is much easier to magnetize along one crystal direction. The model offered to explain this gets the direction right but not the measured amounts. One proposed cause of the change in electrical resistance in a magnetic field is far too weak on the paper's own figures.

## 2. What the paper establishes

- A-01, A-02: a tetragonal crystal close to 1:2:2 composition.
- B-01: TC = 7.5 K, seen by three probes and matching published values.
- B-03, B-05, E-05: a 1.99 µB easy-axis moment, strong anisotropy, [001] easy.
- C-02, C-05: positive MR at 2-3 K, small MR above 50 K.
- F-01: the contrast with Kondo-lattice ferromagnets that order along the hard direction is supported by the cited survey.
- Methods done well: measurements along two axes and a LaRu2Ge2 lattice reference. The level energies and wave functions of Table II follow exactly from the quoted Blm.

## 3. Main problems

### 3.1 Critical

#### I-1: The CEF model does not reproduce the magnetization (E-04)

The ground doublet gives 1.69 µB along [001]; the data give 1.99 µB, above the model in all fields. Along [100] the model gives about 0.02-0.03 µB at 7 T against 0.155 µB (λx ≈ −70 instead of −460 mol/emu would give it). The same parameters imply a mean-field ordering temperature near 4.4 K, not 7.5 K (calculation in this review). The easy axis [001] does follow from the model (E-05); the consistency of the magnetization values does not. The paper's sentence that mixing explains a CEF moment "slightly less" than measured (E-08) does not account for the excess. A refit that includes M(B), or evidence for an extra non-4f moment, would resolve it.

#### I-2: The positive MR is not shown to come from a magnon gap (C-03)

Appendix A assumes the gap falls with field; no Δ(B) is shown. With Table I values the magnon term at 2 K is about 0.0008 µΩ cm, while the observed +18 % is about 0.69 µΩ cm; the gap would have to fall from 19 K to about 3 K, although the text cites it as robust to 4 T. A field along the easy axis would be expected to raise the gap. Orbital MR is dismissed without an estimate (C-06). ρ(T) at several fields and Kohler scaling would test this.

### 3.2 Major

#### I-3: The level energies and the susceptibility account are weakly constrained (E-02, E-03)

No parameter has an uncertainty. The fit uses very different exchange constants (λx = −460, λz = 4.1 mol/emu) and an unreported background per direction; the [100] background is about 40 % of the measured susceptibility at 390 K (read from Figs. 2a and 5a). The plotted curves differ by about 4-7 % from what the quoted parameters give. The paper's cited neutron and heat-capacity values (not read here) are said to agree. A large splitting is plausible; 491 and 671 K are model output. Neutron energies and a fit with stated backgrounds would settle it.

#### I-4: The Schottky "confirmation" rests on processed data that are not explained (E-06)

The curve uses the already fitted gaps. The smooth Cmag of Fig. 5c (5-6 J/(mol K), 150-300 K) does not follow from Fig. 4a, where Ce minus La read from the plot scatters from about 0 to 19 J/(mol K) between 180 and 296 K (average near 10), with one outlier of −20 at 300 K. The raw data and processing steps are needed.

#### I-5: The gap values from two fits are not shown to agree (D-02)

17.8-19.2 K from resistivity against 11 K from heat capacity, without uncertainties, fit windows or a gapless comparison. A gap is compatible with the data; its size is not established.

## 4. Minor and cosmetic points

- B-02: the 8.2 K kink matches a known antiferromagnetic phase; single-crystal neutron work (Raymond et al. 1999, abstract read) is not cited, and the absence of a heat-capacity anomaly is not reconciled with it.
- B-04: figures show 0.155 µB at 7 T, not 0.18.
- C-01: fit window and uncertainties missing.
- C-04: MR is already negative at 4 K, not only from 5 K.
- C-06: Lorentz MR dismissed without estimate.
- D-01: ΘD recomputes to 294 K; γ is poorly resolved.
- D-03: no first-order signature shown.
- D-04: the Cp peak is about 23 J/(mol K), not "slightly larger" than 12.5.
- E-01: parameters are fitted, not calculated from point charges.
- E-08: mixing explains the model moment being below 2.14 µB, not the data being above the model.
- E-07, E-09: meaning of λx and of the low-temperature deviation asserted.
- E-10: literature CEF values not stated; not checkable here.
- F-02: CeRh6Ge4 orders in its easy plane and is not an example.
- F-03: "no signatures" of Kondo coupling overstates; Smag at TC is about 0.5R.
- F-04: ferromagnetism gives way to antiferromagnetism near 2 GPa, not near 10 GPa.
- F-05: the charge density is derived from the fit.
- Not claims: captions of Fig. 2(b) and (c) appear swapped; λ units should be mol/emu; "Eq. III E" is a broken reference; "a = 4.271(0) Å".

## 6. References

[37] (C-005) supports the general statement and CeAgSb2, not CeRh6Ge4. [7] (C-004) was read only as an abstract. [17] (C-008) was not reached. Uncited work (C-001 to C-003) bears on the 8.2 K anomaly and the pressure phase diagram.

## 7. Methods

Sample characterization is adequate. The CEF arithmetic is reproducible. Gaps: unreported χ0, no uncertainties, undescribed heat-capacity processing, no fit windows or alternative forms for the gaps, no data availability statement.

## 8. What would settle the open questions

1. A joint refit of χ, M(B) and neutron levels, with χ0, λ and uncertainties stated (the smallest set for I-1, with the next item for I-2).
2. ρ(T) at several fields giving Δ(B), and a Kohler plot.
3. Raw heat capacity of both samples and the processing to Fig. 5c.
4. Gap fits with windows, covariances and gapless alternatives.
5. Zero-field Cp and ac susceptibility near 8 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: TC = 7.5 K | established |
| B-05: strong anisotropy | established |
| C-02: positive MR at low T | established |
| C-03: magnon gap in MR | not established |
| D-02: gap from ρ and Cp | established in part |
| E-02: levels 0, 491, 671 K | established in part |
| E-03: susceptibility explained | established in part |
| E-04: magnetization consistent with CEF | contradicted |
| E-05: easy axis [001] | established |
| E-06: Schottky confirmation | established in part |
| F-01: contrast with most Ce Kondo ferromagnets | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal structure | 1 | Supported | none | High |
| A-02 | EDS composition | 1 | Supported | none | Medium |
| B-01 | TC = 7.5 K | 1 | Supported | none | High |
| B-02 | antiferromagnetic anomaly at 8.2 K | 2 | Partially Supported | Minor | Medium |
| B-03 | saturation moment 1.99 µB | 1 | Supported | none | High |
| B-04 | hard-axis moment at 7 T | 1 | Contradicted | Minor | High |
| B-05 | strong anisotropy | 1 | Supported | none | High |
| C-01 | magnon-gap fit of ρ(T) | 2 | Partially Supported | Minor | Medium |
| C-02 | positive MR at low temperature | 1 | Supported | none | High |
| C-03 | the MR shows a magnon gap | 2 | Unsupported | Critical | High |
| C-04 | MR negative from 5 K onwards | 1 | Contradicted | Minor | High |
| C-05 | small MR above 50 K | 1 | Supported | none | High |
| C-06 | Lorentz contribution negligible | 2 | Unsupported | Minor | Medium |
| D-01 | γ and Debye temperature | 1 | Partially Supported | Minor | High |
| D-02 | two gap values confirm a gapped magnon spectrum | 2 | Partially Supported | Major | Medium |
| D-03 | mixed first- and second-order transition | 2 | Unsupported | Minor | Medium |
| D-04 | Cmag at TC against mean field | 1 | Contradicted | Minor | High |
| E-01 | point-charge model | 1 | Partially Supported | Minor | High |
| E-02 | level scheme 0, 491, 671 K | 2 | Partially Supported | Major | Medium |
| E-03 | susceptibility anisotropy explained | 2 | Partially Supported | Major | Medium |
| E-04 | magnetization consistent with the CEF ground state | 2 | Contradicted | Critical | High |
| E-05 | easy axis [001] | 1 | Supported | none | High |
| E-06 | Schottky confirmation | 2 | Partially Supported | Major | Medium |
| E-07 | large negative λx is anisotropic exchange | 2 | Unsupported | Minor | Medium |
| E-08 | shortfall of the CEF moment explained by mixing | 2 | Unsupported | Minor | High |
| E-09 | low-temperature deviation does not affect the parameters | 2 | Unsupported | Minor | Medium |
| E-10 | agreement with neutron results | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | most Ce Kondo-lattice ferromagnets order away from the CEF easy axis | 1 | Supported | none | Medium |
| F-02 | /±1/2> compounds with larger moment along the hard axis | 1 | Contradicted | Minor | High |
| F-03 | no strong Kondo interaction | 2 | Partially Supported | Minor | Medium |
| F-04 | pressure phase diagram | 1 | Contradicted | Minor | High |
| F-05 | charge density explains the axes | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Raymond et al. 1999 | abstract | confirmed |
| C-002 | Bouquet et al. 1999 | full_text | confirmed |
| C-003 | Wilhelm et al. 1999 | abstract | corrected |
| C-004 | Loidl et al. 1992 | abstract | confirmed |
| C-005 | Hafner et al. 2019 | full_text | confirmed |
| C-006 | Yamamoto et al. 2025 | full_text | confirmed |
| C-007 | ARPES study, cond-mat/0605021 | full_text | confirmed |
| C-008 | Böhm et al. 1988 | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages and several repositories were blocked; [6], [8], [9], [11], [15]-[17], [25], [29], [41] were not read. The journal version was not compared.
- Values read from plots carry the stated reading uncertainties; no raw data exist.
- The CEF recalculation assumes Eq. 3's molecular-field convention with λ in mol/emu.
- The field dependence of the magnon gap is argued from textbook physics, not from a source opened here.
