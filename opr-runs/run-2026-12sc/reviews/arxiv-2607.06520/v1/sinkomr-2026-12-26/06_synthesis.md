# Review of "Multi-Knob Switchable Chiral Superconductivity Quartet in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2607.06520, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Missing material.** The arXiv v1 PDF ends at the references. It has no Methods section and none of the Extended Data figures the text relies on (1, 2, 3, 6, 7, 8), and no ancillary files. Several verdicts would change once these are available.

## 1. Summary

The paper reports transport on rhombohedral hexalayer graphene: two superconducting states at low field and a third, SCH, that exists only in a perpendicular field above about 0.7 T. It says SCH descends from a quarter metal of the opposite valley, that the set forms a chiral-superconductor "quartet" covering all four spin-valley flavours, and that spin-orbit coupling competing with Zeeman energies explains the switch. The field-induced superconducting region and its control by field, density and displacement field are well shown. The flavour, chirality and mechanism statements are established only in part: the quantum oscillations shown were taken away from SCH's density and D, the valley evidence is one small Hall residual that does not keep one sign across the whole QM′ region, spin is not measured, and the preferred regime of the level model (net orbital g below 1) sits against the paper's own quoted orbital moments of a few µB. No finding is rated Critical, because a narrower form of each headline claim survives.

**In plain language.** The experiment finds that a magnetic field, which usually destroys superconductivity, switches on a new patch of it in six-layer graphene, and that voltages can move the material in and out of it. That part is convincing. What kind of superconductor it is, and why it appears, are much less certain than the title suggests.

## 2. What the paper establishes

- Two zero-resistance regions, SC1 and SC2, at low field, with Tc of order 100 mK and hysteretic switching in perpendicular field (A-02, A-03, A-05, A-06).
- A separate superconducting region, SCH, present only at finite perpendicular field, mirrored at negative field, with zero resistance within about ±10 Ω at 1.1 T and a current- and temperature-suppressed dV/dI dip at 0.8 T (B-01, B-06, B-07).
- A sharp, movable resistive boundary between SC1 and SCH, and switching across it by H, n or D, including 2 mV/nm steps in D/ε0 (B-05, B-08, E-03).
- A second metallic region, QM′, bordering SCH, behind a field-dependent boundary (C-02), and a smooth, electron-like ordinary Hall response across it (C-08).
- Method strengths: dense (n, D, H) mapping; frequencies normalized to density, with a half-metal to quarter-metal change on the same cut as an internal reference.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The parent metal of SCH is not shown at SCH's own density and D (C-03, C-04, C-05, C-11)

Fig. 3b,c establish quarter-metal frequencies along a line at D/ε0 ≈ 0.50–0.66 V/nm (white line, Fig. 3a) and n ≥ 0.63 ×10¹² cm⁻². SCH sits near D/ε0 = 0.77–0.80 V/nm and n ≈ 0.52–0.65 ×10¹² cm⁻². The fans "in the same density range" and the overlap of superconducting contours with QM and QM′ at 1.6 and 2 T are in Extended Data Fig. 3, which is absent. Established: SCH borders a metallic region that connects to a quarter metal. Resolution: fans at D/ε0 = 0.79 V/nm and Extended Data Fig. 3.

#### I-2: Opposite valley polarization rests on a small, undocumented Hall residual (C-07, C-10, E-06)

The evidence is the sign in Fig. 3e. Inverting its colour scale (this review's estimate, about ±30 Ω) gives QM ≈ −80 to −100 Ω and QM′ ≈ +40 Ω at D/ε0 ≈ 0.79, about +10 Ω near 0.78 and about −35 Ω near 0.76. So the reversal is local to the top of the drawn QM′ region. The subtracted ordinary term, B/(ne), is about 800–900 Ω at the QM′ densities and 0.8 T, so a 4–5% error in it matches the QM′ signal. The subtraction is described only as removing a term "supposedly linear" in H, with details in absent Methods; the 4 K check is in absent Extended Data Fig. 6. A sign change could also come from the Berry-curvature distribution changing with filling within one valley. Established: a difference in residual Hall sign next to SC1 and SCH near D ≈ 0.79. Resolution: Rxy(H) loops with hysteresis in both metals, or local magnetometry.

#### I-3: The level model's valley-switching regime conflicts with the quoted orbital moments (D-04, D-06)

Fig. 4b, the valley switch the paper favours, requires 0 < g_orb < g_s, and g_s = 1 in the paper's formula for an ordinary electron spin. Page 11 quotes calculated orbital moments "of the order of a few µB". With g_orb of a few, the model is in the Fig. 4a regime, where spin switches and the valley does not. Numerically: H* = λ_I/(2 g_orb µB). Intrinsic splittings of 42 µeV (monolayer) and about 60 µeV (bilayer; up to 80 µeV in earlier values it quotes) with H* = 0.72–0.80 T require g_orb ≈ 0.45–0.96; g_orb = 3 would require λ_I ≈ 280 µeV. The Hall sign itself does favour a valley change over a spin-only change. The model can still work if the true many-body orbital moment here is small and positive, but the paper does not show that. Resolution: an independent g_orb at SCH's n and D, and tilted-field data.

#### I-4: Chirality, spin flavour and "all four flavours" are inferred, not measured (E-01, E-02, E-05)

Hysteresis is shown for SC1 and SC2. SCH exists only at high field and no time-reversal-breaking signature of the superconductor itself is shown for it. No measurement identifies spin, so the labels K′↓, K↓, K↑, K′↑ come from the model in I-3. The Discussion states that SC1 and SCH have the same spin, opposite valley and opposite chirality, while page 14 says the data do not establish opposite order-parameter chirality, so that sentence is unsupported (E-05). Established: two field- and gate-selectable superconducting regions at one field sign plus their time-reversed partners. Resolution: in-plane or tilted-field dependence, a probe of SCH's own order (diode effect, magnetometry, training), and wording matched to page 14.

## 4. Minor and cosmetic points

- The SQUID value of about 1 µB per carrier offered as compatible with the calculated moments (refs 39, 40) does not show sizeable orbital moments: ref. 40 reports it for a tetralayer and reads it as spin, "consistent with a vanishing orbital part"; ref. 39 reports 9.5 and about 3 µB per electron for pentalayer quarter metals, and no 1 µB superconducting value was found in it. No conclusion rests on the sentence alone (D-03).
- SCH appears near 0.72 T in Fig. 2a, not 0.8 T; the 1.6 T upper value has no criterion (B-02).
- "Much larger" critical field than thinner layers: ref. 4 reports 1.4 T, so 1.6 T is about 14% higher, under a different criterion. SC1 also ends abruptly at about 1.15–1.2 T for all n above 0.65 ×10¹² cm⁻², which the paper does not discuss (B-03).
- No Tc or coherence length supports the strong-coupling suggestion for SCH (B-04).
- Fig. 2e is raw Rxy, so "anomalous Hall signals" in the metals is not shown there (C-01).
- The low-frequency FFT weight in QM′ is strong on the colour scale and its origin untested (C-06).
- Twist angles, stacking, the second device, the 4 K check and the orbital-moment calculation are in absent material (A-01, C-09, C-12, D-02).
- Ref. 19 (pentalayer, D = 0) does not support the density-of-states statement (A-04).
- Refs 6–8 propose chiral states other than plain p ± ip (F-02). Ref. 55 does not treat Majorana braiding (F-06).
- Gate-local selection, stability of gate-defined walls and programmable networks are prospects (E-04, F-04, F-05).

## 6. References

Supports: refs 5, 10, 11, 35, 38, 53, 54. Supports in part: refs 4, 6, 7, 8, 39, 40. Does not support: ref. 19 (for the density-of-states statement), ref. 55 (for Majorana braiding). All deep-dived works were read as arXiv versions; published versions were not opened. Two related works are not cited: arXiv:2509.03295 (a superconductor boosted by a small out-of-plane field in pentalayer graphene) and arXiv:2603.13498 (in-plane-field-induced superconductivity in hexalayer graphene). Neither reports the state claimed here.

## 7. Methods

Transport evidence for superconductivity and density-normalized oscillation analysis are sound. Gaps: no Methods section; no Tc for SCH or criteria and uncertainties for Tc and critical fields; the oscillation cut misses the superconducting footprint; the anomalous Hall separation cannot be checked; model parameters are not fixed; data are on request only.

## 8. What would settle the open questions

Smallest set for the Major findings (1–3):

1. Rxy(H) loops and Landau fans at D/ε0 = 0.79 V/nm in QM and in QM′ with superconductivity suppressed, with the extraction shown.
2. Extended Data and Methods, especially the parent-state overlap, 4 K Hall check, second device and orbital-moment calculation.
3. Tilted or in-plane field dependence of H* and of SC1 and SCH, to separate spin from valley and fix g_orb.
4. A probe of time-reversal breaking in SCH itself.
5. Tc(H) and critical fields of SCH with stated criteria.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: a field-induced superconducting state | established |
| B-08: switched by H, n, D | established |
| C-10: QM′ orbital magnetization opposite to QM | established in part |
| C-11: SCH stems from a field-induced quarter metal | established in part |
| D-04: spin-orbit versus field-coupling mechanism | established in part |
| E-01: superconductivity from all four flavours | established in part |
| E-02: a switchable chiral-superconductor quartet | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No moiré by design | 1 | Cannot Evaluate | Minor | High |
| A-02 | Zero resistance in SC1 and SC2 | 2 | Supported | none | High |
| A-03 | Tc near 100 mK | 1 | Supported | none | Medium |
| A-04 | Enhanced density of states | 1 | Partially Supported | Minor | High |
| A-05 | Hysteresis in SC1 and SC2 | 2 | Supported | none | High |
| A-06 | Resemblance to thinner layers | 1 | Supported | none | High |
| B-01 | A field-induced superconducting state | 3 | Supported | none | High |
| B-02 | Field window of SCH | 2 | Partially Supported | Minor | High |
| B-03 | Critical field compared | 2 | Partially Supported | Minor | High |
| B-04 | Strong-coupling suggestion | 2 | Unsupported | Minor | Medium |
| B-05 | Boundary between SC1 and SCH | 2 | Supported | none | High |
| B-06 | Zero within a few ohms | 1 | Supported | none | High |
| B-07 | Nonlinear response of SCH | 2 | Supported | none | Medium |
| B-08 | Three knobs | 2 | Supported | none | High |
| C-01 | Hall response around the superconductors | 2 | Partially Supported | Minor | High |
| C-02 | A second metal, QM′ | 2 | Supported | none | Medium |
| C-03 | Contours at higher field | 2 | Cannot Evaluate | Major | High |
| C-04 | Oscillations in the superconducting density range | 2 | Cannot Evaluate | Major | High |
| C-05 | Both parents are quarter metals | 2 | Partially Supported | Major | High |
| C-06 | Origin of low-frequency weight | 2 | Unsupported | Minor | Medium |
| C-07 | Sign reversal of the anomalous Hall signal | 2 | Partially Supported | Major | Medium |
| C-08 | Ordinary Hall continuous | 1 | Supported | none | Medium |
| C-09 | Check at 4 K | 2 | Cannot Evaluate | Minor | High |
| C-10 | Opposite orbital magnetization | 2 | Partially Supported | Major | Medium |
| C-11 | SCH's parent metal | 2 | Partially Supported | Major | Medium |
| C-12 | Second device | 2 | Cannot Evaluate | Minor | High |
| D-01 | Small intrinsic spin-orbit splitting | 1 | Supported | none | High |
| D-02 | Calculated orbital moments | 2 | Cannot Evaluate | Minor | High |
| D-03 | Support claimed from SQUID imaging | 2 | Partially Supported | Minor | High |
| D-04 | The mechanism as interpreted | 2 | Partially Supported | Major | Medium |
| D-05 | Switching field | 1 | Supported | none | High |
| D-06 | Scenario b favoured | 2 | Partially Supported | Major | Medium |
| E-01 | All four flavours | 3 | Partially Supported | Major | High |
| E-02 | A chiral-superconductor quartet | 3 | Partially Supported | Major | High |
| E-03 | Electrostatic switching at fixed field | 2 | Supported | none | High |
| E-04 | Local selection by gates | 2 | Partially Supported | Minor | High |
| E-05 | Opposite chirality in the Discussion | 3 | Unsupported | Major | High |
| E-06 | What the paper says is established | 2 | Partially Supported | Major | Medium |
| F-01 | Flavour control unexplored | 1 | Supported | none | Medium |
| F-02 | Theory expects p ± ip | 2 | Partially Supported | Minor | Medium |
| F-03 | Majorana domain walls proposed | 1 | Supported | none | Medium |
| F-04 | Programmable networks | 2 | Partially Supported | Minor | High |
| F-05 | More stable than spontaneous domains | 2 | Unsupported | Minor | Medium |
| F-06 | Quantum computing prospect | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Han et al., Signatures of chiral superconductivity in rhombohedral graphene, Nature 643, 654 (2025) | full_text | confirmed |
| C-002 | Sheekey et al., Visualizing orbital magnetism in electron doped rhombohedral multilayer graphene, arXiv:2605.30316 (2026) | full_text | confirmed |
| C-003 | Dutta et al., Reconfigurable chiral superconductivity, arXiv:2605.13303 (2026) | full_text | confirmed |
| C-004 | Sichau et al., Resonance microwave measurements of an intrinsic spin-orbit coupling gap in graphene, Phys. Rev. Lett. 122, 046403 (2019) | full_text | confirmed |
| C-005 | Banszerus et al., Spin-valley coupling in single-electron bilayer graphene quantum dots, Nat. Commun. 12, 5250 (2021) | full_text | confirmed |
| C-006 | Han et al., Correlated insulator and Chern insulators in pentalayer rhombohedral-stacked graphene, Nat. Nanotechnol. 19, 181 (2024) | full_text | confirmed |
| C-007 | Nagaosa et al., Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-008 | Zhou et al., Half- and quarter-metals in rhombohedral trilayer graphene, Nature 598, 429 (2021) | full_text | confirmed |
| C-009 | Geier, Davydova, Fu, Chiral and topological superconductivity in isospin polarized multilayer graphene, Nat. Commun. 17, 232 (2025) | full_text | confirmed |
| C-010 | Yoon, Xu, Barlas, Zhang, Quarter-metal superconductivity in rhombohedral graphene, Phys. Rev. Lett. 136, 026603 (2026) | full_text | confirmed |
| C-011 | Guerci, Abouelkomsan, Fu, From fractionalization to chiral topological superconductivity in a flat Chern band, Phys. Rev. Lett. 135, 186601 (2025) | full_text | confirmed |
| C-012 | Kim, Timmel, Ju, Wen, Topological chiral superconductivity beyond pairing in a Fermi liquid, Phys. Rev. B 111, 014508 (2025) | full_text | confirmed |
| C-013 | Phong et al., Valley valves at domain walls in symmetry-broken rhombohedral graphene, arXiv:2606.14878 | full_text | confirmed |
| C-014 | Wang et al., Long-range phase coherence and phase patterns in hybrid Josephson junction arrays, arXiv:2602.02255 | full_text | confirmed |
| C-015 | Read & Green, Paired states of fermions in two dimensions, Phys. Rev. B 61, 10267 (2000) | full_text | confirmed |
| C-016 | Nayak et al., Non-Abelian anyons and topological quantum computation, Rev. Mod. Phys. 80, 1083 (2008) | full_text | confirmed |
| C-017 | Serban et al., Domain wall in a chiral p-wave superconductor: a pathway for electrical current, Phys. Rev. Lett. 104, 147001 (2010) | full_text | confirmed |
| C-018 | Seo et al., Family of Unconventional Superconductivities in Crystalline Graphene, arXiv:2509.03295 (2025) | full_text | confirmed |
| C-019 | Deng et al., Magnetic-field-induced superconductivity in hexalayer rhombohedral graphene, arXiv:2603.13498 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Methods and Extended Data were not available; claims resting only on them are Cannot Evaluate.
- Cited works were read as arXiv versions, by targeted search of the relevant passages and not cover to cover. Published versions were not opened.
- The Nature article that may be the published form of arXiv:2509.03295 returned an error and was not read.
- Hall values from Fig. 3e are estimates from the colour scale of a rendered figure, not data. Field onsets are read from plots.
- References used only as background (refs 1–3, 9, 12–18, 20–34 other than those above, 36, 37, 41–52) were not opened except where listed in Appendix B; several were not record-checked.
- The search for prior and competing work was not exhaustive.
