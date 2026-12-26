# Phase 0: Extraction

## 1. Bibliographic header
- Title: Correlated offset charge jumps in Si/SiGe quantum dots
- Authors as printed: Brighton X. Coe, M.A. Wolfe, Owen M. Eskandari, Jared Benson, Tyler Kovach, J. Reily, A. R. Huffman, H. Ekmel Ercan, J. Corrigan, Mark Friesen, Shimon Kolkowitz, M. A. Eriksson
- Server: arXiv (cond-mat.mes-hall), arXiv:2612.35757v1, submitted 21 Dec 2026, dated December 23, 2026. 8 pages, 7 figures. Public.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.35757v1) shows only v1, no withdrawal, no journal reference. No ancillary files listed.

## 2. Abstract (verbatim)
"We report correlated jumps in the offset charges of closely spaced Si/SiGe quantum dots. We use a fiber optic feedthrough in a cryogenic refrigerator to apply laser pulses to the backside of the host silicon substrate. These bursts of 1.6 eV optical photons deposit energy in the substrate and generate free charges, simulating the effects of background environmental radiation, which has recently been found to cause correlated errors in superconducting qubits on silicon substrates. We track multiple offset charge jumps from a series of photon bursts by using active feedback to sit on the sides of quantum dot Coulomb blockade peaks. We find that photon absorption in the substrate results in discrete jumps in the offset charge, indicating that freed charges can become trapped nearby the dots. By monitoring two Coulomb charge sensors simultaneously, we show that a fraction of these trapping events result in correlated offset charge jumps on both quantum dots. Numerical simulations are consistent with a significant fraction of the charge jumps arising from trapping of individual electrons at the top semiconductor-to-oxide interface."

The listing abstract matches.

## 3. Figures, tables, equations (no tables, no numbered equations)
- Fig. 1 (p. 2): device stack, SEM with dot positions P0, B1, P1, B2, P2 (top) and PS (bottom), Coulomb oscillations before/after illumination, example Q0 traces.
- Fig. 2 (p. 2): (a) jump rate vs photons per pulse for P1, PS (lines through zero; slopes 0.13 and 0.08 s^-1 per 10^13 photons, p. 2) and mean |ΔQ0|; (b) histograms. Read at 400 dpi: rates P1 0.32±0.14, 0.61±0.10, 0.76±0.10, 0.93±0.09 and PS 0.16±0.09, 0.40±0.11, 0.52±0.09, 0.61±0.08 s^-1 at γ ≈ 1.6, 3.8, 5.7, 7.4 (×10^13); mean |ΔQ0| P1 0.12±0.01, 0.16±0.01, 0.17±0.02, 0.18±0.03 e, PS ≈ 0.09, 0.10, 0.07, 0.07 e (±0.01). Printed counts (positive/negative): P1 light 521/119, dark 77/35; PS light 322/81, dark 28/12. Error bars are not defined.
- Fig. 3 (p. 3): ΔQ0 scatter and histograms for P0, B1, P1, B2, P2 each with PS. Printed counts (positive/negative), light: P0 165/22, B1 200/24, P1 199/63, B2 160/23, P2 135/34, PS 948/163; dark: P0 28/25, B1 24/22, P1 47/47, B2 35/25, P2 15/13, PS 188/91. Coincidence quadrants with cross-talk excluded (++ / -- / mixed): P0 1/0/2, B1 5/0/7, P1 8/2/0, B2 4/0/0, P2 8/1/2.
- Fig. 4 (p. 4): (a) Poisson simulation map; (b) measured |ΔQ0| distributions with simulated curves ending at ≈0.25 e; (c) jump times after laser off with exponential (τ = 0.9 s, p. 5); inset includes the laser-on second. Read from the inset at 1600 dpi: laser-on bars ≈ 90, 81, 72, 72, 78 counts (±3 each, five 0.2 s bins, total ≈ 390±15); first dark bin ≈ 40.
- Fig. 5 (p. 6): jump-detection examples (dot B1); threshold band ±0.016 e.
- Fig. 6 (p. 6): coincidence counts vs window. Read (±5): correlated ≈ 45 at 20 ms, 65 at 40, 84 at 60, 100 at 80, 122 at 100 ms; cross-talk ≈ 120 at 20 ms, ≈ 190 at 100 ms.
- Fig. 7 (p. 7): coincidences N_C vs time shift, all pairs. Peak ≈ 39 (±1) at 0; points at |shift| of about 100–400 ms reach ≈ 13–19; far from the peak mean ≈ 3, maximum ≈ 8; secondary maximum near +10 to +11.5 s.

Values in text: photons ≈ 10^13 per 1 s pulse (p. 2); 10 s dark (p. 2); 3.1 K; 785 nm; 250 Hz bandwidth and 20 ms window (p. 3); 36 ms stability (p. 6); 600 mV thermal-cycle criterion (p. 3); cross-talk 5–10% (p. 3); correlated fraction 1.4% at 0.016 e, 3 dark coincidences (p. 4); 94% of jumps within simulated distribution; sign fraction 0.85±0.045 (light), 0.55±0.059 (dark) (p. 4); ≥20% of negative light jumps from rearrangement (p. 5); peak at 0.057 e (p. 5); range 150 nm (p. 5); 2 mV (0.04 e) → 5.7% rotation error (p. 5).

## 4. Methods as stated
- Sample: one Intel "Tunnel Falls" Si/SiGe device (triple dot), 780 µm substrate. Dots: PS (sensor channel) paired with P0, B1, P1, B2 or P2 (pp. 2–3). Abstract: "closely spaced Si/SiGe quantum dots"; Sec. I: "a Si/SiGe triple dot qubit device"; Sec. III: "five total combinations (P0:PS, B1:PS, P1:PS, B2:PS, P2:PS)"; Fig. 2 shows P1/PS; Fig. 3 shows all five; conclusion: "Si/SiGe quantum dot devices".
- Room-temperature 785 nm laser, fibre to wafer backside; 1 s pulses, 10 s dark; PI feedback on the plunger of each dot; voltage converted to e with the peak spacing.
- Jump detection by DBSCAN; coincidence window 20 ms; cross-talk removal by a line in the anti-correlated quadrants.
- Poisson simulation; two slices interpolated.
Not stated: which laser power(s) Fig. 3 and Fig. 4 use (Fig. 4b says "a single laser power"); number of pulses, total live time, number of thermal cycles; meaning of error bars; whether the window is ±20 ms or 20 ms total; the cross-talk acceptance width; simulation geometry, gate voltages, boundary conditions; how ±0.045 and ±0.059 were obtained; fit procedure for τ.

## 5. Supplementary material
None supplied and none referred to (appendices A–C are in the PDF).

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Correlated offset charge jumps occur on closely spaced dots (title, abstract). Tier 2.
2. Backside photon absorption produces discrete offset-charge jumps (abstract). Tier 1.
3. Freed substrate charges become trapped near the dots (abstract, conclusion). Tier 2.
4. Simulations are consistent with many jumps being single electrons trapped at the top semiconductor–oxide interface (abstract, conclusion). Tier 2.
5. Jumps are large enough to shift qubit operating voltages (Sec. I, conclusion). Tier 2.
6. Electrons are predominantly trapped (conclusion). Tier 2.
7. Both dots can be affected by a single charge trapping event (conclusion). Tier 2.

## 8. Open questions
- Q-1 (p. 6): Are chance coincidences subtracted from the correlated counts?
- Q-2 (p. 4): What denominator gives 1.4%?
- Q-3 (pp. 3–4): Do anti-correlated coincidences differ from what chance predicts?
- Q-4 (p. 4): Do 0.85±0.045 and 0.55±0.059 follow from Fig. 3 counts?
- Q-5 (p. 5): How is "at least 20%" derived?
- Q-6 (pp. 3, 4): Why do Fig. 4c laser-on counts differ from Fig. 3 totals?
- Q-7 (p. 6): Does Fig. 7 include cross-talk events, and why is its peak (≈39) below the Fig. 6 total at 20 ms?
- Q-8 (p. 6): Are the stated Fig. 7 elevated regions (0–1000, 1100–1200 ms) correct?
- Q-9 (p. 5): "Fig. 3(a)" cited for a simulation: should it be Fig. 4(a)?
- Q-10 (p. 4): What does "94% fit within this distribution" measure?
- Q-11 (p. 2): Does stray or scattered light reach the front surface?
- Q-12 (p. 2): What do the error bars in Fig. 2a denote?
