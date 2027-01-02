# Phase 0: Extraction

## 1. Bibliographic header

- Title: Scaling laws for contamination traversal times during vacuum breaks in superconducting accelerators
- Authors as printed: Yinghe Qi, Qutadah Rababah, Wei Guo
- Server: arXiv (physics.acc-ph; applied physics, fluid dynamics), arXiv:2610.24876v1, submitted 17 October 2026. Publicly available. 11 pages, 5 figures.
- Landing page https://arxiv.org/abs/2610.24876v1 (fetched in this run): no correction, withdrawal or retraction notice, no journal reference, no ancillary files.
- Scope check: the paper reports new measurements (tube-cell wall-temperature arrival times, Fig. 2d, p. 4), so it is in scope. The uniform-tube data (Fig. 1c,d) come from an apparatus "previously characterized" (p. 3); the paper does not say whether these traces are new.

## 2. Abstract (verbatim, from the listing; same as in the PDF)

"A sudden loss of vacuum in a superconducting radio-frequency (SRF) accelerator drives warm gas into the evacuated beamline, where it propagates through interconnected SRF cavities cooled by liquid helium, causing surface contamination, intense heat deposition, and dangerous pressure buildup. Yet predicting how such a failure propagates through realistic multicell cavities has remained difficult because compressible gas dynamics, condensation and cryogenic heat transfer are strongly coupled. Here we develop and experimentally validate a multidimensional computational framework that resolves these processes, and apply it to a full-scale nine-cell SRF cavity. We find that the repeated cell geometry produces staircase-like gas-front propagation, as impingement, recirculation and localized cryopumping strongly retard the bulk flow within each cell. Across a broad range of breach sizes, the cavity traversal time follows a robust power-law scaling with leakage area, providing quantitative guidance for the response time of beamline isolation and protection systems. The simulations also reveal a geometry-confined Mach disk whose position and size track the advancing gas front, suggesting that its acoustic emission could potentially enable rapid, non-invasive detection and localization of vacuum failures. These findings pave the way for a new generation of predictive diagnostics and protection strategies to safeguard large-scale superconducting accelerators."

## 3. Figures, tables, equations

No tables in the main text. All values "read" below were digitized from page renders at 400-600 dpi.

- **Eqs. (1)-(3), p. 2:** RANS mass, momentum, energy with condensation sinks S_m, S_u, S_h.
- **Eq. (4), p. 2:** Hertz-Knudsen condensation flux; sigma_c = S_D^h, sigma_e "typically close to unity".
- **Eqs. (5)-(8), p. 10:** frost and wall energy balances. **Eqs. (9)-(11):** standard k-epsilon. **Eq. (12), p. 11:** backward-Euler matrix form.
- **Fig. 1 (p. 3):** a, b apparatus. c uniform-tube T_w(t), 7 sensors, measured (dashed) and simulated (solid). d arrival time t_r against x. Read from d: measured S7 (x ≈ 4.97 m) ≈ 1.11 ± 0.02 s, simulated curve ≈ 1.19 ± 0.02 s. From c: S2 measured ≈ 0.065 s, simulated ≈ 0.040 s.
- **Fig. 2 (p. 4):** a schematic, b domain. c "Simulated" T_w(t) at tube-cell sensors. d measured and simulated t_r.
  - Read from c (first time above 6 K, ± 0.003 s): S1 0.000, S2 0.154, S3 0.420, S4 0.456, S6 0.477, S5 0.535 s.
  - Read from d (± 0.002 s), blue line with circle markers: 0.000, 0.152, 0.418, 0.455 (S4), 0.535 (S5), 0.475 (S6).
  - Read from d, red line with square markers: 0.030, 0.176, 0.431, 0.457 (S4), 0.514 (S5), 0.473 (S6).
  - Legend of d: "Exp" is drawn as a blue line with a square marker, "Sim" as a red line with a circle marker. No series on the plot has either combination.
  - Sensor positions read from d: x ≈ 0.65, 1.72, 2.80, 2.92, 2.94, 2.96 m (± 0.01 m).
- **Fig. 3 (p. 5):** a geometry: half-cell l = 57.7 mm, R_eq = 103.3 mm, R_iris = 35 mm, R_c = 42 mm, a = 12 mm, b = 19 mm. b rho u_x fields at 5, 20, 40 ms, L_A = 0.2. c frost thickness along the wall. Read at cell centres at 40 ms (± 0.3 um): 21.3, 21.5, 20.0, 18.0, 15.2, 11.8, 7.2, 2.3, 0.6 um.
- **Fig. 4 (p. 6):** a m-dot(x) at 5-40 ms, L_A = 0.2; m-dot at x = 0.3 m ≈ 0.165-0.175 kg/s; + marks x_f ≈ 0.86, 0.98, 1.10, 1.32, 1.40 m. b x_f(t), L_A = 0.05-0.50; inset: x_f reaches ≈ 1.37 m near t ≈ 1.2 ms for L_A = 0.50 and then falls back to ≈ 0.87 m. c t_trav against L_A. Read (± 1 ms): 192.9, 86.8, 36.2, 20.7, 15.4, 12.2 ms at L_A = 0.05, 0.1, 0.2, 0.3, 0.4, 0.5. Fit printed: a = 5.4 ms, b = -1.19, R² > 0.999 (p. 5).
- **Fig. 5 (p. 7):** a |grad rho| at 10, 50, 70, 100 ms, L_A = 0.2. b centreline Mach number. c, d Mach disk near first iris, t = 100 ms; disk spans r ≈ ±0.019 m. e x_MD against x_f: 40.2 to 41.75 cm over x_f = 0.81 to 1.47 m, in discrete levels about 0.14 cm apart. f D_MD against x_f: 7.4 to 4.1 cm, levels about 0.28 cm apart.

## 4. Methods as stated

- Experiment (p. 3): 230-L N2 reservoir at 100 kPa, solenoid valve, venturi, stainless transition section kept above 77 K, copper test section in 4.2 K LHe. Cernox surface thermometers. Arrival defined by T_w = 4.7 K.
- Samples / geometries, as listed each time:
  - Abstract: "a full-scale nine-cell SRF cavity" (simulation); "experimentally validate" (no geometry named).
  - p. 2: "controlled vacuum-break measurements in both uniform and non-uniform tube systems, and ... a full-scale nine-cell TESLA-type SRF cavity".
  - p. 3: uniform helical copper tube, D_i = 25.4 mm, 5.75 m; tube-cell section with one cylindrical copper cell (diameter 3 D_i, length 1.8 D_i) between the third and fourth turns; six thermometers.
  - Methods (p. 11): copper wall 2.5 mm; niobium wall 2.83 mm.
  - No conclusion section; the Discussion (p. 6-7) names "realistic cavity geometries".
  - Figures show data for the uniform tube (Fig. 1), the tube-cell (Fig. 2) and the nine-cell cavity (Figs. 3-5).
- Model: ANSYS Fluent, pressure-based coupled solver, 2D axisymmetric, standard k-epsilon (Pr_t = 0.85), condensation and wall models as user-defined functions, about 20 outer iterations per step, dt = 1e-6 s. h = 1.3 fitted to the uniform-tube data.
- Nine-cell inlet: choked, P0 = 100 kPa, T0 = 300 K, Ma = 1; L_A = 0.05, 0.1, 0.2, 0.3, 0.4, 0.5. Outlet pressure 0 Pa. Walls initially 4.2 K.
- Mesh: nine-cell grids of 71,849, 90,238 (adopted) and 158,172 cells.
- Front: most downstream x where m-dot reaches 0.001 kg/s, evaluated every 1 mm.
- Left unstated: frost density rho_SN and the other frost property values; initial gas pressure of the "evacuated" domain; beam-tube diameter D_i of the nine-cell model (and hence the inlet area); how the inlet for L_A < 1 is drawn (hole on the axis, ring or other); rule that separates the precursor from the "bulk front" when extracting t_trav; number of experimental repeats; uncertainty of arrival times; thermometer calibration and response time; how "overall discrepancy" was defined for fitting h; the range of h tried; experimental mass-flow rate; wall-function or near-wall treatment.

## 5. Supplementary material

Not supplied, and no ancillary files on arXiv: Table S1 (dimensions, boundary conditions, inlet mass flux, constants), Figs. S1-S4 (velocity vectors, deposition/temperature correspondence, coupling convergence, grid study), Videos 1-2. No published version found on the landing page.

## 6. Data and code availability

"Available from the corresponding author upon reasonable request" (both, p. 11).

## 7. Headline claims

1. The framework is experimentally validated (abstract; pp. 3-4). Tier 2.
2. The simulation reproduces the tube-cell measurements with h unchanged (p. 4). Tier 2.
3. The repeated cell geometry produces staircase-like front propagation (abstract; p. 5). Tier 2.
4. Impingement, recirculation and localized cryopumping retard the bulk flow in each cell (abstract; p. 5). Tier 2.
5. t_trav follows a robust power law in L_A, (5.4 ms) L_A^-1.19 (title, abstract; p. 5). Tier 2.
6. The scaling gives quantitative guidance for isolation response times (abstract; pp. 5-7). Tier 2.
7. A geometry-confined Mach disk forms near the first iris (abstract; p. 6). Tier 2.
8. Its position and size track the gas front (abstract; p. 6). Tier 2.
9. Its acoustic emission could enable detection and localization (abstract; p. 7). Tier 2. (Treated as outlook, not headline, from Phase 3 on: see claim F-01.)

## 8. Open questions

- Q-1 (p. 4): Which series of Fig. 2d is the measurement? Legend colours and legend markers disagree, and the blue series equals the crossing times of the traces captioned as simulated (Fig. 2c).
- Q-2 (p. 4): Is Fig. 2c really simulated, given its stepped traces?
- Q-3 (p. 5): What frost density was used? At bulk solid-N2 density the frost of Fig. 3c would hold more mass than the inlet supplies by 40 ms.
- Q-4 (p. 6): How is t_trav extracted when the inset of Fig. 4b shows x_f past the cavity exit at about 1 ms?
- Q-5 (p. 5): Does the exponent depend on the 0.001 kg/s threshold, which is a different fraction of the inflow at each L_A?
- Q-6 (p. 5-6): Why does m-dot have local minima at irises if the flow obeys Eq. (1)?
- Q-7 (p. 6): How can transient shocks "near the advancing gas front" exist at 50 and 70 ms for L_A = 0.2, when t_trav ≈ 36 ms?
- Q-8 (p. 5): The text says the front traverses in "approximately 40 ms"; Fig. 4c gives about 36 ms.
- Q-9 (p. 3-4): What are the experimental and simulated mass-flow rates and time scales, compared with those of the nine-cell runs?
- Q-10 (p. 6): Is there a run without condensation or without irises to isolate what causes the staircase and the Mach disk?
- Q-11 (p. 7): Is any unsteady pressure or acoustic calculation behind the acoustic-sensing suggestion?
- Q-12 (p. 2-3): How sensitive are the results to h, and is the uniform-tube stage a validation or a calibration?
