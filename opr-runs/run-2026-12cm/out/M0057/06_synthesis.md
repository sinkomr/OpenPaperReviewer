# Review of "A stochastic refrigerator at the human scale"

| | |
|---|---|
| Paper | arXiv:2612.36714v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a refrigeration cycle in which a capacitor carries energy between two motor-and-blade probes in shaken bead gases, and compares heat, work and efficiency statistics with a model. The device and the sign of the mean heat flow hold up, and the heat and work histograms at one temperature ratio follow the predicted shapes. The quantitative claims are weaker than stated. The work is not measured, and the circuit as described must draw at least 1.5 times the quoted value. The plotted averages break identities that hold for any data. The solid line in the efficiency-distribution figure is not the paper's own formula for λ = 0.5. The single most important reason for caution is that the energy cost, and hence every efficiency, is that of an idealized compression and not of the circuit used.

**In plain language.** The authors made a tabletop "fridge" whose working part is one capacitor, jiggled by shaken steel beads. It does move a little energy from the less agitated bead gas to the more agitated one. The electricity cost was calculated rather than measured, and it is likely larger than reported. Some graphs do not agree with each other or with the formulas.

## 2. What the paper establishes

- A cyclic device with one energy-carrying degree of freedom runs for many cycles, and between r ≈ 0.40 and 0.91 (r = kT_L/kT_H, λ = 0.5) it takes energy on average from the colder gas and gives it to the hotter one (A-01, A-02, B-03).
- The energy scale is macroscopic, so single-cycle heats can be read from a voltage (A-04, B-01). Capacitances can be chosen so that heat is pumped for any colder bath (B-08). The expansion and compression steps scale V_C by λ and 1/λ as designed (A-06).
- The averaging formulae, the heat and work distributions and their normalization follow from the stated assumptions; they were rederived here (B-04, C-03, C-04, A-07, A-08, B-09).
- At r = 0.87 the curves for W, Q_H and Q_L follow the histograms. A numerical check shows they are Eqs. (12), (14), (15) with μ = 1.5 (C-05).
- The cited experiments support the use of blade probes in these gases as effective heat baths, and the theory citations on efficiency fluctuations are accurate (A-03, D-02, D-04). The general points that small machines fluctuate and obey thermodynamics on average are sound, and the setup can serve for further single-cycle studies (D-06, D-07).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The work is computed, not measured, and understates the energy supplied (A-09, B-02)

W is defined as (1−λ)U_L/λ (p. 3; Eq. 11). Before recharging C1, the protocol discharges C2, holding (1−λ)U_L, through a resistor. C1 then holds λU_L and must be raised to U_L/λ. The energy added is (1−λ²)U_L/λ = 1.5 U_L at λ = 0.5; a source that imposes V/λ and delivers charge at that voltage draws 2.0 U_L. Only V_L, V_H and V_C are recorded. The quoted W is the energy change of the working capacitor, which is a meaningful idealized quantity, but it is not the measured work input. Efficiencies of the circuit as built are at most two thirds of those plotted. This would be resolved by recording the source current, or by a charge-recovery step that returns C2's energy.

#### I-2: The averages in Fig. 4 are not self-consistent (B-06, B-07)

From Eq. (1) alone, <Q_H> = −<Q_L>/λ over many cycles, and <Q_L> ≤ <W>. The marker coordinates, taken from the PDF's vector drawing, give <Q_H> + 2<Q_L> positive at every state, between 0.2 and 3.1e-9 J in twelve states and 7.0e-9 J in one, against an expected magnitude below 0.1e-9 J. At r ≈ 0.91 one <Q_L> point (16.11e-9 J) lies above both <W> points (≤ 15.21e-9 J). In Fig. 4b the points do not equal the Fig. 4a ratios: at r = 0.262 Fig. 4a gives −0.32 and Fig. 4b shows +0.27; at r = 1.43 the values are 0.92 and 0.84. All Fig. 4b points lie on or above the curve. The trends and signs still agree with theory, to within about 4e-9 J in the means. Recomputing all four means from one set of per-cycle records, with defined error bars, would settle it.

#### I-3: The efficiency distribution and the claim of quantitative reproduction (C-08, C-09, D-01)

The solid line in Fig. 5b differs in shape from the distribution of Eq. (16) at λ = 0.5: with the μ and r that reproduce Fig. 5a, line/correct is 1.44 at η = −1.9, 1.09 at 0 and 0.65 at 0.8. Printed Eq. (17) is also short by a factor 1/λ (C-07), but that changes only the height, so the line is not Eq. (17) either. The data agree with the correct density somewhat better than with the plotted line (data/correct 0.8 to 1.6), so a corrected figure may well support a rough agreement. "Quantitatively" is not shown: there are no error bars, and departures of up to about 50% exceed the counting errors expected from the inferred number of cycles. "Without adjustable parameters" is plausible with the literature value μ = 1.5, but the value used for Fig. 5 is not stated. The abstract's "full probability distributions" are shown at one temperature ratio. Non-Gaussianity is not shown to be needed: μ = 2 describes the histograms nearly as well, and the mean values do not depend on μ.

## 4. Minor and cosmetic points

- A-05: 30.0 + 21.2 Ω with 10 or 20 µF gives 0.51 or 1.02 ms, not 1.4 ms.
- B-05: Eq. (6) omits the C2 discharge loss.
- B-11: a refrigerator needs λ² < r < 1; above 1 the "cold" bath is the hotter one, although L is defined as the weaker vibration and Fig. 4 reaches 1.43.
- B-10: Q_H→L = Q_H − Q_L is not a single transferred energy.
- C-01: the blade energy distribution is not shown.
- C-02: of [19–25], [20] and [23] support μ ≈ 1.5; [21], [22], [24] report other behaviour.
- C-06: η cannot reach +∞; its maximum is λ/(1−λ).
- C-07: prefactor of Eq. (17) should be (1−λ)/λ³.
- D-03, D-05: wording stronger than the support.
- Cosmetic: Fig. 4a labels Q_L as Q_F; reference [21] is printed with the title of [20] (it is "High energy tail in the velocity distribution of a granular gas"); [11] is dated 2016 (record: 2017); "Exprimental protocol"; "µ … 2 (Gaussian distribution)" refers to the velocity, not the energy.

## 6. References

[6], [7], [16], [18], [26] support their use (preprints read). [17] supports it (abstract). [15] supports it in part. For μ ≈ 1.5: [20], [23] support; [22] in part; [21] (abstract) and [24] do not. [19] could not be read beyond its abstract, and [25] was not found.

## 7. Methods

Reading the particle energy as a capacitor voltage is a clean way to get single-cycle heats, and the implied blade inertia (about 4.2e-8 kg m²) matches an estimate from its size. The gaps are: no measurement of the source energy; J, κ and the kT estimator not stated; inconsistent averages; undefined error bars; no cycle counts; μ not stated; no data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Record the current from G and report W and η from it (I-1).
2. Recompute Fig. 4a and 4b from one set of per-cycle records, showing <Q_H> + 2<Q_L> (I-2).
3. Replot Fig. 5b from the corrected Eq. (17) with μ and r stated, with counting errors (I-3).
4. Show the blade energy distributions and Fig. 5 at two or three more temperature ratios.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: realization of a stochastic refrigerator | established |
| A-02: single Brownian degree of freedom | established |
| B-01: heat, work, efficiency fluctuate strongly | established |
| B-02: heat and work directly measurable | established in part |
| B-03: extracts heat for r > λ² | established |
| B-06: average energies agree with theory | established in part |
| B-07: average efficiency agrees with Eq. (8) | established in part |
| C-05: heat and work distributions agree | established |
| C-09: efficiency distribution reproduced without adjustable parameters | established in part |
| D-01: quantitative account of averages and distributions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Realization of the refrigerator | 2 | Supported | none | Medium |
| A-02 | Single Brownian degree of freedom | 1 | Supported | none | High |
| A-03 | Granular gases as effective baths | 1 | Supported | none | Medium |
| A-04 | Amplified fluctuations | 1 | Supported | none | High |
| A-05 | Capacitor energy and RC time | 1 | Partially Supported | Minor | Low |
| A-06 | Expansion and compression act as scaling | 1 | Supported | none | High |
| A-07 | Minimum work for full charge transfer | 1 | Supported | none | High |
| A-08 | Independent random energies | 1 | Supported | none | Medium |
| A-09 | Work supplied by the source | 2 | Contradicted | Major | High |
| B-01 | Cycle-to-cycle fluctuations | 1 | Supported | none | High |
| B-02 | Work and efficiency measured directly | 2 | Partially Supported | Major | High |
| B-03 | Pumping condition | 1 | Supported | none | High |
| B-04 | Average heat and work formulae | 1 | Supported | none | High |
| B-05 | Energy balance | 1 | Partially Supported | Minor | High |
| B-06 | Agreement of average energies | 2 | Partially Supported | Major | High |
| B-07 | Coefficient of performance against experiment | 2 | Partially Supported | Major | High |
| B-08 | Choice of capacitances ensures pumping | 1 | Supported | none | High |
| B-09 | Single cycles go either way | 1 | Supported | none | High |
| B-10 | Net energy transferred | 1 | Partially Supported | Minor | Medium |
| B-11 | Refrigerator for all larger ratios | 1 | Partially Supported | Minor | High |
| C-01 | Stretched exponential for blade energy | 2 | Partially Supported | Minor | Medium |
| C-02 | Literature value of the exponent | 1 | Partially Supported | Minor | Medium |
| C-03 | Normalization and work distribution | 1 | Supported | none | High |
| C-04 | Heat distributions derived | 1 | Supported | none | High |
| C-05 | Heat and work distributions agree | 2 | Supported | none | Medium |
| C-06 | Range of the efficiency | 1 | Contradicted | Minor | High |
| C-07 | Efficiency density formula | 1 | Contradicted | Minor | High |
| C-08 | Plotted efficiency curve | 2 | Contradicted | Major | High |
| C-09 | Efficiency reproduced without adjustable parameters | 2 | Partially Supported | Major | High |
| D-01 | Quantitative description of average and full distributions | 2 | Partially Supported | Major | High |
| D-02 | Heat flux proportional to temperature difference | 1 | Supported | none | High |
| D-03 | Earlier work established the baths | 1 | Partially Supported | Minor | Medium |
| D-04 | Theory of efficiency fluctuations | 1 | Supported | none | High |
| D-05 | Fluctuations predictable without long-time theory | 2 | Partially Supported | Minor | Medium |
| D-06 | Thermodynamics at one particle | 1 | Supported | none | Medium |
| D-07 | Platform for further studies | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lecomte and Naert, J. Stat. Mech. 2014, P11004 | full_text | confirmed |
| C-002 | Naert, EPL 97, 20010 (2012) | full_text | confirmed |
| C-003 | Chastaing, Géminard and Naert, J. Stat. Mech. 2017, 073212 | abstract | confirmed |
| C-004 | Lamèche and Naert, Phys. Rev. E 103, 042143 (2021) | full_text | confirmed |
| C-005 | Losert et al., Chaos 9, 682 (1999) | full_text | confirmed |
| C-006 | Brey, Cubero and Ruiz-Montero, Phys. Rev. E 59, 1256 (1999) | abstract | confirmed |
| C-007 | Brey and Ruiz-Montero, Phys. Rev. E 67, 021307 (2003) | full_text | confirmed |
| C-008 | Barrat and Trizac, Eur. Phys. J. E 11, 99 (2003) | full_text | confirmed |
| C-009 | Brey and Ruiz-Montero, J. Stat. Mech. 2008, L09002 | full_text | confirmed |
| C-010 | Chastaing, Géminard and Naert, Phys. Rev. E 94, 062110 (2016) | abstract | confirmed |
| C-011 | Manikandan et al., Phys. Rev. Lett. 122, 140601 (2019) | full_text | confirmed |
| C-012 | Verley et al., Phys. Rev. E 90, 052145 (2014) | full_text | confirmed |
| C-013 | M. Lagoin, P. Degiovanni, A. Naert, J.-C. Géminard, Using a Maxwell's demon to assess the velocity statistics in a granular gas, Philos. Trans. R. Soc. A (2026) | none | unverified |
| C-014 | Verley et al., Nat. Commun. 5, 4721 (2014) | full_text | confirmed |
| C-015 | Martínez et al., Soft Matter 13, 22 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- No data, code or supplementary material exists; all numbers from Figs. 4 and 5 come from marker coordinates in the PDF. In Fig. 4a the zero is the drawn zero line, and the three means add up to the plotted sum markers to 0.01e-9 J.
- [17], [19], [21] were read as abstracts only (repository hosts refused by the network policy); [25] was not found. Other sources were read as arXiv preprints, not as published.
- The density comparisons of I-3 use a numerical integration by the reviewer with μ = 1.5 inferred from Fig. 5a.
- The cycle number of about 2.7e3 is inferred from histogram levels.
- The circuit analysis assumes ideal switches and capacitors as drawn in Fig. 1b.
