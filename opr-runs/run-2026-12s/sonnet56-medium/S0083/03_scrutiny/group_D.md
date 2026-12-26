# Phase 3: Group D, Phonon bottleneck

### D-01: Phonon gap of about 1.0 THz shown in Fig. 4a

**Claim (verbatim).** "the substantial atomic mass disparity between heavy molybdenum (Mo) and light sulfur (S) atoms opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a)" (Results, p. 9)

**Internal evidence.** Fig. 4a is a reflectance kinetics plot; the paper has no dispersion figure.

**Literature.** A gap between acoustic and optical branches appears in first-principles work [C-002]; the value 1.0 THz was not found in the cited texts.

**Alternatives.** -

**Standard practice.** P-14.

**Strongest reading.** MoS2 has a gap between acoustic and optical branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Show or cite the dispersion with the value.
- **Summary:** Cited figure is missing

### D-02: Gap impedes Klemens decay

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes" (Results, p. 9)

**Internal evidence.** Argued only from the gap. Klemens decay needs two acoustic phonons summing to the optical energy. Table II of ref. 6 gives an acoustic maximum of 29.2 meV, so sums up to about 58 meV exist, above the 48.6 to 50.9 meV zone-centre optical modes. A gap of about 4 meV (1 THz) does not close this channel; that needs an optical energy above twice the acoustic maximum. Matrix elements and momentum conservation can still reduce the rate, which is not examined.

**Literature.** Klemens (1966) gives the lifetime of an optical phonon decaying into two acoustic phonons [C-013]; phonon energies from [C-002]. Neither source gives a decay rate for MoS2, so the energies refute a gap-based blocking argument but do not show that the channel is fast.

**Alternatives.** -

**Standard practice.** P-11.

**Strongest reading.** Some decay channels may be restricted; blocking is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 9
- **Would settle it:** Anharmonic phonon linewidth calculation or a measured Raman-mode population decay.
- **Summary:** The gap offered as the reason does not forbid the decay; no rate is shown

### D-03: Re-absorbed hot phonons sustain super-diffusion

**Claim (verbatim).** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales" (Results, p. 9)

**Internal evidence.** Fig. 4b is a schematic. No phonon population, electron temperature or diffusivity is measured.

**Literature.** Few-layer MoS2 carrier cooling takes about 0.6 ps with hot phonons involved [C-008]; ref. 14 could not be assessed [C-014]; ref. 27 (record only) is by its title a study of polar semiconductors and quantum wells, not of MoS2.

**Alternatives.** Exciton recombination or trapping sets the slow decay [C-009].

**Standard practice.** P-22.

**Strongest reading.** Hot phonons may slow cooling over a few picoseconds in MoS2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4b; C-008
- **Would settle it:** Measure electron temperature or phonon population versus time.
- **Summary:** No measurement of a reservoir lasting tens of ps

### D-04: Hot-phonon bottleneck sets the speed limit

**Claim (verbatim).** "the intrinsic hot-phonon bottleneck within polar lattices is the pivotal physical mechanism sustaining super-diffusion and dictating the ultimate speed limit" (Introduction, p. 3)

**Internal evidence.** The only link offered is Fig. 4c, which conflicts with Fig. 4a (D-06).

**Literature.** Reported cooling of about 0.6 ps [C-008] is far shorter than the 29 to 70 ps timescales ascribed to it.

**Alternatives.** Recombination, trapping, thickness-dependent band structure and optics, circuit response.

**Standard practice.** P-8, P-22.

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Figs. 4a, 4c; C-008
- **Would settle it:** Show phonon population dynamics and tie them to the photocurrent with an independent variable.
- **Summary:** Rests on a correlation the paper's own data do not show

### D-05: Phonon lifetime varies with thickness

**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (Results, p. 9; Fig. 4a,c)

**Internal evidence.** Fig. 4c gives τph-ph = 32, 45, 65 ps for 5, 13, 30 nm, rising with thickness. Fig. 4a, from which optical kinetics come, shows the opposite ordering: at 100 ps the signal is 0.36, 0.20, 0.045 for 5, 13, 30 nm. Reviewer fits of the digitized curves: slow time of a bi-exponential about 165, 100, 62 ps; single exponential plus offset after 40 ps about 91, 62, 42 ps. The fast components are small and depend on the fit window (13 nm: about 10 to 40 ps) and do not rise with thickness. Without any fit, the area under each normalized curve from 3 to 148 ps is about 70, 44 and 20 ps. No rule links the curves to the plotted values, and no uncertainties are given.

**Literature.** Ref. 26 attributes such decays to exciton relaxation, trapping and recombination [C-009].

**Alternatives.** A swapped 5/30 nm legend would restore the ordering; the reviewer's offset fits would then read 42, 62, 91 ps and the bi-exponential slow times 62, 100, 165 ps against the plotted 32, 45, 65 ps. The claim that the decay varies with thickness holds either way; which component is phonon-phonon scattering, and the Fig. 4c values, do not.

**Standard practice.** P-9, P-14, P-23.

**Strongest reading.** The ΔR/R decay time depends on thickness, shortening for thicker flakes as plotted. That narrower statement is established; the assignment to a phonon-phonon lifetime is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4c
- **Would settle it:** Release the Fig. 4a data, fit function and all fitted parameters; correct the legend or Fig. 4c.
- **Summary:** The optical decay varies with thickness, but opposite to the Fig. 4c values and unassigned to phonons

### D-06: Response time synchronized with phonon lifetime

**Claim (verbatim).** "ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck." (Abstract; p. 9)

**Internal evidence.** Fig. 4c compares two sets at three thicknesses. The optical set is inconsistent with Fig. 4a (D-05). The electrical traces for 5 and 30 nm are not shown anywhere. The thickness of the Figs. 1-3 device is not stated. Error bars on τPTE are ±2.5 to ±6 ps and none are given for τph-ph. No step identifies a ΔR/R component as optical-to-acoustic phonon scattering; the pump (400 nm) also differs from the electrical experiment (680 nm).

**Literature.** Ref. 26 does not assign the decay to phonon-phonon scattering [C-009].

**Alternatives.** The authors could answer that the Fig. 4a legend is swapped. That would restore the order and, for one choice of fit, a rough proportionality, so the verdict applies to the figures as published; a corrected figure with fit parameters would reopen it. Both sets could also follow carrier lifetime; three points with chosen fit components can correlate by construction.

**Standard practice.** P-9, P-16, P-23.

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4c; p. 9; p. 13
- **Would settle it:** Show all photocurrent and ΔR/R traces with fits for several devices per thickness under matched excitation.
- **Summary:** Optical data trend opposite; electrical data missing

### D-07: Bottleneck is the rate-limiting step

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)." (Results, p. 9)

**Internal evidence.** A correlation between two decay times, even if present, would not show which process limits extraction; a common carrier lifetime would give the same equality.

**Literature.** -

**Alternatives.** Shared recombination or trapping lifetime.

**Standard practice.** P-8.

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4c
- **Would settle it:** Change the phonon lifetime at fixed geometry and lifetime, for example by substrate or isotope.
- **Summary:** Correlation is not rate limitation, and it is not established

### D-08: MoSe2 has narrower gap and faster cooling

**Claim (verbatim).** "In MoSe2, the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap [5,6]. This accelerates anharmonic phonon decay and weakens the hot-phonon bottleneck, leading to significantly faster hot-carrier cooling" (Results, p. 9)

**Internal evidence.** No MoSe2 phonon or cooling measurement is in the paper.

**Literature.** Refs 5 and 6 treat MoS2 and silicene, not MoSe2 [C-001, C-002]; ref. 28 was not found [C-016].

**Alternatives.** -

**Standard practice.** P-9.

**Strongest reading.** Se is heavier than S, so the cation-anion mass difference is smaller; the rest is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-002
- **Would settle it:** Pump-probe on the MoSe2 flake and a correct source.
- **Summary:** Cited sources do not cover MoSe2

### D-09: Faster cooling compresses MoSe2 lifetime to 14.2 ps

**Claim (verbatim).** "With accelerated cooling, the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps" (Results, p. 9)

**Internal evidence.** MoSe2 differs from the MoS2 device in contact metal (Ag instead of Ni), and its thickness is not given; no MoSe2 cooling time was measured.

**Literature.** -

**Alternatives.** Contact, thickness, defect density and recombination lifetime differences.

**Standard practice.** P-5, P-12.

**Strongest reading.** The MoSe2/Ag device decays faster than the MoS2 device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: p. 4, p. 9, p. 12
- **Would settle it:** Same contact metal and thickness, with measured cooling times.
- **Summary:** Several variables change together

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-08
- Registry changes made in this phase: none
