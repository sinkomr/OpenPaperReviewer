# Review of "Ambient-Dried Carbon Xerogels with Reduced Graphene Oxide for Thermoelectric Thermal Insulation"

| | |
|---|---|
| Paper | arXiv:2612.10744v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes resorcinol-formaldehyde carbon xerogel plates by evaporative drying, dopes them with metal acetates or reduced graphene oxide (rGO), and reports ZT(300 K) = 2.4 × 10⁻³ with λ = 43 mW m⁻¹ K⁻¹ at a nominal 60 wt% rGO. The processing results and the trends with loading stand: λ stays below 50 mW m⁻¹ K⁻¹, and σ, α and ZT rise and then fall. The explanations do not stand as written. Energy filtering is not tested, the rGO work function it relies on is not supported by the cited sources as far as these could be read, and no percolation step appears in the data. The most important open problem is that the density of the rGO samples rises far less than the added rGO mass requires, so the actual composition is unknown. The absolute σ values also lack a contact-resistance check.

**In plain language.** The authors made porous carbon insulating plates that also turn a little heat into electricity, and adding graphene-like flakes made them better at it. The measurements show that trend. The paper does not show why it happens, and it has not checked how much of the added flakes ended up in the plates.

## 2. What the paper establishes

- Plates from ambient drying have λ below 50 mW m⁻¹ K⁻¹ on a heat-flow meter (A-01), and λ = 32 with porosity above 85 % after 1050 °C (B-02).
- Pyrolysis raises σ by about twelve orders of magnitude, to 67 S m⁻¹ (B-01); carbon content, apparent BET area and porosity are as tabulated (A-08); macroporosity changes from two modes to one (A-05), shown on three specimens per state.
- Under the protocol used, copper and iron acetates fail through precipitation and poor dispersion (A-02, B-06), while plates form up to nominal 95 wt% rGO (A-03).
- σ and α rise together with nominal rGO loading at two pyrolysis temperatures (C-01), and ZT has a broad maximum near 50-70 wt% (C-05). The smooth trends over thirteen loadings are the strongest evidence in the paper.
- The tabulated ZT values agree with their own σ, α and λ.

## 3. Main problems

### 3.1 Critical

None. No headline observation fails outright.

### 3.2 Major

#### I-1: The energy-filtering explanation is untested and its work functions are not supported (C-02, C-07)

No barrier, carrier density or temperature dependence is measured, and α of the rGO itself is unknown, so a change in which phase carries the current is an equally open explanation. The rGO value of about 4.2 eV is cited to [51], whose abstract reports single-walled nanotube bundles (4.8 eV) and graphite [C-002]. The graphite value (4.6 eV) agrees with what that abstract implies, but is cited to [50], which by its title concerns reduced graphite oxide [C-003, record only, unverified]. The two citation numbers appear interchanged. The paper also refers to [14] for the same difference, and [14] was read only as a one-sentence abstract. So 4.2 eV is unconfirmed, not shown wrong. To resolve: measure both work functions and σ(T), α(T).

#### I-2: rGO content of the finished plates is unverified (C-08)

*Calculation.* Per batch there are about 27 g of resin solids, and 19.7 g or 31.2 g of rGO at 60 or 95 wt%. With assumed pyrolysis yields of 0.5 (resin) and 0.6-1.0 (rGO), density at equal volume should rise 1.9-2.5 and 2.4-3.3 times. Table 6 gives 1.36 and 1.41. A resin yield of 0.7 still predicts at least 2.0 at 95 wt%. Greater shrinkage with rGO, as reported, would widen the gap. Without any yield assumption, a 15 × 15 × 1 cm plate at 123 kg m⁻³ weighs at most 27.7 g, less than the 31.2 g of rGO fed at 95 wt% (assumes one batch per plate and no swelling). Loss or settling of rGO, a different wt% basis, or an error in density or volume could explain it (hypotheses). This affects the composition axis of Fig. 8 and every loading comparison, not the existence of the measured trends. To resolve: plate mass, dimensions and composition after pyrolysis.

#### I-3: The fall at high loading is only partly traced to aggregation (C-03)

The fall of σ and α above 70 wt% is measured. One SEM field per loading does not track aggregation: the 70 % panel already shows a large sheet aggregate and the 80 % panel does not show large sheets. The large sheets at 95 wt% and the microcracks at 80 and 95 wt% support it at the highest loadings only. To resolve: aggregate statistics over several fields.

#### I-4: Headline transport values rest on unvalidated two-electrode σ and single specimens (C-04)

σ is taken from a two-electrode impedance fit with no contact correction, replicate or specimen dimensions, and no rGO spectrum is shown. The paper's linearity check does not exclude an ohmic contact resistance. The arcs shown for other samples imply capacitances of nanofarads or more, far above the geometric value, so they may be interfacial (hypothesis). Series resistance would make σ too low; geometry errors or an interfacial arc could err either way. The ZEM-3 measures a four-terminal resistivity that is not reported. λ and α are less exposed. The need for four-terminal σ is a benchmark from unverified judgement. To resolve: report that resistivity and three specimens.

## 4. Minor and cosmetic points

- C-06: no percolation threshold is shown for rGO. The matrix conducts already, σ rises gradually by 2.6 times with no step (Fig. 8A) and nothing is fitted. The Abstract and Conclusions state no rGO threshold, so they stand without it; Sec. 3.4 and the zones of Fig. 8A should drop or test it (volume-fraction fit).
- D-03 (supported): the paper gives no price; [8] (preprint) states below 20 $/kg for its carbogel. At equal 850 °C, 60 wt% rGO gives ZT 6.5 × 10⁻⁴ against 8 × 10⁻⁴ for 10 wt% PANOX (Table 6, p.23), which supports the conclusion and shows that the rGO advantage quoted comes partly from the higher pyrolysis temperature. A cost and power table per unit area would make the ranking quantitative.
- B-03: ZT rises 4.8 times from 850 to 1050 °C, not an order of magnitude.
- D-04: the stated target (α 50, σ 10³, L = 2 mm, ΔT = 100 K) gives α²σΔT²/(4L) = 3.1 W m⁻², not 5.5; the 2 mm thickness should be stated. At 1 cm it is 0.63 W m⁻², and the best material here gives at that thickness about 0.085 W m⁻² (α²σ = 3.4 × 10⁻⁷ W m⁻¹ K⁻²; ideal contacts).
- B-04: the "thirteen orders" ratio uses α measured on a specimen of order 10¹³ Ω (assumed bar size), with no method for it.
- A-04: the NaOH addition would by itself give copper hydroxide (general chemistry, not checked against a source); a formaldehyde role is not shown.
- A-06, A-07: Table 3 densities of the dried xerogel do not match its pore volumes, and Table 3 and Table 4 densities disagree; "slight" densification is at odds with a bulk density that more than doubles.
- B-05: the iron σ trend rests on single specimens.
- C-09: 5000 W m⁻¹ K⁻¹ is for suspended single-layer graphene.
- D-01, D-02: the literature values could not be opened (Cannot Evaluate); λ is also compared across two different methods.
- Questions on images: Fig. 5 (labelled 850 °C) and Fig. 7 at 6-12 % (captioned 1050 °C) show smooth spheres like the unpyrolysed gel. Please confirm sample states.

## 6. References

[8], read as a preprint, supports what it is cited for, though its 5.5 W m⁻² does not follow from its stated inputs. [51] does not support the rGO work function, judged from its abstract. [50], [10], [11] and [13] were reached as records only, [12] and [14] as one-sentence abstracts; [14]'s abstract supports the joint rise of σ and α in graphene/RF aerogels. [48] concerns single-layer graphene.

## 7. Methods

Sound: heat-flow-meter λ on plates; triplicate porosimetry and BET; internally consistent ZT arithmetic. Gaps: two-electrode σ without validation; no replicates or uncertainties for transport; final filler content not measured; α temperature and specimen sizes not stated; no test of the mechanism; no data statement. The BET range of 0.05-0.35 on microporous carbon makes S_BET an apparent area (unverified judgement).

## 8. What would settle the open questions

1. Mass, dimensions and composition of each pyrolysed rGO plate (I-2).
2. Four-terminal σ on the ZEM-3 bars, three specimens at 0, 50, 60, 70 wt% (I-4).
3. α and σ of the rGO powder alone; σ(T), α(T); UPS or Kelvin probe (I-1).
4. Volume-fraction fit and SEM statistics (I-3).
5. A cost and performance table at matched pyrolysis temperature (D-03).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: plates with λ below 50 | established |
| A-02: acetates fail | established |
| A-03: plates up to 95 wt% rGO (nominal) | established |
| A-08: carbon, BET area, porosity | established |
| B-01: σ rises to 67 S m⁻¹ | established |
| B-02: porosity and λ after 1050 °C | established |
| C-01: σ and α rise with rGO | established |
| C-02: energy filtering | established in part |
| C-03: fall from aggregation | established in part |
| C-04: σ 175, α 44, ZT 2.4e-3 | established in part |
| C-05: a ZT maximum with loading | established |
| D-01: against freeze-dried hybrids | not established |
| D-02: a third of freeze-dried matrix λ | not established |
| D-03: PANOX remains best compromise | established |

"Not established" for D-01 and D-02 means they could not be checked in this run.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient-dried plates with λ below 50 | 2 | Supported | none | Medium |
| A-02 | Metal acetates fail as fillers | 1 | Supported | none | Medium |
| A-03 | Plates obtained up to nominal 95 wt% rGO | 2 | Supported | none | Medium |
| A-04 | Cause of the Cu(OH)₂ precipitate | 1 | Unsupported | Minor | Medium |
| A-05 | Bimodal to monomodal macroporosity | 1 | Supported | none | High |
| A-06 | Repeatability and consistency of Table 3 | 1 | Partially Supported | Minor | High |
| A-07 | Size of the densification on pyrolysis | 1 | Partially Supported | Minor | Medium |
| A-08 | Carbon content, surface area, porosity | 1 | Supported | none | Medium |
| B-01 | Conductivity gain on pyrolysis | 1 | Supported | none | Medium |
| B-02 | λ and porosity after 1050 °C | 1 | Supported | none | Medium |
| B-03 | ZT gain from 850 to 1050 °C | 1 | Contradicted | Minor | High |
| B-04 | ZT relative to the insulating xerogel | 2 | Unsupported | Minor | Medium |
| B-05 | Iron raises σ | 2 | Partially Supported | Minor | Medium |
| B-06 | Iron dispersion is inhomogeneous | 1 | Supported | none | Medium |
| C-01 | σ and α rise with rGO | 2 | Supported | none | Medium |
| C-02 | Energy-filtering mechanism | 2 | Partially Supported | Major | Medium |
| C-03 | Decrease attributed to sheet aggregation | 2 | Partially Supported | Major | Medium |
| C-04 | Headline transport values | 2 | Partially Supported | Major | Medium |
| C-05 | A maximum in ZT with loading | 2 | Supported | none | Medium |
| C-06 | Percolation threshold at 40-70 wt% | 2 | Unsupported | Minor | High |
| C-07 | Work functions used for the barrier | 2 | Unsupported | Major | Medium |
| C-08 | Density against added rGO | 2 | Partially Supported | Major | Medium |
| C-09 | Cause of the λ increase | 1 | Partially Supported | Minor | High |
| D-01 | ZT and λ against freeze-dried hybrids | 2 | Cannot Evaluate | Minor | Low |
| D-02 | Matrix λ against freeze-dried carbon aerogel | 2 | Cannot Evaluate | Minor | Low |
| D-03 | PANOX fibres as best compromise | 2 | Supported | none | Medium |
| D-04 | Target power density | 2 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [8] S. Athar et al. | full_text | confirmed |
| C-002 | [51] S. Suzuki et al. | abstract | confirmed |
| C-003 | [50] A. Benayad et al. | metadata | unverified |
| C-004 | [14] Z. Lei et al. | abstract | confirmed |
| C-005 | [12] X. Sun et al. | abstract | unverified |
| C-006 | [10] L. Zhao et al. | metadata | unverified |
| C-007 | [11] L. Zhao et al. | metadata | unverified |
| C-008 | [13] X. Sun et al. | metadata | unverified |
| C-009 | [26] M. Thommes et al. | metadata | unverified |
| C-010 | [9] S. Athar et al. | abstract | confirmed |
| C-011 | [48] A.A. Balandin et al. | abstract | confirmed |

## Appendix C: Limits of this review

- [10], [11], [13], [50] reached as records only; [12], [14], [51], [48] as abstracts. Publisher pages refused access and no open copies were found, except a repository copy of [51] on a host that could not be reached.
- [8] was read as a preprint; its supplementary information was not read.
- The IUPAC BET report and instrument specifications were not opened; points depending on them are judgement.
- No raw data are available. Figure readings are from 300 dpi crops.
- Other references were not checked against records.
