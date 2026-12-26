# Review of "Coexisting Charge Density Wave and Superconducting Order in Quantizing Magnetic Fields"

| | |
|---|---|
| Paper | arXiv:2607.05039v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in rhombohedral hexalayer graphene (R6G): re-entrant integer quantum Hall states whose Hall number is well below the Landau filling, a superconducting pocket that appears in a perpendicular field, and a link between the two through charge-density-wave (CDW) order. The re-entrant plateaus and the vanishing of both resistances in the second pocket are clearly shown. The CDW reading of the plateaus is natural but not shown to be the only one. A field-induced superconducting pocket that persists to about 3 T is shown. That it coexists with CDW order is established only in narrower form: no probe sees charge order inside the superconducting state, and two pieces of support (hysteresis, negative differential resistance) do not carry the weight put on them. The most important point outside the data is that an earlier preprint with overlapping authors, arXiv:2507.22026, already reports field-stabilized superconductivity next to re-entrant states in R6G, shares plots with this paper, and is not cited.

**In plain language.** The authors cooled a six-layer graphene device and measured how it conducts electricity in a magnetic field. In some conditions it shows an unusual version of the quantum Hall effect, and nearby it loses all resistance, which is superconductivity. They argue that electrons forming a crystal-like pattern explains the first and helps the second. The first is plausible; the second is not yet demonstrated.

## 2. What the paper establishes

- Re-entrant integer Hall plateaus with vanishing σxx in regime II (B-01), with Hall numbers three or more below the filling factor (B-03), and sharp temperature onsets unlike the ordinary quantum Hall states nearby (B-06).
- A pocket where R∥ and R⊥ both vanish within a stated ±3 Ω floor, with a critical current near 40 nA and steep V(I) (E-01, E-02, E-04). Superconductivity is the reasonable reading. Tc falls with field (E-09).
- At a fixed point, this pocket is resistive at zero and very low field and superconducting from about 0.45 to 2.5 T, with a partial downturn at 3 T; it sits beside the re-entrant states (E-07). Field stabilization at fixed points, persisting deep into field, is shown as claimed (E-05, E-06).
- Current-driven, threshold-like transport with negative differential resistance at selected points (D-01), and warming/cooling onsets that match between neighbouring traces (F-02).
- Under the stated assumption about localized carriers, nCDW and its trends follow arithmetically (C-01, C-02, C-04).
- The level inversion in the model spectrum (A-02) and the theoretical allowance for superconductivity in quantizing fields (G-02).

Sound practice worth noting: controls outside the regimes are shown for linearity and hysteresis (Figs. S7, S10), the noise floor is stated (Fig. M8), and maps over n, D and B are extensive.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The observation was reported earlier and the report is not cited (G-01)

The paper says it provides "the first experimental observation of superconductivity in the quantum Hall regime". arXiv:2507.22026v3 (C-001; 2025, overlapping authors) reports a field-stabilized superconductor coexisting with re-entrant quantum Hall states in moiré-less R6G, and attributes a role to CDW order. Its Fig. 1f,g and Fig. 2a–d show the same maps and traces as Fig. 1e,f and Fig. 2a–d here (compared by eye on page images). The reference list does not contain it. No earlier independent experimental report was found in the searches made; a pentalayer report appeared in July 2026 (C-006). Resolution: cite it, say what is new, and say which data are shared. Readers should not count the two preprints as independent confirmation.

#### I-2: "Only" CDW order mixing many Landau levels, and a "unique" topological CDW (B-04, B-10)

At 6 T the plateau has C = 4 at ν ≈ 7.2, a deficit of about three levels, and localizing that density in an electron solid is a natural explanation. Exclusivity is not shown. A moiré potential from hBN alignment would also give gaps with C ≠ ν, and the paper says nothing about alignment (the earlier preprint states there is no evidence of it, C-001). No ground-state calculation at the measured D, n and B is given, Fig. M2 is a schematic, and no probe of spatial order is used. Resolution: state and document alignment; compute the crystal state and its Chern number; add a probe of charge order.

#### I-3: The non-linear transport does not support all that is drawn from it (D-02, F-03)

- "CDW order throughout region II" rests on a few (n, D) points (Figs. 2f, M6b, S4c). Negative differential resistance in a Wigner solid has been traced to an instability of sample plus circuit (C-002); no circuit details are given.
- The text reports negative dips above the critical current of both the superconducting and re-entrant states. At the pocket centres (Fig. 4b,c) dV∥/dI stays positive above the critical current. In the edge cuts of Fig. S5 it goes negative for one current direction only; current heating, offered for the asymmetry, is even in current.

Resolution: show signed dV/dI at the pocket centres with current reversal; map thresholds across regime II.

#### I-4: Hysteresis read as first-order melting and as evidence that CDW order binds Cooper pairs (D-03, F-04)

Warming curves sit about 0.1–0.4 K above cooling curves. A sample lagging its thermometer gives the same sign, and no ramp rates are given. The control traces (Fig. S10) would reveal a 0.4 K offset at 2–4 K but not one near 0.1 K, seem slightly offset in the lag sense themselves, and do not probe below 1 K, where the loops are. Hysteresis in first-order transitions is normally checked against sweep rate (C-014). Even an intrinsic loop would show a property of the transition, not that the order stabilizes pairing. Resolution: ramp-rate series or point-by-point stabilization. A rate-independent loop would restore the first half of the claim.

#### I-5: Coexistence with CDW order is inferred from neighbourhood (F-01, G-04)

The superconductor sits beside states with solid-like transport, and its resistance rise above Tc resembles theirs. No measurement detects charge order inside the superconducting state, and the other two supports are weakened by I-3 and I-4. Competition (order giving way to pairing) and phase separation are not excluded. The conclusion that charge order and superconductivity are directly connected within one manifold of mixed levels is an interpretation. Resolution: a probe of charge order at the same (n, D, B, T).

#### I-6: The n/nCDW = 2 boundary uses a quantity not measured on one side (C-05)

nCDW is obtained from quantized plateaus, all at n/nCDW ≥ 2. In the superconducting pocket it comes from extrapolated guide lines. The assignment of the n = 0.55 × 10¹² cm⁻² traces (Figs. 2f,h) to 1 < n/nCDW < 2 has the same basis, although the guide lines reach nCDW = n near n = 0.57. Resolution: an independent measure of the crystal period in the superconducting pocket.

## 4. Minor and cosmetic points

- B-02 (Contradicted, Minor): the 6 T re-entrant state is at ν ≈ 7.0–7.2, not about 8; the Methods level count (four of eight) should follow.
- A-01: LL fans are computed at internal fields of 21 and 76.4 mV/nm with no stated link to the measured D ≈ 1000 mV/nm (Δ1 = 7 and 25.6 meV against 324 meV unscreened). A-03: no flatness line is shown.
- B-05: the 4 T state of Figs. S11c and M7b has R⊥ ≈ 4.8 kΩ, not an integer fraction of h/e².
- B-07/B-08: the slope mismatch is shown; the half-integer sequence is drawn by eye. B-09: onset fields do not compare energy scales.
- C-03: the meeting point of guide lines at nCDW = n holds by definition at B = 0 and does not show a Wigner crystal. C-06, C-07: sub-bands and period tuning are not measured.
- D-04: varying thresholds do not exclude heating (a rough estimate of this review suggests it is nonetheless unlikely). D-05, D-06, D-07: the alternative is not excluded; isotropy is shown at B = 0 only; one point per regime.
- F-07: the zero-bias dV⊥/dI of Fig. 4c is about 1.5 kΩ (about h/17e², near ν = 18), while Fig. 3b gives R⊥ ≈ 4.2 kΩ at the same n and B. Fig. 3b lies above h/νe² at other densities too. Its panel says D = 1005 mV/nm and its caption 990. State device, contacts and D for both.
- A note on E-05, not a fault in the claim: the pocket moves with field, and at D = 1015 mV/nm zero resistance reaches low fields (Fig. S2b), near the zero-field superconductor SC iii (Fig. 1d). n–D maps between 0 and 1 T would say whether they connect.
- E-03: β crosses 3 near 0.3 K, not 0.5 K. E-08: nothing robust is shown above 3 T. E-10: field hysteresis could be orbital-magnetic domains, as seen in related samples (C-003, C-004). E-11: "more robust" is not shown.
- F-05: the temperature ordering holds within large bars. F-06: the pairing mechanism is a proposal. G-03: the zero-field insight is not specified.
- A size check the paper does not discuss: superconductivity at 3 T implies a coherence length of at most about 10 nm, shorter than the CDW period of about 16 nm implied by the quoted nCDW (one electron per cell assumed).
- No fabrication or measurement section, no device-to-figure assignment (two devices are shown), no uncertainties on derived quantities, no data statement.
- Reference list: [33] lacks the journal; [56] has a garbled name; [58] is cited under an earlier title.

![Fig. 3b next to the right-hand column of Fig. 4c: the Hall resistance at n = 0.87 differs about threefold](figures/fig3b_vs_fig4c.png)

*What to look at: R⊥ in the red "RIQH" stripe (left, about 4 kΩ) against zero-bias dV⊥/dI (lower right, about 1.5 kΩ). From Figs. 3b and 4c of R. Q. Nguyen et al., arXiv:2607.05039v2; cropped and placed side by side, reproduced for comment.*

## 6. References

Supports the use made of it: [54], [59], [58]. Supports in part: [16] (negative differential resistance arises there through the circuit), [25] (nearest-integer re-entrance, but Wigner-crystal rather than bubble states), [79] and [84]/[85] (other systems or zero field), [67]/[68] (flattening with D, not the value of 1000 mV/nm in the passages searched). Could not be read: [86] (C-011). Not cited but relevant: arXiv:2507.22026 (C-001) and arXiv:2607.15014 (C-006). Most other references are background and were not opened.

## 7. Methods

- Devices and measurement: essentially undocumented.
- Quantum Hall analysis: plateaus sound; derived quantities without uncertainties.
- Non-linear transport: no circuit description or current-reversal test.
- Hysteresis: no rate dependence.
- Superconductivity diagnosis: several consistent signatures; configuration and device not stated.
- Band calculations: internal field not tied to the measured D.
- Data and code: no statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight for the Major ones:

1. A probe of charge order (pinning resonance, local compressibility or STM) inside the superconducting pocket (I-5, I-6).
2. Ramp-rate dependence of the warming/cooling loops (I-4).
3. Signed dV/dI with current reversal at the pocket centres (I-3).
4. hBN alignment data and a calculation of the crystal state at experimental parameters (I-2).
5. Citation of arXiv:2507.22026 with a statement of what is new (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: re-entrant Hall plateaus | established |
| B-03: Hall number far below filling | established |
| B-04: only CDW order mixing many LLs explains it | established in part |
| D-02: CDW order throughout regime II | established in part |
| E-02: superconducting phase | established |
| E-05: field-stabilized, deep in the quantum Hall regime | established |
| F-01: superconductivity on a CDW background | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Closely spaced LLs and dominant Coulomb energy | 2 | Partially Supported | Minor | Medium |
| A-02 | Inverted LL order | 1 | Supported | none | Medium |
| A-03 | Regimes lie on the flat-band line | 2 | Unsupported | Minor | High |
| B-01 | Re-entrant Hall plateaus in regime II | 2 | Supported | none | High |
| B-02 | Filling factor of the 6 T re-entrant state | 1 | Contradicted | Minor | High |
| B-03 | Hall number well below filling | 2 | Supported | none | High |
| B-04 | Only CDW order mixing many LLs explains the plateaus | 3 | Partially Supported | Major | Medium |
| B-05 | Hall response stays at integer values | 2 | Partially Supported | Minor | Medium |
| B-06 | Sharp temperature onset of the re-entrant states | 2 | Supported | none | Medium |
| B-07 | Trajectory slopes differ from the plateau values | 2 | Supported | none | Medium |
| B-08 | Half-integer slope sequence | 2 | Partially Supported | Minor | Medium |
| B-09 | CDW energy scale exceeds the cyclotron gap | 2 | Unsupported | Minor | Medium |
| B-10 | A unique topological CDW | 3 | Partially Supported | Major | Medium |
| C-01 | nCDW from the plateau value | 2 | Supported | none | Medium |
| C-02 | nCDW rises with D and falls with n | 2 | Supported | none | Medium |
| C-03 | Extrapolation to a Wigner crystal | 3 | Unsupported | Minor | High |
| C-04 | Re-entrant states only for 2 < n/nCDW < 3 | 2 | Supported | none | Medium |
| C-05 | n/nCDW = 2 separates superconductor and re-entrant states | 3 | Unsupported | Major | Medium |
| C-06 | Two reconstructed sub-bands | 3 | Unsupported | Minor | Medium |
| C-07 | Tunable CDW period | 2 | Partially Supported | Minor | Medium |
| D-01 | Negative differential resistance | 1 | Supported | none | High |
| D-02 | Compelling evidence for CDW throughout regime II | 2 | Partially Supported | Major | Medium |
| D-03 | Hysteresis as first-order melting | 2 | Unsupported | Major | Medium |
| D-04 | Joule heating ruled out | 2 | Unsupported | Minor | Medium |
| D-05 | Zener-type breakdown ruled out by temperature | 2 | Partially Supported | Minor | Medium |
| D-06 | Isotropic order, unlike stripes | 2 | Partially Supported | Minor | Medium |
| D-07 | Non-linearity universal across regimes I–III | 2 | Partially Supported | Minor | Medium |
| E-01 | Vanishing R∥ and R⊥ | 2 | Supported | none | High |
| E-02 | Attribution to superconductivity | 3 | Supported | none | Medium |
| E-03 | BKT description | 2 | Partially Supported | Minor | Medium |
| E-04 | Critical current | 1 | Supported | none | High |
| E-05 | Field-stabilized superconductor deep in the quantum Hall regime | 3 | Supported | none | Medium |
| E-06 | Absent in regime II at zero field, stabilized by field | 3 | Supported | none | Medium |
| E-07 | Superconducting and re-entrant states side by side | 2 | Supported | none | Medium |
| E-08 | Unconventional order parameter from persistence beyond 3 T | 3 | Unsupported | Minor | Medium |
| E-09 | Tc falls with field | 2 | Supported | none | Medium |
| E-10 | Field-driven transition as quantum melting | 3 | Unsupported | Minor | Medium |
| E-11 | A more robust superconductor in regime I | 2 | Partially Supported | Minor | Medium |
| F-01 | Superconductivity develops on a CDW background | 3 | Partially Supported | Major | Medium |
| F-02 | Resistance peak matches the neighbouring onset | 2 | Supported | none | Medium |
| F-03 | Negative dips above both critical currents | 2 | Partially Supported | Major | High |
| F-04 | Hysteresis shows CDW stabilizes Cooper pairs | 3 | Unsupported | Major | Medium |
| F-05 | Superconducting onset bounded by CDW melting | 2 | Partially Supported | Minor | Medium |
| F-06 | Retarded interaction from CDW collective modes | 3 | Unsupported | Minor | High |
| F-07 | Current-driven transition of the re-entrant state | 2 | Partially Supported | Minor | Medium |
| G-01 | First observation of superconductivity in the quantum Hall regime | 3 | Partially Supported | Major | Medium |
| G-02 | Theory allows superconductivity in quantizing fields | 1 | Supported | none | High |
| G-03 | New insight into zero-field superconductivity | 2 | Unsupported | Minor | Medium |
| G-04 | New regime linking charge order and superconductivity | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Q. Nguyen et al., A Hierarchy of Superconductivity and Topological Charge Density Wave States in Rhombohedral Graphene, arXiv:2507.22026 (2025) | full_text | confirmed |
| C-002 | G. A. Csáthy, D. C. Tsui, L. N. Pfeiffer, K. W. West, Astability and negative differential resistance of the Wigner solid, Phys. Rev. Lett. 98, 066805 (2007) | full_text | confirmed |
| C-003 | P. Qin et al., Stripe Order in the Metallic and Superconducting Phases of Rhombohedral Hexalayer Graphene, arXiv:2504.05129 (2025) | full_text | confirmed |
| C-004 | T. Han et al., Signatures of chiral superconductivity in rhombohedral graphene, Nature 643, 654 (2025) | full_text | confirmed |
| C-005 | G. Chaudhary, A. H. MacDonald, M. R. Norman, Quantum Hall superconductivity from moiré Landau levels, Phys. Rev. Research 3, 033260 (2021) | full_text | confirmed |
| C-006 | Z. Zhou et al., Competing Orders Driven by Wigner Crystal Phase in Rhombohedral Graphene, arXiv:2607.15014 (2026) | full_text | confirmed |
| C-007 | Y. Liu et al., Observation of reentrant integer quantum Hall states in the lowest Landau level, Phys. Rev. Lett. 109, 036801 (2012) | full_text | confirmed |
| C-008 | Y. Huang et al., Apparent inconsistency between Streda formula and Hall conductivity in reentrant integer quantum anomalous Hall effect in twisted MoTe2, Phys. Rev. B 112, 195136 (2025) | full_text | confirmed |
| C-009 | J. Dong, T. Soejima, D. E. Parker, A. Vishwanath, Crystals caught doping: metallic Wigner crystals in rhombohedral graphene, arXiv:2604.00114 (2026) | full_text | confirmed |
| C-010 | J. Feng, Z. Han, M. P. Zaletel, Z. Dong, Self-doped crystal from preempted band-inversion transitions, arXiv:2604.09820 (2026) | full_text | confirmed |
| C-011 | L. Merchant, J. Ostrick, R. P. Barber, R. C. Dynes, Crossover from phase fluctuation to amplitude-dominated superconductivity: a model system, Phys. Rev. B 63, 134508 (2001) | metadata | unverified |
| C-012 | M.-R. Li, Y. H. Kwan, H. Yao, B. A. Bernevig, Berry trashcan with short range attraction, arXiv:2509.16312 (2025) | full_text | confirmed |
| C-013 | B. A. Bernevig, Y. H. Kwan, "Berry Trashcan" model of interacting electrons in rhombohedral graphene, arXiv:2503.09692 (2025) | full_text | confirmed |
| C-014 | A. Kumar, A. Biswas, Y. Mudryk, Stability of the first-order character of phase transition in HoCo2, arXiv:2411.05509 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Values read from figures carry the stated reading uncertainty; raw data are not available.
- [86] could not be read; nothing of weight rests on it.
- Sources read as arXiv preprints: [16], [25], [59], [54], [79].
- Most background references were not opened, and most records without a printed identifier were not looked up.
- The comparison of shared panels with arXiv:2507.22026 was made by eye on page images.
- The literature search for earlier reports was limited.
- The LL spectra were not recomputed.
