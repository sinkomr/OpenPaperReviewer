# Extraction

## 1. Bibliographic header

- Title: Quantum environment afterglow from broadband excitation spectroscopy in superconducting qubits
- Authors (as printed): J. R. Guimarães, Y. Liu, Y. Gao, Y. Haddad, A. Galicia, D. A. Volkov, J. T. Schmieder, H. Bhardwaj, M. Neis, J. Cereijo, M. Jerger, P. A. Bushev, R. Barends
- Server: arXiv:2609.31280v1 [quant-ph], submitted 25 Sep 2026 (the PDF is dated 28 September 2026). Public.
- Landing page (https://arxiv.org/abs/2609.31280v1): no correction or withdrawal notice; no journal reference. 12 pages (main text 7, supplement 5).

## 2. Abstract

"Understanding the qubit environment is central to fault-tolerant superconducting quantum computation. Characterization typically relies on relaxation, leaving excitation largely underexplored. Here, we access this information with time-resolved broadband excitation spectroscopy. The resulting qubit excitation spectrum reveals a highly structured landscape, interspersed with cold regions. Combined with postselection, this technique enables full reconstruction of the noise power spectral density (PSD) and separates quantum from classical noise. With feed-forward, it exposes long-lived two-level-systems (TLSs), whose relaxation times span tens of microseconds to milliseconds - uncovering an intrinsic link between the qubit-TLS coupling and TLS relaxation. The data suggest that the long-lived TLSs are intrinsic to the qubit environment, and can cause excitation that lasts for many qubit operation cycles. Consequently, the environment retains a memory of prior dynamics, and properties like gate fidelity become non-Markovian and protocol-dependent. The presented approach enables identifying and bypassing the hidden roadblocks formed by long-lived TLSs in fault-tolerant quantum computation."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): device image, circuit, PSD schematic.
- Fig. 2 (p. 2): (a) P1(f, Δt), 2.5–5.5 GHz, 1–1000 µs, colour 0–0.04; (b) two slices with fits (P1(∞) ≈ 0.0244 and 0.0049, read ±0.001); (c) Γ↑ (≈1–5×10² s⁻¹) and Γ↓ (≈0.7–4×10⁴ s⁻¹) with "Total", "Quantum", "Classical" curves; (d) T_eff 33 to 60 mK (±1 mK reading).
- Eq. 1 (p. 3): P1(t) = [P1(0) − P1(∞)] exp(−(Γ↑+Γ↓)t) + P1(∞).
- Fig. 3 (p. 3): (a) pump–probe sequence; (b) ΔP1(f, Δt), 3–5.5 GHz; (c) zoom 4.645–4.69 GHz; (d) two slices (peak ΔP1 ≈ 0.28 at ≈6 µs); (e) max ΔP1, threshold ≈0.08, three peaks; (f) histogram in 250 MHz bins; read bin heights 14, 16, 12, 10, 13, 13, 13, 8, 7, 3 (±0.3; sum 109), dashed "expected" line at 11.
- Eq. 2 (p. 4): D(f, T1) = D0 / (2 T1 sqrt(1 − T1min(f)/T1)). Eq. 3: g = (2/ħ)(d·E) Δ0/f. Eq. 4: Γ1,TLS = A Δ0² f, A = (1/vl⁵ + 2/vt⁵) γ²/(16π⁴ρħ).
- Fig. 4 (p. 5): (a) delayed-probe sequence; (b–d) P1(f, Δt) and slices; (e) fitted Γ1,Env (≈0.95–52 ms⁻¹) with qubit baseline Γ1 ≈ 6–15 ms⁻¹; regime bands with edges ≈0.6 and ≈80 ms⁻¹.
- Fig. S1 (p. 8): wiring. XY line: 6, 20, 10, 20 dB.
- Fig. S2 (p. 9): relaxation traces, Markovian and non-Markovian.
- Fig. S3 (p. 9): (a) instrument noise, ≈ −160 to −165 dBm/Hz below 4.6 GHz, −146 dBm/Hz above 5.2 GHz; (b) modelled Γ from instrument (≈2 s⁻¹ at 3–4.5 GHz, ≈95 s⁻¹ at 5.5 GHz), 1 K (25–100 s⁻¹), 10 mK (≈4×10²–3×10³ s⁻¹), total.
- Fig. S4 (p. 10): analytic solution against QuTiP.
- Fig. S5 (p. 11): simulated P1,max against Γ1,TLS for T1,q = 1–1000 µs; peaks read at ≈70, 30, 27, 10 ms⁻¹ (panels b–e, ±20 %) with heights ≈0.060, 0.14, 0.153, 0.21; in each panel the 1000 µs curve is ≈10 % above the 100 µs curve at the peak, and much more (up to about twice) on the slow side near 1 ms⁻¹.
- Table S1 (p. 12): E = 1e3 V/m; d = 0.5, 1 D; T_bath 20 mK; T1,q 1–1000 µs; T_φ,TLS 10, 50 ns; γ 1 eV; ρ 2000 kg/m³; vl 5800, vt 3800 m/s; Δ0 from 1e-3 f to f.
- Text values: T_eff = 38 mK (p. 3); Q = 1.6 M with Γ↓ = ω/Q (p. 10); t_interaction = 10 µs (p. 4); threshold "1σ above the mean" (p. 4); density 44 counts/GHz, D0 ≈ 1.5×10⁴⁴ J⁻¹m⁻³, 0.2 GHz⁻¹µm⁻² (p. 4); ≈2 MHz per TLS, ≈9 % of band (p. 4); 58 % with lifetimes longer than the qubit, after excluding fit errors above 50 % (p. 4).

## 4. Methods

- Sample: one flux-tunable transmon on high-resistivity Si, double-angle Manhattan junctions (p. 8). Every list of samples in abstract, results and conclusion refers to "a frequency-tunable transmon" (one).
- Setup: dilution refrigerator at 10 mK, magnetic shield, ZI SHFSG+/SHFQA/HDAWG, TWPA, flux predistortion (p. 8).
- Excitation spectroscopy: initialize by postselection, flux to f for Δt, measure; fit Eq. 1 (pp. 2–3).
- Pump–probe: feed-forward initialization, π pulse, swap for 10 µs, re-initialize, probe (Fig. 3a); reference without pump sequence subtracted (p. 4). Delayed probe varies Δt before a 10 µs swap (Fig. 4a).
- Noise model: instrument noise by spectrum analyser; coupling capacitance from Rabi amplitude; thermal noise of attenuators and cables; then one-temperature bath fitted to the rest (pp. 9–10).
- TLS counting: maximum ΔP1 per frequency, peak finding, threshold 1σ above mean.
- Left unstated: readout fidelity and error rates; postselection criterion and kept fraction; shots and repetitions; frequency steps of each map; qubit E_C, E_J, sweet spot, capacitance, T2; cable loss; measurement dates and whether the maps were taken together; the window over which mean and σ are computed; number of TLSs excluded by the 50 % cut; how Γ1,Env fits were done; fit uncertainties on T_eff and Q; the qubit frequency assumed in the Fig. S5 simulations.

## 5. Supplementary material

Supplied in the same PDF (Sections I–VIII, Figs. S1–S5, Table S1). The reference [28] placeholder "[URL will be inserted by publisher]" points to it. No ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Full PSD reconstruction (abstract), tier 2.
2. Separation of quantum from classical noise (abstract), tier 2.
3. Structured excitation spectrum with cold regions (abstract), tier 1.
4. Long-lived TLSs exposed (abstract), tier 2.
5. Relaxation times from tens of µs to ms (abstract), tier 2.
6. Frequency distribution and density consistent with the STM (introduction, summary), tier 2.
7. Intrinsic link between qubit–TLS coupling and TLS relaxation (abstract), tier 2.
8. Long-lived TLSs intrinsic to the qubit environment (abstract), tier 2.
9. Excitation lasting many operation cycles (abstract), tier 1.
10. Gate fidelity becomes non-Markovian and protocol-dependent (abstract), tier 2.
11. The approach enables identifying and bypassing these TLSs (abstract), tier 1.

## 8. Open questions

- Q-1: Do the model curves of Fig. 2c match the stated Q = 1.6 M and the Γ↓ data? (pp. 2, 10)
- Q-2: What cable loss turns the instrument noise of Fig. S3a into the rates of Fig. S3b? (p. 9)
- Q-3: Is the classical contribution ever varied experimentally? (p. 3)
- Q-4: How are readout errors and postselection handled for populations of 0.001–0.02? (p. 3)
- Q-5: How do the TLS counts change with the 1σ threshold? (p. 4)
- Q-6: How does 0.2 GHz⁻¹µm⁻² follow from 44 counts/GHz over the stated area? (p. 4)
- Q-7: How many detected TLSs have a fitted Γ1,Env? (p. 4)
- Q-8: Are Eq. 4's constants right? (p. 4)
- Q-9: Is Fig. S5 reproducible from Table S1? (p. 11)
- Q-10: Were long-lived TLSs really reported only in fluxonium before? (p. 1)
- Q-11: Do Refs. [35–38] show protocol-dependent gate performance? (p. 5)
- Q-12: Fig. S5 caption labels panels (a)–(d), the figure (b)–(e); caption says T2,TLS, Table S1 T_φ,TLS; Table S1 has T_bath 20 mK against a fitted 38 mK. Which apply? (pp. 11–12)
- No text addressed to a reviewer or an AI system was found.
