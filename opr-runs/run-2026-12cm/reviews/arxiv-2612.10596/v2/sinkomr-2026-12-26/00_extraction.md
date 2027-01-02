# Extraction

## 1. Bibliographic header

- **Title:** Direct spatiotemporal observation of spinons on a Rydberg quantum simulator
- **Authors (as printed):** Tsz-Chun Tsui, Feng Chen, Xiaoyu Jiang, Wei Xu, Yuanjiang Tang, Kunhong Shen, Kunlun Dai, Zhaodong Huo, Zhigao Li, Xinhui Liang, Yangyang Liu, An Luo, Yanxing Luo, Haoran Qin, Jifa Sun, Zhiyong Tan, Wenping Wang, Xiaoling Wu, Guitian You, Xingyu Zhao, Entong Zhao, Yang Zou, Xiaobin Ma, Bing Yang, Chang-Yan Wang, Xue-Feng Zhang, Qi-Kun Xue, Dongyang Cao
- **Server / identifier:** arXiv:2612.10596v2 [cond-mat.quant-gas], 8 Dec 2026 (v1 7 Dec 2026). Public. 23 pages.
- **Notices:** none seen on the arXiv abstract page (https://arxiv.org/abs/2612.10596v2), read in this run. No ancillary files are listed.

## 2. Abstract (verbatim, from the paper)

"Fractionalization underpins quantum spin liquids and their emergent gauge fields, deconfined quantum criticality and high-temperature superconductivity [1–5]. Ensemble-averaged spectroscopies average over many events, whereas a shot-by-shot view exposes the single-event dynamics essential to the interactions among multiple spinons, the fractionalized carriers of spin, and their strings. Here, we create spinons with controlled gauge charges and observe their spinon–string dynamics in real space and time, on a Kagome Rydberg atom array realizing an effective (2+1)D U(1) lattice gauge theory. A single spinon propagates within a cone imposed by the directional geometry of its gauge string. When multiple spinons interact, their strings bend, branch and reconnect, revealing dynamics that are intrinsically two-dimensional. As in a cloud chamber, we resolve each single-shot outcome into a distinct event class. Oppositely charged spinons annihilate, or one collides with its partner's string and forms a three-pronged junction. A gauge constraint forbids the strings of same-charge spinons from crossing, driving correlated motion. For oppositely charged spinons, the relative weights of the encounter outcomes show no measurable dependence on cone overlap within the explored range, consistent with control by local gauge-string couplings. These observations open a microscopic window onto strongly correlated systems governed by emergent gauge fields."

The listing abstract is the same text with citations spelled out.

## 3. Figures, tables and equations

- **Eq. (1), p. 2:** Rydberg Hamiltonian. a = 6.7 µm, Ω = 2π×2.5 MHz, V0 = 2π×6.5 MHz, Rb ≈ 1.2a, N = 75.
- **Fig. 1, p. 3:** mechanism, geometry, sequence, table of gauge configurations. NS prepared at 0.188 µs.
- **Eq. (2), p. 3:** LGT Hamiltonian. String tension "v ≈ V(√3a) − V(2a) ≈ 0.02 V0".
- **Fig. 2, p. 4:** single spinon. 2b: branch probabilities (at 1 µs, 1 branch ≈ 0.16, 2 ≈ 0.02). 2d: mean L against mean (δx_sp)². 2e: mean L(t), experiment (vector markers: 4.66, 4.70, 4.62, 4.54 at 0.6–0.75 µs; 5.10 at 1.0 µs), TDVP (≈5.4 at 1.0 µs), effective model (dashed: peak ≈6.55 at t ≈ 0.75 µs, ≈4.9 at 1.0 µs, read ±0.2).
- **Fig. 3, p. 5:** d: P_connected for Δx = a, 3a, 5a, 7a. Δx = a ≈ 0.09 at 1.0 µs (TDVP ≈ 0.17). 7a: non-zero markers ≈0.005 at 0.35, 0.60, 0.65 µs. e: six classes at Δx = a. f: q_SA, q_SS, q_MB. Caption: "all markers are experimental data from 1000 shots".
- **Eq. (3), Fig. 4, p. 7:** same-charge correlation ρ_s(r), colour scale ±0.005; 17 times × 500 shots; merged shots (≈10 %) excluded.
- **ED Fig. 1–3, pp. 10–12:** apparatus, sequence, calibration (3c: spatial spread of interactions; 3d: selective excitation).
- **ED Fig. 4, p. 13:** TDVP χ convergence; mean cluster size ≈5.8 at 1 µs at χ = 1536; caption does not say whether disorder is included.
- **ED Fig. 6, p. 13:** triangle occupations; three-excitation fraction near zero.
- **ED Fig. 9, p. 17:** vacuum without defect; mean cluster size saturates near 3.5; P_pair ≈ 0.09.
- **ED Fig. 10, p. 18:** static string with and without a spinon; 500 shots; string-alone P(1,70) reaches ≈0.05.
- **ED Fig. 11, pp. 22:** single-spinon maps. **ED Fig. 12, p. 23:** six classes at Δx = 3a, 5a ("1000 shots").
- **ED Table 1, p. 16:** event classification rules.
- **Eqs. (4)–(17), pp. 17–19:** gauge mapping and effective model (semi-infinite chain, Eq. 15).

## 4. Methods

- Array: 332 tweezers, 75-atom kagome target, 5×6 unit cells; 87Rb, |r⟩ = 68S1/2.
- Temperature 1 µK after ramping trap depth from 800 µK to 50 µK. Trap frequencies 80 kHz radial, 10 kHz axial "at a trap depth of 15 MHz".
- Rabi 1/e time 12.5 µs; T2* = 9.4 µs. State preparation 0.998; Rydberg detection > 0.99.
- V0 from pair spectroscopy; relative standard deviation across the array about 12 % (p. 15).
- Post-selection on defect-free arrays (about half of realizations, p. 13).
- Analysis: background flip on sublattice C; breadth-first search cluster rooted at the defect; main branch; six-class rule.
- TDVP: N = 75, couplings to third shell, χ = 256, 128 disorder realizations with σx = σy = 5 % of a, σz = 15 % of a, 100 snapshots each.
- **Sample statements:** single spinon "1000 experimental shots" (Fig. 2); Δx runs "1000 shots" (Fig. 3, ED 12); same charge 500 shots × 17 times (Fig. 4); vacuum and static string 500 shots (ED 9, 10).
- **Not stated:** shots remaining after post-selection; how error bars are computed; how the effective-model curve's chain length and T were set; whether ED Fig. 4 includes disorder; TDVP time step.

## 5. Supplementary material

The SI is part of the PDF. Text refers to the SI for the many-body-scar and effective-model speed lines (Fig. 2e); no such derivation was found in the SI.

## 6. Data and code availability

No data or code availability statement was found.

## 7. Headline claims

1. The array realizes an effective (2+1)D U(1) lattice gauge theory (abstract) — tier 2.
2. A single spinon propagates within a cone set by its string (abstract, Fig. 2) — tier 1.
3. Single shots are resolved into distinct event classes (abstract, Fig. 3e) — tier 2.
4. Opposite charges annihilate or form three-pronged junctions on collision (abstract) — tier 2.
5. Same-charge strings cannot cross (abstract) — tier 1.
6. This constraint drives correlated motion (abstract, Fig. 4) — tier 2.
7. Outcome weights show no measurable dependence on cone overlap (abstract, Fig. 3f) — tier 2.
8. That is consistent with control by local gauge-string couplings (abstract) — tier 2.

## 8. Open questions

- Q-1: How many shots enter each point of Fig. 3 and ED Fig. 12? (p. 5, 23)
- Q-2: Does the effective model with stated Ω, V0, tension and a semi-infinite chain give the dashed curve of Fig. 2e? (pp. 4, 19)
- Q-3: Do the TDVP disorder widths follow from the stated trap frequencies and temperature, and agree with the 12 % V0 spread? (pp. 8, 11, 15)
- Q-4: Can the exclusion of merged clusters alone produce the Fig. 4b pattern? (p. 7)
- Q-5: Is "no cluster" at Δx = 7a consistent with Fig. 3d? (pp. 5, 6)
- Q-6: Is the difference between ED Fig. 4 and Fig. 2e TDVP cluster sizes due to disorder? (pp. 4, 13)
- Q-7: Why does TDVP exceed the measured P_connected at Δx = a by nearly a factor of two at late times? (p. 5)
- Q-8: ED 9 says the vacuum cluster saturates at L ≈ 3; the panel shows ≈3.5. (pp. 16, 17)
