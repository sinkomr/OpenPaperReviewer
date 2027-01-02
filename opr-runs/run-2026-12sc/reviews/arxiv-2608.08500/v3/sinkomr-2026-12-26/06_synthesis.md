# Review of "Crystalline Germanium Josephson Junctions"

| | |
|---|---|
| Paper | arXiv:2608.08500v3 (Knudsen et al.) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports vertical devices made from an MBE-grown Ga:Ge / Si / Ga:Ge stack, with a supercurrent through the stack and a switching current that rises when an in-plane field of some tens of millitesla is applied. The growth, the local crystallinity, the supercurrent and the field enhancement in one device are shown. "Strong Josephson coupling" holds only in a narrow sense: it is measured against a gap of 56.5 µeV inferred from the temperature at which the supercurrent itself disappears, about one tenth of the gap of the cited film, and no independent gap is given for the electrodes. A second problem is that an in-plane field up to 1.5 T produces no interference minima, although a uniform junction of this size should show one every 10 to 80 mT. The supercurrent therefore may flow through small local paths rather than the whole barrier. No finding is rated Critical.

**In plain language.** The authors built tiny layered devices in germanium that carry electric current without resistance. They say the two sides are linked strongly through a thin crystal layer. The evidence shows a link, but how strong it is depends on an indirect estimate, and it is not shown to run evenly through that layer. A surprising effect of a magnetic field is seen, but its cause is not yet pinned down.

## 2. What the paper establishes

- The stack is grown in one MBE process (A-01), with the reported doping taken from the materials study (A-03).
- Where imaged, the interfaces and the thin barrier are crystalline after processing (A-05, A-06), and contact resistance is removed by the four-terminal layout (A-09).
- All six devices have a switching current (B-01); the hysteresis observations and the cited comparison are stated with suitable caution (B-07, B-08).
- The perpendicular-field response and the geometric argument that it is not interference are sound (C-01, C-02, C-03, C-07).
- In device A, ISW rises by roughly 30 to 50% under an in-plane field of about 60 mT (D-01, D-05, D-07, D-08, D-09). This is a clear, temperature-resolved observation.
- The prospect for merged-element transmons is worded as a potential route (E-02), and the size estimate EJ/EC ≈ 50 is arithmetically reachable (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The coupling strength is normalised by a gap that was not independently measured (B-02, B-04, B-10)

**Established from the paper.** Δ = 56.5 µeV = 1.764 kB × 372 mK, where 372 mK comes from the fit of device A's ISW(T) (Table 1 caption). The same paper uses Δ = 532 µeV (Tc = 3.5 K) for the as-grown trilayer (p. 3) [C-001].

**Calculation.** IcRN = ISW × RN = 108, 89, 93, 109, 82, 58 µV for devices A to F. With 56.5 µeV, eIcRN/Δ = 1.0 to 1.9, as printed. With 532 µeV it is 0.11 to 0.21.

**Assessment.** The paper's reading is plausible: a supercurrent that vanishes at 0.37 K, although EJ/kB is about 13 K, and a perpendicular suppression field far below the film's Bc2 both point to weakened superconductivity in the junction. But no R(T) shows the electrode Tc, and the ratios are then strong only relative to electrodes much weaker than the 3.5 K film described. The paper states on p. 3 that the gap was not measured for the electrodes, inside its anisotropy argument; Table 1, Fig. 2b and the conclusion use it without that caveat. The narrower statement: IcRN of 58 to 109 µV, comparable to the junction's own inferred gap.

**Resolution.** R(T) of both Ga:Ge layers and of the junction on this chip.

#### I-2: A uniform junction through the Si layer is not shown, and the field data argue against it (B-03, C-06, B-06, D-12)

**Calculation.** Device A is about 17 µm wide. Minima are expected every ΔB = Φ0/(W d): 80 mT for d = 1.5 nm (barrier alone, the most lenient case) and 10 mT for the thin-film effective thickness 11.4 nm (λ = 29 nm) [C-007] [C-001]. None appears in Fig. 3a to 1.5 T, nor in the 2 mT-step sweeps of Fig. 4b to 150 mT. Smooth survival to 1.5 T would need current paths narrower than about 0.1 to 0.9 µm.

**Second check (order of magnitude).** RN = 192 Ω over 300 µm² is about 67 units of 2e²/h spread over about 6×10⁸ Fermi-surface channels (mean transmission 10⁻⁷). The fitted τ = 0.93 implies only about 70 channels. So either the barrier is a uniform, very opaque one (not SNS-like, and then interference is expected) or a few transparent spots carry the current.

**Speculation.** Local paths (pinholes, Ga-rich filaments, sidewall residue) would explain both. Assumptions: the field is nearly in plane and W is near √area. The first is not sensitive (flux through the barrier does not vanish by tilting); a narrower W of 10 µm only raises ΔB to 18 to 140 mT. It would be falsified by a Fraunhofer-like pattern with period matching each junction's width.

#### I-3: The thermalisation mechanism is one candidate among untested ones (D-03, D-10, D-15)

The field scale (about 60 mT, near the Al critical field) and the fading with temperature fit the proposal, and similar explanations exist in other junctions [C-003] [C-004]. But no temperature is measured and no control removes the Al. Sato et al. recall an in-plane enhancement ascribed to leads forming a low-pass filter [C-005]; there it came with finite dV/dI above the optimum field, which is not seen here, but filtering by the Al leads is neither tested nor discussed. "Ruled out" covers two alternatives, one by assertion and one by data in the unavailable SI; the paper's own closing sentence says "unlikely".

## 4. Minor and cosmetic points

- A-02: Ga:Ge layers read about 7.7 and 8.0 nm in Fig. 1d against 10 ± 0.5 nm; the barrier (1.55 nm) agrees. Ref. 16's preprint gives 0.5 nm of Si in its trilayer recipe and measures about 1 nm, so how this wafer relates to that study should be stated.
- A-04, A-05: the barrier composition is not shown in the main text, and ref. 16 reports Ge diffusing into it; one field about 9 nm wide cannot speak to uniformity.
- B-06: SNS character is an expectation; RN implies an area-averaged transmission of order 1e-7, and the conclusion leaves the nature of the junctions open.
- D-12: the fit follows the data, but τ = 0.93 with RN = 192 Ω implies only about 70 channels, which is not discussed; no conclusion rests on τ.
- E-02, E-03 (rated Supported as worded): no loss is measured, as p. 2 says. The measured current density also implies a plasma frequency near 1.4 GHz at any area; a transmon would need a much higher value.
- B-11: device A's ISW differs between Table 1 (0.562 µA), Fig. 3b (about 0.65) and Fig. 4 (0.50 to 0.53) at zero field, and more at 160 mT.
- B-05: ISW ∝ A^0.63 and RN ∝ A^-0.86.
- B-09: excess current is introduced but never reported.
- C-04, C-05: anisotropy compares different criteria; 1.5 T is about twice the 0.69 T paramagnetic limit for Δ = 56.5 µeV (g = 2, spin-orbit neglected), another sign the relevant gap is larger.
- D-06, D-11, D-13, D-14: wording of the orientation, saturation and temperature statements outruns the data slightly.
- D-16, E-01, E-04, E-05, A-04: assertions without a measurement (impurities, CMOS compatibility, TLS loss, monolayer control, strain).
- A-07, A-08, D-02, D-04, D-17: cannot be judged without the SI or a test.

## 6. References

Ref. 16 supports the doping, Tc and critical fields, but reports barrier intermixing and a thinner barrier. Refs. 8, 34, 33 and 17 support what they are cited for. Ref. 30 supports the idea in a different circuit; ref. 31 was read only as an abstract. All full texts were preprints; published versions were not opened.

## 7. Methods

Sound: MBE growth, local STEM, four-terminal transport, field and temperature mapping of device A. Gaps: no independent Tc; no interference or phase-sensitive test; no control for the mechanism; no uncertainties or criteria on transport values; field data for one device; SI not posted.

## 8. What would settle the open questions

1. **(Resolves I-1)** R(T) of each Ga:Ge layer and the junction on the measured chip.
2. **(Resolves I-2)** Aligned in-plane interference sweeps on small junctions of several widths; Shapiro steps.
3. The same stack with Au or higher-field contacts; switching histograms; filter variation.
4. Calibrated composition and thickness profiles over several wide fields.
5. A barrier-thickness series with RN and Jc.
6. Posting the SI and field data for all six devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: junctions grown in situ by MBE | established |
| A-05: crystalline interfaces and Si weak link | established (where imaged) |
| B-02: strong Josephson coupling | established in part |
| B-03: crystalline Josephson junctions demonstrated | established in part |
| D-01: in-plane field enhances ISW | established |
| D-03: thermalisation through Al contacts | established in part |
| E-02: potential route to low-loss MET junctions | established (as a hedged prospect) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Junctions grown in situ | 2 | Supported | none | Medium |
| A-02 | Layer thicknesses | 1 | Partially Supported | Minor | Medium |
| A-03 | Doping level | 1 | Supported | none | Medium |
| A-04 | Strained barrier | 2 | Partially Supported | Minor | Medium |
| A-05 | Crystalline interfaces and Si weak link | 2 | Supported | none | Medium |
| A-06 | Continuity after fabrication | 1 | Supported | none | High |
| A-07 | Elemental sequence | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Cleaning removes redeposited Ga | 1 | Cannot Evaluate | Minor | Low |
| A-09 | Contact resistance excluded | 1 | Supported | none | High |
| B-01 | Supercurrent in all devices | 1 | Supported | none | Medium |
| B-02 | Strong Josephson coupling | 2 | Partially Supported | Major | Medium |
| B-03 | Crystalline Josephson junctions demonstrated | 2 | Partially Supported | Major | Medium |
| B-04 | Comparison with theoretical limits | 2 | Partially Supported | Major | Medium |
| B-05 | Area scaling | 1 | Partially Supported | Minor | High |
| B-06 | SNS character from charge transfer | 2 | Unsupported | Minor | Medium |
| B-07 | Cited crossover | 1 | Supported | none | High |
| B-08 | Hysteresis consistent with proximity junctions | 1 | Supported | none | Medium |
| B-09 | Excess current | 1 | Partially Supported | Minor | High |
| B-10 | Junction gap | 2 | Partially Supported | Major | Medium |
| B-11 | Device A values agree | 1 | Partially Supported | Minor | Medium |
| C-01 | Suppression with perpendicular field | 1 | Supported | none | High |
| C-02 | No interference for perpendicular field | 1 | Supported | none | High |
| C-03 | Suppression fields | 2 | Supported | none | Medium |
| C-04 | Anisotropy increase | 2 | Partially Supported | Minor | High |
| C-05 | Thin-film scenario | 2 | Unsupported | Minor | Medium |
| C-06 | In-plane fall-off is orbital | 2 | Unsupported | Major | High |
| C-07 | Unusual enhancement | 1 | Supported | none | High |
| D-01 | Enhancement observed | 2 | Supported | none | High |
| D-02 | All devices | 1 | Cannot Evaluate | Minor | Low |
| D-03 | Quasiparticle thermalisation through Al | 2 | Partially Supported | Major | Medium |
| D-04 | Al softening and critical fields | 1 | Cannot Evaluate | Minor | Low |
| D-05 | Maximum near the Al field | 1 | Supported | none | Medium |
| D-06 | Orientation dependence | 2 | Partially Supported | Minor | Medium |
| D-07 | IR rises less than ISW | 1 | Supported | none | High |
| D-08 | Hysteresis onset matches Al | 1 | Supported | none | Medium |
| D-09 | Zero-field saturation | 1 | Supported | none | High |
| D-10 | Elevated electron temperature | 2 | Partially Supported | Major | Medium |
| D-11 | Rise to base temperature at 160 mT | 1 | Partially Supported | Minor | High |
| D-12 | Model fit | 2 | Partially Supported | Minor | Medium |
| D-13 | Enhancement vanishes by 250 mK | 1 | Partially Supported | Minor | Medium |
| D-14 | Electron-phonon cooling dominates | 2 | Partially Supported | Minor | Medium |
| D-15 | Alternatives ruled out | 2 | Unsupported | Major | High |
| D-16 | No magnetic impurities | 1 | Unsupported | Minor | Medium |
| D-17 | No field hysteresis | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Simple CMOS-compatible process | 2 | Partially Supported | Minor | Medium |
| E-02 | Route to low-loss MET junctions | 2 | Supported | none | Medium |
| E-03 | Charge-insensitive regime | 2 | Supported | none | Medium |
| E-04 | Reduced TLS loss | 2 | Partially Supported | Minor | Medium |
| E-05 | Monolayer control of circuit parameters | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Steele et al. 2025 (preprint) | full_text | confirmed |
| C-002 | Balgley et al. 2025 (preprint) | full_text | confirmed |
| C-003 | Murani et al. 2020 (preprint) | full_text | confirmed |
| C-004 | Wu et al. 2024 | abstract | confirmed |
| C-005 | Sato et al. 2022 (preprint) | full_text | confirmed |
| C-006 | Rogachev et al. 2006 (preprint) | full_text | confirmed |
| C-007 | Wild et al. 2010 (preprint) | full_text | confirmed |
| C-008 | Strohbeen et al. 2023 (preprint) | full_text | confirmed |
| C-009 | Ambegaokar and Baratoff 1963 (ref. 27) | metadata | unverified |
| C-010 | Kulik and Omelyanchouk 1978 (ref. 28) | none | unverified |
| C-011 | Beenakker and van Houten 1991 (ref. 29) | metadata | unverified |
| C-012 | Beenakker 1991 (ref. 32) | metadata | unverified |
| C-013 | Koch et al. 2007 (ref. 2) | metadata | unverified |

## Appendix C: Limits of this review

- The Supporting Information (including Figure S1 and sections IV, V, VI, IX) was not available: no ancillary files, no published version found.
- The theory references (refs. 27, 28, 29, 32, 2) were checked at most as records; the π/2 and π limits and transmon relations are used as standard textbook results.
- Ref. 31 only as an abstract (other copies blocked by network settings); ref. 9 full text not reached and not relied on.
- Full texts read were preprints; findings on ref. 16 (barrier intermixing, barrier thickness) may differ in the published version.
- The channel count, interference period and plasma-frequency numbers are order-of-magnitude estimates with the stated assumptions.
- No raw data were available.
- Verification (Phase 7, separate context) lowered several ratings; see 07_verification.md.
