# Review of "Bistable Memory Effect in Noncoplanar Antiferromagnet MnTe2"

| | |
|---|---|
| Paper | arXiv:2612.30200v1 |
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

The paper reports that MnTe2 crystals carry a tiny uncompensated moment below the Néel temperature (90 K), and that its sign can be "written" by a 1 T field applied and removed above that temperature. The moment itself is shown: it appears at TN in three crystals, takes either sign, and holds against opposing read fields. The writing is not shown. The crystal stays in a superconducting magnet, and no measurement or removal of its trapped field after ±1 T is reported; such a field points opposite to the last strong field and would cool the crystal in exactly the reported direction. The paper's own data show field offsets of 10–30 Oe. The exchange-bias field equals the moment divided by the susceptibility, so it is not independent evidence of an interface, and no measurement places the moment at domain walls.

**In plain language.** The crystals have a very weak leftover magnetism that can point either way. The paper says a brief magnetic pulse at higher temperature tells the crystal which way to point. But the instrument's own magnet can keep a small field after such a pulse, pointing the opposite way, which would produce the same result. Until that is ruled out, the "memory" may be in the magnet and not in the crystal.

## 2. What the paper establishes

- A well-ordered pyrite MnTe2 crystal by synchrotron diffraction and EDX (A-01, A-02).
- A remanent moment with onset at TN, of either sign, sample dependent (B-01, B-02, B-06). Its sign follows the field present during field cooling (C-06).
- The observed correlation that the zero-field-cooled moment is opposite to the preceding 1 T field (C-04), the loop centre near +90 Oe at 10 K (D-08), and the fall of the FC–zfc susceptibility splitting with field (D-01).

The phase and structure work is done with good statistics, and the read protocol with both field signs and three crystals is a useful data set.

## 3. Main problems

### 3.1 Critical

#### I-1: Writing above TN is not separated from the magnet's trapped field (C-01, C-03, C-02, C-05, C-07, C-08, D-06, F-01, E-02)

MPMS magnets keep a trapped field, opposite to the last strong field, that approaches 30 Oe in a 7 T system after large fields [C-001]; after 1 T it is probably smaller. After +Hw the "zero-field" cooling is then a cooling in a negative field, and the frozen moment is negative; after −Hw, positive. That is the reported "selection rule" (Figs. 1G,I, S4). A few tens of oersted at most set the full moment (50 Oe, or a nominal −0.4 Oe plus any residual, Fig. S4). Later ±50 Oe reads are too small to reset the trapped flux, which would make the state look nonvolatile. The paper's data show the instrument offset: ±30 Oe loops in the paramagnet up to 400 K (Figs. 3C, S9), and unequal χ(+H), χ(−H) above TN, as for −12 to −16 Oe (Fig. S7; the protocol of that figure is not given). An independent study of MnTe2 finds the domain state after nominal zero-field cooling likely set by a remanent magnet field [C-002].

The strongest reply available from the paper is that the states repeat over cycles and crystals. All were measured with the same kind of protocol in the same type of instrument, so repetition does not discriminate. What remains established is a two-state moment set by the field during cooling through TN (C-02, C-07 as narrowed).

**Resolution.** Write, then null or reset the magnet (residual verified below 0.1 Oe, or set with the opposite sign to the prediction), cool and read; or write in one magnet and cool in another.

#### I-2: The exchange bias is the frozen moment in field units (D-09, E-03, E-04)

M(H) is linear; a frozen moment M0 moves its zero crossing to H = −M0/χ. With δm = −19×10⁻⁶ µB (Fig. 1G) and χ = 0.205×10⁻⁶ µB/Oe (Fig. 3C, same scale), this gives 93 Oe against H_EB ≈ 89 Oe at 10 K, and H_EB(T) tracks δm(T). No saturating ferromagnetic loop is shown, and the only hysteresis is the same above and below TN. The shift therefore adds no evidence for an AFM/FM interface, and "exchange bias selecting the orientation" has no support; the sign choice is what I-1 predicts.

**Resolution.** Show full loops with χH subtracted, on zero- and field-cooled states, with a saturating component that shifts.

#### I-3: Nothing locates the moment at domain walls (E-01)

Magnetometry gives the total moment. MnTe2 is piezomagnetic: shear strain induces about 0.14 µB/GPa per unit cell [C-002], so about 0.6–3 MPa of residual or mounting stress would give 2×10⁻⁵–1×10⁻⁴ µB per Mn. A strain-induced bulk moment would follow the antiferromagnetic order parameter, take its sign on field cooling, depend on the sample and survive moderate fields, as observed. This is a hypothesis of this review, not a demonstrated cause; δm varying linearly with applied uniaxial stress and reversing with shear would support it, and no stress dependence would count against it. The paper's high-field argument for walls rests on D-02.

### 3.2 Major

#### I-4: Magnetization scales disagree, so the size of the moment is uncertain (B-03, B-04)

Fig. 3C gives a susceptibility 5.7 times smaller than Figs. 3A and S7 at the same temperature. The Curie–Weiss slope of Fig. 3B favours the larger one. Fig. S7 implies δm of 70–85×10⁻⁶ µB at 100–500 Oe, against 6–24×10⁻⁶ in Figs. 1 and S4–S6. The plotted 20×10⁻⁶ is about 4 ppm of Mn, not "a few tens per million"; corrected for the scale it would be about 20 ppm.

#### I-5: The moment does not vanish at high field (D-02)

The splitting in χ falls roughly as 1/H because a fixed moment is divided by H. Δχ·H/2 from Fig. S7 is 75×10⁻⁶ µB at 100 Oe and does not decrease up to 1 T. The paper's definition of δm (excess over the value just above TN) turns negative from 0.2 T instead of reaching zero.

#### I-6: The microscopic support for ferromagnetic correlations does not hold (D-04, D-05)

χ lies below the Curie–Weiss line, the sign for antiferromagnetic correlations, and the cited diffuse scattering is at (100), the antiferromagnetic ordering vector. The XMCD was taken in an applied field of unstated size, so it shows induced magnetization.

## 4. Minor and cosmetic points

- A-04: ρ(400 K)/ρ(5 K) is inverted (Fig. S2); residual-resistivity ratio is not a purity measure for a semiconductor.
- A-03, A-05: diffraction and EDX cannot bound ppm-level defects or strain.
- B-05, B-07: ppm estimate inherits the scale problem; no ac susceptibility or relaxation test against glassiness.
- D-03: Curie–Weiss fit not stated; field-dependent offsets between curves.
- D-07: remanence in text (3.9×10⁻⁵) against about 6.7×10⁻⁶ in Fig. 3C.
- D-10: the 14 K step is not shown to be canting; no clear feature in Fig. S2.
- D-11 (cosmetic): ref. 15 is thermal expansion, not thermal transport.
- F-02: earlier cooling-field domain control and a wall-moment proposal in NiS2 [C-004], and strain moment and training in MnTe2 [C-002], should be compared.
- Unit labels "10⁶" and "10³" should read 10⁻⁶ and 10⁻³; Fig. 2 caption labels panel D as F.

## 6. References

Refs. 12, 16 support their use; 15, 19, 20, 25 support it in part; 11 supports the structure but its abstract does not cover diffuse scattering; 10 could not be read. Refs. 2 and 3 (exchange bias) had no open copy and no finding rests on them.

## 7. Methods

Sound: synchrotron diffraction, EDX, XAS for Mn2+, reproduction of the splitting in three crystals. Gaps: no control of the trapped field; no reference sample; inconsistent magnetization scale; δm definition, masses and Curie–Weiss fit not stated; XMCD field not stated; no strain control; magnetometry data not deposited.

## 8. What would settle the open questions

Smallest set for the Critical findings:
1. **Write with a controlled residual field** (I-1): null or reset, or deliberately set the residual to the sign opposite to the prediction, for both Hw signs.
2. **Stress dependence of δm** (I-3).
3. **Loops with the linear term removed** (I-2).

Then: a Pd standard under the same sequences; corrected axes with masses; δm versus H in moment units; remanent XMCD; scattering near Q = 0.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: FM-like uncompensated moment in the AFM state | established |
| B-02: onset at 90 K with two orientations | established |
| B-04: a few tens of ppm align | established in part |
| C-01: field above TN programs the orientation | not established |
| C-02: intrinsic bistable memory | established in part |
| C-07: single crystal stores/writes information | established in part |
| E-01: domain-wall spins carry the moment | not established |
| E-02: FM correlations preserve history | not established |
| E-03: exchange bias selects orientation | not established |
| F-01: proof of principle for memory from inhomogeneity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal quality | 1 | Supported | — | High |
| A-02 | single domain | 1 | Supported | — | Medium |
| A-03 | no disorder | 2 | Partially Supported | Minor | High |
| A-04 | resistivity ratio | 1 | Contradicted | Minor | High |
| A-05 | extrinsic origins | 2 | Partially Supported | Minor | Medium |
| B-01 | FM-like moment exists | 2 | Supported | — | Medium |
| B-02 | onset and two orientations | 2 | Supported | — | High |
| B-03 | moment size | 2 | Contradicted | Major | Medium |
| B-04 | ppm fraction in abstract | 2 | Partially Supported | Major | Medium |
| B-05 | ppm estimate | 2 | Partially Supported | Minor | Medium |
| B-06 | FC alignment, sample dependence | 1 | Supported | — | High |
| B-07 | not spin glass | 2 | Partially Supported | Minor | Medium |
| C-01 | write above TN | 3 | Unsupported | Critical | High |
| C-02 | intrinsic bistable memory | 3 | Partially Supported | Major | Medium |
| C-03 | crystal remembers Hw | 3 | Unsupported | Critical | High |
| C-04 | sign rule | 2 | Supported | — | High |
| C-05 | nonvolatile between cycles | 2 | Unsupported | Major | High |
| C-06 | only zfc affected | 1 | Supported | — | High |
| C-07 | stores and writes information | 3 | Partially Supported | Major | Medium |
| C-08 | every crystal | 3 | Unsupported | Major | High |
| D-01 | splitting shrinks with field | 1 | Supported | — | High |
| D-02 | moment vanishes at high field | 2 | Contradicted | Major | Medium |
| D-03 | Curie–Weiss deviation from 200 K | 1 | Partially Supported | Minor | Medium |
| D-04 | XMCD | 2 | Unsupported | Major | High |
| D-05 | FM-like short-range correlations | 3 | Contradicted | Major | Medium |
| D-06 | low-field hysteresis as sample property | 3 | Unsupported | Major | High |
| D-07 | remanent magnetization value | 1 | Contradicted | Minor | High |
| D-08 | loop displacement | 1 | Supported | — | High |
| D-09 | exchange-bias interpretation | 3 | Unsupported | Critical | High |
| D-10 | spin canting at 14 K | 2 | Unsupported | Minor | Medium |
| D-11 | 60 K plateau and literature | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | domain-wall spins | 3 | Unsupported | Critical | High |
| E-02 | correlations preserve history | 3 | Unsupported | Critical | High |
| E-03 | exchange bias selects | 3 | Unsupported | Critical | High |
| E-04 | analogy with multilayers | 3 | Unsupported | Major | High |
| F-01 | proof of principle | 3 | Unsupported | Critical | High |
| F-02 | novelty | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Sawicki, W. Stefanowicz, A. Ney, Sensitive SQUID magnetometry for studying nano-magnetism, Semiconductor Science and Technology 26, 064006 (2011) | full_text | confirmed |
| C-002 | S. Sharma, L. Buiarelli et al., Piezomagnetism in a model cubic noncollinear altermagnet (2026) | full_text | confirmed |
| C-003 | P. Burlet et al., Noncollinear magnetic structure of MnTe2, Physical Review B 56, 14013 (1997) | abstract | confirmed |
| C-004 | T. Higo, S. Nakatsuji, Magnetization Anomaly due to the Non-Coplanar Spin Structure in NiS2, J. Phys. Soc. Jpn. 84, 053702 (2015) | abstract | confirmed |
| C-005 | Y.-P. Zhu et al., Observation of plaid-like spin splitting in a noncoplanar antiferromagnet, Nature 626, 523 (2024) | full_text | confirmed |
| C-006 | P. Miltényi et al., Tuning exchange bias, Applied Physics Letters 75, 2304 (1999) | abstract | confirmed |
| C-007 | N. Kasai et al., Thermal Expansion of MnTe2, J. Phys. Soc. Jpn. 50, 3303 (1981) | abstract | confirmed |
| C-008 | N. Kasai et al., Mössbauer and X-Ray Study of MnTe2, J. Phys. Soc. Jpn. 51, 452 (1982) | abstract | confirmed |
| C-009 | N. J. Gökemeijer, J. W. Cai, C. L. Chien, Memory effects of exchange coupling in ferromagnet/antiferromagnet bilayers, Physical Review B 60, 3033 (1999) | abstract | confirmed |
| C-010 | J. Nogués et al., Positive Exchange Bias in FeF2-Fe Bilayers, Physical Review Letters 76, 4624 (1996) | abstract | confirmed |
| C-011 | T. Chattopadhyay, H. Fjellvåg, Magnetic phase transition in MnTe2, Physics Letters A 120, 44 (1987) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 10 not read (publisher refused). Refs. 11, 15, 16, 19, 20, 25 read at abstract level. Refs. 2, 3, 13, 14 and the background references were not opened.
- C-001, C-005 read as preprints; C-002 is itself a preprint.
- No raw data; values read from plots. The crystal shown in each main figure is not stated.
- The trapped-field explanation is inferred from instrument behaviour and the paper's data; it was not and cannot be measured here. The sign and size of the residual depend on the magnet's history, which the paper does not give.
- The piezomagnetic explanation is this review's hypothesis.
