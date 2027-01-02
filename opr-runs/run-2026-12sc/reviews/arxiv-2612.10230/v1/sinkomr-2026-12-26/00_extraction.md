# Phase 0: Extraction

## Bibliographic header
- **Title:** Silicon dioxide-based Josephson junctions in superconducting qubits
- **Authors as printed:** Faranak Bahrami, Q. Rumman Rahman, Apoorv Jindal, Arjan Singh, Matthew S. Ai, Elizabeth Hedrick, Alexander M. Young, Matthew P. Bland, Ambrose Yang, Ciro Salcedo, Jocelyn Liu, Jui-Lin Niu, Alexander C. Pakpour-Tabrizi, Guangming Cheng, Nan Yao, Robert J. Cava, Andrew A. Houck, Nathalie P. de Leon
- **Server, identifier, version:** arXiv:2612.10230v1 [quant-ph], submitted 7 Dec 2026; 30 pages; public.
- **Landing page** (https://arxiv.org/abs/2612.10230v1, opened 2026-12-26): only v1 listed; no correction, concern or withdrawal notice; no ancillary files listed.

## Abstract (verbatim)
The Josephson junction employed in superconducting qubits has been almost exclusively fabricated with aluminum electrodes and aluminum oxide (Al2O3) tunnel barriers. However, it has been well-established that the amorphous native oxide of aluminum hosts two-level systems (TLSs) that pose a major challenge for scalable quantum processors based on superconducting qubits. Although average lifetimes and coherence times have gone up by an order of magnitude in recent years due to improvements in materials and fabrication, state-of-the-art qubits are still plagued by spectrally sparse, strongly coupled TLSs in the junction region, which can give rise to temporal fluctuations in qubit performance and dropouts at particular operating frequencies. Replacing aluminum oxide with an alternative dielectric that hosts fewer TLSs would enable operation of large-scale quantum processors. Here we replace the Al2O3 in the tunnel barrier and on the junction electrode surface with silicon dioxide (SiO2), which exhibits 30 times lower dielectric loss than Al2O3. Transmons fabricated with tantalum capacitors and aluminum/silicon-oxide junctions achieve millisecond-scale lifetimes and coherence times, with a maximum lifetime of 3.4 ms (quality factor Q = 2.8 × 10^7) and a maximum Hahn-echo coherence time of 1.6 ms. The average quality factor is 1.5 × 10^7 across twelve measured qubits, with the best qubit attaining an average quality factor of 2.1 × 10^7. Comparative TLS spectroscopy reveals lower spectral densities of strongly coupled TLSs in SiO2 junctions. These population differences give rise to better temporal stability of transmons that incorporate SiO2-based junctions. The integration of SiO2 as the dielectric layer in the junction is compatible with current fabrication methods used to make superconducting processors, potentially enabling rapid translation to scale.

(The listing abstract matches apart from typesetting.)

## Figures, tables, equations
- **Fig. 1 (p.7).** (a) Q_TLS,0 vs surface participation for resonators with 14 nm SiO2 (UHV e-beam, 10 points; HV PECVD, 4) and Ta2O5; inset "isolated" loss rescaled to 2.5 nm: at p = 1e-3, SiO2 line Q ≈ 1e7, Al2O3 line Q ≈ 3e5 (±30 %, read from 300 dpi crop). (b) SEM and cartoon. (c) HAADF and EDS maps: O and Si in a band where Al signal is dark; scale bar 5 nm. (d) I–V: Ic = 62 nA (Al2O3), 105 nA (SiO2); SiO2 thickness of this device not stated. (e) R0A vs SiO2 thickness, 1.5–5 nm; Al2O3 band ≈ 0.53–0.72 kΩ µm²; SiO2 at 3 nm ≈ 0.66–1.03 kΩ µm²; fit r0 = 39 ± 7 Ω µm², 2κ = 0.94 ± 0.06 nm⁻¹.
- **Fig. 2 (p.8).** (a) Q box plots, 12 qubits (qubit 4 constant near 4.7e6). (b) T2R, T2E violins vs EJ/EC (30–91). (c) T1 = 3.4 ± 0.1 ms, T2E = 1.6 ± 0.1 ms (Q1). (d) T2R = 0.66 ± 0.02 ms (Q3).
- **Fig. 3 (p.9).** (a) Γ1 maps, one Al2O3 (4.0–4.3 GHz) and one SiO2 (2.8–3.1 GHz, qubit 5). (b) density boxes, 58.1 vs 18.6 TLS/GHz. (c) coupling and half-width histograms. (d) density above threshold.
- **Fig. 4 (p.10).** (a) T1 of Q1 over 57 h (11 h gap), mean 2.52 ms. (b) Pooled CDF of Q, 51 Al2O3 [8] vs 12 SiO2; SiO2 minimum 2.99e6; Al2O3 CDF at 3e6 ≈ 0.025 (read, ±30 %).
- **Eq. 1 (p.3):** g = (p_eff/ħ) η V_zpf.
- **Table 1 (p.12).** 12 qubits: f 1.31–4.54 GHz; EC 90 or 175 MHz; T1avg (ms) 2.52, 1.93, 1.46, 0.37, 1.03, 0.92, 0.94, 0.58, 0.78, 0.83, 0.53, 0.50; Qavg (1e7) 2.1, 1.6, 1.5, 0.47, 2.0, 1.9, 1.9, 1.1, 1.9, 1.8, 1.2, 1.4; T2Ravg (ms) 0.20, 0.21, 0.37, 0.31, 0.25, 0.28, 0.15, 0.28, 0.17, 0.28, 0.13, 0.15; T2Eavg (ms) 0.82, 0.66, 0.70, 0.37, 0.64, 0.46, 0.25, 0.58, 0.09, 0.80, 0.52, 0.44; Qmax up to 3.9e7 (qubit 9). No SiO2 thickness per qubit.
- **ED Fig. 1, Eqs. 2–4, Table 2 (pp.12–14).** Resonator loss model; total measured loss UHV (4.1 ± 0.2)e-3, HV (1.4 ± 0.1)e-2; bare Ta-on-Si (11.3 ± 0.5)e-4; "isolated" SiO2 (1.1 ± 0.1)e-4 (UHV), (4.9 ± 0.4)e-4 (HV) "per 2.5 nm"; participation computed with ε = 10 for the 14 nm layers. Participation values of the SiO2 layers not listed.
- **ED Fig. 2 (p.14).** C1s XPS, PECVD vs e-beam SiO2, ratio 1.6.
- **ED Fig. 3 (p.15).** Al2p XPS of 20 nm Al + 3 nm SiO2; surface Al oxide 1.1 ± 0.1 nm; reduced χ² 24.3 → 2.4 with an intermediate species.
- **ED Fig. 4 (p.16).** Si2p: Si⁴⁺ near 104 eV; weak Si⁰ near 99 eV on Al, absent on Ta oxide.
- **ED Fig. 5, Eqs. 5–8 (pp.16–17).** Simmons/WKB fits: d_eff 0.68–0.78 nm for 2, 3, 4 nm SiO2 (AlOx control 0.75); φ_B 1.5 eV (2 nm), 2.0–2.5 (3 nm), 2.1–2.7 (4 nm); AlOx ≈ 1.9 eV.
- **ED Fig. 6 (p.17).** R0 ∝ A^-α, α = 1.41 ± 0.02 (1.5 nm), 1.44 ± 0.06 (3 nm).
- **Tables 3, 4; Eqs. 9–13 (pp.18–20).** Flux-tunable qubits 1–2 (Al2O3), 3–5 (SiO2); datasets and bands: 1: q1 4.43–4.93 GHz; 2, 3: q2 3.90–4.30; 4: q3 3.90–4.30; 5: q4 2.03–2.46; 6, 7: q5 2.80–3.10. Γbg 5.7, 3.7, 4.4, 4.6, 2.9, 2.1, 2.1 kHz.
- **Eqs. 14–17, Table 5, ED Figs. 7–8 (pp.20–22).** Density (/GHz) 69.5, 46.7 | 17.4, 21.3, 16.9; coupling (kHz/µV) 17.3, 16.9 | 28.5, 19.5, 10.8; half-width (MHz) 4.5, 4.9 | 14.2, 8.7, 2.5.
- **ED Fig. 9 (p.23).** RGA scans, not from the runs of the studied qubits.
- **Eqs. 18–21, ED Fig. 10, Table 6 (pp.23–25).** Collision-rate ratio Al2O3/SiO2 1.7, 2.2, 4.0 at 0.37, 1, 2 kHz/µV².
- **ED Fig. 11 (p.26).** Fixed-frequency Stark spectroscopy, 3 + 3 qubits: density 246 vs 151 TLS/GHz; coupling 3.8 vs 5.8 kHz; linewidth 0.51 vs 1.7 MHz.
- **ED Fig. 12 (p.27).** CDFs including 14 "reduced-Al2O3" qubits [11]: minimum Q 3.08e6, pooled CDF close to SiO2.
- **ED Figs. 13–15 (pp.28–30).** Wiring.

## Methods (pp.11, 13, 18)
- Ta on Si (650 °C, ~200 nm), Cl2 etch; piranha, 40 % KOH/IPA 60 °C, 4.9 % HF, UHV anneal 250 °C 16 h.
- Junctions: Ar mill; 20 nm Al at 50°; SiO2 1.5–3 nm; **15 min, 50 mbar O2**; 50 nm Al; 3 nm SiO2; **20 min, 10 mbar O2**; acetone liftoff; ≤10 h exposure for qubit devices.
- Resonators: BOE, then 14 nm SiO2 (UHV e-beam or HV PECVD).
- TLS: Lorentzian fits by maximum likelihood, BIC; common height cutoff 0.37 kHz/µV² (5th percentile).
- Sample lists: abstract "twelve measured qubits"; results: 12 fixed-frequency, 5 flux-tunable (2 Al2O3, 3 SiO2), 14 resonators; SI: 6 SiO2 + 3 Al2O3 transport junctions, 6 fixed-frequency TLS qubits, 51 + 14 comparison qubits. Conclusion gives no list.
- **Not stated:** SiO2 thickness of each qubit and of the Fig. 1b–d devices; chip and run assignment of the 12 qubits and 6 fixed-frequency TLS qubits; Al2O3 control recipe; dates of Al2O3 and SiO2 runs; participation ratios of SiO2 layers; the Al2O3 loss value used for the factor 30; sampling weights of the pooled CDF.

## Supplementary material
Extended Data and Supplementary Information are inside the PDF; nothing referred to is missing. Ref. [11] ("manuscript in preparation") supplies the reduced-Al2O3 and Ta2O5 data and is not available.

## Data and code availability
"available from the corresponding author upon reasonable request" (both).

## Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Al2O3 replaced by SiO2 in barrier and on electrodes | Abstract | 3 |
| 2 | SiO2 has 30× lower dielectric loss than Al2O3 | Abstract | 2 |
| 3 | ms-scale T1 and T2E; maxima 3.4 ms, 1.6 ms | Abstract | 2 |
| 4 | Average Q 1.5e7 over 12 qubits | Abstract | 2 |
| 5 | Best qubit average Q 2.1e7 | Abstract | 2 |
| 6 | Lower density of strongly coupled TLSs in SiO2 junctions | Abstract | 2 |
| 7 | These differences give better temporal stability | Abstract | 2 |
| 8 | Compatible with current fabrication | Abstract | 1 |

## Open questions
- Q-1: Does an AlOx layer remain in the barrier after SiO2 plus 50 mbar oxidation (p.11, p.15)?
- Q-2: Why is R0A so weakly dependent on SiO2 thickness, and d_eff independent of it (p.2, p.16)?
- Q-3: Why does R0 scale as A^-1.4 (p.17) when Fig. 1e compares R0A across areas?
- Q-4: How was 1.1e-4 per 2.5 nm obtained from 4.1e-3 total for 14 nm (p.13)?
- Q-5: Does Table 1 give average T1 = 0.86 ms (p.2, p.12)?
- Q-6: Is the Al2O3 comparator of Fig. 4b matched in junction vacuum, capacitor processing and time (p.3)?
- Q-7: Are fixed-frequency linewidths "comparable" (p.3 vs p.26)?
- Q-8: Does the oxidation step get replaced, as p.3 says, when p.11 keeps two?
- Q-9: Do refs [6], [26] say what they are cited for (pp.1, 3)?
- Q-10: How many Al2O3 flux-tunable chips and runs are there (p.23)?
- Q-11: Is the PECVD/e-beam loss difference due to hydrocarbons (p.14)?

No text addressed to a reviewer or AI system was found in the text or figure captions.
