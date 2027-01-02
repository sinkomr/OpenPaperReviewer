# Phase 0: Extraction

## 1. Bibliographic header

- Title: Evidence for a low-gap component in compressively stressed niobium thin films
- Authors (as printed): J. T. Paustian, Maciej Olszewski, Kiichi Okubo, Lingda Kong, B. L. T. Plourde, Ethan G. Arnault, Caleb W. Fink, Valla Fatemi, Ivan V. Pechenezhskiy
- Server: arXiv:2609.26714v1 [quant-ph], submitted 22 Sep 2026 (PDF dated September 23, 2026). 15 pages; main text pp. 1-7, Appendices A-I pp. 7-13, references pp. 14-15.
- Publicly available: yes. Landing page https://arxiv.org/abs/2609.26714v1: only v1 in the submission history; no withdrawal, correction or retraction notice seen.
- Scope check (batch): the paper reports new measurements (wafer stress, XRD, dc transport, microwave resonators), so it is in scope.
- No text addressed to a reviewer or an AI system was found.

## 2. Abstract (verbatim; the listing matches)

"We investigate the microwave response of sputtered Nb films as a function of biaxial film stress. Although transport measurements show nearly identical superconducting transition temperatures (9.0 ± 0.2 K) and residual resistance ratios across the stress series, microwave resonators fabricated from highly compressive films exhibit enhanced temperature-dependent loss and larger frequency shifts. A conventional single-phase Mattis–Bardeen description yields an effective critical temperature of 2.4 ± 0.2 K, approximately a factor of four below the value obtained from transport measurements. We show that the data are instead consistent with the presence of an additional low-gap component whose contribution increases with compressive stress. These results show that conventional transport measurements can overlook stress-dependent low-energy excitations that strongly influence microwave performance."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) wafer deflection map of the -542 MPa film, range about ±1.5 µm, and resonator layout; (b) XRD Nb(110) 2θ0 vs stress, about 38.03° near -980 MPa to 38.42° near +100 MPa (±0.01°), linear fit slope 0.50 ± 0.04 °/GPa (p. 10); (c) Tc (about 8.75-9.25 K, bars about ±0.25 K) and RRR (about 2.9-5.3, bars about ±0.4) vs stress. Averages Tc 9.0 ± 0.2 K, RRR 4.0 ± 0.6 (p. 2).
- Fig. 2 (p. 3): resonator-averaged 1/Qi and Δf/f vs T, 100 mK to 1 K, five films. Read from panel: -737 MPa 1/Qi ≈ 0.9-1.2e-5, nearly flat; -542 MPa rises from ≈4e-7 (400 mK) to ≈1.8e-6 (1 K); -371 ≈1.5-2.3e-7; -56 and +100 ≈3.5-4.6e-7, flat. Δf/f at 900 mK: -737 ≈ -11.5 ppm, -542 ≈ -6.5 ppm, other three ≈ +0.5 to +0.8 ppm.
- Fig. 3 (p. 4): per-resonator Qi and Δf/f vs T with two-component fits. Stress labels -737±72, -542±56, -371±33, -56±47, 100±77 MPa. Tc2nd = 2.4 ± 0.2 K from loss fit.
- Fig. 4 (p. 6): A2nd (loss amplitude) and B2nd (reactive amplitude) vs stress. Read from panel (±10%): A2nd = 6.0e-4, 2.3e-4, 3.1e-6, 3.6e-6, 2.3e-6; B2nd = 2.0e-4, 1.7e-4, 5.9e-6, 7.2e-6, 9.7e-6 (order: -737, -542, -371, -56, +100). Field-cooled -542 (diamond): A ≈ 2.8e-4, B ≈ 1.2e-4. Vertical bars: spread over the loss-allowed Tc2nd range.
- Table S1 (p. 8): 11 sputter recipes (Ar pressure, throw, thickness, stress -982 ± 82 to 100 ± 77 MPa). Resonator films: 2 mTorr/70 mm/65 nm (-737 ± 72); 6/30/65 (-542 ± 56); 6/70/65 (-371 ± 33); 10/70/65 (-56 ± 47); 2/250/60 (+100 ± 77; 70 sccm; other sputter system, p. 7).
- Fig. S1 (p. 8): tile-wise stress of one wafer. Fig. S2 (p. 9): XRD two-peak Voigt fit of the -737 MPa film, secondary peak near 38.7-38.8°. Fig. S3 (p. 10): setup. Fig. S4 (p. 11): photon number vs T (≈1e3 for -737, ≈4e4 to 1.5e5 others). Fig. S5 (p. 12): 1/Qi vs photon number. Fig. S6 (p. 13): TLS saturation factor during T sweeps (≈0.34 for -542, ≈0.02-0.07 others) and collapse. Fig. S7 (p. 13): -542 film field-cooled in 300 µT, Qi ≈ 0.12-0.2e6, Δf/f to -11 ppm.
- Eqs. (1)-(7) (pp. 4-5): two-component conductivity; loss = δ0 + A_TLS·tanh(hf/2kBT) + A2nd·σ1/σ2(Tc2nd); Δf/f = B_TLS·ΔhTLS + B2nd·kQP with kQP = (1/2)(σ2(T)/σ2(Tref) - 1). (B1)-(B2) Stoney; (C1)-(C6) Poisson likelihood and AIC; (E1) photon number; (F1)-(F2) TLS saturation, β = 0.5 fixed; (G1)-(G2) approximate Mattis-Bardeen, Δ(0) = 1.764 kBTc; (I1) thermal stress.

## 4. Methods (as stated)

- Samples as listed in different places. Abstract: "sputtered Nb films ... across the stress series". Introduction (p. 1): "films spanning a nearly 1-GPa range of intrinsic biaxial stress". p. 2: devices "with eight quarter-wave CPW resonators on each chip spanning the 4.2–6.3 GHz frequency range". p. 3: "for the five film stresses investigated" (p. 5). Appendix A (p. 7): "We tested 11 sputter recipes ... We selected five sputter recipes to fabricate resonators". Appendix C: XRD on "the first 10 wafers listed in Table S1". Appendix D: one extra -371 MPa chip without Al stitch bonds. Appendix H: one -542 MPa chip field-cooled. Conclusion (p. 6): "Highly compressive films".
- Figures show data for: Fig. 1b,c about 10-11 films; Figs. 2-4, S4-S6 the five resonator films; Fig. 3 plots 3, 4, 3, 4, 3 resonators (of eight per chip).
- Stress: KLA P16+ profiler on separate companion wafers (no HF dip), Stoney relation, Es/(1-νs) = 180.3 GPa, ts = 525 µm; room temperature.
- Transport: four-probe, PPMS to 1.8 K, on the companion films.
- XRD: Rigaku SmartLab, Cu Kα, Ge(220) 2-bounce; Poisson likelihood; 1 vs 2 Voigt peaks with shared widths; AIC.
- Fabrication: HF dip, sputter (AJA; +100 MPa film at CCMR), photolithography, BCl3/Cl2/Ar ICP etch, AZ300T strip; Al wire bonds including ground-plane stitching.
- Microwave: ADR, base 70 mK; VNA; circle fit of inverse transmission; power sweeps at 100 mK; temperature sweeps 100 mK-3 K, analysis below 1 K; Cryoperm shield.
- Fits: loss of all resonators simultaneously with common Tc2nd and sample amplitudes; then frequency with Tc2nd fixed; uncertainty from likelihood profile (Tc2nd).
- Unstated: number of resonators measured/excluded per chip and why; number of chips per recipe; fit values of δ0, A_TLS, B_TLS; goodness of fit; weighting and origin of error bars on Qi and Δf/f; how A2nd depends on the Tc2nd interval; individual XRD ΔAIC values and second-peak positions; Al-bond-free device data.

## 5. Supplementary material

Appendices A-I are in the PDF. No ancillary files on the arXiv listing; the main text refers to nothing outside the PDF. Data "not shown": field-cooling frequency offsets (p. 12) and the unstitched-device fit (p. 10).

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | dc Tc (9.0 ± 0.2 K) and RRR nearly identical across stress | abstract; p. 2 | 1 |
| H2 | Highly compressive films show enhanced T-dependent loss and larger frequency shifts | abstract; p. 3 | 2 |
| H3 | Single-phase Mattis-Bardeen gives effective Tc 2.4 ± 0.2 K | abstract; p. 5 | 2 |
| H4 | Data consistent with an additional low-gap component whose contribution increases with compressive stress | abstract; pp. 4-6 | 2 |
| H5 | One common Tc2nd describes loss and frequency across the whole series | p. 5 | 2 |
| H6 | A2nd and B2nd increase strongly with compressive stress and follow similar dependences | Fig. 4; p. 5 | 2 |
| H7 | Transport metrics are insufficient predictors of microwave performance | abstract; p. 7 | 2 |
| H8 | Anomalous thermal response not explained by trapped vortices | p. 6; Appendix H | 2 |

## 8. Open questions

- Q-1: Eq. (1) with Eqs. (4), (7) implies A2nd and B2nd are the same participation factor; why do they differ by factors from about 0.25 to 3 (Fig. 4)? (p. 6)
- Q-2: Do the loss data of the -371, -56 and +100 MPa films, which show no upturn (Fig. 2a), constrain A2nd or Tc2nd at all? (pp. 3-6)
- Q-3: Which films determine the common Tc2nd? (p. 5)
- Q-4: Was the no-stitch-bond control done on a film that shows the anomaly? It used the -371 MPa wafer. (p. 10)
- Q-5: Can stress be separated from pressure, throw distance, thickness and sputter system with one recipe per stress? (p. 8)
- Q-6: The -737 MPa film has a temperature-independent loss about 20-60 times higher; is this the same mechanism? (pp. 3, 5)
- Q-7: Do two-peak XRD preferences occur also for films with no anomaly? (p. 9)
- Q-8: Saturation factor about 0.34 for -542 MPa vs "substantially suppressed"; "5-35%" vs values near 2% in Fig. S6a. (pp. 11, 13)
- Q-9: The bcc-Nb bounds 2.2e-6 and 1.4e-3 are given for 100-900 mK while data extend to 1 K; are they right? (p. 5)
- Q-10: Where is the "conventional single-phase" fit the abstract reports, and how does it differ from the two-component fit? (abstract; p. 5)
- Q-11: Does Ref. [22] predict Tc ≈ 2.3 K for ω-Nb, and does it call it a normal metal possibility? (p. 6)
