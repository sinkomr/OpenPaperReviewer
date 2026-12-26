# Group D: Phonon bottleneck

### D-01: acoustic-optical gap

**Claim (verbatim).** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz" (p. 9)

**Internal evidence.** The cited "Fig. 4a" is a reflectance plot; no dispersion is shown.

**Literature.** A calculation gives a gap of 49 cm-1, about 1.5 THz, in bulk MoS2 and describes the single-layer dispersion as very similar [C-013]. Refs. [5] and [6] give phonon energies [C-001, C-002].

**Alternatives.** Not applicable.

**Standard practice.** Show or cite the dispersion (P-13).

**Strongest reading.** MoS2 has a gap of roughly 1.5 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-013; paper: p. 9
- **Would settle it:** a correct figure or source for the value.
- **Summary:** A gap exists, nearer 1.5 THz in the source opened, and the cited figure does not show it.

### D-02: gap impedes Klemens decay

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes" (p. 9)

**Internal evidence.** Asserted.

**Literature.** Klemens decay takes one optical phonon to two acoustic phonons of opposite wavevector [C-014]. It is closed by kinematics only if the optical energy exceeds twice the highest acoustic energy. Table II of ref. [6] gives, for monolayer MoS2, LA up to 29.2 meV, TA up to 23.1 meV, and zone-centre optical modes at 48.6, 48.9 and 50.9 meV [C-002]. Twice 29.2 meV is 58.4 meV, above all three. Each daughter needs about 25 meV, inside the LA range. In frequency units, the optical modes are about 12 THz and twice the acoustic maximum about 14 THz. A gap of 1 to 1.5 THz therefore does not close the channel; it would take a gap comparable to the whole acoustic band.

**Alternatives.** Anharmonic coupling or phase space could still make the decay slow. The paper gives no calculation or measurement of either.

**Standard practice.** Compare energies (P-22).

**Strongest reading.** None of the stated mechanism: the gap does not block decay into two acoustic phonons.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-002; C-014
- **Would settle it:** a three-phonon lifetime calculation or a measured optical-phonon lifetime for these flakes.
- **Summary:** The paper's own reference gives acoustic energies high enough for Klemens decay.

### D-03: pronounced hot-phonon bottleneck

**Claim (verbatim).** "non-equilibrium optical phonons emitted during rapid initial electron-phonon thermalization [25] cannot efficiently dissipate into the acoustic lattice bath, triggering a pronounced hot-phonon bottleneck" (p. 9)

**Internal evidence.** No phonon population or lifetime is measured. Fig. 4b is a sketch.

**Literature.** Ref. [25] finds that hot carriers in few-layer MoS2 cool in about 0.6 ps, with hot phonons involved [C-011]. Ref. [24] models hot phonons in polar semiconductors with a 7 ps phonon lifetime [C-012]. The abstract of ref. [27] reports simulations of hot phonons in bulk GaAs, InP and GaAs-AlGaAs heterostructures, not MoS2 [C-020]. None shows a bottleneck lasting tens of picoseconds in MoS2.

**Alternatives.** Slow decay of the measured signals from exciton or carrier recombination [C-010, C-009].

**Standard practice.** Time-resolved Raman or a carrier-temperature measurement (P-7, P-21).

**Strongest reading.** Hot phonons affect sub-picosecond cooling in MoS2 [C-011].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 9; C-011
- **Would settle it:** a phonon-population measurement over 0 to 100 ps.
- **Summary:** A bottleneck lasting tens of picoseconds is neither measured nor supported by the cited work.

### D-04: phonon reservoir sustains super-diffusion

**Claim (verbatim).** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales" (p. 9)

**Internal evidence.** A cartoon only.

**Literature.** Reabsorption of hot phonons is an established idea [C-012]; its duration here is not addressed by any source opened, and [14] was not found.

**Alternatives.** As D-03.

**Standard practice.** Carrier temperature against time (P-7).

**Strongest reading.** A possible mechanism, not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 9
- **Would settle it:** measured carrier temperature and its correlation with phonon population.
- **Summary:** Proposed without any measurement of carriers or phonons.

### D-05: the fitted time is the phonon scattering lifetime

**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (p. 9)

**Internal evidence.** ΔR/R decays differ clearly with thickness (Fig. 4a). The fit is bi-exponential; neither component, amplitude nor parameter table is given, and nothing shows that either time is a phonon-phonon time. The probe is resonant with the A exciton, so it follows carrier and exciton populations and their effects on the resonance.

**Literature.** Thickness-dependent MoS2 pump-probe lifetimes have been explained by defect-assisted recombination at the surfaces, from tens of picoseconds to over a nanosecond [C-010], and by defect scattering and trapping [C-009]. In [C-010] (1 to 10 layers) lifetimes lengthen with thickness, the direction of Fig. 4c and not of Fig. 4a, so it shows that a non-phonon origin is possible, not that it explains Fig. 4a.

**Alternatives.** Surface recombination, exciton trapping, heat flow to substrate and metal.

**Standard practice.** Fluence and temperature dependence, or a probe of phonons (P-21).

**Strongest reading.** The reflectance relaxation changes systematically with thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Methods p. 12; C-010; C-009
- **Would settle it:** the fit parameters and a test separating recombination from phonon decay.
- **Summary:** A population signal is assigned to phonon-phonon scattering without a test.

### D-06: extraction time tracks the phonon time

**Claim (verbatim).** "remarkably, the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses (Fig. 4d)." (p. 9)

**Internal evidence.** The data are in Fig. 4c (there is no Fig. 4d): τph-ph of about 32, 45 and 65 ps for 5, 13 and 30 nm, rising with thickness. Fig. 4a shows the opposite order: the 30 nm trace decays fastest and the 5 nm trace slowest. Times to half value are about 9, 22 and 54 ps for 30, 13 and 5 nm. Refitting the digitised traces with two exponentials gives long components of about 110 to 175 ps (5 nm), 80 to 95 ps (13 nm) and 35 to 65 ps (30 nm), with or without a constant; single exponentials from 20 ps give about 135, 90 and 70 ps without a constant and 70, 80 and 35 ps with one. The short components (about 15 to 25, 6 to 13 and 8 to 15 ps) do not give a rising sequence either. No choice among these fits gives times that rise from 5 to 13 to 30 nm as 32, 45 and 65 ps do. Reversing the legend would fix the order but not the values. The on-chip traces behind τPTE at 5, 13 and 30 nm are not shown anywhere, and the crosses have no error bars. There are three points.

**Literature.** Not applicable.

**Alternatives.** Not applicable: the correlation itself is not established.

**Standard practice.** Show both sets of traces and fits, and uncertainties on both axes (P-2, P-12, P-14, P-16).

**Strongest reading.** None: the plotted τph-ph values cannot be obtained from the plotted reflectance data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4c
- **Would settle it:** raw ΔR/R and on-chip traces for all three thicknesses with the fit parameters.
- **Summary:** Fig. 4a decays fastest for the thickest flake, opposite to the times plotted in Fig. 4c.

### D-07: phonon dissipation limits extraction

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)." (p. 9)

**Internal evidence.** Rests on D-06. Even with a correct correlation, two times that both change with thickness can share a cause, and thickness also changes capacitance, resistance, absorption, surface recombination and heat flow. The thickness of the device behind the 48.5 ps value is not stated.

**Literature.** See D-02 and D-05.

**Alternatives.** Circuit time; recombination-limited current [C-003]; heat flow.

**Standard practice.** Vary the proposed cause independently (P-5, P-7, P-8).

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06, D-03
- **Basis:** paper: Fig. 4; C-003
- **Would settle it:** a corrected correlation and a control that changes phonon decay without changing the circuit.
- **Summary:** The causal conclusion rests on a correlation the paper's data do not show.

### D-08: faster cooling in MoSe2

**Claim (verbatim).** "This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling" (p. 9)

**Internal evidence.** The only MoSe2 data are one photocurrent trace (Fig. 1b). No MoSe2 pump-probe, phonon or thickness data. The contact metal also changes (Ag for Ni/Au).

**Literature.** Refs. [5] and [6] concern MoS2 and silicene, not MoSe2 [C-001, C-002]. Ref. [28] was not found.

**Alternatives.** A different RC time from the Ag contact and flake; a different carrier lifetime or defect density.

**Standard practice.** Measure the quantity claimed to differ (P-4, P-8, P-21).

**Strongest reading.** The mass ratio is smaller in MoSe2 (Mo/Se 1.2, Mo/S 3.0), and this device's pulse is faster.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 1b; C-001
- **Would settle it:** MoSe2 pump-probe on matched flakes and the same contact metal on both materials.
- **Summary:** No MoSe2 cooling data, and the comparison changes material and contact together.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
