# Review of "Intrinsic exchange bias from incoherent intercalant registry in a non-coplanar antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.35834, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supporting information was not available: the arXiv version does not include it.

## 1. Summary

The paper reports that Co-poor Co0.27TaS2 crystals have a disordered intercalant lattice, two magnetic anomalies (32 K and 9 K), slow magnetic relaxation, and, below about 10 K, a loop shift that follows the sign of the cooling field. The loop shift and the relaxation are visible in the data. The central framing is not established: no measurement shows that the low-temperature phase of this composition is the non-coplanar triple-Q state. The only neutron study cited covers x of 0.299 and above, where that state orders at 26.5 K, not 9 K. The loop shift is also not separated from a minor hysteresis loop: cooling and sweep fields are both 12 T, the magnetization does not saturate, and stoichiometric Co1/3TaS2 is reported to have a weak ferromagnetic moment whose switching field approaches 9 T at 2 K. The plotted loops also give a coercive field about twice the quoted one, apparently because the two use different background treatments, which is not stated.

**In plain language.** The authors made a cobalt-poor version of a layered magnet and found that its magnetic response remembers the direction of the field it was cooled in. That memory is real in their plots. But they did not check which magnetic pattern the material has at low temperature, and a simpler effect, a magnet that the applied field never fully reverses, could produce the same memory.

## 2. What the paper establishes

- A √3a×√3a arrangement of cobalt is present (A-01).
- Two magnetic anomalies, near 32 K and near 9–13 K, appear in susceptibility and heat capacity (B-01, B-10), with small susceptibility consistent with mainly antiferromagnetic order (B-03). Curie–Weiss numbers can be recomputed from the plot (B-05).
- The raw M does not saturate at 12 T and shows field-induced anomalies (C-01, C-04).
- After ±12 T field cooling the loop centre moves with the sign of the cooling field (C-06), and the shift at 2 K is several times larger along c than across it (C-09). Showing both cooling signs and a zero-field-cooled loop is a sound part of the design.
- The magnetization relaxes slowly, with stretched-exponential form (D-02), and no time dependence is seen at 35 K.

Together these establish a history-dependent, anisotropic, slowly relaxing low-temperature magnetic state in a Co-poor crystal.

## 3. Main problems

### 3.1 Critical

#### I-1: The non-coplanar phase is not identified (B-02, C-14, E-05)

The triple-Q assignment rests on two anomalies being qualitatively like those of Co1/3TaS2. The cited composition study (ref. 60) measured 0.299 ≤ x < 0.34, assigned the triple-Q state for x ≤ 0.325 (its under-doped neutron data are at x = 0.319), found TN2 = 26.5 K for 0.31 < x < 0.325 and lower values below x = 0.31, and left lower x unexplored, noting an old report of 120° order near x = 0.29 [C-001]. At x = 0.27 and TN2 = 9 K the structure is open. The bias disappearing between 8 and 11 K ties it to a temperature, not to a topological phase, and no transport or optical signal of chirality supports the statements about topological spintronics. Zero-field Hall or magneto-optic data below 9 K, then neutron diffraction, would resolve it.

### 3.2 Major

#### I-2: A minor loop is not excluded, so the intrinsic exchange bias and its mechanism are open (C-07, E-02)

Cooling and sweep fields are both 12 T, the raw M does not saturate, and the field-cooled loops are open at their cooling-field end. The strongest counter-argument is that the background-subtracted loops of Fig. 5a level off and otherwise close above about 8 T; this cannot exclude a component that never switches within ±12 T. In stoichiometric Co1/3TaS2 the switching field of the weak ferromagnetic moment rises to almost 9 T at 2 K [C-004]; with disorder, some domains may not reverse at 12 T. Such a minor loop also changes sign with the cooling field [C-009]. A study of the niobium analogue varied sweep range and cooling field and measured training for this reason [C-006]. This is an alternative that has not been tested, not a demonstration that the shift is an artefact. Measuring HEB against the maximum sweep field would decide it.

#### I-3: "Strong" has no benchmark, and the Fig. 5c values need their definition (C-12)

About 47 mT at 2 K compares with about 440 mT in Co0.36NbS2, under a different protocol [C-006]. The paper gives no scale for "strong". The values also need their processing stated. Digitized Fig. 5a, which the caption says is background-subtracted, gives a 2 K coercive field of about 0.72 T, against 0.31 T in Fig. 5c. The unsubtracted 2 K loop of Fig. 4a has a half-width of about 0.25 T, so Fig. 5c appears to use data that keep the linear background. The plotted FC +12 T shift (about −60 to −70 mT, reading uncertainty ±30 mT) agrees with −47 mT within that uncertainty. The existence, sign reversal and anisotropy of the shift do not depend on this choice (C-11, Minor).

#### I-4: The disorder is not tied quantitatively to the synthesis or imaged with a control (A-03, A-05, A-06, A-07)

Site occupancies are in the missing Table S3. One Co-poor recipe differs from the stoichiometric one in feed, temperatures, duration and ramp, so kinetics are not isolated. The high-L spots are assigned away from a 2a×2a phase without an azimuthal or wavelength test, and the Raman band shaded as 2a×2a appears in both compositions. The masked inverse FFT uses very weak spots and has no control.

#### I-5: The only control for the role of disorder was not available (C-08)

The absence of bias in stoichiometric crystals is cited to Fig. S17. Its protocol cannot be checked.

#### I-6: "Canonical spin glass" and the landscape it implies go beyond DC data (D-05, E-01)

Irreversibility and slow decay are shown. No AC susceptibility, ageing or memory is reported, the crystals keep two ordering anomalies, and the ordered parent already has history-dependent domains [C-004].

#### I-7: The novelty statement needs narrowing (E-04)

Loop shifts are already reported in Co0.30NbS2 and Co0.36NbS2 [C-006]; the earlier of those studies was not opened beyond a search summary [C-011].

## 4. Minor and cosmetic points

- ZFC and FC separate by about 14 K or higher, above TN2 = 9 K, not only below it (B-04).
- H⊥c is not reversible and its bias is not zero: Fig. 5c gives about −10 mT and Hc ≈ 47 mT at 2 K (C-03, C-10).
- A loop is still open at 11 K, above TN2 (C-02).
- γ = 49 mJ mol⁻¹ K⁻² is the intercept of a 2–8 K fit inside the ordered state and includes magnetic heat, as the paper partly says; it is not a separated electronic term (B-08).
- The data behind the Fig. 5c values are not stated, and Hc there is about half that of Fig. 5a (C-11).
- Fig. 3e gives about 21 % of R ln 4 at 32 K, not 30 % (B-11); missing entropy does not diagnose non-ergodicity (B-12); the glassy origin of γ is untested (B-09).
- Opposite signs of ΘW need not mean anisotropic exchange (B-06); f ≈ 7 becomes about 2 with TN1 (B-07).
- τ is not "on the order of minutes" everywhere: tens of minutes for TRM, and about 8 × 10⁵ s for IRM at 8 K, far beyond the 1.2 × 10⁴ s record (D-03). The panels show no relaxation at 35 K, not no remanence (D-04). Attribution of IRM groups to TN1 and TN2 is untested (D-01).
- FC loop non-closure (C-05) and the composition uncertainty (A-02) and mixed-domain refinements (A-04) could not be evaluated.
- The domain-coexistence model (E-03), the wider proposal about composition and disorder (E-06) and "slightly suppresses" (E-07) are not supported as written; TN2 drops by about a factor of three.
- Comparison with the metal–organic spin glass does not establish a common origin (C-13).
- The text gives a cooling rate of "∼1 °C/min"; Methods give 0.67 °C/min. "ferromangetic" in the abstract is a typo.

## 6. References

Refs. 12, 66, 67, 73, 75, 62, 23 and 38 support the uses checked. Ref. 60 supports the statement about 0.30 ≤ x ≤ 0.325 but does not extend to x = 0.27. For ref. 85 the compared temperature dependence could not be read. Most background references were not checked.

## 7. Methods

Sound: both cooling-field signs with a ZFC loop; remanence measured by two protocols with a high-temperature null; heat capacity that shows the anomalies are bulk; several structural probes. Gaps: no sweep-range or training test; background subtraction (stated for Fig. 5a) without slope or window, and no statement of which data give Fig. 5c; no magnetic-structure probe; DC-only glass identification; linear heat-capacity term fitted in the ordered state; no uncertainties on HEB, Hc, x or TN; no crystal count or data statement.

## 8. What would settle the open questions

Items 1 and 2 are the smallest set for the Critical issue and the largest Major one.

1. Zero-field Hall or magneto-optic measurement below 9 K after field cooling, then neutron diffraction on the same batch.
2. HEB and Hc against maximum sweep field (beyond 12 T if possible) and cooling field, with training loops.
3. Raw loops and both ways of computing HEB and Hc, with the subtraction stated.
4. Supply the supporting information, above all Tables S3 and S5 and Figs. S12 and S17.
5. AC susceptibility and a memory experiment.
6. Heat capacity with a non-magnetic analogue and below 2 K.
7. Growths that vary cooling rate at fixed composition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: density on 2b sites | not established (cannot be evaluated without Table S3) |
| A-07: under-intercalation and kinetics induce misregistry | established in part |
| B-02: triple-Q ground state at x = 0.27 | not established |
| C-06: loop shift after field cooling | established |
| C-07: intrinsic exchange bias in the non-coplanar phase | established in part (a cooling-field-dependent shift) |
| C-09: bias is anisotropic | established |
| C-12: strong bias | established in part |
| C-14: bias tied to the triple-Q phase | established in part (tied to low temperature only) |
| D-05: canonical spin glass | established in part (slow, history-dependent magnetization) |
| E-01: disorder creates the landscape | established in part |
| E-02: glassy manifold causes the bias | established in part (coexistence) |
| E-04: unexplored in non-coplanar AFMs | established in part |
| E-05: route to deterministic control | established in part (a suggestion) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | average √3a×√3a superlattice | 1 | Supported |  | High |
| A-02 | composition 0.27 | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | density on 2b sites | 2 | Cannot Evaluate | Major | Medium |
| A-04 | mixed-domain models fail | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | high-L 2a×2a reflections are not a phase | 2 | Unsupported | Major | Medium |
| A-06 | IFFT shows clusters of order | 2 | Unsupported | Major | Medium |
| A-07 | under-intercalation and kinetics induce misregistry | 2 | Partially Supported | Major | Medium |
| B-01 | two anomalies | 1 | Supported |  | High |
| B-02 | triple-Q ground state in Co0.27TaS2 | 3 | Unsupported | Critical | High |
| B-03 | predominantly antiferromagnetic | 1 | Supported |  | Medium |
| B-04 | bifurcation only below TN2 | 1 | Contradicted | Minor | Medium |
| B-05 | Curie-Weiss parameters | 2 | Supported |  | Medium |
| B-06 | anisotropic exchange from ΘW signs | 2 | Unsupported | Minor | Medium |
| B-07 | frustration factor 7 | 2 | Partially Supported | Minor | Medium |
| B-08 | large electronic coefficient | 2 | Partially Supported | Minor | High |
| B-09 | glass causes the linear term | 2 | Unsupported | Minor | Medium |
| B-10 | bulk transitions | 1 | Supported |  | Medium |
| B-11 | 30 % of entropy by TN1 | 2 | Contradicted | Minor | High |
| B-12 | missing entropy marks a non-ergodic system | 2 | Unsupported | Minor | Medium |
| C-01 | no saturation to 12 T | 1 | Supported |  | High |
| C-02 | hysteresis only below TN2 | 1 | Partially Supported | Minor | Medium |
| C-03 | in-plane reversible | 1 | Contradicted | Minor | High |
| C-04 | metamagnetic anomalies | 1 | Supported |  | Medium |
| C-05 | FC loops fail to close | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | loop shift after field cooling | 2 | Supported |  | Medium |
| C-07 | shift is intrinsic exchange bias | 3 | Partially Supported | Major | Medium |
| C-08 | no bias in stoichiometric crystals | 2 | Cannot Evaluate | Major | High |
| C-09 | bias is anisotropic | 2 | Supported |  | Medium |
| C-10 | bias vanishes for H perpendicular to c | 1 | Contradicted | Minor | High |
| C-11 | values of HEB and Hc | 2 | Partially Supported | Minor | Medium |
| C-12 | strong bias | 2 | Partially Supported | Major | Medium |
| C-13 | temperature dependence implies common origin | 2 | Unsupported | Minor | Medium |
| C-14 | bias tied to the triple-Q phase | 3 | Partially Supported | Major | High |
| D-01 | IRM regimes from TN1 and TN2 | 2 | Unsupported | Minor | Medium |
| D-02 | stretched exponential describes decay | 1 | Supported |  | Medium |
| D-03 | time constants of minutes | 1 | Contradicted | Minor | High |
| D-04 | 35 K is paramagnetic | 1 | Partially Supported | Minor | Medium |
| D-05 | canonical spin glass | 2 | Partially Supported | Major | High |
| E-01 | disorder creates the non-ergodic landscape | 2 | Partially Supported | Major | Medium |
| E-02 | glassy manifold causes the bias | 3 | Partially Supported | Major | High |
| E-03 | coexisting non-coplanar domains | 2 | Unsupported | Minor | Medium |
| E-04 | unexplored in non-coplanar AFMs | 2 | Partially Supported | Major | Medium |
| E-05 | route to deterministic control | 3 | Partially Supported | Major | High |
| E-06 | disorder rather than composition elsewhere | 2 | Unsupported | Minor | Medium |
| E-07 | disorder only slightly suppresses order | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., Phys. Rev. B 109, L060403 | full text (arXiv) | confirmed |
| C-002 | Takagi et al., Nat. Phys. 19, 961 | full text (arXiv) | confirmed |
| C-003 | Park et al., Nat. Commun. 14, 8346 | full text (arXiv) | confirmed |
| C-004 | Park et al., npj Quantum Mater. 7, 42 | full text (arXiv) | confirmed |
| C-005 | Kirstein et al., arXiv:2507.08148 | full text (arXiv) | confirmed |
| C-006 | Mondal et al., arXiv:2610.25102 | full text | confirmed |
| C-007 | Mandujano et al., Phys. Rev. B 110, 144420 | full text (arXiv) | confirmed |
| C-008 | Murphy et al., ACS Cent. Sci. 7, 1317 | abstract | confirmed |
| C-009 | Klein, Appl. Phys. Lett. 89, 036101 | full text (arXiv) | confirmed |
| C-010 | Craig et al., J. Am. Chem. Soc. 147, 13629 | full text (arXiv) | confirmed |
| C-011 | Mangelsen et al., Phys. Rev. B 103, 184408 | record only | unverified |
| C-012 | Xie et al., Nat. Commun. 16 | full text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The supporting information (Section S1.1, Tables S1–S7, Figures S1–S19) was not available. Claims resting on it are Cannot Evaluate or judged from the main text.
- Values from Figs. 3–5 were read or digitized from the figure images; the underlying data are not available.
- Most sources were read as arXiv versions, not the published ones.
- Mangelsen et al. could not be opened (publisher refused; no arXiv copy found); the Co0.30NbS2 statement rests on Mondal et al.
- Most background references were not checked.
