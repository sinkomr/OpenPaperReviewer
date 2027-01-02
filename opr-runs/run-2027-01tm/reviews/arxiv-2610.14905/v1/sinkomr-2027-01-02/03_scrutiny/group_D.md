# Group D: Differential conductance

### D-01: dI/dV measures the 1D density of states

**Claim (verbatim).** "Four-point-probe current voltage characteristics can be used to estimate an integrated density of states for the current path under study: dI/dV ~ DOS1D." (Fig. 10 caption, p. 15)

**Internal evidence.** Density of states follows from dI/dV when one tunnel barrier takes the whole bias and the probed electrode is in equilibrium. Four-probe sensing removes the contact drop, as the authors could reply, but the measured voltage then falls along a stretch of crystal: it is still not an energy relative to a Fermi level, and conductance reflects scattering. The differentiation procedure is not described.

**Literature.** The Sb2Te3 LDOS measurement cited for comparison here (C-001) uses a tunneling microscope at low temperature.

**Alternatives.** Non-linear contacts, heating, charging and hysteresis (Fig. 7) produce structure in dI/dV.

**Standard practice.** P-10.

**Strongest reading.** dI/dV shows differential conductance of the device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 10 and Sec. 2.3; C-001
- **Would settle it:** Scanning tunneling spectroscopy on edge and interior, or tunnel-contact spectroscopy at low temperature.
- **Summary:** A lateral bias is not a tunneling energy; no tunnel barrier is shown.

### D-02: Both spirals show distinct in-gap states

**Claim (verbatim).** "in both cases there are distinct bandgap states." (Sec. 2.3, p. 15, Fig. 10 (with p. 15: "definite and repeatable features"))

**Internal evidence.** (a) has maxima at −0.099, −0.048, −0.025, +0.030 and +0.061 eV with a minimum at 0. In the same window (b) has its minimum at −0.055 eV and one broad maximum at +0.125 eV. The paper says (b) has less data density, so features are less resolved (p. 15). But (b) is sampled every 20 meV or less, enough to show the ~25 meV wide +0.061 eV peak of (a), and is flat and low there. The narrower peaks might be missed.

**Literature.** Not needed.

**Alternatives.** Each curve's structure may be sweep noise or contact effects.

**Standard practice.** P-8.

**Strongest reading.** Each curve is non-monotonic; no common state is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a and 10b
- **Would settle it:** Repeated sweeps of each device, both directions, on the same voltage grid.
- **Summary:** The two curves' peaks do not coincide within the gap.

### D-03: A pair of isolated doublet states

**Claim (verbatim).** "the differential conductivity of Figure 10 gives a strong suggestion that a pair of isolated doublet states exist within the bandgap. They are positioned at roughly: (-0.05, -0.025) eV and (0.06, 0.03) eV." (Sec. 3, p. 22)

**Internal evidence.** At 293 K, kT = 25.2 meV, and a sharp level seen in conductance is broadened by about 3.5 kT = 88 meV (full width). In a lateral path only part of the bias drops at any one element, which widens a feature on the voltage axis rather than narrowing it. The maxima in Fig. 10a are about 10–25 meV wide, so they are not equilibrium spectral features. Only one curve shows them; the −0.099 eV peak is left out.

**Literature.** Thermal broadening is textbook (Fermi-function derivative), not checked against a source.

**Alternatives.** Noise or interpolation in numerical differentiation; contact non-linearity; charging.

**Standard practice.** P-5, P-8, P-10.

**Strongest reading.** One dI/dV curve has several maxima near zero bias.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-02
- **Basis:** paper: Fig. 10a,b; T = 293 K (p. 8)
- **Would settle it:** Low-temperature tunneling spectroscopy reproducing the doublets on several spirals and their absence on a flat plate.
- **Summary:** Features are narrower than room-temperature broadening and do not reproduce.

### D-04: Upturns at ±0.1 eV are band edges

**Check.** Panel (a) has a maximum at −0.099 eV followed by a dip to −0.112 eV, and rises again at ±0.12 eV; panel (b) shows no onset at ±0.1 eV (P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 10a,b
- **Would settle it:** A spectrum reaching well beyond the gap on the same device.
- **Summary:** At −0.1 eV there is a peak, and panel (b) shows no edges there.

### D-05: The doublets match the 0.155 eV features

**Claim (verbatim).** "the high energy parts of these doublets come close to the observed 1250 cm-1 feature of IR absorption30,31 and our observed 0.155 eV in EELS feature." (Sec. 3, p. 22; abstract)

**Internal evidence.** The high-energy members are −0.05 and +0.06 eV. Neither is near 0.155 eV, and their difference is 0.11 eV. The paper calls the values rough because of contact doping (p. 22), but a rigid doping shift does not change a difference. Only the unmentioned −0.099 eV peak to +0.061 eV would give 0.16 eV, which the paper does not argue. Refs. 30 and 31 are a film study and a work-function table, not IR absorption of spirals.

**Literature.** None needed for the arithmetic.

**Alternatives.** Coincidence among many peak pairs.

**Standard practice.** P-7.

**Strongest reading.** No doublet energy or separation named in the paper equals the EELS energy.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 22 peak positions; Fig. 10a
- **Would settle it:** State which initial and final states give 155 meV and test it.
- **Summary:** The quoted peaks are at 0.05–0.06 eV; their separation is about 0.11 eV.

### D-06: States cannot be van Hove singularities

**Check.** A van Hove singularity is a property of a band extremum, whatever the scattering selection rules, so the reason given does not exclude it (textbook, not checked against a source).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15; no argument given
- **Would settle it:** A band-structure argument about flat bands in the spiral.
- **Summary:** Van Hove peaks arise from band dispersion, not Umklapp scattering.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
