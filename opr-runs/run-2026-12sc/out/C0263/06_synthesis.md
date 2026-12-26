# Review of "Time domain non-linear quantum interferometry"

| | |
|---|---|
| Paper | arXiv:2609.13749v1 (published as Phys. Rev. A 113, 023706; published text not opened) |
| Notices on the paper | none found on the arXiv listing; publisher errata not checked |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a granular-aluminium (grAl) circuit in a microwave cavity that reads out the interference between a strong cavity tone and a very weak one, with two protocols, and claims detection "beyond the shot noise limit" down to 1e-5 photon in 400 ms. The phase-dependent interference signal is clearly shown, its threshold falls as 1/t, and it survives at 100 mT. The shot-noise claim is not established: no limit is computed or measured, the circuit is said itself to add only about 10 % preamplification, and on the paper's photon scale a rough estimate puts the claimed sensitivity short of what an ideal linear receiver could reach. The 400 ms thresholds are also about an order of magnitude below where the plotted data leave the noise floor.

**In plain language.** The experiment shows that a small superconducting circuit can sense a very faint microwave tone whose frequency and timing are already known. It does not show that the circuit beats the fundamental noise limit of ordinary detection. The smallest signals said to be detected are not visible in the plots. Using this to search for dark matter would need work that is not reported.

## 2. What the paper establishes

- A cavity and grAl circuit that reads out the relative phase of two microwave tones (A-01, H-04). The Ramsey phase oscillates with the weak tone's phase (B-01), the output field rotates in the I-Q plane (B-02), and the oscillation is visible directly down to 0.1 photon (B-05).
- A smooth dispersive shift of the circuit with cavity photon number (A-02) and a self-Kerr estimate matching earlier measurements on this kind of circuit (A-04).
- The threshold photon number falls as 1/t over about three and a half decades (C-05).
- The readout works at 100 mT, where 5e-4 photon is resolved (G-01, G-03), and the cited high-field grAl results are reported correctly, for in-plane fields (G-02).
- The auxiliary-mode signal moves along a short path in the I-Q plane (F-02).
- The coherence time quoted for axion signals is of the right order (H-03).

Sound practice includes showing raw phase oscillations, documenting working-point dependences (pump power, probe and readout frequency, circuit drive), giving the wiring and pulse sequences, and running a circuit-free amplifier calibration.

## 3. Main problems

### 3.1 Critical

#### I-1: No sensitivity beyond the shot-noise limit is shown (E-01, E-02, E-03)

The abstract says the circuit "enables interferometry beyond the shot noise limit". Sec. V argues from a contrast that peaks and falls with pump photon number instead of rising as √n_m, and from a fixed readout power. Both concern signal size or operating point, not noise against a limit. No limit is calculated for this measurement, no noise is measured against photon number and no non-classical state is shown. The paper reports about 10 % preamplification (p. 6) and ordinary 1/t averaging.

The reviewer's estimate (a calculation that depends on the paper's photon scale and on the 0.3 µs readout window): photons leaving the output port in 400 ms are about n_w × 8.3e6 s⁻¹ × 0.03 s = 2.5e5 n_w. An ideal phase-preserving linear receiver [C-010] would reach signal-to-noise one near n_w ≈ 4e-6. The claimed 1e-5 is above that, and the resolved signal (about 1e-4) is well above it. The circuit-free calibration (Fig. 11: about 10 photons in one 4 µs sequence, per the text) scales as 1/t to about 1e-4 at 400 ms, comparable with what is resolved with the circuit. This comparison shares the photon scale, so it does not depend on the absolute calibration (I-3); the estimate does: if n_w were overestimated by 2π, the claimed 1e-5 would fall below 4e-6 while the resolved 1e-4 would stay above it. The verdict rests first on the absence of any measured or computed noise limit.

**Resolution:** measured sensitivity against the computed linear-receiver limit with an in-situ photon calibration, and the same 400 ms measurement with the circuit far detuned.

### 3.2 Major

#### I-2: The detection thresholds are not supported by the plotted data (C-01, C-02, C-03, F-01)

- In Fig. 3c (400 ms) the floor points scatter by about ±20 % around 6.3e-5 mV. At the drawn threshold, n_w ≈ 1.3e-5, the fit is about 1 % above its floor. Data sit consistently above the floor only from about 1e-4.
- The stated rule, 5 % above the baseline, would put the point near 7e-5 in Fig. 3c (from the fit floor). In Fig. 11 it would be about 2 photons against a line near 0.3.
- In Fig. 4a the points below about 0.3 photon are indistinguishable from the floor; "nw ≲ 10−2" is contradicted.
- At 200 µs, detection is clear near one photon; "below nw = 1" is marginal (Figs. 13a, 12c).

The strongest statements the data support are detection of order 1e-4 photon in 400 ms in the main mode, about 0.5-1 photon in the second mode, and about one photon in 200 µs. **Resolution:** repeated acquisitions with and without signal, a phase-referenced estimator, and a threshold at a stated false-alarm rate.

#### I-3: The absolute photon-number scale is uncertain (A-07)

Eq. (14), with κ and κ_p listed as 2π × MHz, has an extra 2π compared with the usual two-port expression; Eqs. (5)-(6) do not settle it. The fixed attenuation is given as 69 dB and as 93 dB without reconciliation. No in-situ calibration is reported, although the circuit's frequency shift (Fig. 1b) offers one. Every photon number and sensitivity scales with this.

#### I-4: The power sensitivity and its comparisons with photon counters do not hold (D-01, D-02, D-03)

1.2e-22 W/√Hz is given without a formula, while the threshold it rests on scales as 1/t. A reconstruction by the reviewer reproduces it only if κ is used without its 2π (speculative). The comparison with Balembois et al. sets phase-locked amplitude detection beside counting of photons of any waveform [C-003]. The statement of two orders of magnitude better than Dixit et al. is contradicted by that work's figures: the reviewer's conversion gives about 1.1e-23 W/√Hz, ten times better than the value claimed here [C-004]; the two are different quantities, so the conversion is approximate. Ref. [32] does give 2-9e-21 W/√Hz for earlier qubit-based itinerant counters, 17-75 times worse than 1.2e-22, but that is not the work cited [C-003].

#### I-5: The path to searches for dark matter and other signals is not shown (H-01, H-02, G-04)

All signals are phase-controlled tones at the cavity frequency, averaged for up to 800 ms. The paper itself gives axion coherence times of 100 µs-ms; over longer averaging, the amplitude term that gives the advantage averages out, and a weak signal's phase cannot be found in "a few" repetitions. Only 100 mT is demonstrated; this kind of circuit was reported working to 0.7 T in-plane and resilient to 0.2 T out of plane [C-002], and other grAl devices reach about 1 T in-plane [C-005, C-006].

## 4. Minor and cosmetic points

- A-03: 200 ± 50 kHz holds as the self-Kerr, but the sentence can be read as the cross-Kerr. The cross-Kerr per cavity photon from Fig. 1b is about 1 kHz, as χ = −2Kg²/Δ² gives [C-002].
- A-05: n_q = 3e4 is incompatible with a 200 kHz self-Kerr.
- A-06: 25/150 ns in the main text, 30/250 ns in App. C.
- B-03: radii in Fig. 2d, the Fig. 3c inset and the d_IQ axis disagree in scale; the same rings carry two colour scales.
- B-04: the HEMT noise figure of about 10 photons cannot be checked (Cannot Evaluate).
- C-04: the quoted δn_w ≈ 0.1 gives a floor about five times that plotted.
- C-06: protocol A and B prefactors differ by 1.7 and use different criteria.
- C-07: protocol B does depend on measurement time (Fig. 13).
- C-08: "more than 30 dB" holds for Fig. 3c only marginally and not for Fig. 4a.
- D-04: Dixit et al. used no TWPA [C-004].
- E-04: the 10 % is a pump dependence, not a with/without comparison.
- E-05: the scanning range above 10 GHz is offered as potential and rests on unpublished work [C-008]; one second mode is shown.
- E-06: the amplitude advantage needs a phase-locked reference and is available to linear receivers.
- F-03, F-04: in Fig. 4c the interferometer contrast peaks near 4e4, not 2.5e4; 2.5e4 is the Ramsey-amplitude peak.
- F-04: the printed empirical formula reproduces the Ramsey-amplitude curve, not the contrast curve.
- F-05: the dephasing explanation is untested; a keyword search of the arXiv text of [35] found no such prediction [C-012].
- G-03 (Supported): the caption's 5e-4 holds, but the line drawn in Fig. 5b near 3e-5 does not match it and should be corrected.
- H-05: the transfer to fermionic interferometers is outlook only.
- Cosmetic, not registered as claims: Fig. 4 is protocol A in the text and B in the caption; the text refers to "Fig. S8" for Fig. 8; reference [30] repeats [3]; reference [10] is printed as "Physics Lett. 289, 2105" while the haloscope paper is Phys. Rev. Lett. 51, 1415 [C-013].

## 6. References

Full texts (preprints) were read for [4], [24], [28], [29], [32], [33]. [4], [28] and [29] support their use. [24] supports the self-Kerr and field resilience but not 200 kHz as a cross-Kerr. [25] (abstract) reports grAl self-Kerr values near analytic estimates. [32] gives the quoted number for a different task. [33] does not support the TWPA statement or the factor of 100. The arXiv text of [35] was searched in part and does not clearly support the dephasing analogy. [31] is unpublished and could not be read.

## 7. Methods

Thresholds rest on extreme-value statistics with positive bias and on rules that are neither a signal-to-noise ratio nor a confidence level. Photon number is inferred from nominal attenuations. A circuit-free control exists but not at matched integration times. No quantum limit is computed. Conditions and labels differ between sections. No data or code are deposited. The raw phase oscillations, the 1/t behaviour and the working-point studies are sound.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. In-situ photon-number calibration from the measured shift per photon, with uncertainty.
2. The computed ideal and HEMT-limited thresholds for the actual integration window, beside the measured ones.
3. The 400 ms measurement with the circuit far detuned.
4. Repeated n_w = 0 and weak-signal acquisitions with a phase-referenced estimator and a stated false-alarm rate.
5. A derivation of the W/√Hz figure and a like-for-like comparison.
6. A test with randomized signal phase and finite coherence time.
7. The protocol in the field strength and orientation intended for a haloscope.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: non-linear interferometer implemented | established |
| C-01: 1e-2 photon in 400 µs, 1e-5 in 400 ms | established in part |
| C-02: below one photon in 200 µs | established in part |
| E-01: beyond the shot-noise limit (abstract) | not established |
| E-02: shot-noise limit evaded (Sec. V) | not established |
| H-01: direct application to dark matter and other signals | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the interferometer is implemented | 2 | Supported | none | Medium |
| A-02 | linear AC-Stark shift at low photon number | 1 | Supported | none | Medium |
| A-03 | value of the cross-Kerr parameter | 2 | Partially Supported | Minor | Medium |
| A-04 | self-Kerr against the grAl estimate | 1 | Supported | none | Medium |
| A-05 | photon number held in the circuit | 2 | Contradicted | Minor | Medium |
| A-06 | Ramsey timing | 1 | Partially Supported | Minor | High |
| A-07 | photon-number estimate | 2 | Unsupported | Major | Medium |
| B-01 | interference term observed | 1 | Supported | none | High |
| B-02 | rotating spots in the I-Q plane | 1 | Supported | none | High |
| B-03 | circle radius scales as the square root of n_w | 1 | Partially Supported | Minor | Medium |
| B-04 | spot size matches HEMT noise | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | protocol B oscillations down to n_w = 0.1 | 1 | Supported | none | High |
| C-01 | thresholds at 400 µs and 400 ms | 2 | Partially Supported | Major | High |
| C-02 | below one photon in 200 µs | 2 | Partially Supported | Major | Medium |
| C-03 | the 5 % detection criterion | 2 | Contradicted | Major | High |
| C-04 | fit function and its parameters | 1 | Contradicted | Minor | High |
| C-05 | variance scales as one over time | 1 | Supported | none | High |
| C-06 | the two protocols agree | 2 | Partially Supported | Minor | Medium |
| C-07 | protocol B independent of time | 1 | Contradicted | Minor | High |
| C-08 | dynamic range above 30 dB | 2 | Partially Supported | Minor | Medium |
| D-01 | power sensitivity | 2 | Unsupported | Major | Medium |
| D-02 | similar to single-photon detectors | 2 | Unsupported | Major | High |
| D-03 | two orders better than qubit counting | 2 | Contradicted | Major | Medium |
| D-04 | both benchmark detectors used TWPAs | 1 | Contradicted | Minor | High |
| E-01 | beyond the shot-noise limit | 3 | Unsupported | Critical | High |
| E-02 | shot-noise limit evaded in several ways | 3 | Unsupported | Critical | High |
| E-03 | contrast departs from a linear interferometer | 2 | Unsupported | Major | Medium |
| E-04 | 10 % preamplification | 2 | Partially Supported | Minor | Medium |
| E-05 | very wide scanning range | 2 | Unsupported | Minor | Medium |
| E-06 | phase detection gains a square power | 2 | Partially Supported | Minor | High |
| F-01 | auxiliary-mode sensitivity | 2 | Contradicted | Major | High |
| F-02 | trajectory in the I-Q plane | 1 | Supported | none | Medium |
| F-03 | optimum coincides with fringe contrast | 2 | Contradicted | Minor | High |
| F-04 | empirical fit and optimum position | 2 | Contradicted | Minor | High |
| F-05 | analogy with measurement-induced dephasing | 2 | Unsupported | Minor | Low |
| G-01 | operation at 100 mT | 1 | Supported | none | Medium |
| G-02 | grAl resilience in the literature | 1 | Supported | none | High |
| G-03 | sensitivity at 100 mT | 2 | Supported | none | Medium |
| G-04 | grAl lifts the field constraint | 2 | Partially Supported | Major | Medium |
| H-01 | application to dark-sector and astrophysical signals | 2 | Partially Supported | Major | Medium |
| H-02 | unknown signal phase is a simple offset | 2 | Unsupported | Major | High |
| H-03 | axion coherence time | 1 | Supported | none | Medium |
| H-04 | protocol demonstrated | 1 | Supported | none | High |
| H-05 | transfer to fermionic interferometers | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chang et al. | full_text | confirmed |
| C-002 | Théry et al. | full_text | confirmed |
| C-003 | Balembois et al. | full_text | confirmed |
| C-004 | Dixit et al. | full_text | confirmed |
| C-005 | Günzler et al. | full_text | confirmed |
| C-006 | Zapata et al. | full_text | confirmed |
| C-007 | Maleeva et al. | abstract | confirmed |
| C-008 | Cottet and Kontos, unpublished | none | unverified |
| C-009 | Lamoreaux et al. | full_text | confirmed |
| C-010 | Caves et al. | full_text | confirmed |
| C-011 | Schuster et al. | full_text | confirmed |
| C-012 | Cottet et al. | abstract | confirmed |
| C-013 | Sikivie et al. | abstract | confirmed |

## Appendix C: Limits of this review

- The published version (Phys. Rev. A) was not opened; the listing says it differs in minor ways. Some findings may be corrected there.
- Outside sources were read as arXiv preprints.
- [25] and [35] were read only in abstract and selected passages. [31] is unpublished: the support the paper takes from it (E-05 range, F-05 analogy) is unverified.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- The linear-receiver estimate, the 2π analysis and the sensitivity conversions are the reviewer's calculations and depend on stated assumptions.
- Several background references were not checked.
