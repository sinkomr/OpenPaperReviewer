# Phase 0: Extraction

## 1. Bibliographic header

- Title: Ultrastrong Au-Te bonding drives disorder in monolayer ZrTe5 on gold
- Authors as printed: Konrád Kandrai, Zoltán Tajkov, Péter Kun, Levente Tapasztó, János Koltai, Péter Nemes-Incze
- Server and identifier: arXiv:2609.12836v1 (submitted 11 Sep 2026); 16 pages; publicly available
- Notices: none on the arXiv listing (https://arxiv.org/abs/2609.12836v1).
- Published version: the same title and authors appear in Scientific Reports, doi:10.1038/s41598-026-71902-7 (C-023). Its text was searched for the key numbers and passages, which match; no update record was checked beyond the article page. This review is of arXiv v1.

## 2. Abstract (verbatim)

"Monolayer ZrTe5 is predicted to host a large-gap quantum spin Hall phase, motivating efforts to isolate single layers of the material. Gold-assisted exfoliation produces clean monolayers of many chalcogen-terminated van der Waals crystals, but the strong Te-Au bond may compete with the bonding network of the ZrTe5 layer itself. Across tens of samples, low-temperature scanning tunneling microscopy on gold-exfoliated flakes shows a disordered monolayer surface in the overwhelming majority of cases, while thicker flakes preserve the characteristic quasi-one-dimensional chain structure. Ab initio calculations of the ZrTe5/Au(111) interface reproduce this asymmetry and resolve its mechanism: the Te atoms facing the gold chemisorb, rupturing the weak zigzag Te-Te bonds that cross-link the ZrTe3 chains, turning the discrete bond-length spectrum of the crystal into a continuous one, while the chains persist as distorted units. Charge analysis shows the signature of covalent Te-Au bonding with a modest transfer that hole-dopes the monolayer; in the bilayer, the distortion and the doping stay confined to the layer contacting the gold, and the chemisorption and disorder each preclude the predicted quantum spin Hall phase. The same quasi-covalent Te-Au bond may perturb the contact layer of other gold-exfoliated Te-terminated crystals, particularly those with weakly connected intralayer networks."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): (a) optical image with three faint ribbons; (b) 300 K STM, 50 pA, 0.5 V, no lateral scale bar; (c) 9 K STM, 500 pA, 0.5 V, line section 0–165 nm, heights about 1.0 nm (background) to 2.1 nm.
- Fig. 2 (p. 5): (a) disordered monolayer, 10 nm bar, 0–0.75 nm scale; (b) crystalline monolayer beside gold, 30 nm bar, inset 1.3 nm period; (c) FFT of (a) with faint circled features near 1/1.3 nm⁻¹; (d) FFT of (b) with sharp peaks.
- Fig. 3 (p. 6): (a) monolayer on Au before and after relaxation, strain colour ±7.4 %; (b) pair-distance distributions, "freestanding" and on gold: top panel has Zr–Te peaks at 2.955, 2.975, 3.005 Å and discrete Te–Te peaks; (c) bilayer on Au; (d) distributions for near and far layer.
- SI Table S1 (p. S6): Bader Δn, freestanding: Zr −1.535; Te(d) 0.374 (SOC), 0.373; Te(z) 0.128, 0.129; Te(a) 0.508.
- SI Eq. S1: Δρ = ρ(ZrTe5/Au) − ρ(Au) − ρ(ZrTe5).
- SI Fig. S1–S3: Zr–Te and Au–Te distances; bond lengths and angles; 33 Te–Au bonds, mean 2.89 Å, on 23 of 70 Te.
- SI Fig. S4–S5: Bader charges against height; charge-density-difference maps.
- SI Fig. S6: height histograms; disordered 0.47 nm (peak near 1.92 nm and a shoulder near 2.42 nm, read ±0.1 nm); crystalline 0.6 nm (two peaks, 0.53 and 1.12 nm).
- SI Fig. S7: two more disordered monolayers with chain remnants. Fig. S8: atomically resolved MoS2, MoSe2, WSe2, WTe2 on gold.

Values in the text: Zr–Te 2.975 ± 0.024 Å freestanding, 2.982 ± 0.048 Å on gold, range 0.102 → 0.229 Å (p. 6); 14 of 32 short Te–Te contacts stretch beyond 3.0 Å; 23 of 24 interface Te bonded, mean 2.89 Å; angle width 1.9° → 5.4° (p. 7); 0.37 e per cell, 6.6 × 10¹³ cm⁻²; adhesion 2.43 eV per cell = 44 meV/Å², interlayer 1.10 eV = 20 meV/Å², bilayer separation 1.16 eV; MoS2 ratio "1.2–1.5" (pp. 7–8). SI: closest Te–Au vertical gap 1.92 Å; pull-down 0.15–0.2 nm; ≈0.1 nm density-of-states deficit (p. S9).

## 4. Methods

- Samples: ZrTe5 crystals (HQ Graphene), exfoliated in N2 (water and oxygen ≤ 0.1 ppm) onto template-stripped Au from films evaporated on mica or Si; vacuum-suitcase transfer. Sample lists: abstract "tens of samples"; results "Across tens of samples"; methods give no number. Controls: MoS2, MoSe2, WSe2, WTe2.
- STM: RHK PanScan Freedom, 300 K and 9 K, 5 × 10⁻¹¹ Torr, cut Pt/Ir tips; optical navigation (±5 µm) and coarse-motor search.
- DFT: VASP, PAW, optB86b-vdW, 500 eV, forces < 3 meV/Å, no spin–orbit in relaxations and energies; 20×6×1 k-points (unit cell), 2×2×1 (supercell); 6-layer Au(111) slab, bottom 2 fixed; 7 ZrTe5 unit cells, 312 Au, 14 Zr, 70 Te; mismatch < 2 %.
- Analysis (SI): ASE neighbour lists, CrystalNN, Henkelman Bader, OVITO strain.
- Unstated: number of flakes, samples and regions imaged and how many were disordered, quasi-ordered or crystalline; z calibration; how heights were levelled; which structure Fig. 3b "freestanding" is; how lateral registry and starting height on Au were chosen; dipole correction; convergence tests; which ZrTe5 lattice constants were strained.

## 5. Supplementary material

Supplied as the arXiv ancillary file ZrTe5_mono-gold_SI.pdf (14 pages, Sections S1–S4). Nothing referred to is missing.

## 6. Data and code availability

"available in the Zenodo repository, doi.org/10.5281/zenodo.19680005". That version (21 April 2026, earlier title) lists images, STM files and distance distributions but no structure files; the arXiv page links the later version 10.5281/zenodo.22709167, which adds the relaxed structures (C-002).

## 7. Headline claims

1. E-01 Au–Te bonding is "ultrastrong" (title). Tier 2.
2. E-02 It drives the disorder of the monolayer (title, conclusions). Tier 2.
3. B-01 Monolayers on gold are disordered in the overwhelming majority of cases. Tier 2.
4. B-02 Thicker flakes keep the chain structure. Tier 1.
5. C-01 Chemisorption ruptures the weak zigzag Te–Te bonds. Tier 2.
6. C-02 A discrete bond-length spectrum becomes continuous. Tier 2.
7. D-01 Covalent Te–Au bonding. Tier 1.
8. E-03 Chemisorption and disorder each preclude the QSH phase. Tier 2.

## 8. Open questions

- Q-1 How many samples, flakes and regions were imaged, and how many fell in each class? (pp. 4, 9)
- Q-2 Where are the thicker-flake images from these substrates? (p. 4)
- Q-3 Is the Fig. 3b "freestanding" structure the one whose statistics are quoted? (p. 6; SI S1)
- Q-4 Which Te–Te contacts break, zigzag or dimer? (p. 7)
- Q-5 Is 0.47 nm a step height or a feature of a broad histogram? (SI Fig. S6c)
- Q-6 Does the 1.92 Å gap compare like with like against 3.72 Å? (SI S3)
- Q-7 Do the Table S1 charges sum to zero? (SI S2)
- Q-8 How does 44 meV/Å² compare with published Au adhesion values? (p. 8)
- Q-9 Is there an electronic-structure calculation behind the QSH statement? (p. 8)
- Q-10 An earlier preprint by overlapping authors (C-022) said no monolayer gave clear atomic resolution; is the crystalline flake a later result? (p. 4)
