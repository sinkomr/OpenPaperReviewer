# Review of "Chiral superconductors and competing states across a Lifshitz transition in rhombohedral pentalayer graphene"

| | |
|---|---|
| Paper | arXiv:2608.29873v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps one rhombohedral pentalayer graphene device and reports two superconducting domes with time-reversal-breaking signatures near a circle-to-annulus Fermi-surface transition. The measurements largely hold: the Lifshitz transition, its shift with field, the mass enhancement, the hysteretic superconductivity, the similar Tc and the much smaller critical field of the annular-side dome, and a set of unusual reentrant quantum Hall states. The explanations go further than the data. The main reason is that the field contrast is attributed to Fermi-surface topology from one point per dome, with ordinary vortex depairing not excluded, and with a calculation whose critical fields exceed the measured ones and whose model points are not the measured ones.

**In plain language.** The experiment finds two superconducting patches in a five-layer graphene device that survive magnetic fields very differently. That difference is well measured. The paper's explanation, that the shape of the electrons' momentum-space surface controls it, is plausible but not yet shown. Some other stated conclusions are also stronger than the evidence.

## 2. What the paper establishes

- A gate-tuned change from a disc to an annular single-flavour Fermi surface, from oscillation counting at several displacement fields (A-01, A-03); the stated band model reproduces the underlying flattening and inversion (A-02).
- The Fermi-level mass enhancement, read with the paper's band model, supports a band bottom flat to within a few meV at the transition (B-02); the flatness itself is not measured.
- The boundary moves to lower D with field, consistent with the calculated orbital moment (A-04, A-05).
- The 4 T cyclotron mass rises two- to three-fold toward the boundary from both sides (B-01), with a sharp step at the CQM′ boundary (B-04).
- Both domes show orbital time-reversal-breaking hysteresis (C-01), lie on opposite sides of the boundary as followed by continuity in field (C-02), have similar Tc (C-03) above earlier reports (C-05), and differ by about 2.5–3 in critical field under the uniform criteria tried (C-04). Anomalous Hall response and CQM′ truncation are shown (C-06, C-07, C-09).
- Reentrant states with quantized Hall resistance far from the filling factor, following the boundary, with behaviour consistent with pinned crystals (E-01, E-03, E-04, E-05).
- The calculation does give three finite-momentum maxima for its annular point, by a small margin (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The critical-field contrast is not isolated to topology (D-01, D-02)

Each side is represented by one (n, D) point in one device, and density, D and distance from CQM′ change along with topology (Fig. 3e,f). The paper's calculated orbital-Zeeman critical fields, 8.0 and 1.2 T, both exceed the measured 1.27 and 0.48 T; at the measured fields the computed Tc is still near or above its zero-field value for the circular point and about 0.8 of about 1.0 K for the annular point (ED Fig. 9c,f). The paper notes that vortex effects are omitted. Estimate: Bc2 = Φ0/(2πξ²) gives ξ ≈ 16 and 26 nm, and since ξ ∝ vF/Δ, a factor of about 1.6 in Fermi velocity between the points would produce the contrast at equal Tc. What stands: the two domes differ strongly in field tolerance, and Zeeman effects in the model are stronger on the annulus. Resolving it needs Bc(T) and coherence lengths, Bc/Tc mapped over both domes, and a second device.

#### I-2: The calculation is not at the measured points (D-03)

The model points are n = 0.35 and 1.20e12 cm⁻² against domes at 0.65 and 0.87e12, with one dielectric constant and gate distance and no convergence test. The finite-momentum preference is about 4 % in Tc, and the annular Tc is "~0.9 K" in the text but 1.03 K in ED Fig. 9c. What stands: winding −1 and Tc of order 1 K at both chosen points, with a lower Zeeman field scale for the annular one.

#### I-3: Proximity is presented as causation (E-06)

The superconducting, crystal-like and reentrant states cluster near the boundary, where the mass is large, and the reentrant states move with it under field (E-03). This does not separate a "singular electronic structure" from other drivers; the mass also peaks at the CQM′ boundary (ED Fig. 3j,k). The main text says proximity "suggests" the link (p.3); the abstract says it "produces" the regime. What stands: these states cluster near a boundary with enhanced Fermi-level mass.

## 4. Minor and cosmetic points

- D-05: the topological distinction is an outlook, stated conditionally (p.7-8), and no Chern number is computed. C = 0 for an annulus assumes the same winding on both contours [C-003]; the computed gap phase has vortices near and around the inner contour (ED Fig. 9b), so this needs checking.
- B-02 (supported): the masses are Fermi-level quantities at 4 T; "dispersionless" rests on them together with the model, and should be said so.
- B-03: "tends toward divergence" is not shown; ED Fig. 3d,f,h label as CQM densities that panels j,k place in CQM′.
- C-08: "chiral" pairing is not measured; time-reversal breaking is.
- E-02: the region between the domes is nonlinear, but no sharp threshold is visible (ED Fig. 10i,j).
- Tc and Bc criteria are not stated; data are on request only and no code is given.
- One device; capacitance calibration and electron temperature are not given.
- The caption of Fig. 2k mentions an orbital-Zeeman shift at B = 0; the circular Tc(B) rises before falling (ED Fig. 9f) without comment; ED Fig. 4 caption says "a-d" for six panels; typos "respectiviely", "Extendended", "ressitance".
- Earlier work that a reader would expect to be mentioned at these points: a tentative quarter-metal/annular assignment of two domes [C-001]; reentrant states deviating from Středa in pentalayer graphene [C-004].
- In tetralayer graphene the normal state next to the superconductor did not match a disc, and an annulus was disfavoured though not excluded [C-007]; this bears on how far the assignment carries over.

## 5. Concerns raised at intake

None; standard review.

## 6. References

The sources behind the pairing and topology statements were read as preprints. [31], [48], [54] and [13] support their use; [44] supports the annular-trivial statement for its own minimal model only. [12], [33] and [34] agree with the statements made. [36] reports a field-induced QM′ phase in hexalayer graphene that hosts superconductivity, a partial parallel. Background references without identifiers were not checked.

## 7. Methods

Transport, symmetrization, oscillation counting, critical-current and hysteresis measurements are sound. The gaps are single-device and single-point comparisons, unstated Tc and Bc criteria, mass measured at one field, a calculation at points away from the data with no sensitivity study, and no deposited data or code.

## 8. What would settle the open questions

There are no Critical findings. In order of weight:

1. Bc(T) near Tc and Bc/Tc across both domes, with stated criteria, in a second device (I-1).
2. The gap equation run at the measured (n, D), with εr, gate-distance and mesh sweeps, and including vortex depairing or an estimate of it (I-1, I-2).
3. Compressibility or other thermodynamic density of states across the boundary (I-3).
4. BdG Chern numbers and minimum gaps for both solved states; later, thermal or edge probes (D-05).
5. m*(B) at fixed points and consistent CQM/CQM′ labels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: circle-to-annulus Lifshitz transition | established |
| A-04: boundary shifts with field | established |
| B-01: mass enhanced from both sides | established |
| B-02: implies dispersionless band bottom | established |
| C-01: time-reversal-breaking signatures | established |
| C-02: domes on opposite sides | established |
| C-03: comparable Tc | established |
| C-04: smaller critical field on annular side | established |
| D-01: topology is a key control parameter | established in part |
| D-03: pairing calculation results | established in part |
| E-06: singular structure drives competing states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | circular-to-annular Lifshitz transition | 2 | Supported | none | High |
| A-02 | calculated flattening and inversion | 1 | Supported | none | High |
| A-03 | one frequency set in CQM, two in AQM | 2 | Supported | none | High |
| A-04 | boundary moves with field | 2 | Supported | none | Medium |
| A-05 | calculated AQM moves to lower D | 1 | Supported | none | Medium |
| B-01 | mass enhancement from both sides | 2 | Supported | none | Medium |
| B-02 | mass enhancement taken to imply a dispersionless band bottom | 2 | Supported | none | Medium |
| B-03 | "tends toward divergence" at the Lifshitz boundary | 2 | Partially Supported | Minor | High |
| B-04 | abrupt change at the CQM′–CQM boundary | 2 | Supported | none | Medium |
| C-01 | orbital time-reversal breaking in both domes | 3 | Supported | none | High |
| C-02 | domes on opposite sides of the boundary | 3 | Supported | none | Medium |
| C-03 | comparable transition temperatures | 2 | Supported | none | High |
| C-04 | much smaller critical field on the annular side | 2 | Supported | none | High |
| C-05 | Tc above earlier reports | 2 | Supported | none | Medium |
| C-06 | anomalous Hall response on both sides | 2 | Supported | none | High |
| C-07 | CQM′ truncates CSC1 | 2 | Supported | none | Medium |
| C-08 | both topologies support chiral superconductivity | 3 | Partially Supported | Minor | Medium |
| C-09 | imaging and thermodynamic support | 1 | Supported | none | Medium |
| D-01 | topology as key control parameter | 3 | Partially Supported | Major | Medium |
| D-02 | orbital-moment mechanism for the contrast | 3 | Unsupported | Major | Medium |
| D-03 | what the pairing calculation finds | 2 | Partially Supported | Major | Medium |
| D-04 | three finite-momentum maxima | 2 | Supported | none | Medium |
| D-05 | topologically distinct superconductors | 3 | Partially Supported | Minor | Medium |
| E-01 | Wigner crystal on the low-density side | 1 | Supported | none | High |
| E-02 | depinning-like response between the domes | 2 | Partially Supported | Minor | Medium |
| E-03 | reentrant states follow the boundary | 2 | Supported | none | High |
| E-04 | Chern number below the filling factor | 2 | Supported | none | High |
| E-05 | consistent with pinned crystalline order | 2 | Supported | none | Medium |
| E-06 | singular structure produces the competing instability | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Han et al. [31], arXiv:2408.15233v2 | full_text | confirmed |
| C-002 | Geier et al. [44], arXiv:2409.13829v2 | full_text | confirmed |
| C-003 | May-Mann et al. [54], arXiv:2503.05697v1 | full_text | confirmed |
| C-004 | Zhou et al. [13], arXiv:2607.15014v1 | full_text | confirmed |
| C-005 | Han et al. [12], arXiv:2604.00113v1 | full_text | corrected |
| C-006 | Yang & Zhang [48], arXiv:2411.02503v2 | full_text | confirmed |
| C-007 | Kalantre et al. [35], arXiv:2606.05356v1 | full_text | confirmed |
| C-008 | Dutta et al. [33], arXiv:2605.13303v1 | full_text | confirmed |
| C-009 | Deng et al. [53], arXiv:1110.4121v1 | abstract | confirmed |
| C-010 | Sheekey et al. [34], arXiv:2605.30316v2 | abstract | confirmed |
| C-011 | Li et al. [37], arXiv:2509.16312v1 | abstract | confirmed |
| C-012 | Hua et al. [36], arXiv:2607.06520v1 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited journal papers were not opened; preprints were read.
- Several sources were read in the passages that bear on the claims, not end to end; abstracts only for [34], [37] and [53]; [12] in its abstract, introduction and Wigner-crystal passages.
- Reference [36] was read in its opening and fermiology passages.
- Background references without identifiers were not checked.
- No raw data or code were available. Values read from plots carry the stated reading uncertainties.
- The reviewer's band calculation is single-particle, B = 0, on a finite mesh, and omits interaction renormalization.
- The winding of the gap on the inner contour could not be read reliably from ED Fig. 9b.
