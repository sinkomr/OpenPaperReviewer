# Review of "Dielectric Engineering of Rashba Spin-Orbit Coupling at Oxide Interfaces"

| | |
|---|---|
| Paper | arXiv:2612.01880v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magnetotransport in AlOx/Sr1-xCaxTiO3 gases (x = 0, 0.01, 0.02, 0.03), fits the Rashba coefficient αR, maps room-temperature lattice asymmetry for x = 0.01 and 0.03, and concludes that the host's dielectric susceptibility controls Rashba coupling. The transport trends in n and µ and the gate-dependent magnetoconductance are clearly shown, and fitted αR is larger in the x = 0.02 and 0.03 devices where densities come closest. The dielectric conclusion is not shown. The susceptibility is never measured, the paper's own gate response gives no monotonic permittivity trend, and published bulk data are mixed at low temperature (small-signal permittivity of x = 0.009 not raised near 7 K, large-field polarization larger at 5 K) and do not reach x = 0.02 or 0.03. In addition, the four samples share no carrier-density range, although the Fig. 3c caption says such a range was used.

**In plain language.** The authors added a little calcium to a crystal and saw that a spin-related property of the electrons at its surface changed. They attribute this to the crystal becoming more electrically polarizable. They did not measure that polarizability, and other things changed at the same time. The change may be real, but its cause and size are not yet known.

## 2. What the paper establishes

- n and µ fall with x, and the sheet resistance rises accordingly (A-05, A-06, A-07).
- The Ca samples show a resistance minimum that moves up in temperature with x (A-03).
- x = 0 and 0.01 cross from weak localization to antilocalization with gate voltage, while x = 0.02 and 0.03 stay positive (B-01, B-02). Raw curves and fits are shown for every gate voltage.
- For x = 0 and 0.01 the fitted αR rises steeply with n (C-01). The ratios quoted at the arrows of Fig. 3b are correct for the fitted values (C-04).
- At room temperature, the CoM arrows near the interface point the same way in x = 0.01 and 0.03, with differences deeper in (D-01, D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The dielectric susceptibility is not measured or shown to rise (E-05, E-06, E-07, A-01)

The variable changed is Ca content. No ε or polarization is measured. Ca also brings ferroelectric order, which makes a remanent, gate-history-dependent polarization possible (shown for x = 0.01 in Bréhin et al. [C-003]), and here it comes with lower density and mobility. The authors can point to Rischau et al. [C-001], Fig. 1b: Ca crystals exceed SrTiO3 around 10–50 K, and at 5 K their P(E) loops reach a larger polarization (about 1.7 times at 250 V/mm for x = 0.0045 and 0.009). But that response is hysteretic, the small-signal ε' of x = 0.009 near 7 K is about 1.9 × 10^4 against 2.0 × 10^4 for SrTiO3 (by eye, ±0.1 × 10^4), and nothing is shown for x = 0.02 or 0.03, which Bednorz and Müller [C-009] place in a random-field domain state. The paper's own back-gate slopes over 60–100 V are about 1.8, 1.2, 1.5 and 2.85 × 10^15 m^-2 V^-1 for x = 0 to 0.03 (equal substrate thickness assumed). Neither is a measurement of ε at the interface, and neither establishes the premise for these samples. Dominance over other parameters (E-06) is asserted without ranking any, and generality (E-07) rests on one host. Resolve with ε(T, E) on these substrates and αR against ε at matched density.

#### I-2: A room-temperature structural null is used to support the dielectric role (E-04, D-04, E-03)

4D-STEM covers two of four compositions, without x = 0, without quantified profiles, at room temperature, while transport is at 5 K. Ferroelectric displacements that appear on cooling are not excluded, as the paper itself notes (p. 4). The abstract omits the condition, and the conclusion, which states it for the measurement, still moves on to the dielectric response. Ruling out one cause does not show another. Cryogenic structural data for all four x would address this.

### 3.2 Major

#### I-3: The size of the Ca effect depends on which points are compared (C-05, C-06)

The Fig. 3c caption says the smallest common density range of all four samples was used. None exists: at 100 V, x = 0.03 spans about 0.37–1.5 × 10^13 cm^-2 and x = 0 spans 4.4–5.6. The plotted values are single end points, and the densities closest to one another reproduce the caption's coefficients of variation (38% against 40%, 19% against 19%). This picks the lowest αR of x = 0 and 0.01. At the top of their range those samples reach 2.3–2.95 meV nm, against 2.7–3.4 for x = 0.03. Where ranges overlap pairwise, the higher-x sample does have the larger value. There is one device per x, and the x = 0 device also differs in substrate supplier, Al thickness and cap. Resolve with matched-density comparisons on replicated, identical stacks.

#### I-4: The αR extraction is outside its range or weakly constrained for part of the data (B-05, B-06, B-07, C-02)

With one 2D band, kF·l = h n µ/e. The paper's n and µ give about 0.13 (60 V), 0.9 (80 V) and 2 (100 V) for x = 0.03, where weak-localization theory needs kF·l >> 1. At 60 V the sheet conductance is about 0.38 G0 (about 210 kΩ/□, 8 h/e²) and the magnetoconductance change about 0.16 G0, some 40% of it. BSO, Bφ and AK are not reported; for x = 0.02 and 0.03 the curves are positive and smooth, so the largest αR come from the least distinctive data. The test of the D'yakonov-Perel' mechanism is in supplementary material that was not supplied. The flat αR(n) of x = 0.02 and 0.03 therefore may not be a property of the coupling. Resolve with a parameter table, χ² maps, zero-field conductance at each VG and the τSO–τe plot.

## 4. Minor and cosmetic points

- x = 0 is not metallic to 5 K: Fig. 1c shows a rise of about 10% below 30 K (A-02).
- The link between the minimum and ferroelectricity is taken from other samples (A-04).
- The theory cited for "first-principles calculations predict" (Khalsa et al. [C-002]) is a tight-binding model with a qualitative suggestion about polarizable materials, acting mainly through displacements (E-01).
- Eq. (B1) has ψ(1/2 − Bφ/B) for ψ(1/2 + Bφ/B) and lacks "ln" before (Bφ+BSO)/Be (B-04).
- Fits miss the most negative traces of Fig. 2a,b (B-03).
- Field saturation is suggested without a test (C-03).
- The temperature argument (C-07) and ABF-STEM data (D-03) are only in missing material.
- Ref. [18] is Sci. Rep. 5, 12751, not 2045. Ref. [25] still reads "[url]".
- The VG of Fig. 1c is not stated.
- The x = 0, 150 V value in Fig. 3c (0.85 meV nm) is below the lowest point visible in Fig. 3b.

## 6. References

Refs. [4], [18], [20] and [9] support their use. Ref. [19] supports the resistivity anomaly it is cited for; its 5 K data are mixed on enhancement and stop at x = 0.009. Ref. [10] supports its use only in part. Only the abstract of ref. [15] was read. Relevant and uncited: Varignon, arXiv:2306.12267 [C-008], in which αR in strained SrTiO3 need not grow with polar distortion.

## 7. Methods

Sound: raw magnetoconductance with fits for every gate voltage; a stated gate-cycling protocol; stated caveats on 4D-STEM artefacts. Gaps: confounded x = 0 reference and no replicates; substrate thickness and capacitance not given; fit parameters unreported; comparison across non-overlapping densities; STEM unquantified and at room temperature; no uncertainties on n or µ; no data statement.

## 8. What would settle the open questions

The first two form the smallest set addressing the Critical findings.

1. ε(T, E) at 5 K on all four substrate batches, and αR against ε at matched density.
2. Structure below the Curie temperature (cryogenic 4D-STEM or diffraction) for all x.
3. Replicate devices with identical substrate source and stack.
4. Fitted BSO, Bφ, AK with covariances; fits restricted to the diffusive metallic range.
5. The supplementary material and the points used in Fig. 3c.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ca raises host polarizability | established in part |
| C-02: αR independent of n at higher x | established in part |
| C-06: αR increases significantly with x | established in part |
| D-04: only minor lattice changes | established in part |
| E-03: not explicable by static structure alone | established in part |
| E-04: STEM supports the dielectric role | not established |
| E-05: susceptibility controls Rashba SOC | not established |
| E-06: dielectric response is dominant | not established |
| E-07: general design strategy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ca raises polarizability | 2 | Partially Supported | Major | Medium |
| A-02 | x = 0 metallic to 5 K | 1 | Contradicted | Minor | High |
| A-03 | minimum shifts with x | 1 | Supported | | High |
| A-04 | minimum linked to ferroelectricity | 2 | Partially Supported | Minor | Medium |
| A-05 | n falls with x | 1 | Supported | | High |
| A-06 | µ lower at high x | 1 | Supported | | High |
| A-07 | cause of resistance rise | 1 | Supported | | High |
| B-01 | sign change with VG | 1 | Supported | | High |
| B-02 | positive MC at high x | 1 | Supported | | High |
| B-03 | fits agree well | 1 | Partially Supported | Minor | High |
| B-04 | Maekawa-Fukuyama fit | 2 | Partially Supported | Minor | High |
| B-05 | WL framework applies | 2 | Partially Supported | Major | Medium |
| B-06 | DP gives αR | 2 | Partially Supported | Major | Medium |
| B-07 | τSO ∝ 1/τe | 2 | Cannot Evaluate | Major | High |
| C-01 | αR rises with n at low x | 1 | Supported | | High |
| C-02 | αR flat at high x | 2 | Partially Supported | Major | Medium |
| C-03 | field saturation | 2 | Unsupported | Minor | Medium |
| C-04 | ratios at equal n | 2 | Supported | | Medium |
| C-05 | common density range | 2 | Contradicted | Major | High |
| C-06 | αR increases with x | 2 | Partially Supported | Major | Medium |
| C-07 | temperature effect | 2 | Cannot Evaluate | Minor | High |
| D-01 | CoM direction | 2 | Supported | | Medium |
| D-02 | deeper CoM differs | 1 | Supported | | Medium |
| D-03 | ABF-STEM similar | 2 | Cannot Evaluate | Minor | High |
| D-04 | only minor changes | 2 | Partially Supported | Major | Medium |
| E-01 | theory predicts enhancement | 2 | Partially Supported | Minor | High |
| E-02 | host little explored | 1 | Supported | | Low |
| E-03 | not static structure alone | 2 | Partially Supported | Major | High |
| E-04 | STEM supports dielectric role | 3 | Unsupported | Critical | Medium |
| E-05 | susceptibility controls SOC | 3 | Unsupported | Critical | High |
| E-06 | dielectric response dominant | 3 | Unsupported | Critical | High |
| E-07 | general strategy | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rischau et al. 2017, read as arXiv:1703.01495v1 | full_text | confirmed |
| C-002 | Khalsa et al. 2013, arXiv:1301.2784v1 | full_text | confirmed |
| C-003 | Bréhin et al. 2020, arXiv:2007.03344 | full_text | confirmed |
| C-004 | Bréhin et al. 2023, arXiv:2206.03843v1 | full_text | confirmed |
| C-005 | Caviglia et al. 2010, arXiv:0912.3731v1 | full_text | confirmed |
| C-006 | Hurand et al. 2015, arXiv:1503.00967v1 | full_text | confirmed |
| C-007 | Omar et al. 2022, arXiv:2110.06728v3 | full_text | confirmed |
| C-008 | Varignon, arXiv:2306.12267v2 | full_text | confirmed |
| C-009 | Bednorz and Müller 1984 | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material (ref. [25] has no address), so carrier-density extraction, other gate ranges, temperature data, the D'yakonov-Perel' test, ABF-STEM and 4D-STEM analysis were not assessed.
- Values from figures were read by eye from enlarged renders; no raw data.
- Outside sources were read as preprints, not published versions; some only in the passages relevant here.
- Ref. [15] was read as an abstract only (no open copy of the full text). The Augsburg repository copy of ref. [12] was blocked by the network policy and no claim rests on it.
- The novelty search (E-02) was brief.
