# Extraction

## 1. Bibliographic header

- Title: Wireless readout and control of cavity magnon-polaritons via photonic modes delocalised across a gap
- Authors as printed: Alban Joseph, Ryan D McKenzie, Amy Eden, Morven Last, Shannon Howard, Alžbeta Oravcová, Mawgan A Smith, Robert L Stamps, Rair Macêdo
- Server: arXiv (cond-mat.mes-hall); identifier arXiv:2611.28347v1, 20 Nov 2026. Publicly available. 26 pages (13 main, 13 supplementary in the same PDF).
- Notices on the landing page (https://arxiv.org/abs/2611.28347v1): none seen; only v1.

## 2. Abstract (verbatim, from the paper; the listing matches apart from dash style)

"In cavity magnonics, photon–magnon hybridisation is typically detected by measuring the cavity response (i.e. measuring cavity resonance shifts through its reflection or transmission spectra). While a large body of work in the field has focused on three-dimensional cavities, a variety of two-dimensional resonators have also been explored as hosts for photonic modes due to their compatibility with on-chip integration. Nevertheless, the readout approach remains largely unchanged. Here, we demonstrate remote excitation and readout of cavity magnon-polaritons using two spatially separated, wirelessly coupled ring resonators. Through inductive coupling, energy is transferred between the resonators, enabling the magnonic system to be excited by one resonator while its hybrid-mode spectrum is detected through measurements of the other. We demonstrate wireless readout of cavity magnon-polaritons at separations ranging from millimetres to centimetres, identifying their characteristic response in the remotely measured spectrum. This establishes wireless resonator coupling as a route to remote interrogation of hybrid photon–magnon systems."

## 3. Figures, tables, equations

- Fig. 1 (p.3): (a) stacked-ring schematic; (b) |S11| vs d with mode frequencies as circles; (c) J(d). Read from (b), ±3 MHz: lower/upper circles (GHz) 4 mm 6.143/6.420; 6 mm 6.183/6.317; 8 mm 6.191/6.285; 10 mm 6.192/6.267; 12 mm 6.191/6.254; 14 mm 6.184/6.246; 16 mm 6.185/6.241; 18 mm 6.178/6.235. Read from (c), ±2 MHz: J/2π = 108, 59, 42, 34, 29, 30, 26, 27 MHz (text: 107.8 at 4 mm, 58.9 at 6 mm, p.3).
- Fig. 2 (p.5): (a) geometry and COMSOL field; (b–d) field-swept |S11| at θ = 0°, 45°, 90°; (e) g(θ) with |cos θ| curve (g0/2π = 21.8 MHz, p.4) and COMSOL. Read from (e), ±1 MHz: experiment 0°: 23; 45°: 18.5; 90°: 6.4; 135°: 13; 180°: 16; 225°: 20; 270°: 0; 315°: 17; 360°: 23. COMSOL 75°/105°: 9.5.
- Fig. 3 (p.6): (a) configuration; (b–e) |S11| and |S12| field sweeps at d = 6 and 18 mm.
- Fig. 4 (p.7): magnon-induced change in |S12| and group delay at d = 6, 18 mm. Values in text p.7–8: +3.1/−5.2 dB (6 mm), +6.4/−9.6 dB (18 mm); delay +17.8 ns, −31.9 ns (18 mm); colour scales ±10 dB, ±35 ns.
- Fig. S1 (p.14): two-arm ring and its four S-parameters. Fig. S2 (p.16): calculated vs measured two-arm spectra (κint 25, κext 10, |β| 17.75, βd 5 MHz, φ 197°).
- Fig. S3 (p.19): model |S11| at θ = 0°, 45°, 90°. Fig. S4 (p.20): measured and COMSOL spectra at crossing vs θ. Fig. S5 (p.24): measured and simulated |S11|, |S21| vs d. Fig. S6 (p.24): J(d), measured vs COMSOL; COMSOL read ±3 MHz: 4 mm 88; 6 mm 47; 8 mm 33; 10 mm 22; 12 mm 18; 14 mm 18; 16 mm 14; 18 mm 14.
- Fig. S7 (p.25): S11, S21, S12, S22 field sweeps at d = 4, 6, 8, 10, 18 mm. Dip minima far from the crossing, estimated by colour-bar mapping (±10 MHz): S22 (ring 2) 6.156, 6.184, 6.191, 6.190, 6.177 GHz; S11 (ring 1) lower dips 6.152, 6.187, 6.195, 6.198 and 6.229 GHz (18 mm). Peak |S12| at 18 mm ≈ −13 dB.
- Fig. S8 (p.26): coupled-mode model S-parameters (identical resonators; J = 100, 45, 20 MHz; Jd = 15, 3, 1 MHz; g0 = 10 MHz; κm = 3 MHz).
- Equations: (1) two-ring Hamiltonian; (2) single ring + magnon; (3) S11 single ring (includes χm²); (4) two rings + magnon; (5) S11; (6) S21; (7) Polder tensor; S1–S56.

## 4. Methods

- Resonators (p.9): microstrip rings, r = 4.5 mm, RO4350B εr 3.48, h 0.76 mm, 35 µm Cu, width 1 mm, capacitive stub length 0.6 mm, gap 0.2 mm, feed 1.72 mm; εeff ≈ 2.63, λg ≈ 29.8 mm.
- Sample: one YIG sphere, 0.25 mm diameter (Ferrisphere), on a post ("ceramic rod", p.4).
- Samples by section: abstract: two ring resonators (YIG not named); methods: one ring design and one sphere; results: two nominally identical single-arm rings, one two-arm ring (p.4, S1), one sphere; conclusion: two rings and one sphere. Data shown for: ring 1, ring 2 (Figs. 1, 3, 4, S5, S7), a single loaded ring (Fig. 2, S4; which of the two is not stated), two-arm ring (S1, S2).
- Bare-ring values (p.2–3): ring 2: 6.23 GHz, κl 61.2, κext 10.7, κint 50.5 MHz; ring 1: 6.21 GHz, κl 62.97, κext 15.8, κint 47.2 MHz; Δ = ω2 − ω1 = 2π×20.2 MHz. κm/2π = 3.9 MHz (p.4).
- Instruments (p.9): R&S ZNLE18 VNA, 0 dBm, IF 500 Hz; GMW 3470 electromagnet, CAEN supply; qkit. Field axis calibrated from the magnon frequency via Kittel relation with assumed γ. Room temperature.
- Simulation: COMSOL RF module (p.9). Analysis: Python, NumPy, SciPy, Matplotlib.
- Not stated: VNA calibration or reference plane; how d and lateral alignment were set and their tolerance; termination of port 2 in "reflection" data; number of assemblies or repeats; fit procedure for g(θ), κm, the hybrid-mode couplings (17.0 → 18.5 etc.), and the 15.5 → 19.5 MHz; how J is computed beyond 10 mm; how the "magnon-free" reference and group delay were processed; any uncertainty.

## 5. Supplementary material

Supplied in the same PDF (Notes A–D, Figs. S1–S8). No ancillary files on arXiv. The main text's "Supplemental Note C" for S22 is in fact Note D (Fig. S7).

## 6. Data and code availability

"All experimental data presented in this study is available at DOI TBC" (p.9). No code statement.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| 1 | Remote excitation and readout of cavity magnon-polaritons with two wirelessly coupled rings (abstract, p.1) | 2 |
| 2 | Hybrid-mode spectrum detected through the other resonator, which has no magnetic element (abstract; p.8 summary) | 2 |
| 3 | Readout at separations from millimetres to centimetres (abstract) | 2 |
| 4 | Separation sets how magnon coupling is shared; it concentrates in the mode on ring 2 as rings are drawn apart (p.6, p.9) | 2 |
| 5 | Magnon interaction with the transmitted signal strengthens with separation (p.6–8) | 2 |
| 6 | Modulation of transmission by up to 16 dB peak-to-peak (p.7, p.9) | 2 |
| 7 | Delays of tens of nanoseconds, tuned by field (p.9) | 2 |
| 8 | Link remains substantial to 18 mm, tunable J (p.3, p.9) | 1 |

## 8. Open questions

- Q-1: Does Fig. 1(b)'s 277 MHz splitting at 4 mm agree with J/2π = 107.8 MHz from Ω = √(Δ² + 4J²)? (p.3)
- Q-2: Which ring is lower in frequency: ring 2 (p.6 text) or ring 1 (p.2–3 values)? (p.2, p.6)
- Q-3: Is g0 < κl compatible with calling the response magnon-polaritons with resolved hybridisation? (p.4)
- Q-4: How is J obtained beyond 10 mm, and why does it level off? (p.3)
- Q-5: Do measured and COMSOL J agree "excellently" when they differ by up to about 2×? (p.23–24)
- Q-6: Why does the supplement use g0 ≈ 10 MHz while the main text gives 21.8 MHz? (p.18, p.25)
- Q-7: How does a 20 ns magnon storage time hold when the magnon is coupled to a lossy ring? (p.8)
- Q-8: Is the positive delay (17.8 ns) "tens of nanoseconds"? (p.8, p.9)
- Q-9: How were the mode couplings 17.0, 18.5, 13.5, 12.0, 15.5, 19.5 MHz extracted, and with what uncertainty? (p.6)
- Q-10: Why is an upper-mode coupling quoted at 12 mm when that crossing is said to be unresolved beyond 10 mm? (p.6–7)
- Q-11: Where is the data DOI? (p.9)
- Q-12: Do Figs. S7, S8 captions match their panels (separations, letters)? (p.25–26)
- No text addressed to a reviewer or AI system was found.
