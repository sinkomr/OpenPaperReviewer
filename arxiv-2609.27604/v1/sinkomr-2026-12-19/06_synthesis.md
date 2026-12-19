# Review of "Observation of the orbital Nernst effect"

| | |
|---|---|
| Paper | arXiv:2609.27604, version v1 (23 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (its environment showed no effort setting) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The four Supplementary Notes the paper relies on (first-principles calculations, the anomalous-Nernst conversion, the Ti-thickness series, the structural characterization) and the source data were not supplied, and the arXiv listing has no ancillary files. Claims that rest only on them are marked Cannot Evaluate.

## 1. Summary

The paper reports a voltage between two Ni electrodes on a Ti cross bar, produced by Joule heating of the Ti, that is odd in the magnetization of Ni along y, absent for magnetization along x, and scales as I_DC² (0.68 ± 0.03 µV at 10 mA; one device), and attributes it to the orbital Nernst effect of Ti detected through orbital-to-spin conversion in Ni. The existence and scaling of the signal, its near absence with Cr in place of Ti at equal current, its reduction by a factor of about 2.7 with Ni81Fe19, and the exclusion of an anomalous-Nernst voltage from the out-of-plane gradient are shown. What is not shown is that the signal is an orbital Nernst signal. The single most important reason is the size: with the paper's own assumption of a common conversion factor for the orbital Hall and Nernst signals, its own calculated orbital Nernst conductivity and the orbital Hall conductivity of Ti in the literature, the thermal orbital Nernst step expected at 10 mA is about 0.1 nV, against 680 nV observed, a factor of about 5 × 10³ to 10⁴. Other Joule-heating effects odd in the Ni magnetization are not excluded either, because the two-junction symmetry on which the picture rests is not tested. The headline claims survive in the narrower form that the paper's own conclusion section uses, "consistent with".

**In plain language.** The authors heat a titanium wire with an electric current and measure a small voltage across two nickel strips that depends on which way the nickel is magnetized. They argue that the heat makes titanium emit a flow of orbital angular momentum, a thermal version of a recently discovered effect, which nickel turns into a voltage. The voltage is real and behaves in several ways like their picture, and swapping the metals reduces it. But by the authors' own numbers the effect they propose should give a voltage thousands of times smaller than they measured, and they did not run the tests that would tell their picture from other heating effects.

## 2. What the paper establishes

- A reproducible-looking thermal voltage in the Ti(10 nm)/Ni(8 nm) device (B-01 to B-05): odd in M ∥ y, null for M ∥ x, quadratic in I_DC, 0.68 ± 0.03 µV at 10 mA, linear in the junction-averaged in-plane gradient because that gradient is itself ∝ I_DC² (A-01, A-02).
- The signal depends on the materials: Cr in place of Ti gives about 1/13 of it at equal current and 0.28 ± 0.04 of it at equal gradient (C-01), and Ni81Fe19 in place of Ni gives 0.34 to 0.38 of it (D-01).
- An anomalous-Nernst voltage from an out-of-plane gradient in Ni is not the dominant source (C-03, with the in-plane channel resting on a supplement that was not supplied, C-04), and an intrinsic spin Nernst source in Ti is small by calculation (A-05, D-03).
- The thermoelectric (Seebeck-driven orbital Hall) term is of order 0.5 nV at 10 mA, negligible against the signal (E-04, recomputed).
- Methods done well: infrared thermography with a resolved, current-squared gradient profile (Fig. 2); averaging over ±I_DC; the direct field-geometry anomalous-Nernst measurements (Fig. 5); the use of a measured orbital Hall signal as a calibration (Fig. 6), which this review uses to test the paper's claim.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The signal is thousands of times larger than the paper's own calibration predicts for an orbital Nernst signal (E-05, F-04)

The paper decomposes the orbital Nernst conductivity into a thermal (Mott) part and a thermoelectric part, shows the thermoelectric part is about 0.4 nV against 680 nV observed, and concludes the thermal part dominates (p. 7). In the main text it never compares the observed size with what its own calibration predicts for the thermal part (its Supplementary Note 1, with its own σ_OHE and α^T, was not supplied). With ΔV_ONE/ΔV_OHE = α^T ⟨dT/dx⟩/(σ_OHE E) under its assumption of a common ξ: α^T = 0.730 (ħ/e) A K⁻¹ m⁻¹, ⟨dT/dx⟩ = 1.9 × 10⁵ K/m, E = 1.9 × 10³ V/m (inferred from 19 Ω, 1 mA, 10 µm) and σ_OHE(Ti) = 3.8 × 10⁵ S/m (the calculated value for fcc Ti, Choi et al. [C-004]; 4.5 × 10⁵ from Salemi and Oppeneer [C-001]), the ratio is 1.9 × 10⁻⁴, so the predicted thermal step is 0.12 nV with ΔV_OHE = 640 nV. The observed 680 nV is 5.5 × 10³ times larger (up to 10⁴ over the plausible OHE step, Fig. 6). In terms of the Mott relation the thermal term is 0.25 of the thermoelectric one, whereas the paper needs 1.7 × 10³. The gap stays above 50 for σ_OHE two decades lower (table in `05_methods.md`). The paper's Cr/Ni comparison goes the same way: calculated suppression 19, measured 3.6 at equal gradient (E-06). What would resolve it: the authors' own σ_OHE and predicted ΔV_ONE next to the measurement, and a test that ξ is equal for the two signals. Confidence is Medium: it depends on σ_OHE(Ti) from outside sources (the paper's supplement was not supplied), on E inferred from the stated resistance and on the paper's equal-ξ assumption.

#### I-2: The two-junction orbital picture is untested, and other Joule-heating effects odd in M_y give the same data (D-09, F-01)

The three observations (odd in M_y, null for M_x, ∝ I_DC²) are what any heating effect linear in M_y gives, because all thermal quantities (in-plane and out-of-plane gradients, total temperature rise) scale as I_DC². The picture needs opposite orbital polarizations at the two junctions and parallel magnetizations of the two Ni wires; the single-junction measurement could not be used (p. 8), only the parallel (saturated) state of the two wires is measured and no antiparallel state is shown, no one-junction heating is shown, and the sign is not compared with the calculation. Candidates not excluded by anything in the paper include thermally injected spin or orbital currents from Ni into Ti converted into a voltage in Ti, and out-of-plane gradient effects other than the anomalous Nernst voltage of Ni. What would resolve it: the signal for antiparallel as well as parallel magnetizations (wires with different coercive fields) and for one-sided heating, and the sign against the calculated sign.

#### I-3: The ferromagnet and underlayer dependences are consistent with an orbital origin but not specific to it (D-06, F-02)

Ni81Fe19 reduces the signal to 0.34 to 0.38, Cr to 0.28 at equal gradient. The paper reads both as evidence of orbital origin and against spin Nernst and anomalous Nernst effects. They do exclude, as the dominant source, an intrinsic spin Nernst effect under equal detection efficiency and an anomalous Nernst voltage of the kinds tested. But any detector-dependent or interface-dependent mechanism changes with the alloy and the underlayer; the Ni-only control on a non-orbital underlayer that Liu and Zhu [C-003] make relevant is not shown; the precedent used (Gao et al. [C-002]) shows a suppression of at least 10 in a different geometry together with a control that excludes spin-based detector differences, neither of which is present here; and the Cr/Ni ratio differs from the calculated one by a factor of 5. What would resolve it: a ferromagnet series (Ni, Co, Fe, Ni81Fe19) in the same device, and Ni on SiO2 or Cu heated with matched power.

#### I-4: "Establish thermally driven orbital transport" outruns the results (F-03)

The abstract says the results "establish thermally driven orbital transport", while the paper's conclusions say the signals are "consistent with the orbital Nernst effect" (p. 7). The narrower statement is what I-1 to I-3 leave standing. What would resolve it: the evidence listed under I-1 to I-3.

## 4. Minor and cosmetic points

- ΔV, ⟨dT/dx⟩, ΔV_OHE and the ratios in Figs. 4c and 5d carry no uncertainties; each device type is a single device (B-01; Topic 6 of `05_methods.md`).
- The text calls the Cr/Ni signal "negligible" (p. 4); at equal current it is about 1/13 of Ti/Ni, at equal gradient 0.28 (C-01).
- The OHE step is quoted as 500 nV, the marked levels in Fig. 6 give 0.35 to 0.39 µV, and the traces are not flat at ±60 mT (E-02); the AHE subtraction has no uncertainty (E-03).
- The thermography calibration, ink thickness and fit quality are not stated (A-03).
- The anomalous-Nernst bound from Fig. 5b is given without a number (C-03); the 60 nV estimate is in an unsupplied supplement (C-04).
- Eq. (1) relies on literature values for P, λ and σ rather than the films' own, and has no interface term (D-02).
- The thermoelectric estimate recomputes to 0.49 nV against 0.4 nV (E-04); the field E is not stated.
- The Ti structure used in the calculations (hcp in ref. 30, fcc in the film) is not stated in the main text (A-04).
- "Experimental evidence ... has so far been missing" was not checked beyond 2022 (F-05, Cosmetic).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

- Ref. 30 (Salemi and Oppeneer) supports a large orbital Hall conductivity and a small intrinsic spin Hall conductivity for Ti and Cr, with the Mott-derived Nernst conductivities; it is an hcp calculation and does not discuss Ti in text (C-001).
- Ref. 35 (Choi et al.) supports fcc Ti films and gives σ_OH(Ti) = 3800 (ħ/e)(Ω cm)⁻¹ (C-004).
- Ref. 32 (Lee et al.) supports Ni having the strongest spin-orbit correlation among the 3d ferromagnets it covers (C-006).
- Ref. 54 (Gao et al.) uses a larger ferromagnet suppression in a different effect and geometry (C-002); ref. 49 (Liu and Zhu) shows that Ni single layers produce a self-induced signal of their own in a different measurement, spin-torque ferromagnetic resonance (C-003).
- Ref. 14 (Bose et al.): the arXiv v1 full text was read; Eq. (1) was not found in it and the published full text was not reached (C-005). Ref. 61 (Alasli et al.): only the record, which carries a correction notice (C-007). Ref. 56 (Lee and Lee) was not opened (C-008). Refs 51 to 53, 55, 59, 60 and 62 were not opened. JCGM 100, named in `05_methods.md` as a standard-practice reference, was checked as a record only (C-009).

## 7. Methods

Thermography (Topic 1) is well resolved with no stated uncertainty. Voltage extraction (Topic 2) is sound for the thermal step, whose plateaus are flat, and weak for the OHE step. Controls (Topic 3) are well chosen but lack a Ni-only control. The OHE calibration (Topic 4) was used only to bound the thermoelectric term; used for the thermal term it gives the gap of I-1. The calculations and structure (Topic 5) cannot be assessed without the supplements. One device per type and no uncertainties (Topic 6). The symmetry tests that would discriminate mechanisms were not done (Topic 7). Data availability: the supplements and source data were not supplied (Topic 8).

## 8. What would settle the open questions

No finding is Critical. Most decisive first; items 1 and 2 are the smallest set that would resolve the Major findings I-1 and I-2:

1. The signal for antiparallel as well as parallel magnetization of the two Ni wires, and with heating of one junction only (I-2). This tests the two-junction mechanism, which any non-orbital alternative would not follow.
2. The authors' σ_OHE(Ti) and α^T from Supplementary Note 1, the predicted ΔV_ONE at 10 mA, and a test of ξ equality (I-1).
3. Ni on a non-orbital underlayer (SiO2 or Cu) under matched heating, and a ferromagnet series in the Ti device (I-3).
4. The sign of ΔV for Ti/Ni, Cr/Ni and Ti/NiFe and of the OHE step, against the calculated signs (I-1, I-2).
5. Replication on several devices, with uncertainties on ΔV, ⟨dT/dx⟩ and the ratios, and raw ±I_DC traces.
6. The four supplementary notes and the source data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: a thermally induced voltage that depends on the magnetization direction and scales linearly with the temperature gradient | established |
| F-01: observation of the orbital Nernst effect in Ti | established in part |
| F-02: suppression with Ni81Fe19 and Cr is strong evidence of the orbital Nernst effect rather than anomalous or spin Nernst | established in part |
| F-03: results establish thermally driven orbital transport | established in part |
| F-04: the orbital Nernst effect is identified as the dominant origin | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heating profile and sign of the gradient | 1 | Supported | none | High |
| A-02 | Gradient linear in I_DC² | 1 | Supported | none | High |
| A-03 | Surface thermography as the layer gradient | 2 | Partially Supported | Minor | Medium |
| A-04 | Ti is fcc (111) | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Intrinsic spin Nernst effect of Ti is negligible | 2 | Supported | none | Medium |
| A-06 | ONE predicted significant in Ti | 1 | Supported | none | Medium |
| B-01 | A thermally induced, magnetization-dependent voltage that scales with the gradient | 2 | Supported | none | Medium |
| B-02 | Magnetization-dependent potential difference | 2 | Supported | none | High |
| B-03 | Quadratic in heating current | 1 | Supported | none | Medium |
| B-04 | ΔV vanishes for H along x | 2 | Supported | none | Medium |
| B-05 | ΔV ≈ 680 nV at 10 mA | 1 | Supported | none | Medium |
| C-01 | Cr/Ni shows negligible ΔV | 1 | Supported | none | Medium |
| C-02 | The Cr/Ni comparison excludes Ni-intrinsic thermoelectric effects as the dominant source | 2 | Partially Supported | Minor | Medium |
| C-03 | ANE from the out-of-plane gradient is negligible | 2 | Supported | none | Medium |
| C-04 | V_ANE from the in-plane gradient is about 60 nV | 2 | Cannot Evaluate | Minor | Low |
| C-05 | Parasitic anomalous Nernst voltages do not account for ΔV | 2 | Partially Supported | Minor | Medium |
| D-01 | ΔV is suppressed with Ni81Fe19 | 1 | Supported | none | Medium |
| D-02 | Spin Nernst ΔV expected larger with Ni81Fe19 | 2 | Partially Supported | Minor | Medium |
| D-03 | The spin Nernst effect is not the dominant origin | 2 | Partially Supported | Minor | Medium |
| D-04 | Ni has the strongest orbital-to-spin conversion among 3d ferromagnets | 1 | Supported | none | High |
| D-05 | Fe doping suppresses the spin-orbit correlation of Ni | 1 | Cannot Evaluate | Minor | Low |
| D-06 | The detector dependence is key evidence for an orbital Nernst origin | 3 | Partially Supported | Major | Medium |
| D-07 | Spin Nernst would predict a stronger response in Cr/Ni | 2 | Partially Supported | Minor | Medium |
| D-08 | The Cr/Ni result is contrary to a spin Nernst origin | 2 | Partially Supported | Minor | Medium |
| D-09 | In-plane gradient induces y-polarized accumulation in Ni | 3 | Partially Supported | Major | Medium |
| D-10 | Ti-thickness dependence of the normalized step | 2 | Cannot Evaluate | Minor | Low |
| D-11 | Thickness dependence supports a bulk origin | 2 | Cannot Evaluate | Minor | Low |
| E-01 | The OHE-type step reverses with current | 2 | Supported | none | Medium |
| E-02 | ΔV+I_DC ≈ 500 nV at 1 mA | 1 | Partially Supported | Minor | Medium |
| E-03 | AHE subtraction gives a 320 nV orbital Hall part | 2 | Partially Supported | Minor | Medium |
| E-04 | The thermoelectric contribution is about −0.4 nV | 2 | Supported | none | Medium |
| E-05 | The thermal part dominates the observed orbital Nernst effect | 3 | Contradicted | Major | Medium |
| E-06 | Cr/Ni suppression is consistent with the calculated trend | 2 | Partially Supported | Minor | Medium |
| F-01 | Observation of the orbital Nernst effect in Ti | 3 | Partially Supported | Major | Medium |
| F-02 | Suppression with Ni81Fe19 and Cr as strong evidence for the orbital Nernst effect | 3 | Partially Supported | Major | Medium |
| F-03 | Thermally driven orbital transport is established | 3 | Partially Supported | Major | Medium |
| F-04 | The orbital Nernst effect is identified as the dominant origin | 3 | Partially Supported | Major | Medium |
| F-05 | No earlier experimental evidence | 1 | Cannot Evaluate | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Salemi and P. M. Oppeneer, Phys. Rev. Mater. 6, 095001 (2022), arXiv:2203.17037 | full_text | confirmed |
| C-002 | W. Gao et al., Nat. Commun. 16, 6380 (2025); read as arXiv:2502.11040v1 | full_text | confirmed |
| C-003 | Q. Liu and L. Zhu, Nat. Commun. 16, 8660 (2025); read as arXiv:2501.10260v2 | full_text | corrected (the review had overstated what it shows about anomalous Nernst artefacts) |
| C-004 | Y.-G. Choi et al., Nature 619, 52 (2023); read as arXiv:2109.14847v1 | full_text | confirmed |
| C-005 | A. Bose et al., Appl. Phys. Lett. 112, 162401 (2018); full text read as arXiv:1704.06788v1 | full_text | confirmed for its detection scheme and the 10^8 A/m^2 figure; Eq. (1) of the paper not found in it |
| C-006 | D. Lee et al., Nat. Commun. 12, 6710 (2021) | full_text | confirmed |
| C-007 | A. Alasli et al., Sci. Technol. Adv. Mater. Methods 1, 162 (2021) | metadata | unverified |
| C-008 | H. Lee and H.-W. Lee, Curr. Appl. Phys. 67, 60 (2024) | none | unverified (not opened; no Crossref record found) |
| C-009 | JCGM 100:2008, Guide to the expression of uncertainty in measurement (named in `05_methods.md`) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes 1 to 4 and the source data were not supplied; claims resting only on them are Cannot Evaluate (A-04, C-04, D-10, D-11) and the review cannot see the paper's own σ_OHE(Ti), α^T inputs or its Ti structure used in the calculations.
- The preprint is one version (v1); the paper has no published version yet.
- E, the electric field in the OHE conversion, is not stated in the paper and was inferred from R = 19 Ω, I = 1 mA and l = 10 µm; the check in I-1 depends on it, on σ_OHE(Ti) from outside sources, and on the paper's equal-ξ assumption.
- Values read from plots (Figs. 2 to 6) were read from crops at 300 to 400 dpi; reading uncertainties are given where used.
- Sources not opened: refs 51 to 53, 55, 56, 59, 60, 62 and 61 (record only, correction notice not read), and the published full text of ref. 14 (the arXiv v1 of ref. 14 was read); JCGM 100 (record only). The arXiv versions of refs 30, 35, 49 and 54 were read, which may differ from the published versions.
- The novelty statement (F-05) was not checked against literature after 2022.
- No search for earlier or later reviews, comments or related work on this paper was made, as the run required.
