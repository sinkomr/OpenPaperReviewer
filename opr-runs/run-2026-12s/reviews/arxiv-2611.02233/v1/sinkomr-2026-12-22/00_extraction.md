# Phase 0: Extraction

## 1. Bibliographic header

- Title: Ferroelectric Switching in x-cut MgO-doped Thin-Film Lithium Niobate: Implications for Periodic Poling and Domain-Wall Electronics
- Authors as printed: Niels Staal, Michael Rüsing, Tobias Babai-Hemati, Boris Koppitz, Nivedita Vishnukumar, Laura Bollmers, Noah Spiegelberg, Philipp Mues, Sebastian Lengeling, Tobias Schwabe, J. Christoph Scheytt, Christof Eigner, Lukas M. Eng, Laura Padberg, Christine Silberhorn
- Server and identifier: arXiv:2611.02233v1 [cond-mat.mtrl-sci], 1 Nov 2026 (paper dated 3 November 2026). Public.
- Landing page https://arxiv.org/abs/2611.02233v1 opened: no withdrawal or correction notice seen; no ancillary files.
- The acknowledgments state that parts of the manuscript were drafted and improved with an AI model. No text addressed to a reviewer or AI system was found.

## 2. Abstract (verbatim)

"Thin-film lithium niobate (TFLN) revives a mature ferroelectric as a wafer-scale platform for integrated photonics and, increasingly, for domain-wall electronics such as nonvolatile memories and memristors. Both applications rely on controlled ferroelectric switching, which is poorly understood in TFLN: periodic poling consistently requires electric fields above 30 kV/mm, far above the coercive fields of about 21 kV/mm and 4.5 kV/mm of bulk congruent and 5 mol% MgO-doped lithium niobate, respectively. Here, we present systematic ferroelectric hysteresis measurements on x-cut, 5 mol% MgO-doped TFLN with coplanar electrodes as used for periodic poling, combining the positive-up-negative-down (PUND) method with second-harmonic microscopy (SHM). We obtain a spontaneous polarization of (0.72 ± 0.02) C/m2, consistent with bulk values, while the coercive field varies between 24 and 40 kV/mm with the voltage ramp rate and depends on the electrode geometry. We identify three contributions to the high coercive fields: (i) fast voltage ramps, (ii) finger electrodes, and (iii) the coplanar surface-electrode geometry. Together with bulk data, the coercive field follows a single power law of the ramp rate over five orders of magnitude, showing that the high fields are dominated by switching dynamics rather than by intrinsic thin-film properties. Moreover, the apparent internal field depends on the electrode geometry, and reverse switching leaves buried, electrically isolated domains. These results provide guidelines for scalable, fab-compatible periodic poling—one of the principal bottlenecks of TFLN device integration—and for the write and erase operation of TFLN domain-wall devices."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Table I (p.3): published periodic-poling recipes. MgO:TFLN peak fields ≈25, ≤40, ≤60, ≈31.3, ≈36.6, ≈33.3, ≈31.7, 60, 80, ≈40, ≈85, ≈25 (ridge, no cladding, 136000 kV/(mm s)), ≈40 (ridge through cladding at 250–300 °C, 133000). Ref. 63 ≈25 (250 nm film). Congruent TFLN includes ≈26.6 (ref. 61), ≈28.6–41.3 (ref. 62), ≈30 (ref. 60). Film thicknesses include 200, 250 and 300 nm.
- Fig. 1, 2 (pp.5–6), Table II (p.8), Eqs. (1)–(11): tutorial and PUND definitions. Eq. (4): E_int = (E_C,f − |E_C,b|)/2. Eq. (12) (p.9): E_C = E_C^qs + A_E (dE/dt)^α.
- Fig. 3 (p.9): sample: 600 nm x-cut MgO:TFLN / 2 µm SiO2 / Si; electrodes; d = 40 µm.
- Fig. 4 (p.11): raw PUND, finger electrodes, 4×10^4 kV/(mm s): capacitive plateau ≈6.5 µA; switching peak ≈2–3 µA; reverse peak ≈0.8 µA, broad.
- Fig. 5a (p.12): TFLN loop: P_S 0.72 C/m^2; E_C,f 32.0 ± 0.3; E_C,b −28.1 ± 0.3 kV/mm; remanence after reverse ≈ −0.5 C/m^2. Fig. 5b: bulk z-cut, 1.8 kV/(mm s): 10.7 ± 0.1 / −9.7 ± 0.1 kV/mm, P_S ≈ 0.76.
- Fig. 6 (p.13): SHM top views before (a), after forward (d), after reverse (g); side-view sketches.
- Fig. 7 (p.15): three electrode areas 1.8, 0.6, 0.3 ×10^-9 m^2: E_C,f 32, 32, 32; E_C,b −30, −26, −28 kV/mm. Capacitive plateaus ≈17.5, 8.5, 6.4 µA (±0.5, read); P-pulse peak for A1 ≈33 µA.
- Fig. 8 (p.16): finger vs planar: E_C,f 32.0 / 30.9; E_C,b −28.1 / −24.1 (all ±0.3); remanence −0.47 / −0.38 C/m^2.
- Fig. 9 (p.17): (a) pulses; the 4×10^5 pulse peaks at ≈1.7 kV (≈42.5 kV/mm), the 1×10^5 pulse at ≈2.1 kV. (b) loops: the 4×10^3 loop reaches ≈ +1.13 / −1.3 C/m^2; the 4×10^5 loop crosses P = 0 at ≈ +41 / −40 kV/mm, within 2 kV/mm of the pulse peak. (c, d) E_C,f ≈ 24, 32, 36, 40 and |E_C,b| ≈ 12, 28, 32, 40 kV/mm (±0.5, read); joint fit α = 0.11 ± 0.01.

## 4. Methods

- Samples (p.9): x-cut 5 mol% MgO:TFLN (NanoLN), 600 nm, on 2 µm SiO2 / Si; Cr 170 nm / Au 30 nm electrodes, e-beam lithography; finger (length 495 µm, fingers ≈10 µm long, ≈1.2 µm wide, Λ = 3 µm) and planar electrodes, gap 40 µm. Bulk reference: 200 µm z-cut 5 mol% MgO:LN (Yamaju), liquid NaCl electrodes, contact area 4.9 mm^2, aixACCT TF2000, 3 kV, 0.03 Hz.
- Setup (pp.9–10): DAQ 16-bit 200 kS/s, Trek 20/20C, 99.2 kΩ shunt, TDS 2024C 8-bit; insulating fluid.
- Pulses (p.10): triangular, 1.6 kV, 1 ms rise and fall; delay P–U and N–D > 10 s; 1–2 min between pairs. Ramp rates 4×10^3, 4×10^4, 1×10^5, 4×10^5 kV/(mm s). E = U/d.
- Analysis (p.11): charge integrated, loop centred; transients excluded; E_C from linear fits of E(P) near zero; uncertainty "dominated by the field resolution of 1 kV/mm".
- SHM (p.10): Zeiss LSM 980, 920 nm, NA 0.75.
- Sample lists: abstract: x-cut 5 mol% MgO TFLN with coplanar electrodes; methods: finger and planar geometries; results: finger (Figs. 4–6, 9), three finger electrode lengths (Fig. 7), planar and finger (Fig. 8), "other samples" (up to 100 kV/mm, not shown); conclusion: no sample list.
- Unstated: number of devices and chips; whether each loop/ramp rate used a virgin device; repeatability; which device was imaged; uncertainty of film thickness and electrode length; SHM intensity-analysis procedure; fit weighting and source values taken from Koppitz et al.; data availability.

## 5. Supplementary material

None supplied; the text refers to none. Not shown: the experiments up to 100 kV/mm on other samples.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. First comprehensive/systematic hysteresis measurements of x-cut MgO-doped TFLN (abstract, pp.4, 20). Tier 2.
2. P_S = 0.72 ± 0.02 C/m^2, consistent with bulk (abstract, p.11). Tier 1.
3. E_C varies 24–40 kV/mm with ramp rate (abstract, p.17). Tier 2.
4. E_C depends on electrode geometry; finger electrodes contribute (abstract, p.16). Tier 2.
5. The coplanar surface-electrode geometry contributes to high E_C (abstract, conclusion). Tier 2.
6. A single power law over five orders of magnitude (abstract, p.18). Tier 2.
7. High fields are dominated by switching dynamics, not intrinsic film properties (abstract, pp.18, 20). Tier 2.
8. Apparent internal field depends on electrode geometry (abstract, p.12). Tier 2.
9. Reverse switching leaves buried, electrically isolated domains (abstract, p.14). Tier 2.
10. Guidelines for periodic poling and domain-wall write/erase (abstract, pp.19–20). Tier 2.

## 8. Open questions

- Q-1: Is the 4×10^5 kV/(mm s) coercive field set by the pulse's peak voltage? (p.17)
- Q-2: Is the 4×10^3 loop, with polarization ≈1.6× P_S, good enough to yield E_C? (p.17)
- Q-3: How many devices were measured, and how much do E_C values scatter between nominally identical devices? (all)
- Q-4: Table I shows the sub-curve Yawen point is the room-temperature one; why does the text explain it by elevated temperature? (p.18)
- Q-5: Do refs. 115, 117, 118 report α for congruent LN? (p.17)
- Q-6: Does ref. 107 report 4.5 kV/mm for MgO:LN? (pp.11, 19)
- Q-7: How is periodic poling "consistently above 30 kV/mm" reconciled with Table I entries at 25–29? (abstract, p.3)
- Q-8: Where is the evidence for contribution (iii)? (p.19)
- Q-9: Does P_S discriminate Li out-diffusion at all? (p.19)
- Q-10: Do capacitive currents in Fig. 7a scale with electrode area? (p.15)
