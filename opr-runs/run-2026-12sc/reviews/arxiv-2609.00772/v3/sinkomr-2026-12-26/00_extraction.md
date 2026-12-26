# Extraction

## 1. Bibliographic header

- Title: Superconducting Flux Memory for Cryogenic Applications
- Authors as printed: "Northrop Grumman Microelectronics Design and Applications*"; footnote (alphabetical): Gregory R. Boyd, Jeremy Clark, Mark Covington, David G. Ferguson, Aref Fouladi, Keith D. Hillaire, Moe Khalil, John McFarland, Aaron Pesetski, Anthony J. Przybysz, John X. Przybysz, Sambarta Rakshit, Aruna N. Ramanayaka, Brian Sears, Robert Smith, Colin Stack, Robert M. Young, Tony X. Zhou
- Server: arXiv (quant-ph), arXiv:2609.00772v3, submitted 1 Sep 2026, v3 of 8 Sep 2026. Public.
- Landing page https://arxiv.org/abs/2609.00772v3 (opened in this run): no withdrawal, correction or retraction notice; no ancillary files.

## 2. Abstract (verbatim, from the paper)

"We report the development of flux memory for use with superconducting circuits. This technology stores persistent currents in superconducting loops on chip to be used to provide flux biasing for superconducting circuits, like qubits. We developed three types of flux memory and draw comparisons among them for circuit design. We demonstrate the utility of flux memory by using an in-situ flux detector and characterize each approach and further demonstrate that once flux is set in a memory cell, benchtop DC control sources can be powered off, leaving the on-chip flux bias in place. We propose that flux memory can be arranged in a two-dimensional configuration to multiplex control signals and reduce how line counts scale (N² devices → 2N control lines), and our experimental results pave the path to the proposed scalability. We demonstrate the use of flux memory to flux bias a transmon qubit and show the tunability of the qubit state to a target frequency which remained stable on chip for 20 hours."

The arXiv listing abstract differs only in typography.

## 3. Figures, tables and equations

- Fig. 1 (p.2): schematics of the cell symbol, SJJ, flux lock, htron.
- Fig. 2 (p.3): schematic of the proposed N×N addressing grid.
- Table 1 (p.4): design and experimental step (mΦ0): SJJ 5.2 / 4.63; flux lock 22.5 / 20.8; htron 62.5 / 43.8. Caption: within 10% (JJ) and 30% (cryotron); kinetic inductance not simulated.
- p.4: N < β/2π; barrier expression ΔE_N ≈ (2Φ0Ic/2π)(1 − NΦ0/Ic)^(3/2).
- Eq. (1) (p.5): Φmax = N·(Mc/Lload)·Φ0. Eq. (2) (p.6): I_Δ = Φdevice/Mc.
- Fig. 3 (p.5): SPICE response-drive curves, two SJJ variants; no parameters.
- Fig. 4 (p.6): tunable-resonator flux detector.
- Fig. 5 (p.7): SJJ, detector flux against α current. (a) forward: −0.02 Φ0 at 0 mA to a plateau about −0.17 Φ0 above 0.6 mA, step of about 0.02 near 1.75 mA. (b) reverse: straight lines, spacing alternately about 0.54 and 0.46 Φ0; at 0 mA the visible dip is at 0.01 ± 0.02 Φ0 (read from the embedded image).
- Fig. 6 (p.8): transmon frequency against memory-setting current (0-200 µA; 9.45 → 10.2 → 9.5 GHz, flat above about 110 µA) and against room-temperature bias (6-10.1 GHz).
- Fig. 7 (p.8): (a) staircase 9.557 to about 9.91 GHz against α current (to 600 µA), about 15 plateaus, faint displaced replicas. (b) main line 9.815 GHz from 0 to 22.7 ± 0.5 h, then weak lines near 9.86, 9.96, 9.97 GHz; axis ends at 10.0 GHz.
- Fig. 8 (p.10): flux lock. (a) flat then about 20 mΦ0 staircase above Δ ≈ 155 (axis "mA"). (b) 240-360 "mA", saturates near 290; not discussed in the text. (c) detector flux against α pulses, plateau from about pulse 12; two traces.
- Fig. 9 (p.11): htron. (a) linear, −0.25 to 0.06 Φ0 over 0-66 µA. (b) staircase, 50-100 µA; step 36.0 ± 1 mΦ0 and 6.95 µA (dip centroids in the embedded image).

## 4. Methods

Stated: base temperature below 30 mK; three circuit types; resistively shunted JJs (SJJ, flux lock); htron with resistive heater and constriction; SPICE simulation of SJJ; inductance simulations for layout (no kinetic inductance); detector is a SQUID-terminated resonator probed with a tone; transmon with 10.2 GHz upper sweet spot read by microwaves; 1-minute intervals over the time series.

Sample lists: abstract and conclusion name three memory types; results show one cell of each type ("a single ... cell"), plus one transmon biased by an SJJ cell. Number of chips and devices not stated.

Left unstated: fabrication process and materials; Ic, L, Mc, shunt resistance, β; detector probe frequency and flux calibration; transmon parameters and asymmetry; htron pulse amplitude, duration, energy and recovery time; reset protocol; extraction of Table 1 experimental values; any uncertainty; device count; repeats.

## 5. Supplementary material

None referred to; none in the arXiv ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Three cell types developed and characterized (abstract; tier 2).
2. Sources can be powered off with bias left in place (abstract; tier 2).
3. Row-column arrangement proposed, N² devices with 2N lines (abstract, conclusion; tier 1).
4. Results pave the path to that scalability (abstract; tier 2).
5. SJJ cell biases and tunes a transmon, stable 20 h (abstract, results; tier 2).
6. Transmon bias constant for over 20 h (results; tier 2).
7. Stability of the memory elements makes them suitable for quantum information processing (conclusion; tier 2).

## 8. Open questions

- Q-1 (p.4, p.11): How were the Table 1 experimental steps obtained, and why does Fig. 9b read differently from 43.8?
- Q-2 (p.4): Is the SJJ value within the stated 10% of 5.2?
- Q-3 (p.7): Which point in Fig. 5b reads 0.4 Φ0 at 0 mA?
- Q-4 (p.7): Why does the Fig. 5b sweep reach no rail?
- Q-5 (p.8-9): The axis stops at 10.0 GHz; where is the 10.2 GHz line after the event, and what are the lines at 9.86-9.97 GHz?
- Q-6 (p.9): Can a single thermal event return the cell to zero flux?
- Q-7 (p.3): Has any two-dimensional array been measured?
- Q-8 (p.10): Are the Δ-bias units in Fig. 8a,b mA or µA? Why is Fig. 8b not discussed?
- Q-9 (p.4): Is the barrier expression missing L?
- Q-10 (p.6): Is I_Δ removed before or after the heater is turned off?
- Q-11 (p.14): Reference [16] is dated 2020 with a DOI containing "PhesRevB".
- Q-12 (p.15): "The number of control lines scales linearly number of devices": consistent with 2N for N²?

No text addressed to a reviewer or AI system was found.
