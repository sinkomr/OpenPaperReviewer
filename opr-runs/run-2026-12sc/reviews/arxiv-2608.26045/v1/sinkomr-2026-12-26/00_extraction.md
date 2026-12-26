# Phase 0: Extraction

## 1. Bibliographic header

- Title: Electrical manipulation of oxygen stoichiometry in multiterminal YBa2Cu3O7−δ junctions
- Authors: Daniel Stoffels, Caio C. Quaglio-Gomes, Nicolas Lejeune, Emile Fourneau, Pedro Schio, Huidong Li, Lourdes Fabrega, Anna Palau, Maycon Motta, Alejandro V. Silhanek
- Server: arXiv (cond-mat.supr-con), arXiv:2608.26045v1, submitted 26 Aug 2026. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2608.26045v1). No ancillary files listed.
- Supplementary Material S1–S3 is appended to the PDF (pp. 15–17).

## 2. Abstract (verbatim; the listing's abstract is the same text)

Local manipulation of oxygen stoichiometry offers a route to control the electronic properties of complex oxides, yet the selective modification of individual current-carrying branches through oxygen redistribution remains unexplored in multiterminal high-temperature superconducting junctions. In a YBa2Cu3O7−δ Y-shaped three-terminal device, we demonstrate the possibility to electrically control oxygen vacancy migration on a hand-picked terminal while largely preserving the other two. Oxygen-depleted propagating fronts are directly visualized by the resulting change in optical reflectivity and they are linked to the evolution of the electrical response. The process is highly directional and determined by the polarity of the applied current, allowing for the creation of either a converging or a diverging propagating front from the central node of the Y-shaped device. The associated changes in resistance exhibit relaxation on a timescale of minutes, driven by the vacancy concentration gradient. Effects of oxygen migration are also mapped by Kelvin Probe Force Microscopy and Scanning Laser Microscopy, which probe work-function changes and spatially resolved variations in the superconducting transition, respectively. Notably, the Tc contrast revealed by the latter provides a quantitative handle on the underlying oxygen content, enabling direct visualization of oxygen redistribution. Finite-element modeling and nanoprobe X-ray diffraction qualitatively reproduce the observed vacancy redistribution. These results establish a post-fabrication route to locally tune properties of superconducting multiterminal devices such as nanocryotrons, yTron, and tunable weak links.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): AFM image (narrowest section about 2 µm), wiring, pulse protocol, Rmax/Rmin vs Ipulse. Fig. 1d: Rmin about 690 Ω rising to about 722 Ω (±2 Ω) near 3.4 mA; "Cutoff 5%".
- Fig. 2 (p. 5): a–c, R1, R2, R3 after each of 15 runs (5 per terminal, negative polarity). Read at 300 dpi, ±0.3 Ω: R1 500.1 (run 0), 508.4 (1), 517.1 (5), 512.6 (6), 506.6 (15). R2 554.0 (0), 552.9 (5), 561.7 (6), 569.4 (10), 565.1 (11), 560.8 (15). R3 589.5 (0), 587.2 (10), 596.3 (11), 604.5 (15). d, the same normalised. e, R(t)/R(0) after 5 % runs at 225–330 K, 2 h: final values about 0.993 (225 K), 0.955 (300 K), 0.966 (325 K), 0.988 (330 K), ±0.002. f, Arrhenius plot, Ea = 0.52 ± 0.01 eV.
- Fig. 3 (p. 7): differential optical images after 5, 10, 15 runs on each terminal and cumulative images, one device, 15 runs per terminal.
- Fig. 4 (p. 8): KPFM maps. a, same device as Fig. 3, scale 0 to −0.3 eV. b, second device, positive polarity, 5 cycles per terminal, scale 0 to −0.2 eV.
- Fig. 5 (p. 8): a, R/R(95 K) vs T by transport before and after EM and reconstructed by SLM (400 × 600 nm region). The SLM curve falls from 1 to about 0.3 (±0.05) between 95 and 82 K and reaches zero near 45 K. b, map with p (0.08–0.16) and 7−δ (6.5–6.9) on the same linear colour scale. Tc,max = 89.3 K (p. 8).
- Fig. 6 (p. 9): finite-element oxygen maps and Rmin(Ipulse) for three successive configurations; pulses up to 5.00 mA; temperature map above 600 K at the peak. Initial XO = 0.9. Panel j is flat before the rise; panel o falls from about 679.5 to 676.5 Ω.
- Fig. 7 (p. 10): simulated relaxation over 1 h; stretched exponential τ = 81 min, β = 0.7 at 300 K (text p. 10).
- Fig. S1 (p. 16): 9 runs with 5, 7, 9 % cutoffs. S1d: peaks of the 5 % runs R1 1.061, R2 1.053, R3 1.045 (±0.003), relaxing to about 1.016 before the next run (R1). S1e: τ = 19.2 ± 1.9 min.
- Fig. S2 (p. 17): positive-polarity optical images after 3, 4, 5 runs and simulation.
- Fig. S3 (p. 17): a, c-axis profiles, pristine and after 1–3 runs; pristine about 11.695 Å, EM3 maximum about 11.708 Å (±0.002). b, simulation at 4.0–4.6 mA; maximum near d = 2.7 µm (experiment near 5 µm).
- Eq. (1) (p. 4): oxygen transport with diffusion and electromigration terms only. Eq. (2): D(T) = D0 exp(−Ea/kBT), D0 = 1.4·10⁻⁸ m²/s "from Ref. [17]", Ea = 0.5 eV. Eq. (3) (p. 6): stretched exponential; τ from 13.75 min (300 K) to 2.08 min (330 K), β = 0.455 ± 0.004.

## 4. Methods

- Samples: 50 nm epitaxial YBCO on SrTiO3 by PLD, three-terminal photolithography and ion-beam etching, Au contacts (p. 2). "Several devices with superconducting critical temperatures spanning from 83 to 89 K were measured, all yielding similar EM behavior" (p. 2). Data are shown for: the device of Fig. 1d; the 15-run device(s) of Fig. 2 and Figs. 3/4a; "a single new device" for relaxation (p. 6); "a second device" for Fig. 4b; the device of Fig. 5; the S1 device; the S3 devices.
- Electrical: two-wire circuit with series resistances; Ri from pairwise Rij = Ri + Rj; 12 ms pulses rising in 0.02 mA steps, 12 s probe at up to ±100 µA; run ends at a 5 % rise of Rmin.
- Optical: 50× objective with 2×, 550 ± 50 nm, polarised, background subtracted in Fiji, outliers masked.
- KPFM: Nanosurf DriveAFM, PtIr5 probe; about two weeks after optics.
- SLM: 532 nm, 1.5 µm spot, 188 Hz chopper, 10 µA bias, 30–95 K in 0.5 K steps.
- FEM: COMSOL, 2D film on a 5 µm thick, 60 µm disk; bottom at 300 K.
- XRD: Sirius CARNAÚBA, YBCO(005); constant offset subtracted per scan.
- Not stated: number of devices per result; delay between a run and the resistance values of Fig. 2; value of Z*; fit windows and residuals for Eq. (3); KPFM tip calibration; the Tc criterion for the SLM map in numbers; number of EM runs on the Fig. 5 device.

## 5. Supplementary material

Text S1–S3 with Figs. S1–S3 is in the PDF. Supplementary Videos 1–3 were not supplied (no ancillary files on arXiv; no published version found).

## 6. Data and code availability

"Main data" in the Université de Liège Dataverse, no identifier given; other data on request; no code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | EM controllable on a chosen terminal, largely preserving the other two | Abstract, Sec. 4 | 2 |
| 2 | Depleted fronts imaged optically and linked to electrical response | Abstract | 1 |
| 3 | Polarity selects converging or diverging fronts | Abstract | 2 |
| 4 | Relaxation on minutes, driven by the concentration gradient | Abstract, Sec. 4 | 2 |
| 5 | Ea = 0.52 eV consistent with oxygen diffusion in YBCO (conclusion only; registered as non-headline C-05) | Sec. 4 | 2 |
| 6 | SLM Tc contrast gives a quantitative oxygen content (6.50–6.85) | Abstract, Sec. 4 | 2 |
| 7 | FEM and nanoprobe XRD qualitatively reproduce the redistribution | Abstract | 2 |
| 8 | A post-fabrication route to tune multiterminal superconducting devices | Abstract, Sec. 4 | 2 |

## 8. Open questions

- Q-1 (p. 5): How long after each run were the Fig. 2 resistances measured, given that run 1 raises R1 by 1.7 % while the cutoff is 5 %?
- Q-2 (p. 5): Do the already-modified terminals keep their state while another is driven?
- Q-3 (p. 4): Does D0 from the cited measurement apply with an activation energy other than the one it was fitted with?
- Q-4 (p. 6): Do Refs. [43, 44] report energies near 0.52 eV?
- Q-5 (p. 4): Does Eq. (1) contain any thermomigration term?
- Q-6 (p. 8): Does Ref. [47] give a relation between p and oxygen content?
- Q-7 (p. 17): Is the XRD c-axis change consistent with the SLM depletion to 6.5?
- Q-8 (p. 8): Why does the local SLM curve drop mostly near 88 K at the centre of the depleted region?
- Q-9 (p. 6, Fig. 2e): How much relaxation is lost before the first sample at 330 K?
- Q-10 (p. 8): Fig. 5 caption gives circles for "before" and squares for "after"; the legend has the reverse.
- Q-11 (p. 10): The simulated τ is 81 min against 13.75 min measured at 300 K.
- No text addressed to a reviewer or AI system was found. The paper declares use of ChatGPT for language editing.
