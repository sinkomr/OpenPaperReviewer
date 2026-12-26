# Extraction

## 1. Bibliographic header

- **Title:** Unified scaling of transmon sub-resonant parametric drive strength limits
- **Authors (as printed):** Jacob Repicky, Girish Kumbhar, Mingkang Xia, Roman Baskov, Param Patel, Maria Nowicki, Luigi Frunzio, Steven M. Girvin, Michael Hatridge
- **Venue:** arXiv preprint, quant-ph; **identifier:** arXiv:2609.13055, v1 (submitted 2026-09-11; dated September 14, 2026 in the PDF)
- **Public:** yes. Landing page https://arxiv.org/abs/2609.13055v1 : no withdrawal, correction or retraction notice, no journal reference, no ancillary files listed.

## 2. Abstract

"Achieving fast gates and high-fidelity readout in superconducting quantum circuits often benefits from the use of large amplitude microwave drives. As the strength increases, unwanted effects such as excitation out of the logical states also become more prevalent. In transmon qubits, coherent controls relying on sub-resonant drives are fundamentally limited by the eventual appearance of strong hybridization in the spectrum. Understanding how this threshold depends on intrinsic device parameters is vital for the design and operation of circuits utilizing the transmon as a source of nonlinearity. In this work, we present an experimental study of 14 transmons with a wide range of anharmonicities, and use comparison with Floquet branch analysis and semiclassical simulations to establish a straightforward relationship between the critical value of the effective drive amplitude ηmax and the ratio γ = ωq/α, where ωq is the transmon frequency and −α is the anharmonicity. For the case where the transmon is used as a parametrically driven coupler, these results further allow us to estimate maximum parametric interaction rates, which informs the circuit design process for optimizing gate rates and fidelities."

The arXiv listing's abstract is the same.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** coupler schematic; measured ground-state population vs η and Ωd for ωq/2π = 4343.0 MHz, −α/2π = −33.4 MHz (ratio 130).
- **Eqs. 1–4 (p. 2):** Hamiltonian and rescaling; Eq. 3: γ = sqrt(8EJ/EC) = 8/z ≈ ωq/α.
- **Eq. 5 (p. 3):** η = Ωd ξd sqrt(γ)/(4(1−Ωd²)); nzpf = sqrt(γ)/4; Stark shift −2αη². Ωd approximated by ωd/ωq.
- **Fig. 2 (p. 3):** Floquet branches and Poincaré maps (ωq/2π = 4.986 GHz, α/2π = 0.137 GHz, drive 2.59 GHz).
- **Eqs. 6–9 (p. 4):** Bohr–Sommerfeld areas; classical equations independent of γ.
- **Fig. 3 (p. 6):** experiment (top) and Floquet simulation (bottom) for γ = 18, 36, 99 with BC, MBC, PM markers. Near ωd/ωq ≈ 1/3 the BC markers fall far below MBC.
- **Fig. 4a (p. 7):** ηmax vs γ at Ωd = 0.35: 14 experimental points, BC, MBC (γ 11–132), PM (to ~220), nzpf curve. Experimental points read from a 600 dpi render (±0.5 in γ, ±0.03 in η): (12.7, 0.63), (18.3, 0.80), (27.2, 1.05), (27.0, 1.15), (32.2, 1.29), (36.4, 1.34), (55.9, 1.74), (66.9, 2.01), (71.5, 2.23), (99.0, 2.39), (108.5, 2.34), (130.1, 2.45), (146.4, 2.67), (207.5, 3.49). At γ ≈ 130: BC ≈ 3.0, MBC ≈ 3.3, PM ≈ 3.0.
- **Fig. 4b (p. 7):** log–log fits: MBC m = 0.61 (±0.02 in text), c = −0.75; experiment m = 0.59, c = −0.80.
- **Fig. 4c (p. 7):** MBC ηmax/γ^0.61 vs Ωd for 63 simulated γ in 11–132: main band ≈ 0.18 at Ωd 0.33 to ≈ 0.09 at 0.9, with scattered outliers 0.03–0.24.
- **Fig. 4d (p. 7):** 14 devices (γ = 13, 18, 27, 27, 32, 36, 56, 67, 71, 99, 108, 130, 146, 208) rescaled, with BC mean and max-deviation band. BC mean dips to ≈ 0.03 at Ωd ≈ 0.33; some γ = 56 points at 0.02–0.04 for Ωd 0.22–0.3.
- **Table I (p. 8):** interaction terms; FOMs αη³ ≈ 1e-3 α^−0.83 ωq^1.83, αη² ≈ 1e-2 α^−0.22 ωq^1.22, αη ≈ 1e-1 α^0.39 ωq^0.61; rates 2π × 3.06, 1.08, 12.74 MHz at ωq/2π = 5 GHz, α/2π = 150 MHz, g/Δ = 0.1.

## 4. Methods

- **Samples:** abstract: "14 transmons with a wide range of anharmonicities". Sec. III (p. 4): "a series of 14 transmons with frequency typically around 4.5 GHz, and anharmonicity ranging from −21 MHz to −360 MHz, yielding γ's between 13 and 208." Conclusion: "a wide range of transmon anharmonicities". Fig. 3 shows 3 devices; Fig. 4 shows all 14; Fig. 1b shows one (ratio 130).
- **Device:** α-Ta on sapphire, Al/AlOx/Al junctions, Al-6061 tunnel; λ/2 stripline readout resonator, detuning +1.5 to +4.5 GHz, κ/2π ~ 1 MHz, χ/2π ≤ 1 MHz; drive port Qext ~ 2e6; parametric amplifiers on most devices.
- **Threshold protocol (p. 5):** prepare |g⟩, flat-top pulse, ramp ~10 ns, duration 0.1–1 µs (varies between devices), then measure. Threshold in Sec. IV: ground-state population falls to half its low-drive value.
- **Calibration (p. 5):** ac-Stark shift of a low-amplitude off-resonant tone vs frequency, cubic-spline interpolation, conversion to η by the quartic approximation; linearity of electronics asserted.
- **Simulation:** Floquet branch analysis; BC (distance < 0.6) and MBC (mean distance to three nearest < 1) heuristics, ng averaged over 10 values (Fig. 4a caption); 0.2 ≤ Ωd ≤ 0.9, 11 ≤ γ ≤ 132; Poincaré maps with Bohr–Sommerfeld areas.
- **Left unstated:** per-device parameters, pulse durations and thresholds (said to be in the supplement); uncertainty on experimental thresholds; whether γ for experimental points is ωq/α or sqrt(8EJ/EC); which devices have no parametric amplifier; calibration linearity data; fit weighting.

## 5. Supplementary material

None supplied; none in arXiv ancillary files; no published version found on the listing. Referred to and missing: Secs. I (rescaling, arrays), II (Bessel-function rates), IV (truncation), VI (variance near resonances), VIII (setup, pulse durations), IX (parameter table, other 11 devices), Video 1.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. 14-transmon experimental study over a wide anharmonicity range (abstract; tier 1).
2. A straightforward relationship ηmax ∝ γ^0.61 (abstract, p. 2; tier 2).
3. Experiment and theory collapse to a single curve in Ωd (p. 2; tier 2).
4. Quantitative agreement of experiment with simulation (p. 2, p. 6, conclusion; tier 2).
5. Maximum parametric rates estimated from the scaling (abstract, Table I; tier 2).
6. Beamsplitter rate limits relatively insensitive to anharmonicity (p. 2, p. 8; tier 2).
7. ... and to drive frequency (p. 2, p. 8–9; tier 2).
8. FOM upper limit on beamsplitter rate of around ωq/20 (p. 9; tier 2).

## 8. Open questions

- Q-1: Does γ for experimental points mean ωq/α or sqrt(8EJ/EC), given that they differ by several units at low γ? (pp. 2, 4, 7)
- Q-2: Is one exponent a good description of the experimental points over 13–208? (p. 7)
- Q-3: What uncertainty do the experimental thresholds and the 0.59 exponent carry? (p. 7)
- Q-4: Why does Table I use a prefactor 0.1 when the Fig. 4b intercept gives 0.16 at Ωd = 0.35? (p. 8)
- Q-5: Does 2αηmax² ≈ ωq/8 follow from ηmax ∝ γ^0.61? (p. 8)
- Q-6: Does ref. [40] say ramp time has no significant effect and duration at most 10%? (p. 5)
- Q-7: Is ωq/20 consistent with Table I? (p. 9)
- Q-8: Were any gate rates measured that could show a Bessel roll-over? (p. 9)
- Q-9: The cyan "no data" regions in Fig. 3 (γ = 36) reach down toward the threshold; are thresholds there measured? (p. 6)

No text addressed to a reviewer or an AI system was found.
