# Phase 0: Extraction

## 1. Bibliographic header

- Title: Systematic Evaluation of Metal-Seeded Al2O3 Encapsulation Strategies for Scalable Graphene Field-Effect Transistor Fabrication
- Authors as printed: Anni Virta, Miika Soikkeli, Anton Murros, Leire Morillo, Alba Centeno, Amaia Rebollo, Amaia Zurutuza, Olli-Pekka Kilpi
- Venue: arXiv preprint (cond-mat.mtrl-sci), arXiv:2612.24362v1, submitted 15 Dec 2026. Publicly available. 11 pages.
- Landing page https://arxiv.org/abs/2612.24362v1 opened in this run: no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim)

Graphene field-effect transistors (GFETs) are highly sensitive to surface adsorbates, making device performance susceptible to extrinsic doping, hysteresis, and carrier mobility degradation. While encapsulation can mitigate the influence of these adsorbates, the chemically inert surface of graphene limits dielectric nucleation, complicating the deposition and often requiring surface modification. Here, we present a systematic comparison of atomic layer deposited (ALD) Al2O3 encapsulation strategies, investigating the impact of metal seeding and pre-deposition annealing on the electrical performance of GFETs. Three distinct encapsulation approaches are applied on an identical device platform, allowing for a statistical analysis of Dirac voltage, hysteresis, and carrier mobility. Metal-seeded encapsulation yields near-zero Dirac voltages (~0.2 V) with reduced device-to-device variability and significantly decreased hysteresis compared to direct ALD. The improved electrical performance, however, is accompanied by reduced carrier mobility likely due to increased graphene-dielectric interface scattering. An additional annealing step restores the carrier mobility while preserving the improved charge-neutrality-point stability offered by metal seeding. Mobilities exceeding 2000 cm2 V-1 s-1 are maintained across all encapsulation strategies. These findings provide quantitative insight into scalable GFET encapsulation strategies.

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 3): (a) back-gated GFET schematic; (b) process flow: E1 = ALD 30 nm Al2O3 at 200 °C; E2 = 1 nm Al + oxidation, then ALD; E3 = 1 nm Al + oxidation, 2 h anneal at 200 °C, then ALD. Gate: 7 nm Al2O3 + 3 nm HfO2; contacts and gate 3 nm Ti + 30 nm Au.
- Fig. 2 (p. 5): (a–d) overlaid Rsh vs VGS (−2 to 5 V) for None, E1, E2, E3. (e) VDirac box plots. Legend: None 3.90 ± 0.39 V (N=53); E1 0.27 ± 0.38 V (N=133); E2 0.18 ± 0.08 V (N=110); E3 0.20 ± 0.08 V (N=108). E1 has four points at about 1.28, 1.36, 1.50, 2.50 V (±0.02, read from panel e). E1 box spans about 0.02 to 0.50 V.
- Fig. 3 (p. 6): (a) one forward/backward pair per E1–E3 vs VGSO, arbitrary units, offset. Backward peaks at about +0.67 (E1), +0.15 (E2), +0.30 V (E3), ±0.05 V, read from the embedded image. (b) |ΔVDirac| points. Legend: E1 0.44 ± 0.23 V (N=131); E2 0.17 ± 0.03 V (N=93); E3 0.20 ± 0.09 V (N=87). E1 points fall in two clusters, about 0.1–0.42 and 0.5–0.8 V, plus one at 1.19 V.
- Fig. 4 (p. 7): Rtotal vs VGSO, E3, W = 50 µm, L = 5, 15, 25, 35, 45 µm. Peak values about 0.43, 1.13, 2.03, 2.78, 3.60 kΩ (±0.05).
- Fig. 5 (p. 7): mobility box plots. Electrons: E1 2683 ± 429 (N=27), E2 2077 ± 77 (N=20), E3 2406 ± 150 (N=22). Holes: E1 2679 ± 353 (N=27), E2 2213 ± 102 (N=20), E3 2713 ± 245 (N=22), cm2 V-1 s-1. Lowest points: about 1845 (E1, e), 1900 (E2, e), 2030 (E1, h). E3 hole median about 2705.
- Eq. (1) (p. 4): Rtotal = 2Rc + (Rsh/W) L.
- Eq. (2) (p. 4): n(VGSO) = (1/e) ∫0^VGSO Cg(V) dV.
- Eq. (3) (p. 4): µTLM = (1/Rsh)(1/n(VGSO)). No factor e, as rendered on the page.
- No tables. No capacitance data are plotted or quoted.

## 4. Methods

- Substrate: 200 mm p-type Si, 300 nm LPCVD Si3N4; local back gate Ti 3 nm / Au 30 nm, lift-off; source/drain the same (p. 3).
- Gate dielectric: Al2O3 7 nm + HfO2 3 nm, ALD 200 °C (p. 3).
- Graphene: CVD monolayer, wafer-scale transfer by Graphenea; O2 plasma patterning, PMGI/AZ5214 (p. 3).
- Encapsulation at chip level (p. 3): E2/E3 1 nm Al e-beam at 1 Å/s, oxidised 5 min in 50 Torr O2; 30 nm ALD Al2O3 at 200 °C (all); E3 2 h vacuum anneal at 200 °C in the ALD reactor immediately before encapsulation.
- Transfer curves: VDS = 100 mV; W = 10–50 µm, L = 5–45 µm; SEM offsets −0.2 µm (W), −1.4 µm (L) (p. 3).
- Hysteresis: forward and backward sweeps; ΔVDirac = VDirac,backward − VDirac,forward (p. 3).
- Acceptance: on/off > 4, Rsh at VDirac < 10 kΩ, gate leakage < 100 nA (p. 3).
- CV: MIG capacitors W = 400 µm, L = 250 µm, 0.1 V AC, 10 kHz (p. 3–4).
- Mobility: gated TLM, evaluated at n = ∓1 × 1012 cm-2 (p. 4).
- Statistics: mean and SD; box plots. No significance tests.

Sample lists:
- Abstract: "Three distinct encapsulation approaches are applied on an identical device platform".
- Methods (p. 3): "three encapsulation strategies (E1–E3) were implemented at the chip level".
- Results (p. 4): "135 measured devices for each encapsulation condition (E1–E3) and 60 devices for the unencapsulated sample".
- Conclusion (p. 8): "a statistically significant device population fabricated on an identical device platform".
- Data shown: None (Fig. 2), E1–E3 (Figs. 2, 3, 5), E3 only (Fig. 4). Unencapsulated devices have no hysteresis or mobility data.

Left unstated: number of chips, wafers and graphene transfers per condition; measurement ambient, temperature, humidity; time between fabrication and measurement; sweep rate, sweep start and direction conventions; which sweep gives the VDirac of Fig. 2; why hysteresis N is smaller than Fig. 2 N; what one unit of mobility N is and how many channel lengths enter each fit; how R² or bad fits were handled; Cg values (p. 7 says each strategy's own CV data were used) and at what bias range; contact resistance; which acceptance criterion rejected how many devices; whether the criteria were fixed before measurement; film continuity of the encapsulation.

## 5. Supplementary material

None supplied; none referred to in the text.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Systematic comparison of ALD Al2O3 encapsulation strategies on an identical platform with statistics (abstract; §4). Tier 1.
2. Metal-seeded encapsulation yields near-zero Dirac voltages (~0.2 V) compared with direct ALD (abstract; §4). Tier 2.
3. Metal seeding reduces device-to-device variability (abstract; §4). Tier 2.
4. Metal seeding significantly decreases hysteresis (abstract; §3; §4). Tier 2.
5. Metal seeding is accompanied by reduced mobility (abstract; §4). Tier 2.
6. The reduction is likely due to increased graphene–dielectric interface scattering (abstract). Tier 2.
7. Annealing restores mobility (abstract; §4). Tier 2.
8. Annealing preserves the CNP stability of metal seeding (abstract; §4). Tier 2.
9. Mobilities exceed 2000 cm2 V-1 s-1 for all strategies (abstract; §3). Tier 1.
10. Metal seeding + annealing gives low VDirac, reduced hysteresis, hole mobility exceeding 2700 cm2 V-1 s-1 (§4). Tier 2.
11. The strategy is scalable and offers improved stability and reproducibility (§4; §1). Tier 2.

## 8. Open questions

- Q-1 (p. 4–6): Why do 135 measured devices become 133/110/108 for VDirac and 131/93/87 for hysteresis, and do the rejected devices differ between recipes?
- Q-2 (p. 3, 4): Is the factor e missing from Eq. (3)?
- Q-3 (p. 4, 7): What Cg values were used for each recipe, and do they differ?
- Q-4 (p. 7): What is the unit counted by N = 27, 20, 22?
- Q-5 (p. 3): How many chips and wafers does each condition use?
- Q-6 (p. 7–8): Does "restores" (abstract) agree with "partially recovers" (p. 7) and with the electron values?
- Q-7 (p. 8): Is any time-dependent stability measured?
- Q-8 (p. 5): Where are the data showing that smaller devices have higher Rsh, and does Rsh here include contact resistance?
- Q-9 (p. 2): Do references 17–19 support the statement on hBN-encapsulated record mobility?
- Q-10 (p. 3, 6): Are hysteresis sweep rate, range and ambient the same for all recipes?
- Q-11 (p. 5): Is the Dirac voltage of Fig. 2 from the forward sweep?
- Q-12 (p. 2): Is direct ALD on pristine graphene (E1) a continuous film?

No text addressed to a reviewer or AI system was found.
