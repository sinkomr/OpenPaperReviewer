# Methods deep-dive

## Topic 1: Planar tunnelling and what the zero-bias conductance measures

**What the paper does.** dI/dV between MATTG and a graphite finger through trilayer hBN (Fig. 1); ZBC is followed against field direction (Figs. 2–4).

**What standard practice requires.** A check that the angular signal comes from the sample's density of states and not the junction: high-bias or normal-state sweeps. Ref 36 shows the gap–transport correspondence in a related device [C-001].

**Assessment.** Sound for the gap itself; gap for the angle dependence: the only off-bias data span ±70 µV, and the only near-normal sweep at the working doping is at 0.8 K, where thermal smearing would hide low-energy structure of any origin (Fig. 3b).

**Claims affected.** B-03, C-01, E-03.

**What would close it.** Full-range spectra against θB and an angular sweep with superconductivity suppressed at low temperature.

## Topic 2: Field geometry and alignment

**What the paper does.** Vector magnet, B⊥ compensated to <1 mT (p. 6).

**What standard practice requires.** The calibration and its residual.

**Assessment.** Gap: referred to Extended Data Fig. 3, which is absent. The cusped maxima are not the shape a simple √|B⊥| tilt term would give (calculation in B-01).

**Claims affected.** B-02.

**What would close it.** Supply the calibration.

## Topic 3: Controls and nulls

**What the paper does.** Varies T, B⊥, density and contact pair.

**What standard practice requires.** A condition where the effect should vanish, shown to vanish.

**Assessment.** Gap. B⊥ = 0.3–0.4 T destroys transport superconductivity but leaves η ≈ 3.5 % on the same axis [Fig. 3c,d]. No sweep above Tonset. The −4.1 V point (≈1 %, Fig. 4b) is a useful null at another density and is credited.

**Claims affected.** C-01, C-03, E-03, F-13.

**What would close it.** Sweeps at T ≥ 1 K and higher B⊥ at −3.8 V.

## Topic 4: Noise floor, uncertainty and replication

**What the paper does.** Single values of η and θN from one device; no error bars or repeats.

**What standard practice requires.** Repeated sweeps, or a stated floor.

**Assessment.** Gap for small η. From Fig. 2d at 0.1–0.2 T and Fig. 4 end points, 1θ terms equal the 2θ term at η ≈ 1–2 %. The 13 % signal is far above this.

**Claims affected.** C-04, D-03, D-04, D-05.

**What would close it.** Repeats, sweep order, uncertainties.

## Topic 5: Data processing

**What the paper does.** Normalizes to the maximum; ellipse fit for θN; linear fits 0.4–0.8 T.

**What standard practice requires.** Fit function and uncertainties.

**Assessment.** Mostly sound: η(B∥) and η(T) recomputed from plotted points agree with the text. The ellipse fit is in the absent Methods; the lopsided −3.475 V trace (1θ/2θ = 0.65) is poorly described by any two-fold form.

**Claims affected.** D-02, D-04.

**What would close it.** Fit details and residuals.

## Topic 6: Model and its assumptions

**What the paper does.** Dynes model, isotropic Fermi surface, spin-Zeeman coupling only (p. 12–15).

**What standard practice requires.** Couplings allowed in the device included or bounded [C-004] [C-005].

**Assessment.** Gap: the single bottom gate implies D/ε0 ≈ 0.4 V/nm (estimate in F-02).

**Claims affected.** F-02, F-03, F-06.

**What would close it.** State D; model orbital coupling.

## Topic 7: Availability

**What the paper does.** No data or code statement; Methods and Extended Data missing from the file.

**What standard practice requires.** Both supplied.

**Assessment.** Gap.

**Claims affected.** A-04, B-02, F-09.

**What would close it.** Post the full version and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Figures agree with text | departs | D-05 |
| P-3 | Control where effect absent | departs | Topic 3 |
| P-4 | Sweep order, repeats, drift | not enough detail to tell | Topic 4 |
| P-5 | Alternatives tested | departs | E-01, E-02 |
| P-6 | Evidence proportionate | departs | F-13 |
| P-7 | Processing described | not enough detail to tell | Topic 5 |
| P-8 | Devices and replication | departs | Topic 4; one device |
| P-9 | Uncertainties, noise floor | departs | Topic 4 |
| P-10 | Field calibration shown | not enough detail to tell | Topic 2 |
| P-11 | Displacement field stated | departs | F-02 |
| P-12 | Gap closes with superconductivity | not enough detail to tell | C-01 |
| P-13 | In-plane critical field defined | departs | B-07 |
| P-14 | Model robust to omitted couplings | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
