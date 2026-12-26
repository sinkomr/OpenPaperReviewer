# Extraction

## 1. Bibliographic header

- Title: Heat transfer between two individual molecules
- Authors: Mohammad Musavinezhad, Vahid Sandoghdar, Alexey Shkarin
- Venue: arXiv preprint, cond-mat.mes-hall (cross-list quant-ph)
- Identifier: arXiv:2612.20762, version v1 (13 Dec 2026), 7 pages. Public.
- Notices: the abstract page (https://arxiv.org/abs/2612.20762v1) shows no correction, withdrawal or journal reference, and no ancillary files.

## 2. Abstract

"Thermal phenomena are commonly treated as macroscopic processes that obey the laws of statistical physics. At the microscopic level, however, heat generation and transfer must involve individual atoms and molecules. In this work, we exploit the dispersive coupling between a single dibenzoterrylene (DBT) molecule and its nearby two-level systems (TLS) in an anthracene microcrystal to realize a molecular temperature sensor with millikelvin sensitivity at liquid-helium temperatures. Furthermore, we investigate femtowatt-scale heat generation from individual DBT molecules and attowatt-scale heat transfer to the sensor molecule located at sub-micrometer separations, revealing the non-equilibrium character of heat propagation from a quantum emitter. Our experimental platform provides a gateway for exploring fundamental thermal phenomena at the nanometer scale and quantum level."

The arXiv listing abstract is the same.

## 3. Figures and equations

- Fig. 1 (p. 2): A sketch (AC crystal about 200 nm thick, Cr micro-heater); B level scheme; C, E, F, G are schematic drawings of spectrum, doublet, telegraph signal and g2; D double well.
- Fig. 2 (p. 3):
  - A: four-peak excitation spectrum of the readout molecule. B: 30 min of repeated scans.
  - C: bi-exponential g2; 40 µs and 2 µs.
  - D: rates against cryostat temperature, about 1.96–2.45 K. Slow ≈ 16 → 8×10^2 ms^-1; fast ≈ 4.7×10^2 → 8×10^3 ms^-1 (read from the panel, about ±10 %). Fits give V/kB = 30 K (fast), 40 K (slow). Inset: T_TLS against T_cryo.
  - E: T against time, Cr heater chopped, step ≈ 45 mK. F: σ_T against integration time, fit sqrt(a²/t+σ0²), a = 7 mK/√Hz; floor ≈ 0.6 mK. G: ΔT = 1.4 mK square wave, 100 ms period, 5 ms bins, about 1000 s each, shaded ±σ ≈ 300 µK.
- Fig. 3 (p. 4):
  - A: heater molecule (100 nm) fluorescence and r_slow against detuning; r_slow ≈ 17.5 → 28.5 ms^-1.
  - B: r_slow against excitation rate 0–30 µs^-1; 17.6 → 28 ms^-1; right axis ΔT_slow 0 to about 47 mK.
  - C: positions of eight heaters; rings every 200 nm.
  - D: β against d. Read points (d/nm, β): (97, 3.5e-4), (130, 2.2e-4), (146, 1.7e-4), (272, 9.9e-5), (406, 3.1e-5), (475, 2.3e-5), (506, 3.0e-5), (783, 1.8e-5), each about ±5 % in d and β. Fit n = -1.5 ± 0.1.
- Fig. 4 (p. 5):
  - A: r_slow against excitation power (0.7–3.1 nW) at 1.98, 2.10, 2.17, 2.27 K; baselines ≈ 16, 54, 102, 246 ms^-1. Inset: r_mol, all four temperatures overlap, ≈ 7 → 22 ms^-1.
  - B: r_fast against r_slow. Molecular points (16, 296) to (86, 335), slope 0.65. Classical (Cr) points (19.5, 370), (22.5, 430), (29, 560) ms^-1, slope 20 (±3 ms^-1 in r_fast, ±0.5 in r_slow).
- Equations in text: r ∝ exp(-V/kBT) (p. 2); (1/r)dr/dT ≈ 0.8 %/mK (p. 2); P_TLS ≈ V×r (pp. 2, 4).

## 4. Methods

No methods section and no supplementary material. Stated: electrohydrodynamic nanoprinting of DBT-doped AC crystals on glass near a Cr structure (p. 1); Cr absorbs about 50 % of incident power (p. 1); resonant zero-phonon-line excitation with red-shifted detection; readout power 80 pW for Fig. 2E (p. 2); interleaved excitation with 2 µs period for heater experiments (p. 3); heating laser about 400 nW (Fig. 2E) and 10 nW (Fig. 2G); helium level meters off (p. 2).

Samples: one readout molecule with two TLSs ("In what follows, we will work with a molecule that was simultaneously coupled to two TLSs", p. 2); eight heater molecules (Fig. 3C); the readout molecule also as heater (Fig. 4). The abstract speaks of "a single dibenzoterrylene (DBT) molecule and its nearby two-level systems (TLS)". The conclusion names no sample.

Left unstated: distance from the Cr structure to the molecule; crystal lateral size for the sample used; laser spot, collection efficiency and how "excitation rate" is obtained; g2 fit model and definition of r; how error bars in Figs. 2D and 3D are obtained; localization method; thermometer calibration of T_cryo; number of crystals and molecules screened; how heater molecules were chosen; whether powers are at the sample or before optics.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"All data needed to evaluate the conclusions in the paper are present in the main text and will be publicly available upon peer-review." No code statement.

## 7. Headline claims

1. Molecular temperature sensor with mK sensitivity at liquid-helium temperatures (abstract, p. 1; 7 mK/√Hz, p. 2). Tier 2.
2. Sensitivity exceeds previous single-emitter nanothermometry by more than an order of magnitude (p. 2). Tier 2.
3. Femtowatt-scale heat generation from individual DBT molecules (abstract). Tier 2.
4. Attowatt-scale heat transfer to the sensor at sub-µm separations (abstract; pp. 3–4). Tier 3.
5. Distance dependence β ∝ d^-1.5 as first mapping of nanoscale heat propagation from a point source (p. 4). Tier 3.
6. Non-equilibrium character of heat propagation (abstract; p. 5; Discussion). Tier 3.

## 8. Open questions

- Q-1 (p. 4): Does "3 pW at saturation" follow from a 40 MHz lifetime-limited line and a heat fraction of up to 34 %?
- Q-2 (p. 4): Can a few pW at 100 nm raise any thermalized temperature by the tens of mK shown on the Fig. 3B axis?
- Q-3 (p. 4): Is V×r an absorbed or transferred power?
- Q-4 (p. 4): Were the fast-TLS rates recorded for the heaters, and what ratio do they give?
- Q-5 (p. 4): What excludes non-phonon couplings between heater excitation and TLS?
- Q-6 (p. 5): How can non-equilibrium phonons with a 20 nm decay length act at 100–800 nm?
- Q-7 (p. 5): Why do Fig. 4B fast rates differ from Fig. 2D at the same slow rate?
- Q-8 (p. 3): The interleave period (2 µs) equals the fast-TLS switching time; does this matter?
- Q-9 (p. 4): How does the unknown axial position affect the exponent?
- Q-10 (p. 2): The g2(0) < 0.5 data are not shown.
- Q-11 (p. 3): The heat fraction is taken from a study of DBT in another host; is it transferable?
- Q-12 (p. 6): Is the data statement consistent with no data being released?
