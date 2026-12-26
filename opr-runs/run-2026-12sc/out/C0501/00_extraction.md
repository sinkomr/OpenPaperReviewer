# Phase 0: Extraction

## 1. Bibliographic header

- Title: Universal logic circuit for gate-controlled superconductor-based switches operating at liquid-helium temperatures
- Authors: Martin Berke, Lőrinc Kupás, Tosson Elalaily, Máté Sütő, Szabolcs Csonka, Péter Makk
- Server: arXiv cond-mat.mes-hall, arXiv:2607.00769v1, submitted 1 Jul 2026; publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2607.00769v1, opened this run). No ancillary files. 18 pages: main text PDF pp. 1-8, Supplementary Information PDF pp. 9/10-18 (own page numbers 1-9, cited here as "SI p. n").

## 2. Abstract (verbatim)

"The observation of the gate-controlled supercurrent (GCS) effect in superconducting nanostructures initiated major research efforts toward the realisation of superconducting-based computing architectures. Here we introduce a universal logic circuit that can be a promising superconducting building block of classical hybrid supercomputers. We demonstrate a functionally complete set of logic gates by realising the AND, OR, NOT and COPY gates. The general layout and scalability of our device, combined with recent experiments demonstrating fast switching and small voltage signals, make it a functional candidate in superconducting electronics. Our device enables the realization of all classical logic gates and the half-adder combinational logic circuit using at most three nanowires, each uniquely configured with two side-gate electrodes."

The listing abstract is the same.

## 3. Figures and tables

- Fig. 1 (p. 2): (a) schematic, three NWs with two side gates each; (b) optical image, 25 µm bar; (c) SEM of one NW with gates, 100 nm bar, 10 MΩ leakage resistor.
- Fig. 2 (p. 3): (a) V-I of a NW at 4 K, Isw1 ≈ 332 µA, Ir ≈ 35 µA, V ≈ 2 V above switching; (b) Isw and leakage Il vs Vsg, ±40 V, sharp downward spikes on the plateau (to ≈ 225 µA); (c) operation principle with a bias reset pulse Δt.
- Fig. 3 (p. 5): (a)-(d) circuits for AND, OR, NOT (external R in parallel), COPY; (e) AND: inputs 0/5 V, output 0/≈0.47 V; (f) OR: output 0/≈0.86 V; (g) NOT: input 0/5 V, output 0.16/0 V; (h) COPY: input 0/≈1.69 V, output 0/≈1.72 V. Time axes in seconds. Bias current is not plotted.
- SFig. 1 (SI p. 2): V-I of NW1 and NW2 at Vsg = 0. NW2 reads ≈ -0.6 V at -210 µA.
- SFig. 2 (SI p. 3): gating of NW1 (heat map; gate 1A) and NW2 (gates 2A, 2B), with leakage. Panels labelled a, b, c, c.
- SFig. 3 (SI p. 4): NW1 Isw-Vg with points P (30 V, 322.5 µA), Q (35 V, 150 µA), line at 245 µA.
- SFig. 4 (SI p. 5): second OR realisation; output level ≈ 0.70 ± 0.02 V.
- SFig. 5 (SI p. 7): circuits for NOR, NAND, XOR, half adder, ring oscillator (external resistors, bias tees).
- SFig. 6 (SI p. 9): calculated outputs; NOR 8.2/1.8 mV, NAND 4.2/1.5 mV, XOR 0/4.2/1.5 mV, half adder SUM mV and CARRY ≈ 0.11 V.
- Table 1 (SI p. 1): Tc readings 12.4, 11.8, 12.0, 12.0 K; mean 12.1 K.
- Table 2 (SI p. 2): NW1 Ic 332 µA, Ir 35 µA, Rn 5.86 kΩ; NW2 252 µA, 37 µA, 3.69 kΩ.
- Table 3 (SI p. 3): onset/offset NW1-1A 29.8/37.8 V; NW2-2A 9.3/12.7 V; NW2-2B 58.6 V/none; Is,sup 37.5 µA.
- Table 4 (SI p. 3): P, Q. Table 5 (SI p. 4): AND, Ib 175 µA, output 0.47 V. Table 6 (SI p. 5): OR (series of AND circuit), Ib 232.5 µA, output 0.47 V. Table 7 (SI p. 5): main-text OR, Ib 210 µA, gates 8/13 V and 58/63 V, output 0.86 V. Table 8 (SI p. 5): NOT, Ib 260 µA, 30/35 V, 0.16 V. Table 9 (SI p. 6): COPY, Ib 200 µA, 31.84/33.53 V, 1.72 V.
- No numbered equations.

## 4. Methods

- Samples: NbTiN 30 nm film, lift-off, on undoped Si with 290 nm SiO2 (SI: "290/285 nm"), NW-gate gap 50-100 nm. Main text: "We used only two out of the total of three NWs in our measurements." SI p. 1: "More than five devices of this type were systematically characterized during the initial measurement phase. ... logic gate operation was conducted on a reduced subset of devices (n = 2)." Figures show NW1 and NW2; which device each figure comes from is not stated. NW lengths and widths are not stated.
- Setup: immersion in liquid He (4 K main text, 4.2 K SI), Basel SP927 DAC with HV amplifiers, 200 kΩ series bias resistor, 10 MΩ gate series resistor, Keithley 2000/2001.
- Processing: Isw by a 0.05 V threshold; leakage offset subtracted; input traces "shifted to zero"; "no additional data processing".
- Tc: from switching events while moving the sample relative to the He level.
- Unstated: thermometry for Tc; time between gate change and reading; bias waveform and reset timing during the gate measurements; number of cycles or error counts; device identity per figure; NW dimensions; how SFig. 6 was calculated (bias current, gate model).

## 5. Supplementary material

Supplied in the PDF. No referenced supplementary item is missing.

## 6. Data and code availability

"The data in this publication are available in numerical form at: https://doi.org/10.5281/zenodo.21066259." (p. 6). Opened this run: nine files (gating sweeps, five logic-gate time traces, README). No code.

## 7. Headline claims

1. A universal logic circuit is introduced (abstract) - tier 2.
2. A functionally complete set of logic gates is demonstrated by AND, OR, NOT, COPY (abstract, conclusion) - tier 2.
3. The device enables all classical logic gates and the half adder with at most three NWs (abstract, conclusion) - tier 2.
4. Layout, scalability and recent speed results make it a functional candidate (abstract) - tier 2.
5. The device operates at liquid-helium temperature with gate-controlled switching (title, conclusion) - tier 1.
6. Output voltages of order volts, suitable for CMOS integration (conclusion) - tier 2.

## 8. Open questions

- Q-1 (SI p. 4-6): do the tabulated bias currents reproduce the tabulated output voltages given the V-I curves?
- Q-2 (SI p. 6): does NW1 switch at all at Ib = 200 µA and 33.53 V?
- Q-3 (p. 3-5): when was the bias reset during Fig. 3e-h, and why is it not plotted?
- Q-4 (p. 4): can the NOT mechanism operate under constant bias?
- Q-5 (SI p. 5): Table 6 says 0.47 V but SFig. 4 shows ≈ 0.70 V; which is right?
- Q-6 (p. 4): does COPY reproduce analogue values, given that the output has two levels?
- Q-7 (SI p. 7-9): which parameters and model give SFig. 6, and do they match the device?
- Q-8 (abstract): are speed and scalability measured here? (No time-resolved data.)
- Q-9 (p. 4): are references 8-13 and 17 "devices" with a measured N-state voltage?
- Q-10 (SI p. 3): is the 37.5 µA saturation more than the retrapping current?
- Q-11 (p. 1, ref [1]): does Moore 1965 predict doubling every two years?
