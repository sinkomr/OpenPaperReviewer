# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Flip-chip integrated superconducting qubits using electroplated bump bonds
- **Authors (as printed):** Yen-An Shih, Rebecca Gharibaan, Barka Khan, Dhananjay Joshi, Siddharth Singh, Martijn F. S. Zwanenburg, Eugene Y. Huang, Nataliia Zhurbina, Figen Yilmaz, Lukas Johannes Splitthoff, Srijit Goswami, Christian Kraglund Andersen
- **Server:** arXiv:2608.07306v1 [quant-ph], submitted 7 Aug 2026 (the PDF is dated August 10, 2026); 11 pages, 8 figures. Publicly available.
- **Notices:** abstract page https://arxiv.org/abs/2608.07306v1 opened 2026-12-26: no withdrawal, comment on errors, journal reference or ancillary files; only v1 is listed.

## 2. Abstract (verbatim)

"Flip-chip integration offers a promising route toward scalable superconducting quantum processors and hybrid semiconductor-superconductor quantum devices. We develop a three-dimensional transmon architecture using electroplated indium in which the qubit electric field is shared nearly equally between two bump-bonded substrates while maintaining low participation at the indium-bump interface. The resulting geometry is well suited for future hybrid qubits, enabling the integration of distinct material platforms while minimizing sensitivity to bump-interface loss. Using this platform, we evaluate electroplated indium interconnects for superconducting quantum circuits. Flip-chip transmons incorporating electroplated indium bumps exhibit qubit quality factors around 10^6. In addition, a systematic study of coplanar-waveguide resonators is used to identify losses associated with the electroplating process. In particular, we find that surface losses associated with the gold-layer, used to enable good electric contact with the indium, is likely the primary contributor to the qubit decay rate. These results demonstrate the compatibility of electroplated indium technology with high-coherence superconducting circuits and establish a promising platform for three-dimensional hybrid quantum integration."

The listing abstract matches.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** (a) cross section: NbTiN 200 nm, Au 5 nm, chip separation 10 um, island half-width 130 um, island-ground gap 300 um. (b-f) layout and micrographs. From the scale bars in panels c and e: gap circle radius ≈ 430 um, island radius ≈ 130 um (±5 um), bump ≈ 80-90 um square.
- **Fig. 2 (p. 3):** histograms of qubit Qi over about 20 h; resonator mean ≈ 0.15e6, qubit mean ≈ 0.95e6. Counts extend from ≈0 to 2.4e6; qubit 4 has ≈7 counts in the lowest bin (Qi < 0.06e6).
- **Table I (p. 3):** f = 2.85, 2.98, 2.74, 2.75 GHz; T1 = 31.0(+0.7/-0.7), 74.8(+1.8/-1.7), 42.3(+2.1/-2.0), 60.4(+7.4/-6.4) us; Qi = 0.56, 1.40, 0.73, 1.05 (e6). Qubit 1 is on a second chip.
- **Fig. 3 (p. 4):** (a-e) process steps and layouts. (f) box plots of low-power Qi, read from the 400 dpi crop (reading ±5 %): medians Step 1 5.3e5, Step 2 2.0e5, Step 3 lower 1.7e5, Step 3 upper 1.85e5, qubit-chip resonators 1.75e5, Au removed 2.8e6. Step 1 range 3.4e4 to 1.2e6 (quartiles 1.55e5, 9.7e5). Step 2 range 8.7e4 to 2.8e5. Step 3 lower max 3.0e5, upper max 3.2e5, upper min 5.5e4. Au removed range 1.55e6 to 3.1e6.
- **Fig. 4 (p. 5):** Qi vs simulated P_Au,MA, with lines labelled tan δ = 1e-2, 1e-1, 5e-1. Read from the 400 dpi crop: transmon points at P ≈ 6.4e-7 (upper-axis tick 300 um); resonator points at 6.2e-6, Qi 7.8e4 to 2.45e5; flip-resonator points at 1.5e-5, Qi 4.8e4 to 4.5e5. Upper-axis tick 42 um sits at P ≈ 1.5e-6, 6.2 um at ≈ 7e-6. The "1e-1" line passes through (P = 4.1e-7, Qi = 1.47e6) and (3.2e-4, 2.05e3).
- **Fig. 5 (p. 7):** fabrication flow.
- **Fig. 6 (p. 8):** wiring diagram.
- **Fig. 7 (p. 8):** Qi of Step 3 upper resonators vs in-plane field, <n_ph> ≈ 1e7: 8.5e4 (0 mT), 5.5e4 (2.5), 4.3e4 (5), 4.0e4 (8), 3.5e4 (10), 2.5e4 (20), 5e3 (30-50 mT).
- **Fig. 8 (p. 9):** (a-c) simulation cross sections (CPW: centre 30 um, gap 17.5 um; chip separation 10 um). (d) flip-transmon |E|: field singularities at x = -142, -100, +100, +142 um (±2 um) at z = 0 and 10 um, i.e. a simulated island radius of 100 um and island-ground gap of 42 um. Conductor between the chips fills |x| < ≈80 um.
- **Table II (p. 9):** P_Au,MA = 6.2e-6 (resonator), 1.52e-5 (flip-resonator), 1.5e-6 (flip-transmon); substrates 92 %, 80.9 %, 49.3 % + 49.3 %. No bump-surface participation is listed.
- **Eqs. D1, D2 (p. 9):** participation ratios as εr-weighted |E|^2 integrals.

## 4. Methods

- **Samples (all statements):** methods/results (p. 3): four transmons on two chips of identical design (qubit 1 on one, 2-4 on the other), fabricated and cooled together. Resonators (p. 4): "two chips for each step meaning between 12 and 16 resonators per step for a total of 75 resonators"; a "subset of Step 2 resonators" / "a Step 2 chip" had Au removed; 10 flag resonators per qubit chip (six in Fig. 1b lower half). Fig. 3f has six categories.
- **Fabrication (p. 2-3, 6-7):** high-resistivity Si; 10 um PECVD SiOx hard stops (BOE, 22 min); 200 nm NbTiN; break vacuum, < 5 min transfer, 5 nm e-beam/AJA Au with no surface cleaning; electroplated In (5 mA, ~10 min, target 20 um) on Au seed; KI Au etch, SF6/O2 then SF6 RIE; top chip NbTiN + Au, Al/AlOx/Al Manhattan junctions on the Au with Al patches; bond at 196 N.
- **Measurement (p. 7-8):** Bluefors LD400 at ~10 mK; copper can and two mu-metal shields; SHFQC; 75 dB attenuation; HEMT. Field sweep in a 6-1-1 T vector magnet without the shields.
- **Analysis:** Qi = ω T1; bootstrap 68 % interval of the mean for T1; resonator Qi "in the low photon regime (between 10 and 100 photons)".
- **Simulation (p. 8-9):** ANSYS Maxwell 2D (Cartesian for resonators, axisymmetric for transmon); perfect conductors; 5 nm MA layers with εr = 10; MS and SA neglected; bump as a cylinder of "radius of 100 µm"; no hard stops or junction.
- **Left unstated:** resonator fit model, coupling Q, photon-number calibration; T1 pulse sequence, fit and rejection rules, number of repetitions, and how time correlation enters the bootstrap; T2; couplings, linewidths and readout frequencies behind the Purcell limit; Ec or anharmonicity; measured chip separation; bond or plating yield; number of resonators per box in Fig. 3f; whether the flag resonators are under the top chip.

## 5. Supplementary material

None supplied and none referred to. Data are at https://data.4tu.nl/datasets/6d2b9f2d-2d92-49bc-a2b6-a3281736054d and code at https://github.com/AndersenQubitLab/electroplated-flip-chip-transmon (links embedded in refs [40], [41]). Neither was opened: data.4tu.nl is blocked by this run's network policy and the repository is outside its GitHub scope.

## 6. Data and code availability

"All experimental data are available through [40] and the code used for data processing is available through [41]."

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Field shared nearly equally between the two substrates | Abstract | 1 |
| 2 | Low participation at the indium-bump interface | Abstract | 2 |
| 3 | Geometry well suited for hybrid qubits | Abstract | 2 |
| 4 | Flip-chip transmons have Q around 1e6 | Abstract | 2 |
| 5 | Electroplating adds no resistive loss at the resonator level | Sec. III | 2 |
| 6 | ~49 % participation per substrate, nearly zero at bump surface | Sec. IV | 2 |
| 7 | Au surface loss likely limits the qubits | Abstract | 2 |
| 8 | Compatibility with high-coherence circuits | Abstract | 2 |
| 9 | Superconducting galvanic interconnects compatible with qubits | Sec. IV | 2 |

## 8. Open questions

- Q-1: Is the simulated flip-transmon (Fig. 8, Table II) the fabricated one (gap 42 um against 300 um)? (p. 9)
- Q-2: Do the tan δ lines of Fig. 4 obey Q = 1/(P tan δ)? (p. 5)
- Q-3: Do the flip-resonator and resonator points of Fig. 4 match the ranges of Fig. 3f? (p. 4-5)
- Q-4: Does removing the Au separate surface loss from loss in the Au film or at the NbTiN/Au interface? (p. 4)
- Q-5: Does ref. [30] report an improvement from in-situ Au? (p. 4)
- Q-6: Is the bump at a voltage node or antinode (App. C "current node", App. D "voltage antinode")? (p. 7-8)
- Q-7: Is T2 measured? (throughout)
- Q-8: Why is the T1 interval of qubit 4 so much wider than the others? (Table I)
- Q-9: Where is the Purcell estimate? (p. 3)
- Q-10: What is the bump-surface participation? (Table II)
