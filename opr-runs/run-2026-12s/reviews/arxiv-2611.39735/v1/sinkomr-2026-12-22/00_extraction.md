# Phase 0: Extraction

## 1. Bibliographic header
- **Title:** Recombination or Transport? Understanding Electronic and Ionic Processes in Perovskite Solar Cells by Combining Impedance and Light-Modulation Spectroscopies
- **Authors as printed:** Agustin O. Alvarez, Athira Shaji, Max Mundt, Biruk A. Seid, Riccardo Pallotta, Elena Mas-Marzá, Giulia Grancini, Felix Lang, Francisco Fabregat-Santiago, Bruno Ehrler
- **Server / identifier:** arXiv:2611.39735v1 (cond-mat.mtrl-sci), submitted 2026-11-29; 37 pages including Supporting Information
- **Public:** yes
- **Notices:** none on the abstract page (https://arxiv.org/abs/2611.39735v1); one version; no ancillary files listed.

## 2. Abstract (verbatim; the listing abstract matches)
"Impedance spectroscopy (IS) is widely used to investigate dynamic processes in perovskite solar cells (PSCs), but impedance alone cannot distinguish whether a process, observed as an arc in the Nyquist plot, is associated with recombination or transport. Here, we combine IS with intensity-modulated photocurrent (IMPS) and photovoltage (IMVS) spectroscopies, which modulate photogeneration, and show directly how each process changes the photocurrent and photovoltage. We apply this methodology to three different PSCs. In a PSC with a high-power conversion efficiency of 24.3%, we identify two processes (two IS arcs) as recombination: a fast electronic process and a slow ion-related process. In a PSC with non-optimized contacts, we observe the same two processes and an additional process, that we identify as a transport limitation because it produces no change in photovoltage and reduces the photocurrent. In a lower-efficiency PSC, the ion-related process, showing an inverted (inductive) IS arc, instead increases recombination. For each device, a simple equivalent circuit that explicitly includes the photogenerated current fits the three techniques simultaneously. These results show that combining IS with IMVS and IMPS resolves the ambiguity in interpreting impedance spectra and clarifies the functional roles of electronic and ionic processes in PSCs."

## 3. Figures, tables, equations
- **Eq. (1)** p. 6: Z = W/Q.
- **Fig. 1** p. 7: schematic and simulated single-process spectra and circuits. Parameters in SI S1 (p. 32): recombination RS 2.5, Rrec 10 Ω cm², C 1 µF cm⁻²; transport RS 0.5, Rrec 2, Rtr 10, Ctr 1 µF cm⁻²; aη 0.8.
- **Fig. 2** p. 13 (two-arc device): JV (Voc 1.200 V, Jsc 23.5, FF 80.8 %, PCE 24.3 %); IS arcs labelled 100 kHz, 1 Hz; IMVS 100 kHz, 1 Hz; IMPS 251 kHz, 2.51 Hz; measured to 316 mHz. IMPS high-frequency peak -Q'' data ≈ 19.9 ± 0.4 %, fit ≈ 21.7 %. JV slope at Voc ≈ 3 ± 1 Ω cm² (read from the vector panel at 600 dpi, J = 0 to 6 mA cm⁻²).
- **Fig. 3** p. 16 (non-optimized contacts): JV (1.118 V, 24.10, 72.82 %, 18.81 %); IS 200 kHz (shoulder), 12.6 kHz, 5.01 Hz; IMVS 200 kHz, 3.98 Hz; IMPS 316 kHz, 20 kHz (inverted), 5.01 Hz; measured to 1 Hz. JV slope at Voc ≈ 7 ± 1 Ω cm².
- **Fig. 4** p. 19 (inverted arc): JV (1.070 V, 20.86, 75.14 %, 16.77 %); IS 251 kHz, 251 Hz (inverted); IMVS 251 kHz, 398 Hz (inverted); IMPS 398 kHz, 158 Hz; measured to 10 Hz. IMPS inset scatter ≈ ±1 % in Q'; IMPS HF peak data ≈ 17 %, fit ≈ 18.7 %. Reconstructed IMVS (grey) reaches W' ≈ 4.25 and does not follow the measured inverted arc. JV slope at Voc ≈ 4 ± 1 Ω cm².
- **Table S1** p. 35 (Fig. 2 / Fig. 3 / Fig. 4): RS 5.47/17.27/5.42 Ω cm²; Rrec 14.0/8.2/5.7; Crec 170/141/116.3 nF cm⁻²; Rion 22.3/19.3/90; α 0.58/0.47/–; CPE 11.4/8±3 mF s^(α-1) cm⁻²; L –/–/55 mH cm²; Rtr 30.7 (Fig. 3 only); Ctr 431 nF cm⁻²; τrec 1.46/0.81/0.66 µs; τtr 13.24 µs; τion 216±41 ms / 36±33 ms / 0.57±0.08 ms; a 96/96/93 %; ηsep 74.0/34.7/78.4 %; ηcol 71.9/14.6/49.5 %; EQE_PV-Diff 51.0/4.9/36.1 %.

## 4. Methods (pp. 23-24)
- **Samples.** One device per case. Two-arc: Cs0.05(MA0.05FA0.95)0.95Pb(Br0.05I0.95)3, inverted, EDAI2–PEAI, C60/BCP/Cu, 0.06 cm². Non-optimized: same without EDAI2–PEAI, ~20 nm Cu, 0.16 cm². Lower-efficiency: Cs0.05FA0.87MA0.08PbI3, PCBM, Ag, no passivation, 0.048 cm², after shipping and storage. The abstract, results and conclusions all name these three; data are shown for all three.
- **JV.** Figs 2, 3: Potsdam, AM1.5G, 93.8 and 104.3 mW cm⁻², N2, 20 mV s⁻¹. Fig. 4: AMOLF, ~1 sun, no aperture mask.
- **Spectra.** Fluxim PAIOS at AMOLF-type setup, 465 nm LED, open circuit, 14.18 / 37.83 / 37.22 mW cm⁻². IS 20/20/10 mV; IMPS 20/20/7 %; IMVS 15/20/7 %. LED EL correction per ref. 50.
- **Fit.** "global fit" of the three spectra.
- **Unstated:** fitting software, weighting, residuals or goodness of fit, how Table S1 uncertainties were obtained; UV-vis absorptance measurement; photon-flux calibration for the small-signal measurements; frequency sweep order, repeat sweeps or stability checks; delay between JV and spectroscopy for Figs 2, 3; number of devices measured; whether JV of Figs 2, 3 was masked.

## 5. Supplementary material
SI (pp. 31-37: S1 circuits, S2 Table S1) is part of the PDF. Nothing referred to is missing.

## 6. Data and code availability
No data or code availability statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | IS alone cannot distinguish recombination from transport | Abstract | 1 |
| 2 | Two-arc device: both arcs are recombination | Abstract, §2.2 | 2 |
| 3 | The slow process there is ion-related | Abstract, §4 | 2 |
| 4 | Three-arc device: the extra process is a transport limitation | Abstract, §2.3 | 2 |
| 5 | Inverted-arc device: the low-frequency process acts on (increases) recombination | Abstract, §2.4 | 2 |
| 6 | That process is ion-related | Abstract, §4 | 2 |
| 7 | A simple circuit fits the three techniques simultaneously in each device | Abstract | 2 |
| 8 | Combining the three resolves the ambiguity and clarifies functional roles | Abstract, §4 | 2 |

## 8. Open questions
- Q-1 (pp. 23, 13-19): Are the fitted RS and Rtr consistent with the slope of the JV curves at Voc?
- Q-2 (p. 23): Were spectra taken at the Voc marked on the JV curves, given the different illumination?
- Q-3 (p. 17, 20): Can Rrec and Rion be compared between devices measured at different intensities?
- Q-4 (p. 35): Why is ηsep 34.7 % in a device with Jsc 24.1 mA cm⁻²?
- Q-5 (p. 35): How was a = 96 % measured?
- Q-6 (pp. 20, 22): Is a photocurrent reduction resolved in Fig. 4d?
- Q-7 (pp. 18-22): What shows the 0.6 ms process is ionic?
- Q-8 (p. 23): Were JV and spectra of Figs 2, 3 taken on the device in the same state?
- Q-9 (p. 35): How uncertain are the fit parameters (τion 36 ± 33 ms)?
- Q-10 (p. 23): Ref. 36 is cited for the Pavia fabrication together with 48, 49; is that intended?

No text addressed to a reviewer or an AI system was found.
