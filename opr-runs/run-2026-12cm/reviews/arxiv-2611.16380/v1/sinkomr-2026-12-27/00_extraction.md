# 00 Extraction

## 1. Bibliographic header

- Title: Dynamic Tunneling a Prior Phenomenon to Intermediate Resistive States in Defect Engineered Mn-SrTiO3 RRAM Devices
- Authors as printed: Gowtham Velpandi, Ishaan Tushir, Durairaj Murugan, Thanumalayaperumal Thirunavukarasu, Ranjith Ramadurai
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2611.16380v1, submitted 12 Nov 2026. Publicly available, CC BY 4.0.
- Notices: none found on https://arxiv.org/abs/2611.16380v1 (read 2026-12-27). No ancillary files listed.
- Pages: 36, supporting information on pp. 31-36.

## 2. Abstract (verbatim, from the PDF, pp. 1-2)

"Resistive random-access memory devices work under the principle of resistive switching from high resistive state to low resistive state under applied electric field. In this work, 2%Mn doped SrTiO3, devices were fabricated using PLD in which, the defects are engineered such that the conducting filament formation is expected to have two oppositely charged defects: a) presence of Mn3+ dopants, giving rise to a negatively charged Mn'Ti and b) single and double positive oxygen vacancies. This process of two filaments emanating from both the electrodes has shown enhancement in the resistive switching characteristics aiding in forming-free switching that exhibits over 102 as ON/OFF ratio with a memory retention beyond 103 seconds at a low read voltage of 0.1V. All devices demonstrated a stable bipolar resistive switching dominated by conduction filament formation resulting from a synergic effect of oxygen vacancies and the varying oxidation states of Mn based negative defects that propagates toward each other under bias. The formation of defect-based filaments and the lateral segregation of defects around the surface of the bias electrode was evidently observed using x-ray photoelectron spectroscopy of the devices before and after switching. A dynamic tunnelling process is observed as an intermediate process before the conduction filament forms in the SET region and following the snapping in the RESET region. Conduction filaments being heavily doped localizes conduction pathways with a small finite tunnelling barrier gap that are instantaneously formed and ruptures during switching cycles. The dynamic tunnelling behavior gives rise to a tiny spike in current and is observed at the intermediate resistive states which are potential for multi-state usage of these devices. Overall, Mn:STO devices of varying thicknesses show promising retention features and defect engineering offers control over single and/or multi-states memory."

The arXiv listing differs in places: it prints "a negatively charged Mn and Ti" and "The formation of defect-based filaments around the bias electrode was evidently observed using XPS" (no "lateral segregation").

## 3. Figures, tables, equations

- Fig. 1 (p.6): cross-section SEM (450, 870 nm), EDX maps, XRR of 25 and 54 nm with fits. XRR: weak oscillations on the 25 nm trace up to about 2θ = 3°; the 54 nm trace shows oscillations only below about 1.5°.
- Fig. 2 (p.9): I-V, 1st and 1000th cycle, 25 ("SMTO27"), 110, 870 nm; (d-f) zooms of set/reset features. Low-bias HRS/LRS ratios read from (a-c) at ±0.2 to ±0.5 V: about 10 to 130, mostly 20 to 90 (log-axis reading uncertainty about ±30%).
- Fig. 3 (p.13): XPS. (a-c) STO25 pristine; (e-h) SMTO25 pristine, (h) Mn 2p unfitted noise; (i-p) after switching; (d) Vo··/Oo ratio: STO 0.50, SMTO25 0.49 before and 0.86 after, SMTO220 1.88 after (±0.03).
- Fig. 4 (p.16): model sketch; simulation vs experiment for 25 nm; zoom of set.
- Fig. 5 (p.20): simulated set windows. Fig. 6 (p.21): simulated thickness and g_tun variation. Fig. 7 (p.23): schematic.
- Fig. 8 (p.24): retention to 1000 s at 0.1 V, six thicknesses; labelled ON/OFF 75, 75, 80, 120, 110, 110.
- Fig. S1 (p.32): thickness vs pulses. Fig. S2 (p.33): GIXRD. Fig. S3 (p.33): I-V of panels labelled SMTO54, SMTO220, SMTO450; caption says 54, 110, 870 nm.
- Table S1 (pp.33-34): XPS binding energies. Table S2 (pp.34-35): model parameters (g_tun 0.80 nm; α 0.5; m 1.47e4, 1.50e4; φ, κ 0.20 eV, 1.619 nm^-1; m* 1.8 and 1.6 me; Nd 4.92e21; Na 6.03e21, 1.04e22 cm^-3; ξa 0.657 eV for both; Rs 77.9, 14.30 Ω; Vpeak "placed at measured bias" -0.805, -1.083 V).
- Fig. S4, S5 (p.36): reset voltage and HRS; set voltage and LRS, vs thickness. HRS at 0.1 V: about 5.8k, 1.35k, 2.55k, 2.4k, 8.7k, 12.1k Ω for 25 to 870 nm; LRS about 63, 27, 32, 20, 170, 65 Ω (±10%).
- Eqs. 1-4 (pp.17-18): degeneracy energy, peak voltage, gap dynamics. Eqs. 5-8 (p.19): currents. Eqs. 9-11 (pp.20-21): set voltage and tunnelling window.

## 4. Methods

- Target: 2% Mn-doped SrTiO3 by solid state reaction (p.32). PLD: KrF 248 nm, 5 Hz, 300 mJ, 4 cm, 650 °C, 10 mTorr, Pt/Si; 25 to 870 nm (p.5). Pt top electrode 20 nm, 500 µm diameter, e-beam (p.5).
- Electrical: Lake Shore probe station, tungsten tips 25 µm radius, Keithley 2450, "DC voltage pulse with a pulse width of 2ms", 0 → -2 → 0 → +2 → 0 V (p.8). Retention: 1e3 s at 0.1 V.
- Samples listed: SMTO25, 54, 110, 220, 450, 870 (Fig. 8, Fig. S1); STO25 pristine for XPS only. XPS data: STO25, SMTO25, SMTO220.
- Not stated: number of devices per thickness, compliance current in experiment (0.1 A appears as I_comp in Table S2), voltage step and hold time, sweep-rate units, XPS source, spot size, pass energy, charge reference, fit constraints, ambient gas of the PLD (O2 not stated), GIXRD incidence angle, code.

## 5. Supplementary material

Supplied within the PDF (pp.31-36). Nothing referred to is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Defect engineering gives two oppositely charged defects (abstract) - tier 2.
2. Forming-free bipolar switching (abstract, conclusions) - tier 1.
3. ON/OFF over 1e2 (abstract, conclusions) - tier 2.
4. Endurance over 1e3 cycles (conclusions) - tier 2.
5. Retention beyond 1e3 s (abstract) - tier 1.
6. Two filaments enhance switching (abstract) - tier 2.
7. Filaments and lateral segregation observed by XPS (abstract) - tier 3.
8. Filaments comprise Mn'Ti and oxygen vacancies (conclusions) - tier 3.
9. Current spikes at intermediate states (abstract) - tier 2.
10. Spikes are dynamic tunnelling in SET (abstract) - tier 3.
11. Tunnelling also after snapping in RESET (abstract) - tier 3.
12. Simulation reproduces experiment and indicates tunnelling (conclusions) - tier 2.
13. Multi-state control through defect engineering (abstract) - tier 3.

## 8. Open questions

- Q-1 Do the plotted data give ON/OFF above 100? (pp.9, 24)
- Q-2 Is any endurance series shown beyond two cycles? (p.9)
- Q-3 Does a Mn 2p signal exist in the as-grown film? (p.13)
- Q-4 Do the Mn and Sr fits respect spin-orbit area ratios? (p.13)
- Q-5 Does Fig. 3d follow from the fitted areas in Fig. 3k? (p.13)
- Q-6 Ti2O3 is invoked while the Ti spectrum is said to be unchanged: which holds? (pp.14, 15, 17)
- Q-7 Which defect is donor and which acceptor? (p.3 vs p.17)
- Q-8 Mn accumulates at the bottom (p.10) or top (p.14) electrode? (Phase 7: not in itself inconsistent, since each sweep ends at positive top bias.)
- Q-9 Do simulation and experiment agree to 0.4%? (pp.16, 20)
- Q-10 Do Eqs. 7-8 with Table S2 reproduce the curve? (pp.19, 34)
- Q-11 g_tun 0.6 nm (p.19, Fig. 6 caption) or 0.80 nm (Table S2)?
- Q-12 Is the sample "SMTO27" the 25 nm film? (Figs. 2, 8)
- Q-13 Which thicknesses are shown in Fig. S3? (p.33)
- Q-14 Is the Pt top electrode's lateral resistance or the probe contact part of the 14-60 Ω LRS? (p.9)
No text addressed to a reviewer or AI system was found.
