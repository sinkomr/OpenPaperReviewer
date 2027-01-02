# Phase 0: Extraction

## 1. Bibliographic header

- Title: Tunable responsivity and bandwidth in microwave kinetic inductance detectors via readout current nonlinearity
- Authors as printed: M. Rouble, J. Montgomery, S. Savchyn, G. Smecher; P. Day; M. Dobbs
- Server: arXiv (cond-mat.supr-con; astro-ph.IM), arXiv:2607.09178v2, submitted 2026-08-26 (v1 2026-07-10); PDF dated August 28, 2026; 13 pages, 9 figures
- Publicly available: yes
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2607.09178v2). No ancillary files listed.

## 2. Abstract (PDF)

"Microwave Kinetic Inductance Detectors (MKIDs) are generally read out with microwave readout tones of high enough amplitude to adequately raise the signal above the noise contribution of the first-stage amplifier. At high readout power, the detector's resonant frequency is altered as a result of the dependence of the kinetic inductance on the internally circulating microwave current. With the tone placed below the resonance frequency, the nonlinear frequency shift results in a positive feedback effect that can significantly enhance the responsivity of the detector, to both optical and microwave power. We report an order of magnitude enhancement in optical response by tuning the readout power and frequency to close to the resonator's bifurcation point. A corresponding decrease in the bandwidth of the resonator is observed under these conditions. We show that the strength of the feedback effect can be easily selected by adjusting the excitation, and provide a map of possible operational states. Operation of MKIDs in this mode could be used to improve sensitivity when non-intrinsic noise sources are significant."

The arXiv listing differs in wording: "high enough amplitude to adequately suppress the noise contribution of the first-stage amplifier"; "resonant frequency"; "We report a factor of 10 enhancement in optical response"; "a map of possible operational states to do so."

## 3. Figures, tables, equations

- Fig. 1 (p. 3): readout chain, array photo, resonator rendering (TiN hairpin inductor, Nb/NbN parallel-plate capacitors), box with short-wave IR LED; 100 mK.
- Fig. 2 (p. 4): three-port model of the side-coupled resonator.
- Fig. 3 (p. 4): measured power sweeps of one resonator at Qr·x0 = -0.3, -0.5, -0.8, -0.9, -1.0, -1.2 lw, up and down, with model curves (grey dotted). Read from a 300 dpi crop: hysteresis at -1.0 and -1.2; at -1.2 up jump at Pg/Pg,c ≈ 1.95 ± 0.05, down jump ≈ 1.45 ± 0.05.
- Fig. 4 (p. 6): calculated optical and readout responsivity, feedback factor, detuning, at Qr·x0 = x0,c - 0.2, x0,c, x0,c + 0.1; β = 20 (placeholder).
- Fig. 5 (p. 7): calculated τr/τr,0 for the same three offsets.
- Fig. 6 (p. 8): calculated maps of τr and Rx in (x0, Pg).
- Fig. 7 (p. 8): maps in (Qr·x, Qr·xr): calculated up, calculated down, and measured (up sweeps, five resonators, inverse-variance weighted mean). Measured Rx/Rx,0 colour scale reaches ≈ 15; the largest cells lie near Qr·x ≈ -0.3, Qr·xr ≈ -0.55 ± 0.1. Caption: "Rx/Rx,0 = 16 ± 4" with "τr/τr,0 = 17 ± 4".
- Fig. 8 (p. 9): measured Sxx for one MKID at Qr·xr = -0.20, -0.45, -0.51 (Qr·x ≃ -0.4), with single-pole fits labelled τr ≃ 0.08, 0.5, 2 ms; LED line at 37 Hz; inset of shifted resonances. Read from a 300 dpi crop (reading ±30 % in Sxx): fit plateaus ≈ 4.5e-17, 1.2e-15, 2e-14 1/Hz; data near 10 Hz at -0.51 ≈ 1.3e-14, below its fit; 37 Hz peaks ≈ 2.4e-16, 4e-15, 6e-14 1/Hz; floors beside the peak ≈ 5.5e-17, 1.2e-15, 1.3e-14; near 8 kHz ≈ 1.2e-17 (black) and 5e-18 (other two).
- Fig. 9 (p. 12): numerical trajectories of Eq. B15 at the critical point.
- Eqs. 1-7 (pp. 2-4): resonator transmission, nonlinear inductance, steady state. Eqs. 8-11 (pp. 4-5): critical point x0,c = (√3/2Qr)K/|K|, xc = (1/2√3 Qr)K/|K|, nph,c, Pg,c. Eqs. 12-19 (pp. 5-6): small-signal responsivity, feedback factor; Eq. 19: ratio at x = 0 = (1 - 2 Qr E β^-1)/(1 - E), β = δx0/δQi^-1. Eqs. 20-22 (pp. 6-7): eigenvalues. Appendices A, B (pp. 11-13).
- No tables.

## 4. Methods

- Samples: "A number of arrays and test devices were studied ... using either aluminum or titanium nitride"; "all experimental results presented within this work are measurements of a single test array", about 300 hybrid-metal lumped-element resonators, TiN hairpin inductors, NbN-capped Nb capacitors (p. 2). Data shown: one resonator (Fig. 3), five resonators (Fig. 7), one "representative" MKID (Fig. 8). The abstract and conclusion name no sample.
- Setup: CRS board tones, attenuators, cryogenic LNA, two warm amplifiers; BlueFors LD250S at 100 mK; short-wave IR LED in the box (p. 2, Fig. 1).
- Unstated: resonant frequencies, Qr, Qc, Qi, K or E*, Tc and film thickness; readout powers; optical load and LED drive; how S21 is converted to x in the driven state; how the measured Rx and τr in Fig. 7 are obtained and normalised; what "operably stable" means and how many detectors met it at each point; how the five detectors and the Fig. 8 detector were chosen; fit range and model for Fig. 8; meaning of the ± values; acquisition length.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Positive feedback with the tone below resonance can enhance responsivity to optical and microwave power (abstract). Tier 1.
2. Order-of-magnitude enhancement in optical response near bifurcation (abstract). Tier 2.
3. Corresponding decrease in bandwidth (abstract). Tier 1.
4. Feedback strength easily selected; map of operational states (abstract). Tier 2.
5. Could improve sensitivity when non-intrinsic noise is significant (abstract). Tier 2.

## 8. Open questions

- Q-1 How are Rx/Rx,0 and τr/τr,0 in the measured panel of Fig. 7 obtained? (p. 8)
- Q-2 Is 16 ± 4 the maximum over grid cells, and what does ± 4 describe? (p. 8)
- Q-3 Does Eq. 19 give enhancement or suppression for smaller β? (p. 6)
- Q-4 Is the low-power roll-off set by the quasiparticle lifetime, given no Qr or ω0? (p. 9)
- Q-5 Does Appendix B's chain B4, B7, B9 close, factor by factor? (pp. 11-12)
- Q-6 Caption of Fig. 8 says x0,c < x0 < 0; Qr·x ≃ -0.4 with Qr·xr = -0.51 gives Qr·x0 ≈ -0.91, beyond -0.87. (p. 9)
- Q-7 No curves of the model on Fig. 8: is the "laboratory verification" quantitative? (p. 10)
- Q-8 Are the data for the other devices, "consistent", or the dissipative response, shown anywhere? (pp. 2, 3)
- Q-9 Which improvements "have been reported" in the nonlinear regime? No citation at that sentence. (p. 1)
