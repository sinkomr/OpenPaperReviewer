# Phase 3: Group D, insulating state and nonlinear transport

### D-01: insulating upturn below T_S′

**Check.** Figs 2g, 4a and 5a show ρ∥ rising on cooling below about 0.2–0.3 K for E ≈ 25–40 mV/nm, from 0.9 to about 4.6 kΩ at 36 mV/nm. The text cites Fig. 2d, which is at 53.8 mV/nm and outside this field range; 2g is meant. The resistance stays well below h/e² at this point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The upturn is shown in three figures.

### D-02: thermodynamic transition to pinned insulating stripes

**Claim (verbatim).** "Near the stripe-to-superconductor transition, we also observed an additional thermodynamic phase transition from metallic stripes to pinned insulating stripes." (abstract; p. 5)

**Internal evidence.** Below T_S′ there is an upturn (D-01) and strongly non-ohmic transport (D-03). The upturn is gradual, ρ∥ stays at a few kΩ at base temperature (Fig. 4a), and T_S′ is defined from a maximum in ρ⊥/ρ∥, a ratio whose curve stops near 0.12 K.

**Literature.** Sliding density waves are identified in bulk materials with more than one signature; the cited review was not accessible in this run [C-012].

**Alternatives.** A localization crossover of a disordered anisotropic metal, or an insulating state of another order, gives an upturn and a current-suppressible resistance.

**Standard practice.** A thermodynamic transition needs a thermodynamic or critical signature; a pinned density wave is usually confirmed by narrow-band noise or interference with an ac drive (P-7, P-13).

**Strongest reading.** A low-temperature regime with insulating-like, current-sensitive resistance exists inside the anisotropic region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Figs 4, 5; ED 5, 6
- **Would settle it:** Narrow-band noise or Shapiro-type steps under combined ac and dc bias, and a thermodynamic probe across T_S′.
- **Summary:** An insulating-like non-ohmic regime is shown; a thermodynamic transition to pinned stripes is not.

### D-03: current suppresses the resistance and gives negative dV/dI

**Check.** Fig. 4c, the integral of Fig. 4b, turns back near 2–4 nA and becomes linear above about 6–8 nA; ED 5 shows negative transverse dV/dI in the same range and ED 6 shows it over a region of gate voltages. Fig. 4b itself has a colour scale starting at zero, so it cannot show the sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in Fig. 4c, ED 5 and ED 6.

### D-04: threshold, S shape and hysteresis

**Claim (verbatim).** "we observed a highly nonlinear 𝐼 − 𝑉∥ dependence exhibiting a threshold onset near 𝑉∥ ≈ ±10µV and a S-shape dependence (and thus a hysteresis) near the threshold" (p. 5, Fig. 4c)

**Internal evidence.** Fig. 4c shows the turn-back at about +9 µV and −12 µV (read ±1 µV), consistent with a threshold near 10 µV. The curves were obtained by integrating dV/dI against current, so each is single-valued in current; no voltage-biased sweep or up-and-down sweep is shown.

**Literature.** Not applicable.

**Alternatives.** An S-shaped curve permits hysteresis under voltage bias, but whether it occurs depends on the circuit and on switching; it was not measured.

**Standard practice.** Hysteresis is normally shown with forward and reverse dc sweeps (P-6).

**Strongest reading.** The I–V curves are S-shaped with a threshold near 10 µV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c and captions
- **Would settle it:** Forward and reverse dc I–V sweeps.
- **Summary:** S shape is shown; hysteresis is inferred, not measured.

### D-05: sliding density wave

**Claim (verbatim).** "The observed non-ohmic transport at 𝑇 < 𝑇𝑆′ is fully consistent with the behavior of sliding density wave transport induced by depinning of the insulating stripes near the threshold bias53,54." (p. 5)

**Internal evidence.** Non-ohmic transport with negative dV/dI appears below about 0.2 K in device 1 (Fig. 4, ED 5, 6) and device 2 (ED 7c,d). In device 3 the curves of ED 8d show a threshold-like shape with no visible turn-back. No narrow-band noise, ac interference or length dependence is shown.

**Literature.** Electron overheating produces bistable, S-type current–voltage curves in insulators whose resistance falls steeply with temperature [C-003]. The density-wave references could not be opened here [C-012].

**Alternatives.** Heating. Dissipation at the turn-back is about 10 µV × 2 nA = 20 fW (device 1) and about 30 µV × 4 nA ≈ 0.1 pW (device 2). Calculation: for a diffusive conductor cooled only through ideal Wiedemann–Franz contacts, T_e,max = sqrt(T² + 3 (eV/2πk_B)²), which for T → 0 gives about 32 mK at 10 µV and 96 mK at 30 µV. This is an order of magnitude, not a bound. This assumes the four-probe voltage equals the heated-section voltage and ignores contact and filter heating, poorer heat escape from an insulator (which raise T_e) and phonon cooling (which lowers it), so it does not settle the question either way. The paper does not discuss heating.

**Standard practice.** Discrimination needs the threshold as a function of device length, pulsed against dc drive, or a thermometer of the electrons; or a density-wave signature such as narrow-band noise (P-13).

**Strongest reading.** The non-ohmic behaviour is compatible with depinning of a density wave. It is also compatible with heating of a fragile insulating state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, ED 5–8; C-003
- **Would settle it:** Narrow-band noise at a frequency proportional to the dc current, or Shapiro-like steps.
- **Summary:** Consistent with depinning but heating is not excluded and no density-wave-specific test is shown.

### D-06: filling range of the insulating stripe

**Claim (verbatim).** "a pinned insulating stripe phase is also identified over a region of 0.92 ≲ 𝜈 ≲ 0.98 and 25 ≲ |𝐸| ≲ 40mV/nm." (p. 5, Figs 1g, 2c, ED 6)

**Internal evidence.** ED 6b, at E = 27.6 mV/nm, marks the stripe insulator between dashed lines at ν ≈ 0.90 and ≈ 0.965 (read ±0.005), with the Mott insulator above. The text gives 0.92–0.98. Fig. 2c is schematic and cannot resolve the difference.

**Literature.** Not applicable.

**Alternatives.** The range may have been read from a different criterion or device region; none is stated.

**Standard practice.** One criterion for the boundary should be used throughout (P-9).

**Strongest reading.** An insulating non-ohmic region exists at about 0.90–0.98 and 25–40 mV/nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; ED Fig. 6b
- **Would settle it:** State the boundary criterion and reconcile the two ranges.
- **Summary:** ED 6b places the region at 0.90–0.965, not 0.92–0.98.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
