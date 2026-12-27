# Review of "Electric Field-Induced Hole- and Electron-Type Flat Bands in Twisted Double Bilayer Graphene"

| | |
|---|---|
| Paper | arXiv:2610.37402v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gated microARPES on twisted double bilayer graphene at nominal angles of 6.0° and 3.1°. The gate-dependent spectra are real measurements of interest: hybridisation gaps at both angles, a bottom bilayer that shifts more than the top one, and a hole-type feature at 3.1° that moves down with gate voltage (D-08). The headline physics goes further than the data. A mixed electron-hole flat band and an electron-electron flat band are inferred from a weak shoulder, a faint patch and a schematic; flatness is not quantified anywhere; and the reported field dependence of the gaps is measured at a fixed momentum while the two layers shift against each other. The most important reason is that the carrier and layer character of the new features is never measured or calculated (D-10, D-12).

**In plain language.** The authors stacked two sheets of two-layer graphene with a small twist and watched how electron energies change when a voltage is applied. They see gaps and shifts that depend on the voltage. Their further statement that the voltage creates new "flat" energy bands mixing two kinds of charge carriers is not yet shown by these data.

## 2. What the paper establishes

- Devices of two nominal twist angles give momentum separations consistent with those angles (A-01), in a gating geometry designed against stray fields (A-02).
- At 6.0°, two band sets per bilayer and two hybridisation gaps near −0.4 and −0.65 eV are visible in raw data (C-01, C-02), and the bottom-layer neutrality point moves below E_F under gating (C-03).
- The fixed-momentum peak separations at 6.0° rise from about 180 to 210 meV, similar for both gaps (C-06, C-08); the plotted values follow the plotted fit curves within about 10 meV.
- At 3.1° a hole-type spectral feature moves from about −65 to −145 meV between 0 and 12 V (D-08).
- The calculations show what the text describes for them (B-01, B-02, D-14).
- Raw spectra are shown beside second-derivative images, and EDCs with fits are plotted, which made most of the checks here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Electron-hole and electron-electron flat bands are not established (D-10, D-12, D-03, D-09, E-02)

The h/e band rests on a weak EDC shoulder 26–47 meV below E_F at 8–12 V, at 300 K, summed over a momentum window (Fig. 5b). The e/e band rests on one faint patch about 60 meV above E_F in a second-derivative image (Fig. 4b). Neither layer composition, carrier character nor dispersion is measured. The paper argues from the downward shift of the bottom bilayer and from the calculated alignment of its conduction minimum with the top bilayer's band-edge region (p.5, p.10, Fig. 1b); this makes overlap plausible but does not identify the shoulder as a hybrid. The paper's calculation at 12 V (Fig. 1b) does not show these flat bands, and the text says the flattening is not captured. Ordinary alternatives (the top-layer valence apex under the Fermi cutoff, an unhybridised conduction minimum seen thermally, processing artefacts) are not excluded. The observation that stands is additional weak spectral weight at high gate voltage. The statement that the experiments establish combinations supporting electron-hole excitations depends on this (E-02). What would resolve it: a layer-resolved calculation that reproduces the features, spectra tracking the bottom-layer conduction band into them, and conduction-band access by surface doping or time-resolved ARPES.

### 3.2 Major

#### I-2: Flatness is asserted, not measured (C-05, D-07, E-01)

No slope or bandwidth is given for any band. At 6.0° flattening is read from arrows on second-derivative images (Fig. 3b), a processing that need not preserve quantitative shape [C-006]. At 3.1° the "flat band" positions come from EDCs summed over 0.05 Å⁻¹ (Fig. 5b), which cannot show dispersion inside the window. The hole-type feature is also present at 0 V, so the field moves it but does not create it, which narrows the title. A measured dispersion with bandwidth at each voltage would settle it; prior ARPES near 1.5° reports such a number [C-001].

#### I-3: Field dependence of the gaps (C-07, D-05, D-06)

*Fixed momentum.* The separation of two coupled bands at a fixed k is sqrt(Δ0² + δ²), with δ the uncoupled splitting there. The layers shift differently with gate, so δ changes even if the coupling Δ0 does not. Going from 180 to 210–219 meV needs δ ≈ 108–125 meV; the relative layer shift read from Fig. 3 is of order 50–100 meV or somewhat more. Detuning could therefore explain anything from a small part to most or all of the 6.0° increase (about 7 of 30–39 meV for a 50 meV shift, 26 meV for 100 meV). The estimate assumes a two-band form and no detuning at 0 V, and is sensitive to the roughly read shift.

*Plotted values at 3.1°.* The markers in Fig. 4c, stated to be the fitted positions, do not reproduce Fig. 4d (meV, 0 to 12 V in 2 V steps):

| V_G (V) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| Fig. 4d | 171 | 177 | 182 | 188 | 182 | 175 | 167 |
| Fig. 4c markers | 176 | 187 | 191 | 199 | 193 | 196 | 185 |
| Fig. 4c fit-curve maxima | 181 | 192 | 199 | 207 | 195 | 199 | 184 |

The values were read from the PDF's vector coordinates. A maximum at 6 V survives; the smooth symmetric fall does not. The fit also changes from two to three peaks at 8 V, where the fall begins. Momentum-tracked fits with one model and a table of fitted centres would settle it.

#### I-4: Statements about the band edges (C-11, D-02)

"Unchanged compared to separate graphene bilayers" at 6.0° has no reference measurement or model fit, and only the top-layer valence apex is seen clearly. At 3.1° changes at the valence edge are shown; for the conduction edge there is only the faint patch of D-03.

## 4. Minor and cosmetic points

- The abstract interchanges the layers: it gives the bottom bilayer the VBM and the top bilayer the CBM, opposite to p.10 and Fig. 5d (D-11).
- Fig. 5a: the κ–γ tick spacing is 0.05 Å⁻¹, while a 3.1° moiré zone with γ at its centre requires 0.092 Å⁻¹ (D-13).
- Reference 42 reads "DOI here."; the data deposit cannot be located from the paper (A-05).
- The factor of 14 in layer intensity has no extraction method, and mean free path alone is not shown to explain it (A-04).
- "Very little" top-layer shift and "most" of the charge screened are not quantified (C-04).
- Calculated 6.0° gaps (about 0.11–0.14 eV) are well below measured ones (0.18–0.22 eV); this is not mentioned (C-10).
- How gate voltage enters the calculation is not described (B-03); resolution is stated without a measurement (A-03).
- The flattening explanation for the gap increase and the stated cause of the theory mismatch are untested (C-09, D-15).
- Zero-field flatness at 3.1° is not quantified (D-01); the three-peak onset depends on an untested fit choice (D-04).
- Prior work covers part of the "not studied" regime (E-03); refs 23 and 11 support narrower statements than cited for (E-04, E-05); transport accessibility and band overlap are not shown (E-06, E-07).
- The ±5 meV bars in Figs. 3d and 4d have no stated origin. Fig. 5b markers sit 5–13 meV below the Fig. 5c values.

## 6. References

Reference 23 supports correlated electron-hole physics near 2–3°, not 3.1° as an onset. Reference 11 supports superconductivity in tDBG near 1.3° and says nothing about excitons. References 16 and 18 support their use; 16 also bears on the novelty sentence.

## 7. Methods

The graphite-gated geometry under the measured spot, the display of raw data with processed images, and the plotted EDC fits are sound. Gaps: no measured twist angle, E_F or reversibility check, gate-to-density conversion, fit-parameter table, bandwidths, gate-to-model mapping or data DOI.

## 8. What would settle the open questions

Items 1 and 2 are the smallest set for the Critical findings.

1. Layer-resolved calculated spectra under the experimental gate conditions, compared with the h/e and e/e features.
2. Spectra that track the bottom-layer conduction band, at lower temperature, with surface doping or pump-probe for states above E_F, and dispersions with bandwidths.
3. Momentum-dependent gap fits at each voltage with one model, with a table of centres and uncertainties.
4. Raw-data dispersion fits for the flattened segments.
5. Return-to-0 V sweep, E_F reference at each voltage, leakage current.
6. Corrected Fig. 5a labels, abstract wording and data DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: field-induced hole- and electron-type flat bands | established in part |
| C-11: 6.0° extrema unchanged from separate bilayers | established in part |
| C-07: field-tunable hybridisation gaps at 6.0° | established in part |
| C-05: band flattening at 6.0° | established in part |
| D-02: superlattice changes both band edges at 3.1° | established in part |
| D-07: hole-hole flat band | established in part |
| D-10: mixed electron-hole flat band | not established |
| D-12: electron-electron flat band | not established |
| D-05: non-monotonic gap | established in part |
| E-02: combinations for excitations; theory benchmark | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Twist angles | 1 | Supported | none | Medium |
| A-02 | Device design against stray fields | 1 | Supported | none | Medium |
| A-03 | Resolution | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Layer intensity ratio 14 | 1 | Partially Supported | Minor | Medium |
| A-05 | Data deposit | 1 | Unsupported | Minor | High |
| B-01 | Calculated 3.1° gap | 1 | Supported | none | Medium |
| B-02 | Calculated 6.0° field dependence | 1 | Supported | none | Medium |
| B-03 | Calculation matches experimental conditions | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Two band sets per bilayer | 1 | Supported | none | Medium |
| C-02 | Positions of the two gaps | 1 | Supported | none | High |
| C-03 | Bottom-layer neutrality point below E_F | 1 | Supported | none | Medium |
| C-04 | Screening by the bottom bilayer | 2 | Partially Supported | Minor | Medium |
| C-05 | Band flattening at 6.0° | 2 | Partially Supported | Major | Medium |
| C-06 | Peak separation increases | 2 | Supported | none | Medium |
| C-07 | Field-tunable hybridisation gaps at 6.0° | 2 | Partially Supported | Major | Medium |
| C-08 | Gaps similar in size | 1 | Supported | none | High |
| C-09 | Flattening explains the gap increase | 2 | Unsupported | Minor | Medium |
| C-10 | Agreement with calculation | 1 | Partially Supported | Minor | Medium |
| C-11 | Extrema unchanged from separate bilayers (6.0°) | 1 | Partially Supported | Major | Medium |
| D-01 | Zero-field gap and flat segments at 3.1° | 2 | Partially Supported | Minor | Medium |
| D-02 | Superlattice changes both band edges at 3.1° | 2 | Partially Supported | Major | Medium |
| D-03 | Top-layer conduction minimum above E_F | 2 | Partially Supported | Major | Medium |
| D-04 | A third peak appears at 8 V | 2 | Partially Supported | Minor | Medium |
| D-05 | Non-monotonic hybridisation gap at 3.1° | 2 | Partially Supported | Major | Medium |
| D-06 | Fig. 4d values | 2 | Contradicted | Major | High |
| D-07 | Hole-hole flat band | 2 | Partially Supported | Major | Medium |
| D-08 | h/h feature moves down | 1 | Supported | none | High |
| D-09 | Additional flat band near E_F | 2 | Partially Supported | Major | Medium |
| D-10 | Mixed electron-hole (h/e) flat band | 3 | Unsupported | Critical | Medium |
| D-11 | Which layer supplies which edge | 2 | Contradicted | Minor | High |
| D-12 | Electron-electron (e/e) flat band | 3 | Unsupported | Critical | High |
| D-13 | Momentum labels in Fig. 5 | 1 | Contradicted | Minor | Medium |
| D-14 | Calculation lacks the flattening | 1 | Supported | none | Medium |
| D-15 | Cause of the calculation mismatch | 2 | Unsupported | Minor | Medium |
| E-01 | Title: field-induced hole- and electron-type flat bands | 2 | Partially Supported | Major | Medium |
| E-02 | Combinations for electron-hole excitations and a benchmark | 2 | Partially Supported | Major | Medium |
| E-03 | Regime not studied before | 2 | Partially Supported | Minor | Medium |
| E-04 | 3.1° as onset of correlations | 1 | Partially Supported | Minor | Medium |
| E-05 | Exciton-driven superconductivity citations | 2 | Partially Supported | Minor | Medium |
| E-06 | Accessible to transport | 2 | Unsupported | Minor | Medium |
| E-07 | Overlap speculation | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nunn et al. 2023 (arXiv:2304.01931) | full_text | confirmed |
| C-002 | Rickhaus et al. 2021 (arXiv:2005.05373) | full_text | confirmed |
| C-003 | Su et al. 2023 (arXiv:2211.16449) | full_text | confirmed |
| C-004 | Sasmal et al. 2025 (arXiv:2510.19632) | full_text | confirmed |
| C-005 | Rickhaus et al. 2019 (arXiv:1910.10524) | abstract | confirmed |
| C-006 | Sobota, He, Shen 2020 (arXiv:2008.02378) | full_text | confirmed |
| C-007 | Lee et al. 2024, paper's ref 40 (arXiv:2403.00530), record only: title of v1 and current version | abstract | corrected |

## Appendix C: Limits of this review

- The raw data were not available (placeholder DOI; Zenodo unreachable from this environment).
- "Full text" sources were read in the relevant passages, from preprint versions.
- References 24, 25 and 26 were not read; no verdict depends on their content.
- Energies read from figures carry reading uncertainties of about ±0.02–0.03 eV for image features; vector-coordinate readings about ±1–5 meV.
- Several checklist benchmarks are unverified judgement (P-15, P-17, and parts of Methods topics 1, 3, 5).
