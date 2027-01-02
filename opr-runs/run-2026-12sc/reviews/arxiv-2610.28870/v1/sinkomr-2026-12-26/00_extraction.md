# Phase 0: Extraction

## 1. Bibliographic header
- Title: Development of a Prototype Superconducting Radio-Frequency Multicell Cavity for Compact, Conduction-Cooled Accelerators
- Authors as printed: J. Vennekate, J. Armstrong, G. Ciovati, K. Harding, A. O'Brien, P. Owen, U. Pudasaini; D. Packard, D. Vollmer; T. Schultheiss
- Venue: arXiv physics.acc-ph; the listing and PDF state "Published in IEEE Transactions on Applied Superconductivity, 2026", DOI 10.1109/TASC.2026.3732991
- Version reviewed: arXiv:2610.28870v1 (20 Oct 2026), 13 pages. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2610.28870v1). The publisher page was not opened.

## 2. Abstract
Jefferson Lab and General Atomics are jointly advancing compact, high-power irradiation systems capable of delivering electron-beam powers in the hundreds of kilowatts based on superconducting radio-frequency (SRF) technology. A critical step toward deploying SRF accelerators in industrial environments is replacing traditional liquid-helium cryogenic systems with conduction-cooled cryomodules powered by commercial cryocoolers. This paper reports recent progress in the design, fabrication, and testing of a prototype three-cell SRF cavity developed at Jefferson Lab and evaluated in a dedicated horizontal test cryostat at General Atomics. Peak surface magnetic fields up to 18.4 mT, corresponding to accelerating gradients of approximately 4.3 MV/m, were achieved in one of the cells. The results provide key insights into cavity preparation, thinfilm coating, mechanical robustness, and cryogenic integration, offering guidance for the continued maturation of compact, conduction-cooled SRF accelerators for industrial irradiation applications.

The arXiv listing abstract matches apart from TeX markup.

## 3. Figures, tables, equations
- Fig. 1-2 (pp. 2): bare and ring-welded three-cell. Text: G ≈ 272.6 Ω, Bpk/Eacc ≈ 4.30 mT/(MV/m), wall 2.56-1.55 mm (1.43 mm after machining), rings 2.8 mm; flatness 97.52 % to 97.28 %.
- Fig. 3 (p. 2): 2 K baseline; 16.3 MV/m, Q0 ≈ 1.65e10.
- Fig. 4 (p. 3): flange covers. Figs. 5, 9 (pp. 3-4): 4.3 K Q(E) after first and second coating; 7.7 MV/m; 8.9 MV/m, read Q0 ≈ (4.3 to 5.0)e9 at 8.85-8.95 MV/m.
- Figs. 6-8, 10 (pp. 3-5): inspection, underbead, furnace, OST set-up and defect.
- Fig. 11 (p. 5): thermal simulation, 3.97-5.66 K at 10.5 MV/m. Fig. 12: plated cavity (about 3.6 mm Cu per side).
- Table I (p. 6): 4 K π frequencies 1.287875, 1.287400, 1.287625, 1.286371 GHz.
- Fig. 13 (p. 6): post-plating Q(E); read Q0 ≈ (4.0 ± 0.4)e8 at 4.5 MV/m, ≈ 1e9 near 3.9 MV/m, ≈ 7.5e9 at low field.
- Fig. 14-15 (p. 6): passband patterns; 2π/3 peak fields, about 44.2 / 8.5 / 43 mT at 47 W.
- Eqs. 1-6, Fig. 16 (pp. 5-7): penetration depth fit; Tc = 17.83 ± 0.02 K, λ0 = 158.42 ± 2.69 nm.
- Figs. 17-19, 21, 22 (pp. 7-9): cryostat, sensors, heaters, boom.
- Table II (p. 8): room-temperature π frequencies 1.285088, 1.284938, 1.283600, 1.283513 GHz.
- Fig. 20 (p. 8): bent cavity. Figs. 23-25 (pp. 9-10): cooldown temperatures; fluxgates, read from -101 to +133 µT (± 3 µT).
- Fig. 26-27 (p. 10): powers, temperatures, damaged connector.
- Figs. 28-29 (p. 11): bead pulls; after-HTC π peaks 3.6, 7.5, 11.45 (± 0.1 a.u.).
- Eqs. 7-8, Fig. 30 (p. 11): Q0 vs Bpk; π cell 3 to 16.9 mT, π/3 cell 2 to 18.4 ± 1.5 mT, 2π/3 cell 3 to about 14 mT; T 2.6-3.6 K.

## 4. Methods
Sn vapour diffusion (500 °C nucleation; 1200/1150/1100 °C), 3 g Sn + 1.5 g SnCl2; electropolish about 50 µm; cold spray plus pulse plating; vertical tests at 2 K and 4.3 K; optical inspection; OST; bead pull; three Sumitomo RDE-418D4 coolers, four straps, 16 Cernox, six fluxgates; RF limited below 70 W.
Samples: one three-cell (all results); a two-cell for weld trials; a single-cell NbTi-flange qualification (no data shown). Abstract, results and conclusion name the same three-cell.
Not stated: RF power calibration and uncertainty budget, coupling (Qext), fluxgate zeroing, thermal-model inputs, fit weighting, number of repeat measurements.

## 5. Supplementary material
None referred to and none supplied. No ancillary files on the arXiv page.

## 6. Data and code availability
No statement.

## 7. Headline claims
A-08 (tier 2), B-07 (2), D-01 (2), D-02 (2), D-08 (2), D-09 (1).

## 8. Open questions
- Q-1: Do the signs of the frequency shifts in the text agree with Tables I and II? (pp. 6-9)
- Q-2: Does the post-plating Q0 quoted on p. 5 agree with Fig. 13?
- Q-3: Is Eq. 4 consistent with the Δλ of Eq. 2? (p. 6)
- Q-4: Are the "field ratios" of p. 11 field or energy ratios?
- Q-5: Is 4.3 MV/m an accelerating gradient if it comes from the π/3 mode? (p. 11)
- Q-6: Does the IMP comparison follow arithmetically and like for like? (p. 11)
- Q-7: What are the 40-130 µT fluxgate readings? (p. 10)
- Q-8: What limited the conduction-cooled test: cavity or input line? (p. 10)
- Q-9: Was the peak coating temperature lowered (p. 12) or not (p. 3)?
- Q-10: Do simulation ring and copper thicknesses match the hardware? (p. 5)
No text addressed to a reviewer or AI system was found.
