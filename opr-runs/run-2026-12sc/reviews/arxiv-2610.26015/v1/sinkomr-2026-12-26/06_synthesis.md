# Review of "Phase engineering of odd parity state in a quantum dot Josephson junction"

| | |
|---|---|
| Paper | arXiv:2610.26015v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports tunnel spectroscopy of a gate-defined dot in an InAs/Al junction closed into a flux loop. The central observations hold: the lowest Andreev pair crosses zero bias twice near phase π (D-01), the crossings close into a loop against gate voltage (D-03), and an in-plane field widens the interval between them (F-01). Reading the interval as a change of ground-state parity is sound (D-02). Two things need narrowing. The work is presented as complementary to earlier studies, but two papers it cites for other purposes already report phase-controlled parity crossings by tunnel spectroscopy (A-04). "Strong coupling", defined as Γ > U, is asserted without any value of Γ or U (D-06). The second device reproduces the pattern; its flux period, less than half the first device's, is consistent with the spectrum's shape but not independently checked (G-02, minor).

**In plain language.** The experiment shows that tuning a magnetic flux can flip a tiny superconducting device between two kinds of quantum state. That observation is convincing. Similar flips controlled this way had been reported before, and the paper does not say how strong the coupling in its device actually is. A second device shows the same pattern, though its phase scale is less well documented.

## 2. What the paper establishes

- Subgap resonances in device A oscillate with flux, with a period of 0.16 mT that matches h/2e divided by the stated loop area to 7% (C-01, C-02), and the zero of phase is set soundly (C-04).
- Two zero-bias maxima with a dip between them appear near π (D-01). This review finds the same separation, about 0.27π, in two independent scans (the spectrum of Fig. 2(a) and the gate–phase map of Fig. 2(b)).
- The crossings form a closed loop in gate and phase (D-03), occur only near π (D-05), and are absent at zero phase across 0.5 V of gate voltage (D-04, G-01). A null sweep of this kind is a useful control.
- The odd-parity reading follows the established signature (D-02).
- The interval grows with in-plane field (F-01), close to linearly from 100 to 600 mT (F-02: about 0.08π per 100 mT in this review's reading of Fig. 4(c)). Zeeman splitting is a sufficient explanation (F-03).
- The model algebra and phase diagrams check out (E-01, E-03, E-04), and the qualitative correspondence claimed in the abstract holds (E-02). The model is not fitted.
- The coupling of the dot is asymmetric between probe and superconductor (B-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Earlier phase-controlled parity transitions by tunnel spectroscopy are not presented as such (A-04)

The introduction cites ref. [13] for gate-induced parity transitions and ref. [29] for gate and Zeeman control, lists earlier phase-induced work as [36–38] and [14], and calls the present tunnel-spectroscopy study complementary to those. Ref. [13] (Chang et al. 2013, read as arXiv:1211.3954) states: "We also report the first evidence of a singlet/doublet QPT induced by the superconducting phase difference." [C-001] Its subgap pairs cross twice per period around π, in a junction its authors describe as strongly coupled. Ref. [29] (read as arXiv:2101.09706) reports flux modulating dot parity and a zero-bias crossing at π that splits with field [C-002]. A phase-mediated singlet–doublet transition was also measured through the current–phase relation [C-005]. What stands is a further, clearly resolved demonstration in a two-dimensional gate-defined dot with a gate–phase map and a field dependence. To resolve it: attribute phase control to [13] and [29] and state what is new.

#### I-2: The strong-coupling regime is asserted, not determined (D-06)

The paper defines strong coupling as Γ > U, and concludes that phase control works "even in the strong-coupling regime". No Γ, U or Δ is given. The evidence offered is no crossing at zero phase and a smeared normal-state map. In the paper's own Eq. (1), no crossing at zero phase needs only Γ > U/2. This review's estimate, for symmetric leads and ε = −U/2, uses Δφ = 4 arcsin(U/2Γ): the measured 0.27π–0.38π gives Γ/U of about 1.7–2.4. Asymmetric leads or an off-centre level allow smaller Γ for the same Δφ, and the large-gap limit is approximate here, so this does not establish the regime, although it is compatible with it. To resolve it: U from normal-state data, and Γ, Δ and the asymmetry from a fit.

## 4. Minor and cosmetic points

- A-01: the superconducting diode effect does not in general rely on a dot with an odd-parity ground state.
- A-02: the statement that parity stays even without field under strong coupling holds at zero phase or for one lead, not near π in a two-lead junction, as the paper's own model and refs. [31], [32] show [C-003], [C-008].
- A-03: ref. [36] does not report parity transitions; it names them as future work [C-004].
- B-01: Fig. 1(b) is dominated by gate-only and bias-only stripes. Tilted lines of one slope are present, but closed diamonds are not visible.
- C-03: the causes given for the bias offset and asymmetry are not tested.
- E-05: in Fig. 4(e) the |E+ − E↓| branch outside the odd interval is not a transition from the ground state.
- F-04: the reasons offered for unresolved Zeeman branches cannot be assessed.
- F-05: the map said to confirm the odd region at the Fig. 4 gate setting is not shown.
- G-02, G-03: device B's drawn axis puts 2π at 0.072 mT against 0.16 mT in device A, with no loop area or repeat. The shape of Fig. 8(a) favours the drawn value in this review's fit, and the crossings and loops recur; state the area or period. 'Strong-coupling' there carries the limit of I-2.
- G-04: the outlook for arrays names no requirement against which it could be tested.
- Markers: the circles in Figs. 2(b) and 8(c) do not sit on the measured zero-bias maxima (D-03, G-03).
- Appendix C prints −0.775 mT where the axis shows +0.775 mT.
- Fig. 2(b) shows a second ring near −2.16 V that is not discussed.

## 6. References

Refs. [12] and [14] support their use. Refs. [13], [29], [31] and [32] support part of what they are cited for (I-1, A-02). Ref. [36] does not support its use (A-03). Refs. [37] and [38] and most background references were not opened. All opened sources were read as arXiv versions.

## 7. Methods

Spectroscopy of device A is sound: sharp periodic resonances, a checked flux period, a zero-phase null and consistent crossing positions between independent scans. A second device was measured, which is good practice. Gaps: no excitation amplitude or resolution, no uncertainties on phase positions, no description of phase-offset handling under in-plane field, no Γ, U, Δ or g factor, no fit of the model, no data availability statement, and no loop area or repeated period for device B.

## 8. What would settle the open questions

1. U from normal-state data and a fit giving Γ, Δ and lead asymmetry (resolves I-2).
2. A statement of what is new relative to refs. [13] and [29] (resolves I-1).
3. The loop area of device B, or a multi-period scan (G-02).
4. A g-factor from the slope, or a second in-plane field direction, to separate spin splitting from gap reduction.
5. Deposited raw maps and stated marker placement.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: two zero-bias crossings near π | established |
| D-02: parity differs between the crossings | established |
| D-05: transitions only in a range around π | established |
| D-06: phase-controlled odd parity even at strong coupling | established in part |
| E-02: correspondence with the single-level model | established (qualitative) |
| F-01: in-plane field widens the odd interval | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Diode effect said to rely on a QDJJ | 1 | Partially Supported | Minor | High |
| A-02 | Strong coupling said to forbid odd parity without field | 2 | Partially Supported | Minor | High |
| A-03 | Prior phase-induced transitions | 1 | Partially Supported | Minor | High |
| A-04 | Framing of what is new | 2 | Partially Supported | Major | High |
| B-01 | Coulomb diamonds | 2 | Partially Supported | Minor | Medium |
| B-02 | Asymmetric coupling | 1 | Supported | none | Medium |
| C-01 | Periodic subgap resonances | 1 | Supported | none | High |
| C-02 | Flux period of device A | 1 | Supported | none | High |
| C-03 | Offset and asymmetry | 1 | Unsupported | Minor | Medium |
| C-04 | Zero of phase | 1 | Supported | none | High |
| D-01 | Two zero-bias crossings | 2 | Supported | none | High |
| D-02 | Parity change | 2 | Supported | none | Medium |
| D-03 | Loop in gate–phase map | 2 | Supported | none | High |
| D-04 | No inversion at zero phase | 1 | Supported | none | High |
| D-05 | Transitions only near π | 2 | Supported | none | High |
| D-06 | Realization in the strong-coupling regime | 2 | Partially Supported | Major | Medium |
| E-01 | Model eigenstates | 1 | Supported | none | High |
| E-02 | Correspondence with the model | 2 | Supported | none | Medium |
| E-03 | Coupling threshold | 1 | Supported | none | High |
| E-04 | Model loop | 1 | Supported | none | High |
| E-05 | Branches drawn in Fig. 4(e) | 1 | Partially Supported | Minor | High |
| F-01 | Field widens the odd interval | 2 | Supported | none | High |
| F-02 | Linear growth | 2 | Supported | none | High |
| F-03 | Zeeman explanation | 2 | Supported | none | Medium |
| F-04 | Unresolved Zeeman branches | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | Map not shown | 1 | Cannot Evaluate | Minor | High |
| G-01 | Gate sweeps at 0 and π | 1 | Supported | none | Medium |
| G-02 | Phase axis of device B | 2 | Partially Supported | Minor | Medium |
| G-03 | Reproduction in device B | 2 | Partially Supported | Minor | Medium |
| G-04 | Outlook for arrays | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Chang, V. E. Manucharyan, T. S. Jespersen, J. Nygård, C. M. Marcus, Tunneling Spectroscopy of Quasiparticle Bound States in a Spinful Josephson Junction, Phys. Rev. Lett. 110, 217005 (2013) | full_text | confirmed |
| C-002 | A. M. Whiticar et al., Zeeman-driven parity transitions in an Andreev quantum dot, Phys. Rev. B 103, 245308 (2021) | full_text | confirmed |
| C-003 | T. Meng, S. Florens, P. Simon, Self-consistent description of Andreev bound states in Josephson quantum dot devices, Phys. Rev. B 79, 224521 (2009) | full_text | confirmed |
| C-004 | M. Coraiola et al., Phase-engineering the Andreev band structure of a three-terminal Josephson junction, Nat. Commun. 14, 6784 (2023) | full_text | confirmed |
| C-005 | R. Delagrange et al., Manipulating the magnetic state of a carbon nanotube Josephson junction using the superconducting phase, Phys. Rev. B 91, 241401 (2015) | abstract | confirmed |
| C-006 | J.-D. Pillet et al., Andreev bound states in supercurrent-carrying carbon nanotubes revealed, Nat. Phys. 6, 965 (2010) | full_text | corrected |
| C-007 | A. Bargerbos et al., Singlet-Doublet Transitions of a Quantum Dot Josephson Junction Detected in a Transmon Circuit, PRX Quantum 3, 030311 (2022) | abstract | confirmed |
| C-008 | A. Oguri, Y. Tanaka, A. C. Hewson, Quantum phase transition in a minimal model for the Kondo effect in a Josephson junction, J. Phys. Soc. Jpn. 73, 2494 (2004) | abstract | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions; published versions were not opened. C-005, C-007 and C-008 were read at abstract level (with selected passages for C-007).
- Refs. [18]–[20], [37], [38] and most background references were not opened; no verdict rests on their content.
- Phase positions, the device B period and the Fig. 1(b) decomposition were read by this review from the raster images in the PDF, by mapping colours to colour bars. Phase positions are uncertain by about ±0.03π. The device B period comparison fits colour-decoded resonance positions with two assumed dispersion forms, so it is indicative only. No raw data were available.
- Device geometry and fabrication could not be checked beyond what is printed.
