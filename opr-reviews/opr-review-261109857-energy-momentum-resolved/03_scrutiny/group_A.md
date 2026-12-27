# Group A: Samples, set-up, calibration and coincidence method

Re-read for this group: p. 2–3, Fig. 2, Methods (p. 5–6), SI II (p. 10–11), SI III A–C (p. 12–15), Supp. Figs. S1, S3, S5.

### A-01: Optimally doped Bi-2212 with Tc = 93 K

**Check.** Tc is asserted, not measured in the paper (no magnetization or transport shown). The Fermi surface (Fig. 2b) and the d-wave leading-edge gap of up to about 30–35 meV at the antinode (Supp. Fig. S1b) are consistent with near-optimal doping. The crystals come from a long-established source; how Tc was determined is not stated (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Fermi surface matches optimally doped Bi-2212

**Check.** Fig. 2b shows constant-energy maps in regions 1–3 with arcs and a dispersive cut that resemble the bonding-band Fermi surface of Bi-2212; SI II B says the tight-binding parametrization of S2 matches. No overlay or quantitative comparison is shown, but for routine characterization this suffices.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Fermi-level reference for 2e-ARPES

**Claim (verbatim).** "This calibration establishes the Fermi-level reference, relative to which E1 and E2 are defined for all subsequent 2e-ARPES measurements performed with the same sample orientation, detector geometry, and experimental conditions." (p. 3)

**Internal evidence.** The paper describes fitting the Fermi–Dirac cut-off at the nodal point on both detectors (p. 3; Eq. S7). No fit, no fitted edge position and no uncertainty are shown. The single-ARPES electrons have kinetic energy hν − Φ (about 18 eV); the 2e-ARPES electrons have nominal kinetic energy hν/2 − Φ (about 7 eV; Supp. Table 1). The paper does not say how the analyzer energy scale is related between these two kinetic-energy settings (time-of-flight analyzers are normally run with different lens settings for different energy windows), nor how the photon energy and work function enter the zero of E1 and E2 for pairs, where E1 + E2 = 0 requires hν − 2Φ to be known.

**Literature.** Standard ARPES practice references EF to a metal or to the sample's own Fermi edge at the same analyzer settings (P-24). No source in the paper covers the transfer.

**Alternatives.** An offset of the energy zero of a few tens of meV would move the "zero pair binding energy" point. Nothing in the paper bounds it.

**Standard practice.** Show the edge fit and give the uncertainty of the zero; state the calibration of the energy scale at the 2e kinetic energy (P-22, P-23).

**Strongest reading.** A Fermi-edge reference is obtained at the single-ARPES kinetic energy; its transfer to the 2e-ARPES energy axes is asserted, without an uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Supp. Table 1; SI II C
- **Would settle it:** the Fermi-edge fit at the 2e-ARPES analyzer settings (or the energy-scale calibration linking the two settings), with the resulting uncertainty on E1 = E2 = 0.

### A-04: Better than 15 meV energy resolution

**Claim (verbatim).** "Our purpose-built 2e-ARPES setup combines a high-flux, 525-kHz XUV source with better than 15-meV energy resolution" (p. 2)

**Internal evidence.** The value is stated without a measurement in this paper (no Fermi-edge width, no photon bandwidth after the monochromator). It is attributed to Methods and [29]; the Methods do not give it. In 2e-ARPES the photon bandwidth broadens E+ but not E−, so the resolution along the two axes differs; the paper does not distinguish them.

**Literature.** [29] could not be read beyond its record, which carries a corrigendum [C-003, C-004].

**Alternatives.** Not applicable.

**Standard practice.** State how the resolution was measured, for each electron and for the photon bandwidth (P-24, P-32).

**Strongest reading.** An instrument specification that cannot be checked here.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Methods; C-003
- **Would settle it:** a Fermi-edge or narrow-line measurement giving the analyzer resolution at 7 eV kinetic energy and the photon bandwidth.

### A-05: Earlier failures were instrumental

**Claim (verbatim).** "overcoming the instrumental limitations that have previously prevented the superconducting condensate peak from being resolved (Methods and [29])" (p. 2)

**Internal evidence.** No earlier attempt on a superconductor is cited or described, so the paper does not show which limitation prevented detection. The Methods describe the present set-up only.

**Literature.** [29] not readable [C-003]. The review [17] (abstract read, [C-005]) lists solid angle, resolution, repetition rate and photon energy as the relevant conditions for laser-based double photoemission, which is consistent in general terms but says nothing about superconductors.

**Alternatives.** Earlier experiments may not have been attempted below Tc, or may have been limited by coincidence statistics rather than resolution.

**Standard practice.** Cite the earlier attempts and their parameters (P-12).

**Strongest reading.** The present set-up has higher repetition rate and finer stated resolution than generic DPE set-ups; that these were what prevented earlier detection is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-005
- **Would settle it:** citation of earlier superconducting DPE attempts and their resolution, rate and temperature.

### A-06: 2e-ARPES regions contain the antinodes

**Check.** Fig. 2a and Supp. Table 1 compute regions 4 and 5 from Eq. S6 at kinetic energy hν/2 − Φ with an assumed 15° acceptance; they sit at kx ≈ ±0.9 Å⁻¹, near (±π, 0). The kinematics are standard; [33] treats antinodal momenta [C-002]. The work function used is not stated, but a few-hundred-meV error would shift k by only a few per cent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Pulse-offset pairs give the accidental background

**Claim (verbatim).** "Because electrons from different pulses cannot originate from the same microscopic emission event, this provides a direct estimate of the uncorrelated background." (Methods, p. 6)

**Internal evidence.** Eqs. 1–5 and SI III A define I_acc as the mean of offsets ±1. Supp. Fig. S5a shows the time-of-flight window (about 0.65–1.35 µs) fits within the 1.9 µs period, and Supp. Fig. S5b shows offsets l = 1–10 agree within Poisson scatter (A-08). This validates pulse independence between pulses.

**Literature.** The delayed-coincidence method is established for pulsed ToF pair spectrometers [C-008, full text].

**Alternatives.** Pulse-to-pulse fluctuations of the HHG flux make the same-pulse accidental rate exceed the offset estimate: for a flux with relative variance v, the same-pulse rate of independent pairs is (1 + v) times the product of single rates, while the offset estimate is the product alone. This produces an apparent excess with the shape of I(1)(ξ1)I(1)(ξ2). Supp. Fig. S5b tests only l ≠ 0 and cannot detect it. The paper gives no flux statistics. The artefact would follow the single-electron spectra rather than form a sharp peak at (0, 0), so it bears on the background level of P(2) more than on the peak; still, it is untested.

**Standard practice.** Show the same-pulse excess in a region where no true coincidences are expected, or demonstrate true coincidences by the flux dependence (true ∝ flux, random ∝ flux²), as described in [C-008] (P-31, P-39).

**Strongest reading.** The offset estimate is valid for pulse-to-pulse independent and constant-intensity pulses; the second condition is not checked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods Eqs. 1–5; Supp. Fig. S5; C-008
- **Would settle it:** the distribution of per-pulse photoelectron counts (or HHG pulse energies), or the signed same-pulse excess away from E1 = E2 = 0.

### A-08: Offset counts consistent with Poisson, χ²red = 0.891

**Check.** Reading Supp. Fig. S5b: M_l ≈ 67,940; 67,260; 67,670; 67,490; 67,730; 67,380; 68,060; 67,680; 67,550; 67,770 (l = 1–10); mean ≈ 67,653; Σ(M_l − N)² ≈ 5.3 × 10⁵; divided by N(p − 1) = 67,653 × 9 gives ≈ 0.88, consistent with 0.891 given read-off error. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-09: Grey band is 2σ

**Claim (verbatim).** "The grey region encapsulates 2σ, where σ = √N." (Supp. Fig. S5b caption)

**Internal evidence.** √67,653 ≈ 260. The grey band in Supp. Fig. S5b spans about 67,390–67,910, i.e. N ± 260 = ±1σ (total width 2σ). Two of ten points (l = 2, 7) fall outside it, as expected for ±1σ, not for ±2σ. The caption is ambiguous at best; read as "±2σ" it disagrees with the plot.

**Literature.** Not applicable.

**Alternatives.** "Encapsulates 2σ" may mean a band of total width 2σ; then the caption is correct but unclear.

**Standard practice.** State "±1σ".

**Strongest reading.** The band is ±1σ, of total width 2σ.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Supp. Fig. S5b
- **Would settle it:** a corrected caption.

### A-10: Background map is structureless

**Check.** Supp. Fig. S3 shows I_B over ±0.5 eV at 8.5 K as a smooth, mottled map with no feature at (0, 0). The map appears smoothed (the paper does not say how), which limits what "no discernible structure" can show, and no quantitative test (e.g. χ² against a flat or factorized model) is given. Accepted as a qualitative statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-11: d-wave gap anisotropy

**Check.** Supp. Fig. S1b shows the leading-edge gap rising from ≈ 0 at θ ≈ π/4 to about 30–35 meV toward the antinodes at 33 K, with 68% error bars, consistent with the known d-wave gap of optimally doped Bi-2212. The leading-edge method is a standard, if model-dependent, estimate (P-29).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-02), A-07 (all P(2) results)
- Registry changes made in this phase: none
