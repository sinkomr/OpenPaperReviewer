# Group E: Phonon bottleneck

### E-01: Phonon gap of ≈1.0 THz

**Check.** The phonon dispersion is not shown; "Fig. 4a" is a pump-probe plot. The statement is attributed to [5,6] (first-principles transport papers that compute phonon dispersions), which I did not open beyond metadata, so the value ≈1.0 THz is not checked. The claim that the gap impedes Klemens decay is also asserted, as is the extension "polar layered MoS2 … atomic mass disparity" to a bottleneck lasting tens of ps.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9 (no dispersion shown; Fig. 4a is ΔR/R0)
- **Would settle it:** the dispersion figure from [5,6] with the gap read off.
- **Summary:** Cited figure is wrong; the 1.0 THz gap is unchecked.

### E-02: τextraction tracks τph-ph point-by-point

**Claim (verbatim).** "the macroscopic electrical extraction lifetime (τextraction) quantitatively tracks τph-ph point-by-point across all sample thicknesses" (Abstract 5; p. 9; Fig. 4c)

**Internal evidence.** Fig. 4c shows τPTE ≈ 29 (24–34), 45 (42.5–47.5), 70 (64–76) ps and τph-ph ≈ 32, 45, 65 ps for 5, 13, 30 nm, the markers inside the error bars. The agreement is taken at face value, but τph-ph is not derived anywhere: the Methods say only that the ΔR/R0 decays "fitted using a bi-exponential relaxation function" (p. 12), and nothing says which component (fast, slow, weighted) is "τph-ph". The raw kinetics in Fig. 4a (read ±0.03) contradict a rising trend: ΔR/R0 at 100 ps is 0.37 (5 nm), 0.19 (13 nm), 0.05 (30 nm), at 150 ps 0.28, 0.13, 0.03. The effective decay time therefore falls with thickness: crudely, 1/e-type times of ≈100 ps (5 nm) to ≈33 ps (30 nm) from the 100 ps values; the the 100→150 ps tails give ≈180, ≈130 and ≈100 ps (falling with thickness, and not 32→65 ps either). A τph-ph of ≈65 ps for the 30 nm flake would leave 0.21 of the signal at 100 ps for a single exponential, against 0.05 observed. Fig. 4c thus rises (32→65 ps) where the plotted data in Fig. 4a fall. Other limits: three points, thickness is the only parameter, no statement of how many devices per thickness, the optical data are taken at 400 nm pump on the "device channel" at unknown fluence, the error bars on τph-ph are absent, and the text cites a non-existent "Fig. 4d". The coincidence of a free parameter set (extracted by different methods) in three points is the entire support.

**Literature.** [26] studies exciton dynamics versus thickness in MoS2; I did not open it, but the title implies the ΔR dynamics are interpreted there as exciton dynamics, not phonon–phonon scattering (unverified).

**Alternatives.** Thickness-dependent carrier recombination/trapping, heat spreading into the substrate and the Au contact, interlayer and surface effects, exciton–exciton annihilation, each of which can scale with thickness for both the optical and the electrical decay without the bottleneck being involved.

**Standard practice.** Report fit parameters and the component used for each thickness, with uncertainties and several devices, P-2, P-14, P-16, P-20.

**Strongest reading.** Three PTE decay times rise from ≈29 to ≈70 ps with thickness; the paper's plotted τph-ph values rise likewise, but they cannot be reproduced from the shown Fig. 4a kinetics, and their definition is not given. No narrower relationship between the two measurements is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a vs Fig. 4c; Methods p. 12; p. 9
- **Would settle it:** a table of the bi-exponential fit parameters for each thickness with a definition of τph-ph, and several devices per thickness.
- **Summary:** τph-ph is undefined and the shown kinetics decay faster with thickness while Fig. 4c rises; the match is not established.

### E-03: Phonon bottleneck is the rate-limiting step

**Claim (verbatim).** "the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction" (p. 9; Discussion)

**Internal evidence.** The only support is the correlation of E-02. Even if E-02 held, a correlation of three points would not identify a rate-limiting step. No optical-phonon population, Raman, or phonon lifetime is measured; ΔR/R0 at the A exciton (probe 680 nm) reports carrier/exciton density and band renormalization, not the optical-phonon decay. Known time scales: hot-phonon effects raise the electron temperature for ps, while the 30–70 ps times here are those of the thermal gradient decay, comparable to heat flow out of a micron-scale hot spot (thermal relaxation, see D-01). The extraction lifetime would be the same order for a thermal decay not involving a phonon bottleneck. No fluence or temperature dependence is shown.

**Literature.** [23] (Klemens), [24] (Ridley), [27] (Lugli): theoretical background; [24]'s record title does not match what is printed (C-009 not opened). None is a measurement in MoS2 devices. [25] (Nie) is cited for e–ph thermalization; its record title differs from the printed one (C-005); not opened.

**Alternatives.** Heat diffusion/thermal boundary conductance with thickness, recombination, circuit time constants.

**Standard practice.** Control experiment that changes the phonon bottleneck without changing the thermal/recombination environment (e.g. temperature, isotope or strain), or direct phonon-sensitive measurement, P-5, P-8.

**Strongest reading.** A thickness-dependent decay time is seen in the photocurrent; its cause is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4c; p. 9; Methods p. 12
- **Would settle it:** a phonon-specific measurement (e.g. temperature dependence or time-resolved Raman) on the same devices.
- **Summary:** One three-point correlation, itself unestablished, cannot identify the rate-limiting step.

### E-04: MoSe2 corroborates

**Claim (verbatim).** "the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps" (p. 10)

**Internal evidence.** One MoSe2/Ag device; unknown thickness; a different metal (Ag vs Ni/Au) and device geometry; no MoSe2 pump-probe or phonon data; no MoSe2 phonon dispersion. The claimed link (narrower gap → faster decay → 14.2 ps) is an inference from a single number. The cited support [28] could not be found (C-008). The paper's own difference in lifetime could come from the metal, thickness or the circuit.

**Literature.** [28] unverified (not found).

**Alternatives.** Different contact metal and geometry, thickness, absorption at 680 nm (MoSe2 excited ≈0.25 eV above its A exciton; MoS2 near it).

**Standard practice.** A series with systematic variation, controlling the contact metal.

**Strongest reading.** One MoSe2/Ag device has a faster decay than one MoS2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 1b; p. 10
- **Would settle it:** MoSe2/Au and MoS2/Ag comparison with matched thickness, plus pump-probe data.
- **Summary:** A single device with a different metal; mechanism and cited source not shown.

### E-05: Re-absorbed optical phonons sustain super-diffusion

**Check.** Fig. 4b is a cartoon; there is no calculation of how long a phonon-reabsorbed hot-carrier distribution would last. A hot-phonon bottleneck extends the electron temperature (a thermalized gas), not a non-thermalized distribution; the paper's own "super-diffusion" is for energetic non-thermal carriers (D-01). The cited [14], [27] cannot support it here ([14] not found; [27] is Monte Carlo for GaAs-type polar quantum wells).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4b; p. 9
- **Would settle it:** a rate-equation or Monte Carlo estimate with MoS2 parameters.
- **Summary:** A cartoon with no calculation; hot phonons would sustain Te, not non-thermal carriers.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
