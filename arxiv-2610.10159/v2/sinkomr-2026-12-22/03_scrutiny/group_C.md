# Group C: Raman thermometry

### C-01: Apparent G temperature

**Check.** Recomputed with w_L = 15803 cm^-1: ratios 0.039 and 0.0112 give 592 K and 447 K. No error bars are given; the decrease is monotonic within scatter, not point by point (562 K at 0 meV, 592 K near 9 meV). A substrate interference factor, about 1.2 in a two-interface estimate here, is not applied and would lower the value near 590 K by some 25 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The values follow from Eq. 2 and Fig. 4; they are apparent temperatures without interference correction.

### C-02: Si reference near room temperature

**Check.** Si points lie between about 297 and 317 K at all |E_F| (read, +/-5 K). The Si spectra themselves are not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows the Si temperature flat at about 297-317 K.

### C-03: Optical-path artefact disfavoured

**Check.** Si samples a narrower wavelength span than G, so a sharply wavelength-dependent absorber could differ; none is expected in these electrolytes, and the flat Stokes area adds support.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A gate-dependent change in transmission strong enough to mimic a threefold ratio change would be expected to move the Si ratio.

### C-04: High temperature is not lattice heating

**Claim (verbatim).** "This apparently high graphene temperature reflects an anomalously large anti-Stokes intensity relative to the Stokes counterpart, rather than a genuine elevation of the lattice temperature." (Results, p. 9)

**Internal evidence.** At neutrality the ratio is about 40 times the 300 K value of Eq. 2 (0.039 against 0.00093).

**Literature.** Berciaud et al. measured a near-theoretical prefactor, C = 0.85 +/- 0.15, at room temperature and very low power [C-003], so the excess is specific to the higher-power condition or this setup.

**Alternatives.** Interference on the substrate (estimate about 1.2) and resonance [C-004] change the prefactor but are too small or unquantified to give 40. A local graphene lattice temperature above that of Si is not excluded by Si alone; an estimate of absorbed flux (about 1e8 W/m^2) over an interface conductance of order 50 MW/m^2K gives only a few kelvin (reviewer estimate with assumed values).

**Standard practice.** A low-power point on this device would test the prefactor directly (P-24).

**Strongest reading.** The excess is not lattice heating; whether it is phonon occupation or correlated scattering is open.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Si stays near 300 K, the G position shows no large thermal downshift, and omitted optical factors are far too small to explain the ratio.

### C-05: Room-temperature C factor

**Claim (verbatim).** "Normalization of such IaS /IS ratios to room temperature would yield the C factor ranging between ≈0.5 and ≈0.7, which partially explains the large span of C values found in graphene-thermometry-related literature." (Results, p. 9-10)

**Internal evidence.** At 300 K Eq. 2 gives 9.3e-4. As a factor on Eq. 2, the measured ratios of 0.0112-0.039 need C = 12-42. The quoted 0.5-0.7 matches 300/590 = 0.51 and 300/450 = 0.67, a temperature ratio.

**Literature.** Ref. 15 defines I_aS/I_S = C exp(-hbar w/kT) and finds C = 0.85 +/- 0.15 [C-003]. That form has no photon-energy factor, so in it the same ratios need C = 22-77 (ratio divided by exp(-7.59) = 5.07e-4). The paper's data therefore differ from that calibration by more than an order of magnitude, not by the spread the sentence suggests.

**Alternatives.** Another definition of C (a temperature scale factor) would reproduce the numbers but is not the C of the cited formulation, and it cannot be compared with literature C values.

**Standard practice.** State the definition and compare like with like (P-24).

**Effect.** The C values appear only in this sentence (p. 9-10); the abstract and Conclusions (p. 16-17) do not use them, and the apparent temperatures are reported with C = 1. Correcting it leaves every conclusion standing.

**Strongest reading.** The apparent temperature is 1.5 to 2 times 300 K. The data do not show agreement with, or explain, the literature range of C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 4; C-003
- **Would settle it:** A definition of C and the measured ratio on this device in the low-power limit.
- **Summary:** For C as a multiplicative factor the data require more than 10, not 0.5 to 0.7; 0.5 to 0.7 equals 300 K divided by the apparent temperature.

### C-06: Deviation from equilibrium population

**Claim (verbatim).** "Here, we investigate the gate-dependent anti-Stokes Raman response of monolayer graphene and find that the anti-Stokes response deviates from that expected from an equilibrium phonon population." (Abstract)

**Internal evidence.** Apparent temperature falls by about 140 K with gate voltage while Si stays flat and the ratio is far above the 300 K value.

**Literature.** Non-equilibrium optical phonons in biased graphene are established [C-003]; the gate dependence under optical excitation is the new element.

**Alternatives.** Gate-dependent resonance strength could change the prefactor; the nearly constant Stokes area limits this.

**Standard practice.** One excitation wavelength only.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The gate dependence at fixed illumination with a flat Si reference cannot be an equilibrium lattice temperature.

### C-07: Cooling would be needed under doping

**Check.** Fig. 3a gives a fall of about 140 K for electrolyte gating. No apparent temperature or ratio is reported for AuCl3 doping (Fig. S5 has an unresolved doped peak, at different power).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** The ratio or an upper limit for the AuCl3 sample.
- **Summary:** Shown for electrolyte doping; no temperature is extracted for chemical doping.

### C-08: Several-fold fall of the ratio

**Check.** Fig. 4: 0.032-0.039 near neutrality to 0.011 at 382 meV, a factor of about 3 to 3.5. Fig. S6 reaches 0.2 of the neutral value. Fig. 4 has no error bars; the scatter about the line is about 0.0024.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows 0.039 to 0.011, and Fig. S7 shows three to four-fold in other datasets.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
