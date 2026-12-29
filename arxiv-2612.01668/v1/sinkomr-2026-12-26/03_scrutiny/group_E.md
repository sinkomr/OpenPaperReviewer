# Phase 3: Group E, Waveguide phase modulators

### E-01: Simulated cutout optimum

**Check.** Phase contrast rises with d/w while amorphous-state loss grows beyond about 50 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S4 shows the amorphous loss diverging above about 50-55 %.

### E-02: Pure phase modulation of guided SAWs

**Claim (verbatim).** "This demonstrates pure phase modulation of guided SAWs" (p. 11, Fig. 4C)

**Checks.** Fig. 4C: magnitudes agree across the passband; phase traces are offset. One device and one pair of states. (checklist P-16, P-18)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 11, Fig. 4C
- **Summary:** The two S21 magnitude traces overlap while the phase is clearly displaced.

### E-03: Guided phase shift value

**Claim (verbatim).** "Switching between the fully amorphous and crystalline states produces a phase shift of approximately 1.2 𝜋 (1.8·10−3 𝜋/µm) at the center frequency of 305 MHz" (p. 11, Fig. 4C)

**Checks.** From a 600 dpi render of Fig. 4C over 301-314 MHz, amorphous minus crystalline phase is +0.82π modulo 2π (within about 0.04π), i.e. +0.82π or −1.18π, not +1.2π. Phase falls with frequency, and in Fig. 2C, Eq. (2) and Fig. S4 the amorphous state is ahead (positive shift). 1.2π would therefore need amorphous GeTe to slow the wave more than crystalline; 2.82π (4.3e-3 π/µm) would exceed the full-film delay-line value (3.7e-3). The data give 0.82π, 1.24e-3 π/µm, unless the legend colours are swapped. This agrees better with Fig. S4 (0.93e-3 at 41 %) and the 52 % interferometer (null near 0.63 mm, 1.6e-3, against 1.22e-3 simulated). The 41 % interferometer still disagrees: the first 1.0 mm (row 1, Fig. S6) changes transmission only from -23.0 to -23.9 dB (about 0.3π for ideal two-arm interference, against 1.24π expected), and the null comes near 2.1 mm. The 1.7 ns group delay cannot decide: the phase difference is too flat to fix a slope that small. (checklist P-14, P-23, P-25)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C, Fig. 2C, Fig. 5D, Fig. S4, Fig. S6
- **Would settle it:** Raw S21 phase of both states, and unwrapped phase versus stepwise switched length on the 41 % waveguide and interferometer, with the simulation at the same d/w.
- **Summary:** The Fig. 4C traces give 0.82π with the expected sign, not 1.2π; the 41 % interferometer implies still less.

### E-04: Group-velocity contrast attribution

**Claim (verbatim).** "The contrast in group velocity between the amorphous and crystalline states is caused by the crystalline state screening the electric field" (Fig. S5 caption)

**Checks.** From Fig. S5, Δt = L(1/v_c - 1/v_a): 2.66 mm, 3210 and 3287 m/s: 19 ns; 3.47 mm, 3335 and 3406: 22 ns; 4.27 mm, 3399 and 3498: 36 ns. Fig. 4C gives 1.7 ns for 660 µm. Referred to the modulator alone (0.66 to 2.26 mm) the fractional change is 5-10 %, above K²/2 = 2.7 % for complete screening of a free surface, and the cutout covers only part of the beam. Waveguide dispersion could make group and phase delays differ, but no such estimate is given. The curves are labelled "part. amo." and 36 %. The Fig. 4C phase difference (41 %, 660 µm) stays at 0.79-0.85π from 301 to 314 MHz, whereas a 19 ns difference would change it by about 0.4π over that span. The effective-length method or the plotted values need checking. (checklist P-4, P-13, P-15)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Fig. 4C, Eq. (2)
- **Would settle it:** Raw S21 and time-gated group delay for both states of one device.
- **Summary:** The plotted contrasts imply delays of 19-36 ns, about ten times the Fig. 4C delay and above the screening limit.

### E-05: Amorphous waveguides lossier

**Claim (verbatim).** "Since the conductivity in the amorphous states (see main text Fig. 1a) is slightly shifted toward the acoustoelectric attenuation peak compared to the crystalline states, these states show a lower transmission than their crystalline counterparts." (Fig. S5 caption)

**Checks.** At the stated amorphous conductivity α ≈ 1.3e-4 dB/µm, or 0.3 dB over 2.26 mm even with full overlap; the longer devices differ by 2.1-2.6 dB. With the higher plotted values (1.4e-8 to 5e-8 S) full overlap would give 2 dB or more, but a 36 % cutout overlaps only part of the beam. Fig. 2C shows the opposite sign, and Fig. 4C (41 %) no difference. Leakage in partly amorphized cutouts or scattering at state boundaries are untested alternatives. (checklist P-7)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, Fig. 2C, Fig. 4C, p. 36
- **Would settle it:** Fully amorphous and fully crystalline data on the same devices with FE loss.
- **Summary:** The stated conductivity predicts far less loss than the 2 dB or more seen, and other data show no such excess.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
