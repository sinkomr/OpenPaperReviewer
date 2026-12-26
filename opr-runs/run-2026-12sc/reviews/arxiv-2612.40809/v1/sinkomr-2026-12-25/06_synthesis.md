# Review of "Nodeless spin-triplet pairing in K2Cr3As3 evidenced by µSR"

| | |
|---|---|
| Paper | arXiv:2612.40809v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transverse-field muon spin relaxation on one powder of K2Cr3As3 down to 30 mK and finds that the relaxation rate levels off at low temperature. That observation is well shown at two fields and is hard to reconcile with line nodes of the size modelled. It does not by itself establish a fully open gap: point nodes can give a very flat curve in some current directions, the alternatives are not fitted, the sample is not characterized, and its superfluid signal is about a third below an earlier study's. Other probes, including a preprint posted a day earlier, report nodes. The spin-triplet character does not come from this measurement, and the proposed A″1 state requires a very anisotropic spin-orbit coupling that is not estimated.

**In plain language.** Muons show how densely the superconducting electrons are packed. Here that density stops changing when the material is very cold, which suggests there are no easy ways to excite the electrons. The data lean that way but do not settle it, and the experiment cannot tell what kind of electron pairs are formed.

## 2. What the paper establishes

- Muon data down to 30 mK at 500 Oe and 4 kOe, with σ rising below about 6 K and flat at low temperature (B-04, B-05), and a standard subtraction that reproduces (B-06).
- Among the three curves computed, the data are closest to the nodeless one (C-03).
- Within the single-orbital model: the gap classes without spin-orbit coupling (D-04), the full gap of A″1 kz ẑ when the in-plane coupling is negligible (D-07), its Knight-shift-like anisotropy (D-08), and the loss of full gaps with large coupling (D-06, D-11).
- The background citations are largely accurate (A-02 to A-05, A-07 to A-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Saturation does not establish a full gap (C-01, C-04, C-06)

No activated or power-law fit is made (Fig. 2). The read-off low-temperature points exclude the drawn line-node and point-node curves but do not constrain a T⁴ term. Point nodes give T² or T⁴ depending on the current direction [C-018]; only the zz component of one quasi-1D model is computed, so the statement that the features are generic is not shown. Free-parameter fits of powder-averaged models would settle how much can be excluded.

#### I-2: The conflict with nodal evidence is not resolved (C-07)

NQR (T⁵), penetration depth, specific heat and the earlier µSR favour nodes [C-008, C-005, C-009, C-001], and an STM preprint reports a V-shaped gap at 50 mK [C-002]. The paper says the discrepancy is unclear. Its data motivate re-examination; they do not overturn these results. A shared, characterized crystal measured by both kinds of probe would help most.

#### I-3: The sample is not characterized and differs from the earlier one (B-07)

Quality is inferred from the onset temperature. σs(0) ≈ 0.35 µs⁻¹ against about 0.53 µs⁻¹ in the earlier field-cooled data [C-001], with no λ(0) reported. The compound is air sensitive [C-006]. Characterization of the measured batch is needed.

#### I-4: µSR does not show the triplet or A″1 character (D-13, D-14)

The temperature dependence of σs does not depend on spin parity; the paper says so for the calculated curves (p. 3). The triplet input is the Knight shift [C-004], whose authors proposed a different state with point nodes. A″1 kz ẑ is fully gapped only if the in-plane coupling is much smaller than a gap of about 1 meV, against a calculated splitting of about 60 meV [C-011]; no estimate is given, and the paper itself argues (p. 4) that an ASOC noticeably larger than the gap probably exists. Pauli-limited Hc2 along the chains, argued to be inconsistent with triplet pairing [C-003], is not discussed. The title should separate what was measured from what is proposed.

## 4. Minor and cosmetic points

- Eq. (3) and (S2): the in-plane spin-orbit term is not threefold symmetric; (kx²−ky²)sy + 2kxky sx is. Table 1 should be recomputed. The kz ẑ results are unaffected (D-03).
- The earlier µSR preprint did describe saturation-type behaviour (B-08).
- Δ(0) ≈ 2.25 Tc is chosen to improve the fit, without uncertainty (C-05).
- The lower bound on the spin-orbit splitting is a plausibility argument (D-02).
- At λ2 = 2Δ the computed χzz saturates near 0.3, while the measured shift vanishes (D-09).
- "Predominant" odd parity goes beyond the phase-sensitive source (A-06).
- Ref. [36] is unpublished and cannot be checked (C-09).
- CrAs is not shown to be quasi-one-dimensional by its citation (A-01).
- Fig. 1a,b time axis reads µs⁻¹; "quadratically subtracting the spectra" means the relaxation rate; no data or code statement.

## 6. References

Refs. [14]-[19], [31], [35] support the uses made of them. [25] and [20] support them in part. [28] supports the field values but argues against triplet pairing. [36] could not be read. [16] was read as an abstract only.

## 7. Methods

The muon measurement is sound in outline (two fields, silver reference, reproducible subtraction); fit parameters are missing. Sample characterization is absent. The gap analysis overlays fixed curves without fits or powder averaging. The symmetry analysis is clear, with one term that breaks the stated symmetry. Data and code are not offered.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Phase purity, shielding fraction and λ(0) of the measured batch.
2. Free-parameter, powder-averaged fits of nodeless, point-node and line-node models, with χ².
3. µSR or penetration depth on single crystals also used for a nodal-reporting probe.
4. An estimate of the in-plane spin-orbit coupling relative to Δ.
5. Table 1 recomputed with the invariant term.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: TF-µSR measured down to 30 mK | established |
| C-06: saturation indicates a fully gapped state | established in part |
| C-07: nodeless evidence contradicts nodal conclusions | established in part |
| D-08: anisotropy consistent with Knight shift | established |
| D-13: likely triplet A″1 | established in part |
| D-14: nodeless spin-triplet evidenced by µSR | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rarity of quasi-1D pairing | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | Upper critical fields exceed the Pauli limit | 1 | Supported |  | Medium |
| A-03 | NMR points to point nodes | 1 | Supported |  | High |
| A-04 | Line nodes from specific heat and penetration depth | 1 | Supported |  | High |
| A-05 | Knight shift supports d along c | 1 | Supported |  | High |
| A-06 | Phase-sensitive result: odd parity | 1 | Partially Supported | Minor | High |
| A-07 | Zero-field µSR on the two compounds | 1 | Supported |  | Medium |
| A-08 | Earlier TF-µSR read as nodal | 1 | Supported |  | Medium |
| A-09 | Earlier µSR stopped at about 0.6 K | 1 | Supported |  | Medium |
| B-01 | Synthesis and air protection | 1 | Supported |  | Medium |
| B-02 | Instrument and field conditions | 1 | Supported |  | High |
| B-03 | Relaxation is enhanced below Tc | 1 | Supported |  | High |
| B-04 | Measurements to 30 mK | 2 | Supported |  | High |
| B-05 | σ rises below Tc and flattens | 2 | Supported |  | High |
| B-06 | Superconducting part by quadrature subtraction | 1 | Supported |  | High |
| B-07 | Onset suggests good sample quality | 2 | Partially Supported | Major | Medium |
| B-08 | Saturation not seen before | 2 | Partially Supported | Minor | Medium |
| C-01 | Exponentially activated σs | 3 | Partially Supported | Major | Medium |
| C-02 | Relaxation rate measures superfluid density | 1 | Supported |  | High |
| C-03 | Data closest to nodeless curve | 2 | Supported |  | High |
| C-04 | Result insensitive to bands and symmetry | 3 | Unsupported | Major | Medium |
| C-05 | Enhanced gap amplitude | 2 | Partially Supported | Minor | Medium |
| C-06 | Saturation indicates a full gap | 3 | Partially Supported | Major | Medium |
| C-07 | Previous nodal conclusions contradicted | 3 | Partially Supported | Major | Medium |
| C-08 | Earlier data also allow nodeless | 1 | Supported |  | High |
| C-09 | Independent nodeless results | 2 | Cannot Evaluate | Minor | High |
| D-01 | Band structure background | 1 | Supported |  | High |
| D-02 | ASOC size | 2 | Partially Supported | Minor | Medium |
| D-03 | Form of the ASOC | 1 | Contradicted | Minor | High |
| D-04 | Without ASOC: two pz states can be fully gapped | 1 | Supported |  | High |
| D-05 | ASOC couples equivalent gap functions | 1 | Supported |  | Medium |
| D-06 | With large ASOC no triplet state is nodeless | 2 | Supported |  | Medium |
| D-07 | Full gap for negligible in-plane ASOC | 2 | Supported |  | High |
| D-08 | Susceptibility anisotropy matches Knight shift | 2 | Supported |  | High |
| D-09 | Agreement persists for larger λ2 | 2 | Partially Supported | Minor | Medium |
| D-10 | s-wave conflicts with Knight shift | 2 | Supported |  | Medium |
| D-11 | 3D bands: one fragile option | 2 | Supported |  | Medium |
| D-12 | Sign change and missing coherence peak | 1 | Supported |  | Medium |
| D-13 | Proposed pairing: triplet A1'' | 3 | Partially Supported | Major | Medium |
| D-14 | Title: nodeless spin triplet evidenced by µSR | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Adroja et al., PRB 92, 134505 (2015); arXiv:1505.05743 | full_text (v1); abstract (published) | confirmed |
| C-002 | Huang et al., arXiv:2612.38345 (2026) | full_text | confirmed |
| C-003 | Balakirev et al., PRB 91, 220505 (2015); arXiv:1505.05547 | full_text | confirmed |
| C-004 | Yang et al., Sci. Adv. 7, eabl4432 (2021); arXiv:2109.01336 | full_text | confirmed |
| C-005 | Pang et al., PRB 91, 220502 (2015); arXiv:1501.01880 | full_text | confirmed |
| C-006 | Pang et al., JMMM 400, 84 (2016); arXiv:1508.04529 | full_text | confirmed |
| C-007 | Zhi et al., PRL 114, 147004 (2015); arXiv:1501.00713 | full_text | confirmed |
| C-008 | Luo et al., PRL 123, 047001 (2019); arXiv:1905.06055 | full_text | confirmed |
| C-009 | Shao et al., EPL 123, 57001 (2018); doi:10.1209/0295-5075/123/57001 | abstract | confirmed |
| C-010 | Zhang et al., arXiv:2408.07342 | full_text | confirmed |
| C-011 | Jiang et al., Sci. Rep. 5, 16054 (2015); arXiv:1412.1309 | full_text | confirmed |
| C-012 | Watson et al., PRL 118, 097002 (2017); arXiv:1610.04157 | full_text | confirmed |
| C-013 | Kong et al., PRB 91, 020507 (2015); arXiv:1501.01554 | full_text | confirmed |
| C-014 | Bao et al., PRX 5, 011013 (2015); arXiv:1412.0067 | full_text | confirmed |
| C-015 | Adroja et al., JPSJ 86, 044710 (2017); doi:10.7566/JPSJ.86.044710 | abstract | confirmed |
| C-016 | Wu et al., Nat. Commun. 5, 5508 (2014); arXiv:1406.6431 | full_text | confirmed |
| C-017 | Greenblatt et al., Solid State Commun. 51, 671 (1984); doi:10.1016/0038-1098(84)90944-X | metadata | unverified |
| C-018 | Prozorov and Giannetta, Supercond. Sci. Technol. review (2006); arXiv:cond-mat/0605612 | full_text | confirmed |
| C-019 | Sonier, Brewer and Kiefl, Rev. Mod. Phys. 72, 769 (2000); doi:10.1103/RevModPhys.72.769 | abstract | corrected |

## Appendix C: Limits of this review

- Ref. [36] is unpublished and was not read. Refs. [7], [9]-[13], [21]-[23], [26], [29], [32]-[34], [37], [38] were not opened.
- Sources read from arXiv versions may differ from the published ones; long sources were read in the passages relevant to the claims.
- Data points were read from an enlarged render of Fig. 2; the low-temperature fits are approximate and are this review's own.
- The raw spectra are not available. The model calculations were not reproduced; only the symmetry of the spin-orbit term and node positions were checked.
- Phases 0 to 6 were run by one agent; verification is Phase 7.
