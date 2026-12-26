# Phase 0: Extraction

## 1. Bibliographic header

- Title: Quasiparticle-induced transitions in a fluxonium qubit
- Authors: Maksim Litskevich, Kesavan Manivannan, Benjamin Byrd, Pavel D. Kurilovich, Vladislav D. Kurilovich, Gianluigi Catelani, Ivan V. Pechenezhskiy
- Server: arXiv:2607.21329v2 [quant-ph], dated 13 Aug 2026 on the listing (v1 23 Jul 2026); 25 pages. Publicly available.
- Notices: none found on https://arxiv.org/abs/2607.21329v2 (checked 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim, from the listing; the PDF text agrees apart from line breaks)

"Quasiparticles are a prominent decoherence source in superconducting qubits, but their effects are notoriously difficult to isolate in fluxonium. Unlike the transmon, fluxonium is insensitive to offset charge, precluding charge-parity detection of quasiparticle tunneling. We address this challenge by measuring the excitation and de-excitation rates in a fluxonium qubit under controlled on-chip quasiparticle injection and isolating the quasiparticle-induced contribution by subtracting the background transition rates. We show that to accurately model the external magnetic flux dependence of the quasiparticle-induced transition rates, it is necessary to account for the superconducting gap asymmetry across the Josephson junctions. A comparison between theory and experiment constrains the relative quasiparticle densities in the small junction and the junction array and helps explain previously reported discrepancies between the bounds on the quasiparticle densities inferred for these two circuit elements."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): circuit, weighted matrix elements against flux, chip cross-section. Parameters EC/h = 1.086, EJ/h = 2.043, EL/h = 0.078 GHz; γ computed with δΔ/h = 1.72, kBTqp/h = 1.2 GHz.
- Eqs. (1)–(4) (pp. 2, 3, 6): Hamiltonian; three-term rate; structure factors with BCS densities of states; thermal distribution with density x_qp.
- Fig. 2 (p. 4): protocol; example at 0.5 Φ0, Vinj = 7.0 ΔAl/e, tinj = 2.0 µs: Γbg↓ 6.3, Γbg↑ 5.2, Γinj↓ 25.4, Γinj↑ 28.8 ms⁻¹.
- Fig. 3 (p. 5): spectroscopy; rates against Vinj at 0 and 0.5 Φ0, tinj = 4.0 µs. Read from the vector graphics near Vinj = 0 (uncertainty about ±0.3 ms⁻¹ from scatter): IFQ Γbg↓ 24.0, Γbg↑ 1.65; HFQ Γbg↓ 8.4, Γbg↑ 8.2 ms⁻¹.
- Fig. 4 (p. 6): (a) background, (b) post-injection, (c) ΔΓ↓, ΔΓ↑ with one-parameter fit and parameter-free excitation curve; Vinj = 5.0 ΔAl/e, tinj = 4 µs. Medians of points within ±0.03 Φ0 (read from the vector graphics): (a) IFQ Γ↓ 14.6, Γ↑ 0.84; HFQ 5.3, 5.1. (c) ΔΓ↓ 17.7 (IFQ), 19.3 (HFQ); ΔΓ↑ 11.2 (IFQ), 23.9 (HFQ); ΔΓ↑ 10.8 at 0.1 Φ0, 11.5 at 0.25 Φ0 (ms⁻¹). Fit curve ≈ 24.5 (IFQ), 20 (HFQ).
- Fig. 5 (p. 12): wiring.
- Fig. 6 (p. 14): spectroscopy of Q1–Q4.
- Fig. 7 (p. 15): rates against Vinj within ±2ΔAl/e, tinj = 1 ms.
- Fig. 8 (p. 15): T1 of Q2 against post-injection wait; reaches background by about 8 ms.
- Fig. 9 (p. 17): simplified-model fits (δΔ = 0, two densities) for Q1–Q4.
- Fig. 10 (p. 18): δΔ = 1.72 GHz fits (x_qp and Tqp free); Tqp/h 1.4, 2.1, 1.6, 1.2 GHz.
- Figs. 11, 12 (pp. 19, 20): three-level analysis. Fig. 11 rates (7.0 ΔAl/e, 2 µs): inj Γ10 25.5, Γ01 33.5, Γ20 97.4, Γ02 1.1, Γ21 43.8, Γ12 1.9 ms⁻¹. Fig. 12(b): ΔΓ02 bump of about 2 ± 1 ms⁻¹ near 0.1 Φ0; below about 1 ms⁻¹ at 0.5 Φ0.
- Figs. 13, 14 (p. 21): dispersive shifts; simulated rates from |0⟩ and |1⟩. At 0.5 Φ0: 0→1 ≈ 16, 0→2 ≈ 12, 0→3 ≈ 0, 0→4 ≈ 2 ms⁻¹.
- Figs. 15, 16 (p. 22): narrow athermal-distribution model (kBTqp/h = 0.20 GHz, δµ/δΔ = 0.81).
- Table I (p. 9): literature bounds; "This work (Q1)": x_small 4×10⁻⁷, x_array 4×10⁻⁸.
- Table II (p. 14): parameters of Q1–Q4.
- Table III (p. 17): simplified fits x_small (10⁻⁶) 2.1, 1.8, 2.0, 3.2; x_array 0.4, 0.3, 0.3, 0.3; δΔ ≠ 0 fits x_qp 3.1, 2.0, 2.0, 3.3.

## 4. Methods

Samples: four chips, each with one fluxonium (Q1–Q4) and a transmon, Al/AlOx/Al junctions (40/80 nm leads), Nb ground plane on Si, on-chip injector junction (Sec. III A, App. C, E). Main text shows Q1 only; App. H, I show Q1–Q4; the transmon used is the one on the Q1 chip (EJ/h 7.278, EC/h 0.293 GHz). Abstract speaks of "a fluxonium qubit"; App. I, J, K use all four or Q1.

Measurement: dilution refrigerator below 10 mK; OPX control; preselection in |0⟩, I or X gate, injection pulse, flux excursion to Φext for tdelay, readout at 0.5 Φ0; interleaved with and without injection; tbg_wait ≥ 0.8 ms, tinj_wait ≥ 16 ms; joint two-level fit (4 parameters) over 0–16 µs; N = 2400 repetitions in Fig. 2. Three-level fit over 0–16 µs (App. J), N = 2000.

Model: Eqs. (1)–(4); x_qp fitted to ΔΓ↓; δΔ from the ω02 feature (App. J 2) and film thickness; Tqp from transmon detailed balance (ΔΓ↑ 3, ΔΓ↓ 81 ms⁻¹).

Unstated: repetitions behind each point of Figs. 3, 4, 12; meaning of the error bars; weighting of the model fits and any uncertainty on x_qp, the density ratio, δΔ, Tqp; how Table I "This work" bounds were obtained (which T1, which flux); whether the full flux sweep was taken in one run.

## 5. Supplementary material

None referred to; appendices A–K are part of the PDF.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. QP-induced contribution is isolated by injection and background subtraction (abstract, Sec. I), tier 2.
2. Accounting for gap asymmetry is necessary to model the flux dependence (abstract), tier 2.
3. Finite δΔ reconciles the two comparable peaks without unequal densities (Sec. I, V), tier 2.
4. The comparison constrains the relative densities; ratio 1.2 (abstract, Sec. IV C), tier 2.
5. This helps explain the literature disparity between small-junction and array bounds (abstract, Sec. I, V), tier 2.
6. Gap asymmetry can strongly suppress QP-induced de-excitation in fluxonium (Sec. I, V), tier 2.

## 8. Open questions

- Q-1: Does a δΔ = 0 model with a free density ratio fit ΔΓ↓ as well as the δΔ ≠ 0 model? (pp. 7, 17)
- Q-2: How does the fitted density ratio depend on δΔ and Tqp? (p. 7)
- Q-3: Does measured ΔΓ↑ show the IFQ peak that the text says the model reproduces? (p. 7, Fig. 4c)
- Q-4: Are the quoted qubit temperatures 35 mK and 80 mK consistent with the background rates? (p. 5)
- Q-5: Does the paper's simulated leakage account for the excess ΔΓ↑ at 0.5 Φ0? (p. 21, Fig. 14)
- Q-6: Is the simulated 0→2 rate consistent with the measured one? (Figs. 12b, 14a)
- Q-7: Are Γ20, Γ21 negligible over a 16 µs window? (p. 19)
- Q-8: Do the Table I bounds for this work follow from Fig. 4(a)? (p. 9)
- Q-9: What is the uncertainty on the ω02 peak position? (p. 7, p. 20)
- Q-10: Is the recovery time shown on Q2 applicable to Q1? (p. 16)
- No text addressed to a reviewer or an AI system was seen.
