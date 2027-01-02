# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Pyroelectric Harvesting from Steady Heat Sources via Active Piezoelectric Thermal Switching
- **Authors (as printed):** Jun Usami, Yuki Okamoto, Shimpei Saito, Saeko Tachikawa, Soumei Baba, Takeshi Fujii, Sucheta Gorwadkar, Natsumi Makimoto, Takeshi Kobayashi
- **Venue:** arXiv preprint; the listing comment says "Accepted for publication in the 2027 IEEE 40th International Conference on Micro Electro Mechanical Systems (MEMS 2027)"
- **Identifier:** arXiv:2611.29928, version v1 (4 pages, 4 figures); publicly available
- **Notices:** none on the arXiv listing (https://arxiv.org/abs/2611.29928v1); only v1 listed; no ancillary files seen.

## 2. Abstract (verbatim)

"This study demonstrates pyroelectric energy harvesting from a steady heat source using active piezoelectric thermal switching in a PZT/Si bimorph cantilever. The same PZT layer serves as both the mechanical actuator and the pyroelectric energy-conversion element. Dual output electrodes enable separation of the pyroelectric and piezoelectric signals. Pyroelectric energy harvesting is experimentally demonstrated at frequencies up to 110 Hz and temperature differences as small as 5 K. Comparison with the response predicted from the independently measured pyroelectric coefficient, together with transient thermal simulations, identifies dynamic interfacial heat transfer as a key limitation to high-frequency operation. This work demonstrates a compact MEMS approach for higher-frequency pyroelectric energy harvesting from low-grade steady heat sources."

The listing abstract is the same.

## 3. Figures, tables, equations

- **Fig. 1 (p.1):** cycling frequency against reservoir ΔT, prior work [2], [5]–[8] and "This work". Star at ΔT ≈ 5 K, f ≈ 110 Hz (read from the embedded image).
- **Fig. 2 (p.2):** (a) operating principle; (b) electrodes: two drive strips, a reference "piezoelectric" strip without pad, and a "(pyro + piezo)" strip ending in a tip contact pad; (c) photograph and schematic; cantilever 9 mm long, 1.5 mm wide, Si 10 µm, PZT 2 µm. Pad area not stated.
- **Fig. 3a (p.3):** ΔT against heater power: (0 W, 0.5 K), (0.04, 1), (0.16, 5), (0.36, 11), (0.64, 20), (1.0, 30), ±0.5 K.
- **Fig. 3b (p.3):** −Π against DC bias, −25 to +25 V. Points: as-grown ≈ 111 at 0 V; ≈ 124 at 0 V on the return branch; minima near 0 V (≈ 6) and −13.8 V (≈ 17); ≈ 110 at ±25 V (±3 µC m⁻² K⁻¹).
- **Fig. 4a (p.4):** current against time at 5 Hz, 1 W. Least-squares sinusoid fits (with 2 harmonics) to the pixels of the embedded image: red fundamental 30.5 nA; blue 8.2 nA; heater-off black 11.0 nA; red and blue differ by 25° in phase, black within 4° of blue; red second harmonic 9.4 nA (31% of fundamental). Fit residuals 1.6, 0.3, 1.9 nA.
- **Fig. 4b (p.4):** amplitudes against ΔT at 5 Hz. Red: ≈ 11.5 (0.5 K), 11.8 (1), 13.3 (5), 17.5 (11), 25.5 (20), 37.0 (30) nA; blue "× 1.45": ≈ 11.4, 11.3, 11.3, 11.5, 11.9, 12.4 nA (±0.3).
- **Fig. 4c (p.4):** amplitudes against frequency at 30 K, blue **not** scaled by 1.45. Read from marker centres in the embedded image (±1 nA; ±0.5 Hz):

| f (Hz) | red (nA) | blue (nA) |
|---|---|---|
| 1 | 13.7 | 2.1 |
| 2 | 22.6 | 4.5 |
| 5 | 37.0 | 7.5 |
| 10 | 52.8 | 15.4 |
| 20 | 72.0 | 32.2 |
| 60 | 163.2 | 102.5 |
| 110 | 287.3 | 192.3 |

- **Fig. 4d (p.4):** simulated PZT temperature after contact, starting at 35 °C. At 0.05 s: ≈ 54.8 (Rth,c = 250), 54.1 (500), 53.3 (1000), 48.5 (2000), 43.7 (4000) °C; at 0.2 s: 55.9, 55.5, 54.8, 53.1, 50.0 °C (±0.3).
- **Eq. (1) (p.2):** Ipyro ≈ I(pyro+piezo) − Ipiezo.
- **Eq. (2) (p.3):** Ipyro,calc = −Π A dT/dt. **Eq. (3):** dT/dt = 2πfΔT/2.
- **Text values (p.3):** Π = −115 µC m⁻² K⁻¹; 11.25 nA at 1 Hz, 30 K; 10.25 nA after subtracting the pad piezoelectric contribution; calculated 12.75 nA; at 10 Hz 36.48 nA against 127.46 nA calculated ("approximately 70% smaller").

## 4. Methods

- **Sample:** one cantilever device is described and shown. No list of further devices; number of devices and repeats not stated.
- **Fabrication (p.2):** commercial PZT capacitor/SOI wafer (I-PEX); top electrode, PZT, bottom electrode patterned; backside Si etch; BOX removal.
- **Setup (p.2):** film (Kapton) heater below, Si chip heat sink above; thermistors G10K3976B1.
- **Drive (p.3):** 15 V DC bias plus 15 V sinusoidal voltage.
- **Π (p.2–3):** periodic-heating method of refs [9]–[11].
- **Simulation (p.3):** COMSOL transient, Rth,c 250–4000 mm² K W⁻¹.
- **Not stated:** current-measurement instrument, load/input impedance, bandwidth, filtering, averaging; definition of "amplitude"; whether the two outputs are recorded simultaneously; pad area A; DC potential on the sense electrodes; gap, stroke, resonance frequency and contact duration; uncertainties and repeats; derivation of the factor 1.45; simulation geometry, material properties, boundary conditions and reservoir temperatures.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Demonstration of pyroelectric energy harvesting from a steady heat source (abstract, conclusions). Tier 2.
2. One PZT layer is both actuator and converter (abstract). Tier 1.
3. Dual output electrodes separate pyroelectric and piezoelectric signals (abstract). Tier 2.
4. Demonstrated up to 110 Hz (abstract, conclusions). Tier 2.
5. Demonstrated at ΔT down to 5 K (abstract, intro, conclusions). Tier 2.
6. Pyroelectric signal grows with frequency over 1–110 Hz (p.3). Tier 2.
7. Dynamic interfacial heat transfer is a key limitation (abstract, conclusions). Tier 2.
8. Fig. 1: "This work" at high frequency and small ΔT relative to prior work. Tier 2.

## 8. Open questions

- Q-1 (p.3–4): Is the factor 1.45 of Fig. 4b applied in Fig. 4c? How was it obtained?
- Q-2 (p.3): Were amplitudes subtracted without regard to phase?
- Q-3 (p.1): Which measurement is at ΔT = 5 K and 110 Hz?
- Q-4 (p.3): Is the 36.48 nA at 10 Hz corrected for the pad, as the 1 Hz value is?
- Q-5 (p.3): What is A?
- Q-6 (p.4): Why does the Fig. 4d step start at 35 °C, and what are the reservoir temperatures?
- Q-7 (p.3): Is the cantilever in contact at every frequency, and for how long?
- Q-8 (p.3): What electrical power is delivered, and what does the drive consume?
- Q-9 (p.3): Why is the ΔT dependence in Fig. 4b not proportional, as Eqs. (2)–(3) imply?
- Q-10 (p.3): Π data end at +25 V while the operating range is to +30 V; what bias does the sense pad see?

No text addressed to reviewers or AI systems was found.
