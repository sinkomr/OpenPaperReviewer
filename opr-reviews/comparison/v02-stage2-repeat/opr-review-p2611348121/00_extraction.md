# Phase 0: Extraction

Page numbers are those of the arXiv PDF (9 pages): p.1 abstract, introduction, Fig. 1; p.2 introduction, simulation framework, Fig. 2; p.3 observables, procedure, Fig. 3; p.4 Fig. 4, Results; p.5 Conclusion, references; p.6 references; p.7 Appendices A and B, Figs. 5 and 6; p.8 Appendices C to E, Fig. 7; p.9 Fig. 8.

## 1. Bibliographic header

- Title: Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device
- Authors as printed: Leah Tom, John Nichol, Chris Anderson, Mark F. Gyure
- Venue: arXiv preprint, cond-mat.mes-hall; 9 pages, 8 figures (per the arXiv page)
- Identifier: arXiv:2611.34812
- Version reviewed: v1, submitted 25 Nov 2026 (PDF dated 26 Nov 2026). Only v1 exists on the arXiv page.
- Public: yes (arXiv).
- Landing page checked (https://arxiv.org/abs/2611.34812v1) on 2026-12-17: no journal reference, no published DOI (arXiv-issued DOI pending registration), no ancillary files, no correction, expression of concern or retraction notice.

## 2. Abstract (verbatim)

"Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging. Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot. Applying this method to previously reported measurements from a gated Si/SiGe quantum dot device, we use electrostatic simulations to jointly constrain the fluctuator's three-dimensional position and the magnitude of its electric dipole moment. We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source. The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ. This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."

Sentences are numbered 1 to 6 in the registry's coverage table.

## 3. Figures, tables and equations

The paper has no tables and no experimental data plots: every figure is a simulation result or a schematic. All experimental inputs come from Ref. [15] (Ye et al., Phys. Rev. B 110, 235305) and are quoted in text.

- **Fig. 1 (p.1).** (a) Cross-section of the simulated device: gate on top, oxide 0 to 15 nm, Si cap 15 to 17 nm, SiGe 17 to 67 nm, Si well 67 to 75 nm, SiGe below; sensor dot in the well. (b) Schematic of the gate-referred voltage shift measurement. (c) Schematic of the detuning lever-arm measurement, plus a false-colour SEM of the gate layout (gates T1, P, T2, SS2, S, and P1 to P4, the last as labelled in the image). Layer thicknesses read from panel (a) agree with the text of p.2 (8, 50, 2, 15 nm).
- **Fig. 2 (p.2).** Surviving configurations for (a) the sensor shift alone (a large dome through oxide, spacer and below), (b) the five detuning lever arms alone ("only vertically oriented ... 3, 4 and 6 eÅ", in oxide and the top of the SiGe spacer), (c) all six datasets (a small cluster near the top), (d) gate layout with the search box in yellow and a zoom showing P spanning x about -160 to -50 nm and y about 195 to 265 nm (read from the zoom axis labels, about ±5 nm), SS2 to its left, T2 above, T1 below, S to its right; the TLF is marked by a red arrow at the left (SS2/P) edge near x ≈ -160 nm, y 230 to 261 nm.
- **Values in the text (pp.3 to 4) for the localization:** region x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm (p.4); vertical orientation; displacement 3 Å and 4 Å; search grid 1 nm; dipole magnitudes 1 to 10 Å; three orientations x, y, z.
- **Experimental inputs (p.3).** Plunger lever arm αP = 0.053 eV/V; detuning lever arms (µeV/mV, 95% bounds): P −5.6 (+0.6, −0.4); T2 1.33 (+0.27, −0.18); T1 0.24 (+0.85, −0.60); S −0.03 (+0.75, −0.43); SS2 0.005 (+0.048, −0.052). Sensor gate-referred shift: no value in the main text; Appendix A (p.7) gives "200 µV [15]".
- **Eq. on p.3:** detailed balance Γ_A→B/Γ_B→A = exp(−ΔE/kB Teff), ΔE = √(t² + ε²) "for small values of detuning"; λ = ∂ε/∂Vg. Simulated proxy: ε = φ(r+d/2) − φ(r−d/2); λ_sim = (ε(V0+δV) − ε(V0−δV))/(2δV), δV = 1 mV.
- **Fig. 3 (p.3).** Synthetic fluctuator tests. (a) a few synthetic fluctuators (three orientations). (b) circled vertical 6 eÅ fluctuator recovered with assumed uncertainties 50 µV (sensor) and 1 µeV/mV (lever arms): volume z = 5 to 79 nm, x = -179 to -65 nm, y = 178 to 265 nm, dipoles 3 to 10 eÅ, 0.04% horizontal (text, p.4). (c) same with 20 µV and 0.1 µeV/mV: only vertical, 6 eÅ (one 5 eÅ), z = 16 to 38 nm, x = -160 to -158 nm, y = 195 to 200 nm (text, p.4). The true location of the circled fluctuator is not marked in Fig. 3 and its coordinates are not given.
- **Fig. 4 (p.4).** Configurations with gate-referred shift below a 20 µV "noise threshold", by orientation. Panel (d) bar heights, read by eye: z ≈ 1.1 × 10^6, x ≈ 4.7 × 10^6, y ≈ 5.7 × 10^6 (±0.2 × 10^6). In the z bar the 1 eÅ segment is about 0.45 × 10^6.
- **Appendix A, Fig. 5 (p.7).** Gate-referred shift for a charge trap: at 0.1 nm below the gate/oxide interface 2420 to 2460 µV (colour scale), at 1 nm 2600 to 3100 µV, at 66 nm depth (1 nm above the well) 10 000 to 50 000 µV. Text: "at least 2.4 mV", experiment "200 µV [15]".
- **Appendix B, Fig. 6 (p.7).** Sensitivity of the simulated chemical-potential shift (about 40 µeV at shallow depth, rising to about 70 µeV near 60 nm, read from plot, ±5 µeV) and of the P detuning lever arm (about −25 to −4 µeV/mV across depth) to the oxide ε_r (8 versus 10) and to 16, 18, 20 electrons in the sensing dot. The caption does not say which dipole or orientation the linecut uses. Text: discretization error from mesh refinement 3% (sensing-dot chemical potential) and 0.1% (excluded potential), measured 1 nm above the well.
- **Fig. 7 (p.8).** Four more synthetic fluctuators (7 eÅ y, 2 eÅ z, 9 eÅ x, 4 eÅ y); recovered volumes large for the three horizontal ones, narrow for the vertical one. Captions refer to "Fig. 6(a)" for the arrows, which are in Fig. 3(a).
- **Fig. 8 (p.9).** Chart of surviving (orientation, dipole) pairs as datasets are added, read from the figure. Sensor alone and P alone: all orientations, 1 to 10 eÅ. Sensor and P: z at 3 to 10 eÅ, x and y at 7 to 10 eÅ. P and T2: z at 1 to 10 eÅ, x at 2 and 7 to 10 eÅ. Sensor, P, T2: z only, 3 to 9 eÅ. Sensor, P, T2, T1: z only, 3 to 9 eÅ (no visible change from adding T1). P, T2, T1, S, SS2 without the sensor: z at 3, 4 and 6 eÅ. All six: z at 3 and 4 eÅ. Vertical orientation is therefore fixed by Sensor, P and T2; the 3 to 4 eÅ magnitude appears only when S and SS2 are added.

## 4. Methods

As stated, with pages:

- Device and model (p.2): self-consistent Schrödinger-Poisson simulation of "the exact device" of [15]; 8 nm well, 50 nm SiGe spacer, 2 nm Si cap, 15 nm ALD oxide; 1 electron under P3, 0 under P4, 18 under the sensing dot P; electron density from 1D states in z times 2D Thomas-Fermi in xy.
- TLF model (p.2, p.7): point charge switching between two closely spaced positions; displacement 1 to 10 Å as a proxy for dipole; three axis-aligned orientations.
- Search (p.2): x = -200 to -10 nm, y = 160 to 300 nm on a 1 nm grid; z = 0 to 79 nm at 1 nm, "excluding the quantum well and the interfaces between layers".
- Observables (p.3): sensor chemical-potential shift converted with αP; detuning lever arms from [15] (relative switching rates, detailed balance).
- Consistency criterion (p.3): consistent only if for every observable the simulation interval from the estimated numerical uncertainty overlaps the experimental interval. Results (p.4) call this "within 95 % confidence".
- Uncertainties (p.7): lever-arm CIs from [15]; ε_r = 8 versus 10 and 16/18/20 electrons along one linecut through the sensing dot centre, using the maximum relative deviation along the linecut as the uncertainty; mesh refinement test.
- Numerics (p.7 to 8): local mesh refinement; "higher-order spline interpolation" of observables over the 3D grid.
- Synthetic tests (p.4, p.8): synthetic observables generated from the same simulator, with assumed uncertainties (Fig. 3).

Left unstated: the experimental sensor-shift value and tolerance used in the matching; how the numerical uncertainty components are combined; the simulation grid spacing and the interpolation error; the gate stack (heights, thicknesses, number of layers) of the simulated device; material parameters other than the oxide ε_r (Si, SiGe, Al2O3 gate-to-gate oxide); the sign convention linking TLF state labels to orientation sign; whether the effective temperature Teff behind the lever arms is the one used in [15]; the number of synthetic fluctuators tried in total; the source of the 18-electron estimate, of αP, and of the 20 µV "noise threshold"; any software or code name.

## 5. Supplementary material

Supplied: Appendices A to E are inside the PDF. The main text refers to no separate supplementary file. The experimental inputs are in Ref. [15] and its supplementary information (the preprint arXiv:2401.14541v2 contains its supplementary pages; read in Phase 4). No ancillary files on the arXiv page; no published version found.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. The spatial triangulation method combining gate-dependent TLF detuning with sensing-dot chemical-potential shifts works (abstract s2; Intro p.1 to 2). Tier 2.
2. The fluctuator is localized to a region 1 nm (x) by 31 nm (y) by 4 nm (z) (abstract s4, Results p.4, Conclusion p.5). Tier 3.
3. That region is within the bulk of the ALD aluminum oxide, identifying the material hosting the TLF (abstract s4). Tier 2.
4. The TLF is vertically oriented (abstract s5, Results p.4). Tier 2.
5. Its dipole magnitude is 3 to 4 eÅ (abstract s5, Results p.4). Tier 2.
6. The approach provides a route to determining which materials and interfaces host active charge fluctuators (abstract s6). Tier 2.
Supporting claims that are not headline: charge traps are ruled out (Intro p.1 to 2, App. A); synthetic validation (Fig. 3, Fig. 7); vertical TLFs are localized better (Results, Conclusion).

## 8. Open questions

- Q-1 (p.3, p.7): What experimental gate-referred shift value and tolerance were used in the matching? Only "200 µV [15]" appears, in Appendix A.
- Q-2 (p.2): Does "the exact device" include the four overlapping gate layers and gate-to-gate oxides of the real device, or are all gates drawn in one plane at z = 0 as Fig. 1(a) and Fig. 2(d) suggest?
- Q-3 (p.2): Ref. [15] states "0 (1) electron in dot 3 (4)"; the paper has 1 electron under P3 and 0 under P4. Is the dot-to-gate numbering different, or is this a swap? Where does "18 electrons" come from?
- Q-4 (p.3): Which effective temperature Teff sets the scale of the lever arms, and are its model assumptions inside the quoted 95% bounds?
- Q-5 (p.3, p.7): How are the numerical-uncertainty components (ε_r, electron number, mesh, interpolation) combined into the "simulation interval", and is a deviation measured on one linecut valid over the 3D volume?
- Q-6 (p.4): The localization is on a 1 nm grid with dipole magnitudes in 1 Å steps. Is "1 nm in x" two grid points, and what is the continuous extent? Would 3.5 eÅ be tested?
- Q-7 (p.2, p.3): Only x, y, z orientations are tested. Are signs (±d) and state labels handled so that the signs of the measured lever arms (P negative, T2 positive) constrain orientation?
- Q-8 (p.4, p.8): How many synthetic fluctuators were run in all? Did the true configuration always lie inside the surviving set? Were the synthetic inputs noisy or exact, and is the true location of the Fig. 3 fluctuator inside the Fig. 3(b) and 3(c) regions?
- Q-9 (p.4): What is the source of the 20 µV "noise threshold" of Fig. 4? Does Fig. 4(d) support "most of the vertically oriented fluctuators ... are those with ... 1 eÅ" (the 1 eÅ segment is about 40% of the bar)?
- Q-10 (p.7): Why is a trap 0.1 nm below the gate (2.4 mV) not much smaller than one 1 nm below it (2.6 to 3.1 mV), and nearly uniform over x and y, when screening by the gate should scale the shift with distance to the gate?
- Q-11 (p.3): Where is αP = 0.053 eV/V measured, with what uncertainty?
- Q-12 (pp.5 to 6): References [19] to [36] are never cited in the text. Which statements were they meant to support (for example Stopa [34] for the simulation and the GUM [35, 36] for the uncertainty treatment)?
- Q-13 (p.8): Appendix D and the Fig. 7 caption cite "Fig. 6(a)" and "Fig. 6(b)" where Fig. 3(a) and a lever-arm comparison of synthetic fluctuators seem meant. Is there a missing figure or table of lever arms for the synthetic fluctuators?
- Q-14 (p.5): No data or code statement. Will the simulation code and the surviving-configuration sets be released?
- Q-15 (p.2, p.4): The inferred 3 to 4 eÅ is large next to the dipoles measured in alumina TLSs that the paper cites in [18]; is the "monopole displacement" a bare or an effective dipole, and is it compared with any microscopic candidate?
- Q-16 (p.4): The consistency set is built from six 95% intervals. What joint confidence does the surviving region carry?
- Q-17 (p.7): Which dipole and orientation does the Fig. 6 linecut use? A caption naming them is needed to read the sensitivity.
- Q-18 (p.2): Why are positions on the layer interfaces excluded from the search, when the stated aim includes identifying which interfaces host TLFs?
