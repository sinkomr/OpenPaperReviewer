# Review of "Observation of Time-Reversal Symmetry Breaking in the Type-I Superconductor YbSb2"

| | |
|---|---|
| Paper | arXiv:2601.07460v1 |
| Notices on the paper | none found on arXiv; a published version (Phys. Rev. Lett. 137, 136002) exists, with no update notice in Crossref, and was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews preprint v1; the published article could not be fetched and may differ.

## 1. Summary

The paper reports µSR, heat-capacity and resistivity data on YbSb2 with DFT and model calculations, and concludes that YbSb2 is a type-I superconductor that breaks time-reversal symmetry (TRS), has a fully gapped triplet (INT) state and is a topological superconductor. The type-I character is well supported, and the zero-field muon relaxation does rise on cooling. The rise becomes clear only below about 0.6 K, not at Tc = 0.95 K, and impurity, diffusion and residual-field origins are not tested, so TRS breaking is suggested but not established. The pairing and topology conclusions rest on that, on a symmetry argument that rejects weak spin-orbit states and then adopts one, and on a model not fitted to the material. The claim that YbSb2 is a topological superconductor is not supported.

**In plain language.** The crystals do superconduct in the "type-I" way. Muons implanted in them feel a very weak extra disturbance at the lowest temperatures, but it does not start where superconductivity starts, and other causes were not ruled out. The further statement that the material is a topological superconductor is a theoretical possibility, not a finding.

## 2. What the paper establishes

- A bulk transition near 0.95 K with no second heat-capacity anomaly down to 0.2 K (A-04, A-05).
- Type-I behaviour, with normal domains at about 51 G in a 40 G field and full field penetration at 100 G (D-01, D-03, D-04, D-06). This agrees with earlier magnetization work [C-001].
- A clear increase of the zero-field relaxation rate Λ from about 0.055 to 0.11 µs⁻¹ on cooling, with a constant nuclear width, removed by 100 G (C-01 to C-03).
- A DFT normal state with a nonzero Z2 index, surface states and a nodal line near EF (B-01, B-02, B-04, B-05); an independent study also finds a nodal line [C-006].
- The group-theory statement that strong spin-orbit coupling in D2h admits no single-transition TRS-breaking state (E-01, E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Topological superconductivity is not established (E-10)

The chain runs from TRS breaking (unproven, I-2) to an INT state (not shown compatible with the material, I-3) to surface states of a cubic two-orbital model whose parameters are not fitted to YbSb2 (I-4). No surface or spectroscopic measurement is made, and p.5 itself defers ARPES and STM to future work. A superconductor with broken TRS and spin-orbit coupling is in class D, which has no strong invariant in three dimensions [C-005]; weak or crystalline invariants could exist but none is computed. What would resolve it: surface spectroscopy on YbSb2 and an invariant for a fitted Hamiltonian with an experimentally supported order parameter.

### 3.2 Major

#### I-2: TRS breaking is suggested, not established (C-04, C-05, C-10)

In Fig. 2(b), Λ at 0.8 K (0.056 µs⁻¹) equals the normal-state level (0.055), and the points at 0.9 K and at 1.0 K, on either side of Tc, are both 0.062. A clear excess appears only from about 0.5 K (readings ±0.002, error bars ±0.0045). A BCS-like order parameter would reach about 0.64 of its zero-temperature value at 0.84 Tc; in LaNiGa2 the signal starts at Tc [C-002]. The dashed guide that kinks at Tc is not a fit. Dilute paramagnetic moments, muon diffusion [C-007] or trapped flux in a type-I sample are not tested, and field zeroing and cooling history are not given. Earlier crystals showed impurity features [C-001]. The first-of-kind statement (C-10) depends on this. What would resolve it: a second characterized crystal, zero-field cooled with stated residual field, dense points between 0.4 and 1.2 K, and LF or temperature scans that test diffusion and impurities.

![Lambda versus temperature, Fig. 2(b)](figures/fig2b_lambda.png)

*What to look at: the points from 0.6 to 1.0 K, next to the dashed Tc line; the dashed curve and shading are the paper's guides. From Fig. 2(b) of Kataria et al., arXiv:2601.07460v1; cropped and enlarged, reproduced for comment.*

#### I-3: The choice of the INT state is not consistent (E-04)

The paper rejects the weak-spin-orbit TRS-breaking states partly because DFT shows strong spin-orbit coupling (splitting up to about 80 meV), then selects INT, which was proposed for LaNiGa2 in the weak-spin-orbit setting [C-003, C-004]. With strong coupling the chosen d-vector components do not condense at one transition [C-002]. What would resolve it: a pairing calculation with spin-orbit coupling for YbSb2.

#### I-4: The model surface states do not carry over to the material (E-07)

Fig. 3 shows zero-energy states along one momentum line of a cubic model for two chemical potentials. No invariant, full surface zone or connection to the DFT bands is given.

#### I-5: The full gap is attributed to a measurement that cannot show it (D-09)

TF-µSR here is three field distributions at 0.1 K. They show type-I behaviour and contain no penetration depth or other gap-sensitive quantity. A nodal type-I superconductor would give the same three pictures.

#### I-6: The specific-heat evidence for a full gap cannot be checked (D-10)

The s-wave fit is in a supplement not supplied. Fig. 1(c) alone, reaching 0.2 K, does not discriminate; my reading of the jump, ΔC/γTc ≈ 0.8–1.0, is below the BCS 1.43, as in earlier work (0.85) [C-001], which did favour s-wave from penetration depth.

#### I-7: Triplet coexistence is not shown (E-11)

Type-I behaviour and a topological normal state coexist, as an earlier study already noted [C-006]. Triplet pairing rests on I-2 and I-3.

## 4. Minor and cosmetic points

- C-06: Bin = 0.44(3) G does not follow from the formula and Fig. 2(b); ΔΛ ≈ 0.054–0.063 µs⁻¹ gives 0.63–0.74 G. An unstated factor of √2 would reconcile them.
- C-08: the principal-component analysis does not locate the onset. In Fig. 2(c), PC1 changes smoothly through Tc (0.127 at 1.0 K to 0.105 at 1.5 K), and PC2 varies above Tc by about half its total range. It uses the same spectra as the fit, so it is not a second line of evidence.
- A-04, A-06: Tc = 0.95 K against about 1.3 K earlier [C-001, C-006] is not mentioned; single phase is not demonstrated.
- A-02: AIrGe compounds are listed as type-I; TiIrGe and HfIrGe are reported type-II [C-009].
- A-03: a (0k0) scan cannot confirm the space group.
- C-09: "reproducible" with no repeat shown.
- D-02: the Meissner-state peak at 3–4 G is above the nuclear-field scale (about 1.5 G width); silver fraction not given.
- D-07: three fields at one temperature cannot exclude other phases.
- D-08: attributing an earlier RF signal to topological surface states is untested.
- E-02: the cited states have line nodes, not point nodes [C-002, C-003].
- E-05: the quasiparticle density of states is only in the missing supplement.
- E-06: that parallel sheets favour INT is asserted.
- E-08: the Γ-point mode in Fig. 3(a) is flat, not linear.
- E-09: no bulk gap closing is shown for the claimed transition, and the Fig. 3 caption ("more prominent with increasing µ") disagrees with panel (b).
- B-03 (cosmetic): the Fig. 1 caption puts a valence-band nodal line near EF; Fig. 1(g) has it about 0.4–0.9 eV below.
- Reference [12] is printed as Phys. Rev. B 12; Crossref gives volume 112. Reference [50] has unresolved placeholders.

## 6. References

Refs. [48], [49], [42], [41], [26], [44], [28], [36], [60] and [68] support their uses in the sense checked. [15] and [65] support the classification and the INT proposal but not "point nodes"; [16] places both in the weak-spin-orbit setting. [13] reports type-II superconductivity, against its listing as type-I. Ref. [54] could not be read. Refs. [50] (not supplied), [46], [55], [56], [61] and [66] were not read; no negative verdict rests on them.

## 7. Methods

µSR statistics, the constant nuclear width and the decoupling test are sound. Gaps: sample characterization and the Tc difference; field zeroing, impurity and diffusion tests; onset analysis built on guides; no gap-sensitive data shown with fits; a theory chain without consistent spin-orbit assumptions or a topological invariant; no data or supplement in the preprint.

## 8. What would settle the open questions

1. (Critical and I-2) ZF-µSR on a second characterized crystal, zero-field cooled, residual field stated, dense in 0.4–1.2 K, with diffusion and impurity tests.
2. (Critical) Surface spectroscopy (STM or point contact) and an invariant computed for a fitted Hamiltonian.
3. Electronic C(T) or penetration depth to below 0.1 K with competing gap fits shown.
4. Pairing analysis including spin-orbit coupling.
5. RRR, composition and powder XRD of the measured crystals; data and supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Nodal line near EF | established |
| B-04: Z2 invariant (1;110) | established |
| C-04: Fields emerge just below Tc | established in part |
| C-05: TRS is broken | established in part |
| C-10: First type-I TRSB superconductor | established in part |
| D-01: TF-µSR shows type-I | established |
| D-09: TF-µSR confirms full gap | established in part |
| D-10: Specific heat supports full gap | not established |
| E-04: INT most probable | established in part |
| E-07: Model has Majorana surface modes | established in part |
| E-10: YbSb2 is a topological superconductor | not established |
| E-11: Type-I, triplet and topology coexist | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior TRSB superconductors are type-II | 2 | Supported | none | Medium |
| A-02 | Cited type-I studies preserve TRS | 1 | Partially Supported | Minor | High |
| A-03 | XRD shows Cmcm crystals | 1 | Partially Supported | Minor | Medium |
| A-04 | Bulk transition at 0.95 K | 1 | Supported | none | High |
| A-05 | Only one transition seen | 1 | Supported | none | Medium |
| A-06 | Single-phase type-I bulk superconductor | 2 | Partially Supported | Minor | Medium |
| B-01 | SOC opens continuous direct gap | 1 | Supported | none | Medium |
| B-02 | Nodal line near EF | 2 | Supported | none | Medium |
| B-03 | Valence nodal line near EF (caption) | 1 | Partially Supported | Cosmetic | Medium |
| B-04 | Z2 invariant (1;110) | 2 | Supported | none | Medium |
| B-05 | Surface states in gap | 1 | Supported | none | Medium |
| B-06 | Yb 4f below EF | 1 | Supported | none | Medium |
| C-01 | Faster ZF relaxation at 0.1 K | 2 | Supported | none | High |
| C-02 | LF decouples relaxation | 1 | Supported | none | High |
| C-03 | Λ rises, Δ constant | 2 | Supported | none | High |
| C-04 | Fields emerge just below Tc | 3 | Partially Supported | Major | High |
| C-05 | TRS is broken | 3 | Partially Supported | Major | Medium |
| C-06 | Internal field 0.44 G | 2 | Contradicted | Minor | High |
| C-07 | Field size typical | 1 | Supported | none | Medium |
| C-08 | PCA confirms onset below Tc | 2 | Unsupported | Minor | High |
| C-09 | Clear, reproducible signal | 2 | Unsupported | Minor | High |
| C-10 | First type-I TRSB superconductor | 3 | Partially Supported | Major | Medium |
| D-01 | TF-µSR shows type-I | 2 | Supported | none | High |
| D-02 | 20 G field distribution | 1 | Partially Supported | Minor | Medium |
| D-03 | Intermediate state at 40 G | 1 | Supported | none | Medium |
| D-04 | Critical field 51 G | 1 | Supported | none | Medium |
| D-05 | Asymmetry loss explained | 1 | Supported | none | Medium |
| D-06 | 100 G destroys superconductivity | 1 | Supported | none | High |
| D-07 | No type-II or type-1.5 crossover | 2 | Partially Supported | Minor | High |
| D-08 | TDO upper field from surface states | 2 | Unsupported | Minor | Medium |
| D-09 | TF-µSR confirms full gap | 2 | Partially Supported | Major | High |
| D-10 | Specific heat supports full gap | 2 | Cannot Evaluate | Major | Medium |
| E-01 | No TRSB in strong SOC | 1 | Supported | none | High |
| E-02 | Weak-SOC states have point nodes | 2 | Contradicted | Minor | High |
| E-03 | Nonsymmorphicity cannot give TRSB | 1 | Supported | none | Medium |
| E-04 | INT most probable | 3 | Partially Supported | Major | High |
| E-05 | INT model is fully gapped | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Parallel sheets favour INT | 2 | Unsupported | Minor | Medium |
| E-07 | Model has Majorana surface modes | 2 | Partially Supported | Major | Medium |
| E-08 | Linear Majorana mode at Γ | 2 | Contradicted | Minor | High |
| E-09 | µ drives topological transition | 2 | Unsupported | Minor | High |
| E-10 | YbSb2 is a topological superconductor | 3 | Unsupported | Critical | High |
| E-11 | Type-I, triplet and topology coexist | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Type-I superconductivity in YbSb2 single crystals, Phys. Rev. B 85, 214526 (2012) | full_text | confirmed |
| C-002 | Hillier et al., Nonunitary triplet pairing in the centrosymmetric superconductor LaNiGa2, Phys. Rev. Lett. 109, 097001 (2012) | full_text | confirmed |
| C-003 | Ghosh et al., Quantitative theory of triplet pairing in the unconventional superconductor LaNiGa2, Phys. Rev. B 101, 100506 (2020) | full_text | confirmed |
| C-004 | Weng et al., Two-gap superconductivity in LaNiGa2 with nonunitary triplet pairing and even parity gap symmetry, Phys. Rev. Lett. 117, 027001 (2016) | full_text | confirmed |
| C-005 | Chiu et al., Classification of topological quantum matter with symmetries, Rev. Mod. Phys. 88, 035005 (2016) | full_text | confirmed |
| C-006 | Gao et al., Quantum oscillations and anisotropic magnetoresistance in the quasi-two-dimensional Dirac nodal line superconductor YbSb2, arXiv:2510.05401 (2025) | full_text | confirmed |
| C-007 | Jonas et al., Quantum muon diffusion and the preservation of time-reversal symmetry in the superconducting state of type-I rhenium, Phys. Rev. B 105, L020503 (2022) | full_text | confirmed |
| C-008 | Anand et al., Specific heat and muSR study on the noncentrosymmetric superconductor LaRhSi3, Phys. Rev. B 83, 064522 (2011) | full_text | confirmed |
| C-009 | Meena et al., Superconductivity in hourglass Dirac chain metals (Ti, Hf)IrGe, Adv. Sci. 12, e12434 (2025) | full_text | confirmed |
| C-010 | Oudah et al., Superconductivity and quantum oscillations in single crystals of the compensated semimetal CaSb2, Phys. Rev. B 105, 184504 (2022) | full_text | confirmed |
| C-011 | Shang et al., Time-reversal symmetry breaking in Re-based superconductors, Phys. Rev. Lett. 121, 257002 (2018) | full_text | confirmed |
| C-012 | Ghosh et al., Recent progress on superconductors with time-reversal symmetry breaking, J. Phys.: Condens. Matter 33, 033001 (2020) | full_text | confirmed |
| C-013 | Tula et al., Joint machine learning analysis of muon spectroscopy data from different materials, J. Phys.: Conf. Ser. 2164, 012018 (2022) | full_text | confirmed |
| C-015 | Oudah et al., Time-reversal symmetry breaking superconductivity in CaSb2, Phys. Rev. B 110, 134524 (2024) | full_text | confirmed |
| C-014 | Sato et al., Phys. Rev. B 59, 4714 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- Only preprint v1 was reviewed. The published article (doi:10.1103/drzq-lfn5) and its supplement were refused to automated fetch (HTTP 403).
- The supplement referred to as [50] was not available; D-10 and E-05 are Cannot Evaluate, and fit, PCA and DFT details are unchecked.
- All sources were read as arXiv versions, not the published versions.
- C-014 was not read. The DFT calculations and model were not reproduced.
- Values read from figures carry the reading uncertainties given. The Fig. 2 temperature ticks labelled 0.8 sit at 0.75 K (labels rounded); temperatures here follow the tick positions.
