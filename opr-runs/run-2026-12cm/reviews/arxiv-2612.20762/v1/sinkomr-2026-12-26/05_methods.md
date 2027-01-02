# Methods deep-dive

## 1. Switching rate as a thermometer

The rate of one TLS is calibrated against cryostat temperature under equilibrium conditions (Fig. 2D). Changes of r then give changes of T at the mK level (Figs. 2E–G). Three limits matter.

- The calibration holds only for thermal driving. Figs. 4A and 4B show that molecular excitation is not thermal. A rate change from a molecular heater therefore cannot be read as a temperature (C-05).
- One TLS has one calibration. Drift of TLS parameters between sessions is possible; the mismatch of fast rates between Fig. 2D and Fig. 4B may be such a drift, and is unexplained (D-04).
- The T_TLS against T_cryo inset uses the same data as the fit, so it shows fit quality, not accuracy.

## 2. Order-of-magnitude check of the heater effect

Calculation from the paper's numbers, with v = 2 km/s and a Debye solid at 2 K (C = 1.2e2 J/(m³ K)). Equivalent rise ΔT = p/(4π r² v C) at r = 100 nm, ballistic:

| heater power p | ΔT ballistic | ΔT diffusive, l = 100 nm | ΔT diffusive, l = 10 nm |
|---|---|---|---|
| 30 fW | 1 µK | 3 µK | 30 µK |
| 100 fW | 3.3 µK | 10 µK | 100 µK |
| 300 fW | 10 µK | 30 µK | 300 µK |
| 1 pW | 33 µK | 0.10 mK | 1.0 mK |
| 3 pW | 0.10 mK | 0.30 mK | 3.0 mK |
| 11 pW | 0.36 mK | 1.1 mK | 11 mK |

Scaling: ΔT ∝ p v² T⁻³ / r² (ballistic); multiply by about 3r/l for diffusion (l < r). Most sensitive to distance and temperature. It stops holding if phonons are trapped in the crystal, if the substrate conducts very differently, or for l below the phonon wavelength (tens of nm at 2 K), where the last column is already doubtful. Compare: about 47 mK on the Fig. 3B axis for p ≤ 2.6 pW.

## 3. What would separate heat from other couplings

Speculation, offered as tests. (a) Fast and slow rates for each distant heater: a thermal field gives a slope near 20 (Fig. 4B, classical), the self-drive gives 0.65; a third value would point to another mechanism. (b) A time-resolved scan: ballistic phonons at 800 nm arrive within 1 ns, which a TLS rate cannot resolve, but a delay or decay after the pump could separate optical from slower transport. (c) Pumping at a vibronic line to deposit more vibrational energy per excitation: a phonon mechanism scales with it, an electronic-state mechanism does not. (d) A second sensor molecule, or a crystal cut between heater and sensor.

## 4. Localization and distances

No procedure is given. Distances are lateral. For a 200 nm crystal, axial offsets comparable to the smallest distance (about 100 nm) are possible and steepen the exponent (C-11).

## 5. Reporting

There is no methods section and no supplementary material. Missing: how excitation rates are obtained, g2 fit model and definition of r, error-bar construction, TLS-to-Cr distance, crystal size, localization, and selection of the molecules.
