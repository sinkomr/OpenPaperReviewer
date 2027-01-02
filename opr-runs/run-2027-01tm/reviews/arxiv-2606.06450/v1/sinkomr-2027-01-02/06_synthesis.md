# Review of "1/3 Fractional and Gapless Integer Quantum Anomalous Hall States in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2606.06450v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a ν = 1/3 fractional quantum anomalous Hall state in rhombohedral pentalayer graphene/hBN, thermodynamic gaps of several fractional states, and a change near ν = 1 from an incompressible to a compressible bulk while a non-local resistance stays near zero. The 1/3 state is the strongest result: a field slope close to 1/3 in one device and an anomalous Hall signal near 3 h/e² in a second. The gap of about 7 K holds as an approximate value. The weaker part is the ν ≤ 1 region: only non-local transport in the capacitance device, a "distinct transition" that the data show as a crossover, a proposed gap at ν = 1/2 that is not shown, and a priority statement that is too broad. Gap and slope uncertainties also omit systematics (Minor). The most important single reason for caution is that the conclusions about the ν ≤ 1 region go further than the measurements shown for them.

**In plain language.** The experiment finds a new electronic state in which the charge carriers behave as if they came in thirds, without a magnet. That finding is reasonably solid, though the electrical signature is not perfectly sharp. Some of the broader conclusions, about a second unusual state near one full band, are not yet backed by all the measurements they would need.

## 2. What the paper establishes

- A 1/3 state with Chern number near 1/3, seen by capacitance in D1 and by zero-field anomalous Hall transport in D2 (A-01, A-05, A-08), and a reasonable account of why it was hard to see (A-07).
- A displacement-field change at ν = 1/3 from a trivial charge-ordered state to a topological one, with trivial states identified by their lack of field dependence (B-01, B-02, B-03).
- A gap of about 7 K at 1/3, frequency checks on the fractional gaps, and a ν = 1 gap of about 2.7 meV consistent with other work (C-02, C-03, C-05, C-06, C-07, C-08).
- Conjugate fractions with comparable gaps and the same hierarchy, shrinking toward half filling (D-01, D-02).
- No earlier zero-field transport or thermodynamic 1/3 state was found (D-03), and the background statements about the platforms are correct (D-05, D-06).
- A hedged picture of localised carriers in the ν ≤ 1 region (E-06).

Done well: two independent techniques on two devices for the headline state, disclosure of the dissipative component of the capacitance, and three peak-finding methods for the fan slopes.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ν ≤ 1 transition and unchanged edge are not fully shown (E-02, E-04, E-05)

The bulk is compressible below ν ≈ 0.97 with little loss. The body calls this a crossover; the abstract's "distinct transition", as opposed to the edge of the ν = 1 incompressible peak, is not shown by temperature, current or hysteresis data. Transport on this device is a non-local resistance only, which the text states, but the abstract and §V go on to unchanged transport and a ballistic edge without a Hall measurement. Hall quantisation in this region comes from other devices [C-002]. Resolution: capacitance and transport against temperature and current, with a Hall measurement.

#### I-2: A ν = 1/2 gap and a zero-field symmetry-broken Chern insulator are asserted without a shown gap (E-07, E-08)

No line cut, value or uncertainty is given; the colour map has at most a faint broad maximum, and no Chern number or symmetry breaking is measured. Resolution: line cuts with extracted gaps and their field slope.

#### I-3: The priority statement of §V is too broad (E-09)

"Not previously been observed in any system" covers the ordinary quantum Hall plateau, where the bulk takes up charge while the edge stays quantised; local compressibility imaged this in 2004 [C-013]. The paper's mention of Wigner-solid and re-entrant states does not address plateaus. Resolution: restrict to zero-field anomalous Hall systems and compare.

## 4. Minor and cosmetic points

- A-02: 1/3 slope error is statistical only; use C = 0.33 ± 0.02.
- A-03: the 2/5 slope (0.465 ± 0.007) sits 16 % above 0.4 and is not discussed; the assignment rests on its filling and earlier transport [C-001].
- A-04: peak finders differ by several quoted errors.
- A-06: "dissipationless" and quantised: Rxx ≈ 0.1 h/e² and no plateau.
- A-09: moiré wavelength formula and n1 relation are wrong as written; figures are correct.
- B-04: moiré pinning of the crystal has no controlled comparison.
- C-01: the background choice is not negligible. A zero shift of ±0.22 eV nm², half the difference of the paper's two windows, moves the 1/3 gap by about ±12 % and the 2/5 gap by about ±40 % (calculation, from a digitised figure). Quote gaps for each admissible background.
- C-04: 1/3 exceeds 2/3 only in central value and not at all D.
- C-09: GaAs comparison could not be checked.
- C-10: the cited dielectric calculation is out-of-plane.
- D-04: the three theory papers do not all find the same thing.
- E-01: ν = 1 peak height at 39 mK is affected by loss.
- E-03: sign of the negative compressibility depends on the zero level.
- F-01: the braiding outlook is not tied to a result.

Notes without a change of verdict: cite and distinguish the optical ν = −1/3 report in twisted MoTe2 [C-014] (D-03); particle-hole symmetry is approximate, since the conjugate states' D ranges are offset (D-01).

## 6. References

Refs. [3], [4], [15], [30], [39], [42] and [29] support their use. Refs. [16], [21] and [45] support it in part. Ref. [25] could not be read (no open copy found), and [44] was checked as a record only. The paper does not mention the 1/3 state reported in [30] on the moiré-proximal side.

## 7. Methods

Capacitance is read carefully at the fractional states (loss shown). Gap extraction and fan fits lack full systematic errors. D2 transport identifies the state but is not a plateau. D1 transport is non-local. One device carries all thermodynamic results. No data or code statement was found.

## 8. What would settle the open questions

1. Smallest set for the main Major points: Rxy and Rxx on a device where capacitance shows the crossover, with temperature and current dependence (I-1).
2. Line cuts at ν = 1/2 with field slope (I-2).
3. A restricted priority statement, compared with quantum Hall plateaus (I-3).
4. Gaps with background systematics, total errors on fan slopes, and deposited traces (Minor).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: FQAH at 1/3 | established |
| B-03: D-driven FCI to CDW transition | established |
| C-03: Gap of 7 K at 1/3 | established |
| D-01: Particle-hole symmetry | established |
| D-03: 1/3 was missing | established |
| E-02: Gapped to gapless transition | established in part |
| E-04: No change in transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | FQAH at 1/3 | 3 | Supported | none | High |
| A-02 | Chern number of the 1/3 state | 2 | Partially Supported | Minor | High |
| A-03 | Chern numbers of 2/5, 3/5, 2/3 | 2 | Partially Supported | Minor | Medium |
| A-04 | Agreement of peak finders | 1 | Partially Supported | Minor | High |
| A-05 | D2 Hall resistance and hysteresis | 2 | Supported | none | High |
| A-06 | Dissipationless quantised edge | 2 | Partially Supported | Minor | High |
| A-07 | Why 1/3 was missed | 1 | Supported | none | Medium |
| A-08 | C = 1 state from 1/3 | 2 | Supported | none | Medium |
| A-09 | Moiré wavelength formula | 1 | Contradicted | Minor | High |
| B-01 | Trivial CDW states | 2 | Supported | none | Medium |
| B-02 | Triviality from field dependence | 1 | Supported | none | Medium |
| B-03 | D-driven FCI to CDW transition | 2 | Supported | none | Medium |
| B-04 | Moiré pins the Wigner crystal | 2 | Partially Supported | Minor | Medium |
| C-01 | Background choice negligible | 2 | Contradicted | Minor | Medium |
| C-02 | Frequency independence of gaps | 1 | Supported | none | Medium |
| C-03 | Gap of 7 K at 1/3 | 2 | Supported | none | Medium |
| C-04 | 1/3 gap is the largest | 2 | Partially Supported | Minor | Medium |
| C-05 | Largest graphene FCI gap | 2 | Supported | none | Medium |
| C-06 | ν = 1 gap | 1 | Supported | none | Medium |
| C-07 | ν = 1 gap similar to other work | 1 | Supported | none | High |
| C-08 | Smaller than graphene FQH gaps | 1 | Supported | none | Medium |
| C-09 | Comparable to GaAs gaps | 1 | Cannot Evaluate | Minor | Low |
| C-10 | Dielectric explanation | 2 | Partially Supported | Minor | Medium |
| D-01 | Particle-hole symmetry | 2 | Supported | none | Medium |
| D-02 | Gaps shrink toward half filling | 1 | Supported | none | High |
| D-03 | 1/3 was missing | 2 | Supported | none | Medium |
| D-04 | Theory: 1/3 unstable | 2 | Partially Supported | Minor | High |
| D-05 | FQAH platforms | 1 | Supported | none | High |
| D-06 | Importance of 1/3 | 1 | Supported | none | Medium |
| E-01 | Gapped IQAH at ν = 1 | 1 | Partially Supported | Minor | High |
| E-02 | Gapped to gapless transition | 3 | Partially Supported | Major | Medium |
| E-03 | Negative compressibility | 2 | Partially Supported | Minor | Medium |
| E-04 | No change in transport | 2 | Partially Supported | Major | Medium |
| E-05 | Ballistic edge unaltered | 2 | Partially Supported | Major | Medium |
| E-06 | Localised bulk picture | 2 | Supported | none | Medium |
| E-07 | Gap at ν = 1/2 | 2 | Unsupported | Major | Medium |
| E-08 | Zero-field SBCI at 1/2 | 3 | Unsupported | Major | Medium |
| E-09 | Unprecedented transition | 3 | Unsupported | Major | Medium |
| F-01 | Paves the way to braiding | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Lu et al., Fractional quantum anomalous Hall effect in multilayer graphene, Nature 626, 759 (2024) | full_text | confirmed |
| C-002 | Z. Lu et al., Extended quantum anomalous Hall states in graphene/hBN moiré superlattices, Nature 637, 1090 (2025) | full_text | confirmed |
| C-003 | S. H. Aronson et al., Displacement field-controlled fractional Chern insulators and charge density waves in a graphene/hBN moiré superlattice, Phys. Rev. X 15, 031026 (2025) | full_text | confirmed |
| C-004 | J. Xie et al., Tunable fractional Chern insulators in rhombohedral graphene superlattices, Nat. Mater. 24, 1042 (2025) | full_text | confirmed |
| C-005 | Y. Choi et al., Superconductivity and quantized anomalous Hall effect in rhombohedral graphene, Nature 639, 342 (2025) | full_text | confirmed |
| C-006 | T. Han et al., Evidence of metallic Wigner crystal in rhombohedral graphene, arXiv:2604.00113 (2026) | full_text | confirmed |
| C-007 | H. Li, B. A. Bernevig, N. Regnault, Multiband exact diagonalization and an iteration approach to search for fractional Chern insulators in rhombohedral multilayer graphene, Phys. Rev. B 112, 075130 (2025) | full_text | confirmed |
| C-008 | J. Yu et al., Moiré fractional Chern insulators. IV. Fluctuation-driven collapse in multiband exact diagonalization calculations on rhombohedral graphene, Phys. Rev. B 112, 075110 (2025) | full_text | confirmed |
| C-009 | Z. Guo, X. Lu, B. Xie, J. Liu, Fractional Chern insulator states in multilayer graphene moiré superlattices, Phys. Rev. B 110, 075109 (2024) | full_text | confirmed |
| C-010 | R. Xiao et al., Density functional investigation of rhombohedral stacks of graphene: Topological surface states, nonlinear dielectric response, and bulk limit, Phys. Rev. B 84, 165404 (2011) | full_text | confirmed |
| C-011 | A. Assouline et al., Energy Gap of the Even-Denominator Fractional Quantum Hall State in Bilayer Graphene, Phys. Rev. Lett. 132, 046603 (2024) | full_text | confirmed |
| C-012 | H. Polshyn et al., Quantitative Transport Measurements of Fractional Quantum Hall Energy Gaps in Edgeless Graphene Devices, Phys. Rev. Lett. 121, 226801 (2018) | full_text | confirmed |
| C-013 | S. Ilani et al., The microscopic nature of localization in the quantum Hall effect, Nature 427, 328 (2004) | full_text | confirmed |
| C-014 | H. Pan et al., Optical signatures of -1/3 fractional quantum anomalous Hall state in twisted MoTe2, arXiv:2602.04561 (2026) | full_text | corrected |
| C-015 | D. Waters et al., Chern Insulators at Integer and Fractional Filling in Moiré Pentalayer Graphene, Phys. Rev. X 15, 011045 (2025) | full_text | confirmed |
| C-016 | Y. Xie et al., Fractional Chern insulators in magic-angle twisted bilayer graphene, Nature 600, 439 (2021) | full_text | confirmed |
| C-017 | E. M. Spanton et al., Observation of fractional Chern insulators in a van der Waals heterostructure, Science 360, 62 (2018) | full_text | confirmed |
| C-018 | J. P. Eisenstein, L. N. Pfeiffer, K. W. West, Compressibility of the two-dimensional electron gas: Measurements of the zero-field exchange energy and fractional quantum Hall gap, Phys. Rev. B 50, 1760 (1994) | metadata | unverified |
| C-019 | R. R. Du et al., Experimental evidence for new particles in the fractional quantum Hall effect, Phys. Rev. Lett. 70, 2944 (1993) | metadata | unverified |
| C-020 | R. K. Goodall, R. J. Higgins, J. P. Harrang, Capacitance measurements of a quantized two-dimensional electron gas in the regime of the quantum Hall effect, Phys. Rev. B 31, 6597 (1985) | metadata | unverified |

## Appendix C: Limits of this review

Refs. [25] and [44] were not read. Published versions were not opened where an arXiv copy was read; findings resting on preprints are marked in the citation table. The search for larger graphene FCI gaps and earlier 1/3 reports was not exhaustive. Values read off figures (gaps, slopes, resistances) come from raster images and carry a few per cent uncertainty. No raw data are available.
