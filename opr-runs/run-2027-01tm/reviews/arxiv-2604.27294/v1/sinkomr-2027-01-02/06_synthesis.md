# Review of "Electrically Tunable Terahertz Chirality from Quantum Geometry"

| | |
|---|---|
| Paper | arXiv:2604.27294, version v1 |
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

The paper reports that gating a 40 nm Cd3As2 film changes one component (E_Y) of the terahertz emission under circular pumping while the orthogonal component (E_XZ) stays nearly constant, and concludes that this gives electrical control of emission chirality through the Berry curvature of Floquet–Weyl states. The measured change of E_Y with gate voltage is visible in the data, somewhat smaller than stated. The chirality is not established. In the time traces of Fig. 2 the two components rise and fall together (relative delay at most about 20 fs), which is nearly linear polarisation. The loops and polarisation values of Figs. 3 and 4 correspond to the same pulses offset by about 0.17 ps. The paper states no such offset. This is the most important finding. Separately, the proposed mechanism is not isolated, and the geometric argument for why a larger Fermi pocket should weaken the response does not hold.

**In plain language.** The authors change a voltage on a thin film and one part of the light pulse it emits gets stronger or weaker. They conclude this steers how "twisted" (circularly polarised) the pulse is. Their own raw pulse traces suggest the pulse is hardly twisted at all, and other figures in the paper disagree with those traces. The explanation offered for the voltage effect is also not demonstrated.

## 2. What the paper establishes

- A transverse THz component whose peak-to-peak amplitude changes monotonically with gate voltage from −90 to +90 V, by roughly +45% to −55% (B-03, B-01 in narrowed form).
- Within each bias polarity, the orthogonal component changes by only a few per cent (B-02 in narrowed form). This is a useful internal reference: it argues against a common change of outcoupling or detection.
- The transverse polarity does not depend on the incidence angle (C-06), and the longitudinal component behaves as an oblique-incidence current (C-05 in narrowed form).
- The monopole form of the Weyl-node curvature (A-01) and the weak effect of gating on pump absorption (B-05).
- The measured device capacitance is reported, which allows the induced sheet charge to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The time traces do not show the quadrature on which chirality rests (D-01, D-02, D-04, D-07, D-11)

Fig. 2a and 2b put the E_Y minimum and maximum at 1.09 and 1.37 ps and those of E_XZ at 1.08 and 1.35 ps. Circular polarisation at about 1.8 THz needs an offset near 0.14 ps. Digitising all nine voltages gives a lag of 0–20 fs, an FFT phase within about 25° of zero between 1 and 2.5 THz, and an analytic-signal |S3| of at most about 0.2, so |χ| ≤ 6° (circular light has |S3| = 1). Fig. 2f instead plots a phase of about 1.46π, and Figs. 3 and 4 follow that. Panels 3a–c and 3h are reproduced from the Fig. 2 traces only when E_XZ is advanced by 0.16–0.18 ps. The figure shows the 0 V case.

![Published Fig. 3a beside parametric plots of the digitised Fig. 2a,b traces, unshifted and with E_XZ advanced by 0.17 ps](figures/fig3a_vs_fig2_parametric.png)

*What to look at: the unshifted traces (middle) are nearly a straight line; the published loop (left) appears only after the shift (right). From Figs. 2a, 2b and 3a of S. S. Mishra et al., arXiv:2604.27294v1; Fig. 3a cropped, the other panels redrawn from digitised traces.*

The paper does not say which is the measured relative timing. A time-zero correction between the two polariser settings may exist and be undocumented; if so, the traces of Fig. 2 are not on a common time base and the correction and its calibration are needed. As published, the π/2 phase, the χ ≈ −42° state and the control of chirality are contradicted by the paper's own waveforms. Also, with the phase of Fig. 2f the largest possible |χ| is about 41°, not 42°.

#### I-2: The mechanism is not isolated (C-04, E-03, E-05)

The attribution of the gated signal to Berry curvature at Floquet–Weyl nodes rests on helicity-dependent emission and a model curve. Murotani et al. found the Floquet–Weyl contribution minor in Cd3As2 under interband pumping [C-002], though with a 9 µm pump and a THz probe field, so this does not transfer directly. No fluence, photon-energy or azimuth dependence under bias separates the curvature term from photocarrier or field-assisted currents. Photon drag, which in PtSe2 reverses with incidence angle [C-004], is not the main source of E_Y here (Fig. S3b). The paper's reference [20] reports that gating changes the emission by about 30% even under linear pumping [C-003], where the Floquet state does not exist; the present paper does not mention this. The model curve does not follow from the SI integral (I-3), and the printed SI equations give a negative carrier density at −90 V. Resolving this needs fluence, pump-photon-energy and wave-plate dependences of each component under bias, and gated transport.

### 3.2 Major

#### I-3: Pocket size does not dilute a monopole flux (A-02, A-03, E-01)

The flux of a monopole field through any closed surface around it is 2πC [C-007], and the anomalous Hall conductivity of a Weyl metal near its nodes is (almost) independent of the Fermi surface [C-001]. The SI's own integral is πC ln(k_F/k_0), which increases with k_F; the step to Δk/k_F² is not given. The curve tracks the data up to +50 V but not "across the full ±90 V range": 0.43 against 0.62 at +90 V.

#### I-4: Headline numbers do not match the figures (B-01, B-02)

The figures give a 57% fall and 43% rise of E_Y (Fig. 2e), or 54% and 48% from the traces, not 60% and 49% (the main trough alone in Fig. 2a falls by nearly 60%). E_XZ in Fig. 2d (1.44–1.52) is below the values plotted for the same voltages in Fig. 2e (1.64–1.72).

#### I-5: Polarisation range (D-06)

Even on Figs. 4 and S5, only |χ| from about 27° to 41° with one handedness is covered, a short arc of the Poincaré sphere.

#### I-6: Floquet state and isolation of the signal assumed (A-06, C-01)

No measurement shows node splitting. An upper estimate from the stated pump gives Δk ≲ 6×10⁷ m⁻¹ against k_F = 2.1×10⁸ m⁻¹. The cancellation of helicity-independent terms is shown for one unstated geometry and not under bias, although [20] reports they depend on voltage [C-003, C-005].

## 4. Minor and cosmetic points

- A-05: [20], which the paper calls its previous work, already reports gate tuning of chiral THz emission from Cd3As2 with about 60% modulation. The paper should say what is new and which data are shared.
- D-03, D-10: the amplitude ratio is 1.08 at 10 V and it and S1 cross over near 23–24 V; 10 V is the best sampled voltage, not a measured crossing.
- D-08: the ellipse axis turns from near vertical to near horizontal, contrary to the wording of SI S6.
- A-04: the nonlinear Hall effect involves the curvature dipole, not the same integral [C-006].
- B-04, B-06: E_F = 210 meV has no measurement or source for this film; λ_TF = 21 nm does not follow from the stated formula with two nodes (14.6 nm).
- B-07: no reversibility data; temperature not stated.
- C-02, C-03: "twice" holds against D alone; L1 ≈ −0.30 in Fig. S2b is not negligible.
- C-05, C-07: helicity dependence of E_XZ not shown; Fig. S4 matches a panel of [20] described there as 130 nm film data.
- D-05: text χ values (−27°, −25°) differ from Fig. 4a (−28.7°, −27.4°); Fig. 4a at 50 V (−35.5°) differs from Fig. S5a (about −39.4°).
- D-09: degree of linear polarisation at 10 V is 0.15, not near zero, and is not independent evidence.
- D-12, E-02, E-06: handedness, screening explanation and extension to other effects are asserted.
- E-04: C_ox and C/A printed as 10⁻⁸ F/m², should be 10⁻⁵.
- The Poincaré description assigns S3 = −1 to LCP but draws LCP at the north pole; "Time Delay" in Fig. 2b lacks a unit.

## 6. References

[20] supports the component separation only in part and reports results that cut against the exclusive attribution. [7] and [25] support narrower statements than the context suggests. SI 5 supports the thermal term. [12] does not support the shared-integral sentence. [10] supports the monopole form. [18] and [19] are theory for the Floquet state. Other references had their records checked only.

## 7. Methods

Sound: an internal reference component, dry-nitrogen detection path, measured capacitance, a wave-plate decomposition. Gaps: no common time base or polariser calibration documented; Stokes parameters from three broadband numbers; no mechanism controls under bias; inconsistent SI model; one device with no uncertainties or data statement; panels shared with [20] not identified.

## 8. What would settle the open questions

1. Release raw E_Y(t) and E_XZ(t) on one delay axis for every voltage, with delay-line positions and polariser calibration. (Resolves I-1; smallest set, with item 2.)
2. Wave-plate, fluence and pump-photon-energy dependence of both components under several biases, including linear pumping. (Resolves I-2.)
3. Gated Hall measurements of this film; a derivation of J_Y(E_F).
4. Repeated and reversed voltage sweeps, a second device, and data at 10–50 V.
5. A statement of which panels and samples are shared with arXiv:2501.16498.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: gate modulation 60% / 49% | established in part |
| B-02: E_XZ unchanged | established in part |
| C-04: E_Y is a Berry-curvature current | not established |
| D-01: fields phase-locked at π/2 | contradicted |
| D-04: χ ≈ −42° at +10 V | contradicted |
| D-06: tuning across the Poincaré sphere | established in part |
| D-07: electrical control of chirality | contradicted |
| E-03: gate reshapes pockets around Floquet nodes | not established |
| E-05: general route to quantum-geometric control | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | monopole curvature of a Weyl node | 1 | Supported | none | High |
| A-02 | pocket size dilutes the curvature flux | 3 | Contradicted | Major | High |
| A-03 | pocket integral gives Δk/k_F² | 2 | Contradicted | Major | High |
| A-04 | one Fermi-surface integral for four effects | 1 | Contradicted | Minor | High |
| A-05 | gate control of optical observables not previously shown | 2 | Partially Supported | Minor | High |
| A-06 | circular pumping at 800 nm creates Floquet–Weyl states | 3 | Unsupported | Major | Medium |
| B-01 | modulation of 60% and 49% | 2 | Partially Supported | Major | High |
| B-02 | E_XZ unchanged with gate | 2 | Partially Supported | Major | Medium |
| B-03 | E_Y falls with positive and rises with negative bias | 2 | Supported | none | High |
| B-04 | E_F lies 210 meV above the Dirac point | 2 | Unsupported | Minor | High |
| B-05 | gating too weak to change pump absorption | 1 | Supported | none | High |
| B-06 | shift from 210 to about 250 meV | 2 | Partially Supported | Minor | High |
| B-07 | reversible, room-temperature switching | 2 | Unsupported | Minor | High |
| C-01 | other contributions can be ignored | 2 | Unsupported | Major | Medium |
| C-02 | helicity term twice the other | 1 | Partially Supported | Minor | High |
| C-03 | shift-current term negligible | 1 | Contradicted | Minor | High |
| C-04 | E_Y measures Berry-curvature anomalous Hall current | 3 | Unsupported | Critical | High |
| C-05 | E_XZ is circular photon drag | 2 | Partially Supported | Minor | Medium |
| C-06 | transverse direction independent of incidence angle | 1 | Supported | none | High |
| C-07 | angle-dependence data of E_XZ | 1 | Partially Supported | Minor | Medium |
| D-01 | fields phase-locked at π/2 | 2 | Contradicted | Critical | Medium |
| D-02 | phase stays near −π/2 at all voltages | 2 | Contradicted | Critical | Medium |
| D-03 | equal amplitudes at +10 V | 2 | Partially Supported | Minor | High |
| D-04 | near-circular emission at +10 V | 2 | Contradicted | Critical | Medium |
| D-05 | χ at ±90 V | 2 | Contradicted | Minor | High |
| D-06 | tuning across the Poincaré sphere | 2 | Partially Supported | Major | High |
| D-07 | electrical control of chirality | 2 | Contradicted | Critical | Medium |
| D-08 | polarisation axis does not rotate | 1 | Contradicted | Minor | High |
| D-09 | degree of linear polarisation near zero | 1 | Contradicted | Minor | High |
| D-10 | S1 zero crossing confirms the operating point | 2 | Contradicted | Minor | High |
| D-11 | parametric loops show the control in real space | 2 | Contradicted | Major | Medium |
| D-12 | handedness fixed over the sweep | 1 | Unsupported | Minor | Medium |
| E-01 | data follow Δk/k_F² over ±90 V | 2 | Partially Supported | Major | High |
| E-02 | deviation due to screening length | 2 | Unsupported | Minor | Medium |
| E-03 | gate reshapes pockets around Floquet nodes and so controls chirality | 3 | Unsupported | Critical | High |
| E-04 | capacitance consistent within a factor of two | 1 | Partially Supported | Minor | High |
| E-05 | general route to quantum-geometric control | 3 | Unsupported | Critical | High |
| E-06 | same strategy applies to other nonlinear effects | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. A. Burkov, Anomalous Hall Effect in Weyl Metals, Phys. Rev. Lett. 113, 187202 (2014) | full_text | confirmed |
| C-002 | Y. Murotani et al., Disentangling the Competing Mechanisms of Light-Induced Anomalous Hall Conductivity in Three-Dimensional Dirac Semimetal, Phys. Rev. Lett. 131, 096901 (2023) | full_text | confirmed |
| C-003 | S. S. Mishra et al., Electrically tunable Floquet Weyl photon emission from Dirac semimetal Cd3As2, arXiv:2501.16498 (2025) | full_text | confirmed |
| C-004 | L. Cheng et al., Giant photon momentum locked THz emission in a centrosymmetric Dirac semimetal, Sci. Adv. 9, eadd7856 (2023) | full_text | confirmed |
| C-005 | W. Lu et al., Ultrafast photothermoelectric effect in Dirac semimetallic Cd3As2 revealed by terahertz emission, Nat. Commun. 13, 1623 (2022) | full_text | confirmed |
| C-006 | I. Sodemann and L. Fu, Quantum Nonlinear Hall Effect Induced by Berry Curvature Dipole in Time-Reversal Invariant Materials, Phys. Rev. Lett. 115, 216806 (2015) | full_text | confirmed |
| C-007 | N. P. Armitage, E. J. Mele and A. Vishwanath, Weyl and Dirac semimetals in three-dimensional solids, Rev. Mod. Phys. 90, 015001 (2018) | full_text | confirmed |
| C-008 | H. Hübener et al., Creating stable Floquet–Weyl semimetals by laser-driving of 3D Dirac materials, Nat. Commun. 8, 13940 (2017) | full_text | confirmed |
| C-009 | T. V. Trevisan et al., Bicircular Light Floquet Engineering of Magnetic Symmetry and Topology and Its Application to the Dirac Semimetal Cd3As2, Phys. Rev. Lett. 128, 066602 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- Traces were digitised from the 220 dpi figure images in the PDF (about ±10 fs, ±0.03 field units). No raw data are available.
- Panel matches with arXiv:2501.16498 were judged from rendered pages (S4 by eye; Fig. 2a by digitised extrema).
- The E_Y–E_XZ timing was digitised twice; S3 and FFT phase depend on the digitisation at the level of about 0.1 and 20°.
- Several sources were read as arXiv versions, and [10], [18], [19] only in the relevant parts.
- Background references were checked for their records only.
- The Floquet estimate ignores screening and reflection at the film.
