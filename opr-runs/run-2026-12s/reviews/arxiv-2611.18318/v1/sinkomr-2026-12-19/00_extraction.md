# Phase 0: Extraction map

Page numbers are PDF pages of the 160-page file (main text pp. 1–16, Supplementary Material pp. 17–160; pp. 18–160 are image-only plots with no text layer and were read by viewing them).

## 1. Bibliographic header

- Title: Quantized resistance limitations for graphene p-n junction devices
- Authors as printed: T. M. Padwa, D. Henry, D. S. Scaletta, H. M. Hill, A. L. Levy, D. G. Jarrett, D. B. Newell, A. F. Rigosi
- Venue: arXiv preprint, cond-mat.mes-hall; identifier arXiv:2611.18318; version reviewed v1 (submitted 13 Nov 2026); publicly available.
- Landing page (https://arxiv.org/abs/2611.18318v1) opened in this run: no correction, expression of concern or retraction notice; no ancillary files; no journal reference listed.

## 2. Abstract (verbatim)

"Developing high-resistance quantized Hall resistance standards requires accessing values beyond the robust value seen in epitaxial graphene (R_H = 1/2 h/e^2). This study evaluates the available parameter space of the coefficient of effective resistance across various epitaxial graphene p-n junction topologies, including rectangular, Corbino, and triangular layouts. Because mapping desired resistances to device configurations is mathematically degenerate, an automated Landauer-Büttiker Python solver was developed for all three topologies and was validated by cryogenic multi-terminal transport measurements and LTspice simulations. By analyzing the Shannon entropy of available states, it is found that rectangular checkerboards maximize topological complexity and tunable outputs, whereas Corbino geometries exhibit highly constrained resistance availabilities."

The arXiv listing abstract is the same text (with the R_H formula typeset in LaTeX).

## 3. Figures, tables and equations

- **Eq. 1 (p. 3):** recursion for the coefficient of effective resistance (CER) q of a linear chain of N terminals (from Ref. [18]); not used numerically in the paper.
- **Eq. 2–3 (pp. 4–5):** Landauer-Büttiker current-voltage relation I_i = (1/R_H) Σ_j (T_ji V_i − T_ij V_j), T_ij = 1 for a direct edge path j→i; CER q = (V_A − V_B)/(I_total R_H).
- **Eq. 4 (p. 9):** Shannon entropy H = −Σ_{i=1..K} P(q_i) log2 P(q_i); P(q_i) = degeneracy of q_i / number of valid configurations (p. 10).
- **Fig. 1 (p. 4):** (a) optical image of a linear device of 8 alternating p/n regions, 300 µm scale; (b) LTspice schematic, N = 4 example; (c) four-terminal magnetoresistance traces V1–V4 at 1.6 K, 1 µA, plateaus at ≈ ±13 kΩ (R_H = 12.9064 kΩ), |B| up to 9 T; (d) three multi-terminal traces with dashed lines at 20/9, 32/23, 18/35 R_H, i.e. 28.68, 17.96, 6.64 kΩ. Read from the crops at 300 dpi: at |B| ≳ 6 T the traces lie on or within about 1% of the dashed lines (reading uncertainty about ±0.3 kΩ for 20/9, ±0.2 kΩ for the others); at |B| ≲ 4 T all three dip far below (to ≈ 19, 9.5 and 1 kΩ near 0 T). No numerical deviation or uncertainty is given.
- **Fig. 2 (pp. 6–7):** (a) optical image of a 2 × 2 checkerboard device, 300 µm and 15 µm scale bars; (b) schematic with perimeter contacts 0–7; (c) magnetoresistance of isolated n- and p-type regions (n-type reaches ≈ 12.9 kΩ only above ≈ 4 T); (d–g) multi-terminal sweeps with dashed lines at R_H (12.906 kΩ), 4/9 R_H (5.736 kΩ), 3/7 R_H (5.531 kΩ), 4/3 R_H (17.209 kΩ). Values read at |B| = 6–9 T from enlarged panels: (d) ≈ 12.9 kΩ; (e) ≈ 5.77 ± 0.02 kΩ (+0.6%); (f) ≈ 5.55 ± 0.02 kΩ (+0.3%); (g) ≈ 17.27 ± 0.05 kΩ (+0.35%). Between ≈ 2 and 5 T the traces overshoot the dashed lines by up to ≈ +7% (g: 18.4 kΩ), +7% (f: 5.9 kΩ), +8% (e: 6.2 kΩ), and between ≈ 0 and 2 T they fall 10–40% below. The inset terminal drawings show 4 (g), 4 (d) and 6 (e, f) active terminals.
- **Fig. 3 (p. 7–8):** rectangular, Corbino and triangular layouts with example calculated CERs: 1776/881, 1901/811, 1947/817 (rectangular); 1411/196, 2222/761 (Corbino); 577/239, 1349/777 (triangular). Figure text lists these; no measurements.
- **Fig. 4 (p. 9):** density-of-states plots. Insets (read at 110 dpi and confirmed against the matching Supplementary panels): (a) Corbino 4×4, N = 4: 4228 configurations, 21 unique fractions, S = 2.49; (b) Rectangular 4×4, N = 4: 97960, 471, 4.72; (c) Triangular L-4, N = 4: 27522, 236, 4.39; (d) Corbino 7×6, N = 3: 2772, 36, 3.25; (e) Rectangular 7×7, N = 3: 40068, 805, 5.65; (f) Triangular L-7, N = 3: 16380, 447, 5.22. (g) H against N = 2–6 for the six grids; read at N = 4: Corbino 4×4 ≈ 2.5, rectangular 4×4 ≈ 4.7, L-4 ≈ 4.4 (±0.2). Maximum CER on the x axes: ≈ 1.6 (a), 3.0 (b), 5.3 (c), 2.0 (d), 3.7 (e), 7.2 (f).
- **Supplementary pp. 17–160:** text pp. 17 (fabrication; code description with Eq. S1), then 143 single-panel density-of-states plots, each titled "<topology> <r×c or L> Grid (Max Contacts: N)" with an inset of total configurations, unique fractions and "Shannon Entropy S". Tabulated from the insets (selected values used in the review, PDF page in brackets):
  - Corbino 2×2, N = 3 [19]: 60 configs, 2 fractions, S = 0.69 (bars at 28 and 32 read from a 300 dpi crop; 28/60, 32/60).
  - Number of configurations depends only on the number of boundary segments P and on N: N = 3: P = 4 → 60; 8 → 728; 12 → 2772; 16 → 6960. N = 4: P = 8 → 4228; 12 → 27522; 16 → 97960. N = 5: P = 8 → 14308; 12 → 170082; 16 → 884200.
  - P = 12, N = 3: rectangular 2×4 [94] 11 unique, S = 2.14; rectangular 3×3 [93] 28, 2.81; Corbino 2×6 [21] 24, 2.79; Corbino 3×6 [25] 36, 3.23; triangular L = 4 [145] 53, 3.39.
  - P = 12, N = 4: rectangular 2×4 [110] 36, 2.70; rectangular 3×3 [109] 114, 3.63; Corbino 3×6 [49] 188, 4.35; Corbino 4×6 [53] 196, 4.41; triangular L = 4 [151] 236, 4.39.
  - P = 16, N = 3: rectangular 4×4 [96] 72, 3.59; rectangular 3×5 [98] 180, 4.37 (added in Phase 7); Corbino 2×8 [22] 35, 3.12; Corbino 3×8 [26] 66, 3.75; Corbino 4×8 [30] 64, 3.69.
  - P = 16, N = 4: rectangular 2×6 [117] 105, 3.59; rectangular 4×4 [112] 471, 4.72; rectangular 3×5 [114] 1131, 5.61; Corbino 2×8 [46] 207, 4.29; Corbino 3×8 [50] 475, 5.07; Corbino 4×8 [54] 461, 5.03; Corbino 5×8 [58] 486, 5.08; Corbino 6×8 [62] 480, 5.07; Corbino 7×8 [66] 476, 5.06.
  - P = 16, N = 5: rectangular 2×6 [132] 308, 4.29 (added in Phase 7); rectangular 4×4 [127] 2000, 5.72; rectangular 3×5 [129] 4734, 6.67 (added in Phase 7); Corbino 3×8 [74] 2172, 6.22.
  - Largest tested grids: rectangular 7×7, N = 5 [141]: 18,754,218 configurations, 79,656 fractions, S = 8.92, q up to ≈ 3.7; triangular L = 7, N = 5 [160]: 3,978,450, 26,585, 8.14, q up to ≈ 7.2 (1411/196).
  - The Supplementary Material contains no table of configurations or CER values, and no code.

## 4. Methods (as stated)

- Samples: "several pnJ devices were fabricated with EG" (p. 3); two devices are shown: a linear 8-region device (Fig. 1) and a 2 × 2 checkerboard (Fig. 2). No Corbino or triangular device is shown. No sample identifiers or counts of devices measured.
- Fabrication (p. 17): 4H-SiC(0001) chips, HF clean, AZ-5214-E polymer-assisted sublimation in argon at 1900 °C; NbTiN superconducting contacts; Cr(CO)3 functionalization "to lower the electron density to about 1010 cm-2" (superscript lost in the PDF text; presumably 10^10 cm^-2); S1813 photoresist protects n-type regions; p-type doping by nitric acid vapour.
- Measurement (p. 3): cryogenic system at 1.6 K, B up to 9 T, 1 µA current; "several orthogonal pairs of voltages" in Fig. 1(c).
- Computation (pp. 5–8, 17): edge-node network; each region contributes 4 side nodes with clockwise (n) or counter-clockwise (p) routing; exhaustive combinatorial search over boundary contact allocations up to N_max terminals; Corbino uses periodic boundary conditions, triangular uses oblique coordinates; CER = (V_A − V_B)/(I R_H); Shannon entropy over the degeneracy distribution, uniform over "valid configurations".
- LTspice: used with the Ortolano–Callegaro macro-model [30] to "confirm" Fig. 1(d) and the 2 × 2 values; no LTspice output is shown.
- Left unstated: what counts as a "valid configuration" and how configurations are counted (the counts imply weights 2, 12, 50, 180 for 2, 3, 4, 5 terminals, not explained); what "similar dimensions" and "grid dimension" mean for each topology (number of boundary segments P is not stated); how voltages and currents were measured (two-terminal or four-terminal across merged terminals, lock-in or dc, contact resistance); the carrier density of each region; the number of devices measured; measurement uncertainties; the logarithm base actually used in the code; code and data availability; the maximum N and grid sizes searched beyond those shown; how the 143 supplementary panels were selected.

## 5. Supplementary material

Supplied (inside the same PDF): fabrication text, code description, Eq. S1, 143 density-of-states plots. The main text also promises "Additional results for Landauer-Büttiker matrix calculations" (as a list entry on p. 17); the plots are these. No separate ancillary files on arXiv. Not supplied: code, the configuration lists, raw measurement data, LTspice netlists or outputs.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Abstract: the Python solver "was validated by cryogenic multi-terminal transport measurements and LTspice simulations" (tier 2).
2. p. 7: the agreement "confirms that the Landauer-Büttiker network solver accurately captures the transport physics without requiring ad hoc correction factors at these grid scales" (tier 2).
3. Abstract: "rectangular checkerboards maximize topological complexity and tunable outputs, whereas Corbino geometries exhibit highly constrained resistance availabilities" (tier 2).
4. p. 10 and conclusion: Corbino lowest, triangular intermediate, rectangular highest Shannon entropy, "similarly maintained at larger grid scales" (tier 2).
5. p. 11: the systematic evaluation "defines the operational boundaries for any quantized Hall resistance standards based on pnJ devices" (tier 2).

Not treated as headline (not in the title, abstract or conclusion): the order-of-magnitude bound on q (p. 10), the star-mesh paragraph (pp. 10–11) and the suggested tilings (p. 11).

## 8. Open questions

- Q-1 (p. 9, Supp.): Eq. 4 uses log2 but the Supplementary 2 × 2 Corbino panel reports S = 0.69 for a 28/32 split; is the code using natural logarithms?
- Q-2 (pp. 9–10): are the compared Corbino, rectangular and triangular grids matched in the number of boundary contacts? The total configurations in Fig. 4 differ by factors of 4–25.
- Q-3 (p. 6): in the Fig. 2(f) inset the terminals as drawn give 1/2 R_H in my own LB calculation, not 3/7 R_H.
- Q-4 (pp. 4, 6): how close is "closely match" — no deviations or uncertainties are given for any plateau; the 2 × 2 traces overshoot by ≈ 7% at 2–5 T.
- Q-5 (p. 3): how was the 1 µA current shown to avoid breakdown at the p-n interfaces? No breakdown-current measurement.
- Q-6 (p. 17): the stated electron density ≈ 10^10 cm^-2 corresponds to a ν = 2 field of about 0.2 T, yet the n-type region in Fig. 2(c) reaches R_H only above ≈ 4 T. Is the density stated correctly?
- Q-7 (p. 10): the claim that quantized resistances "never go beyond an order of magnitude" rests on grids up to 7 × 7 and N ≤ 5 (≈ 7.2 at L = 7); does the maximum grow with grid size?
- Q-8 (pp. 10–11): no calculation or data back the star-mesh paragraph (parasitics, thermal EMFs, decadic deviations).
- Q-9 (p. 11): Penrose, Voronoi and "asymmetric polygon" tilings generally have odd numbers of tiles meeting at vertices, which the paper's own bipartite condition (p. 7) excludes.
- Q-10 (pp. 3–8): no code, configuration database or data are provided, although a "searchable database" is the stated route to reverse lookup.
- Q-11 (p. 3): "functionalization ... outperforms other encapsulation methods" is asserted with a reference range [9, 22–29] and no comparison.
- No text addressed to a reviewer or to an AI system was found in the paper.
