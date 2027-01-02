# Phase 3: Group C, Resistivity and magnetoresistance

### C-01: semiconducting at low temperature

**Claim (verbatim).** "Transport measurements show a semiconducting behaviour at low temperatures." (Abstract, p. 1; Conclusions, p. 11)

**Internal evidence.** From Fig. 2d: ρ(2 K)/ρ(minimum) = 5.26/4.87 = 1.08; ρ then increases with T to 6.21 mΩ cm at 300 K. Hall n_h = 1.35 × 10^21 cm^-3 at 2 K and 1.1 × 10^21 at 100 K (Fig. 3c): no freeze-out. A semiconductor with the calculated 0.23 eV gap would show a large, activated rise on cooling.

**Literature.** Zhou et al. report an insulating ρ(T) and low carrier density for x = 1 crystals [C-001]; Guguchia et al. call x = 1 semiconducting [C-003]. This pellet behaves differently.

**Alternatives.** Weak localization, electron-electron interaction or grain-boundary scattering in a disordered degenerate metal give a small upturn. Nothing excludes them.

**Standard practice.** A fit of the upturn (activated, ln T, √T) and a statement of the residual conductivity (P-6).

**Strongest reading.** The pellet is a poor, disordered metal (ρ about 5 mΩ cm) with a weak upturn below about 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 3c
- **Would settle it:** ρ(T) to lower temperature with fits to activated and localization forms, ideally on single crystals.
- **Summary:** There is an 8 % resistivity upturn below about 30 K; resistivity rises with T from 35 to 300 K and carrier density stays near 10^21 cm^-3.

### C-02: 9 T leaves ρ(T) shape unchanged

**Claim (verbatim).** "Even at a magnetic field of 9 T, the overall temperature dependence of ρₓₓ remains unchanged, although its magnitude decreases by a small amount." (Sec. 4A, p. 6; Fig. 2d)

**Internal evidence.** Fig. 2d: ρ(9 T) is below ρ(0 T) by about 0.1 mΩ cm (about 1.7-2 %) from 2 to 380 K. Fig. 2e: MR at 9 T is about +0.8 % at 2 K and -0.15 % at 20-50 K. The two panels disagree in size at all these temperatures and in sign at 2 K.

**Literature.** Not needed.

**Alternatives.** Drift between separate temperature sweeps, thermal cycling of contacts, or an offset applied for clarity (none is stated).

**Standard practice.** Consistency of field sweeps with temperature sweeps (P-12).

**Strongest reading.** The shape of ρ(T) is the same at 0 and 9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 2e
- **Would settle it:** MR(9 T) from both sweep types on the same cooldown.
- **Summary:** Same shape, but the drop of about 2 % at all temperatures is far larger than the measured MR at 9 T.

### C-03: T2 anomaly is electronic

**Claim (verbatim).** "Since magnetization changes very little at T₂ but the temperature dependence of resistivity changes dramatically near T₂, it is most likely that T₂ anomaly is electronic (non-magnetic) in origin." (Sec. 4A, p. 6)

**Internal evidence.** Near and below T2 the FC magnetization goes from about 0.0066 at 100 K to 0.0158 µB/f.u. at 2 K and ZFC peaks at 23 K, so the premise is not true of Fig. 2a. The ρ minimum is at about 30-35 K, not 23 K.

**Literature.** Not needed.

**Alternatives.** Magnetic scattering (Kondo-like) or localization; neither is tested.

**Standard practice.** P-6.

**Strongest reading.** Both M and ρ change below a few tens of kelvin.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2d
- **Would settle it:** Field and frequency dependence of both anomalies.
- **Summary:** Magnetization changes strongly at T2 in Fig. 2a (ZFC peak, FC more than doubles).

### C-04: resistivity ratio to end members

**Check.** Using the supplement's 0.0187 and 0.00543 mΩ cm the ratios are about 280 and 960.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, p. 23
- **Summary:** 5.2/0.0187 = 280 and 5.2/0.0054 = 960.

### C-05: MR changes sign with field

**Check.** Fig. 2e shows it at 2-10 K. Only positive fields are shown and symmetrization is not stated (P-7), so a Hall admixture cannot be checked.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Shown at 2-10 K; above 20 K MR stays negative to 9 T.

### C-06: origin of negative MR

**Claim (verbatim).** "This suggests that the low-field negative MR arises from the suppression of electron-spin fluctuation scattering by the external magnetic field." (Sec. 4A, p. 7)

**Internal evidence.** MR = αB + γB² with α < 0. A longitudinal MR is even in B, so a term linear in B can only mean |B|, and at 2-5 K the fit lines run above the data near the minimum (-0.6 to -0.7 % against -0.76 %).

**Literature.** The form is taken from work on NiTe2 [C-009, not opened].

**Alternatives.** Weak localization (consistent with the ρ upturn), Kondo or spin-glass scattering, grain-boundary tunnelling. None excluded.

**Standard practice.** Fit low-field forms for each mechanism; symmetrize data (P-7, P-8).

**Strongest reading.** MR is negative at low field, strongest at low T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Eq. (1)
- **Would settle it:** Angle-dependent, symmetrized MR with competing low-field fits.
- **Summary:** The sign of a fitted coefficient does not identify a mechanism, and the fit form misses the low-temperature data.

### C-07: small MR shows Weyl nodes moved

**Claim (verbatim).** "Extremely smaller MR in Co₃SnInS₂ suggests that 50% In-substitution moves the Weyl nodes away from the Fermi level." (Sec. 4A, p. 7)

**Internal evidence.** ρ(2 K) is about 280 times higher than in the Co3Sn2S2 pellet, so ω_cτ and hence orbital MR are correspondingly suppressed whatever the band topology.

**Literature.** Removal of electrons by In lowers the Fermi level [C-001].

**Alternatives.** Disorder alone suppresses orbital MR.

**Standard practice.** P-6.

**Strongest reading.** In substitution lowers the Fermi level; the MR data do not independently show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. S4; C-001
- **Would settle it:** Quantum oscillations or photoemission.
- **Summary:** The nodes are expected to move for electron-count reasons, but a small MR in a disordered pellet does not show it.

### C-08: B² MR in Co3In2S2

**Claim (verbatim).** "In Co₃In₂S₂, MR exhibits a 𝐵 dependence at 2 K (see supplement fig. S6), consistent with the behaviour seen in simple metallic system." (Sec. 4A, p. 7; Fig. S6)

**Internal evidence.** Fig. S6 data include negative values near zero field and scatter of tens of per cent; no fit exponent or uncertainty is given. The supplement also says MR 'reaches a value of 2' while the curve reaches about 100 %.

**Literature.** Not needed.

**Alternatives.** Noise from a very small voltage signal.

**Standard practice.** Lower-noise measurement (P-17).

**Strongest reading.** MR in Co3In2S2 rises with |B|.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** Remeasurement with adequate signal-to-noise.
- **Summary:** The scatter (about -50 % to +150 %) is too large to establish a B² law.

### C-09: negative MR of Co3Sn2S2 near Tc

**Claim (verbatim).** "In Co₃Sn₂S₂, negative MR is observed near 𝑇 because near this temperature scattering from spin fluctuations dominates" (Sec. 4A, p. 7; Fig. S4a)

**Internal evidence.** Fig. S4a stops at 100 K, well below Tc = 178 K.

**Literature.** Negative MR near Tc in Co3Sn2S2 was reported by Liu et al. [C-006].

**Alternatives.** None relevant.

**Standard practice.** P-14.

**Strongest reading.** MR turns negative at 100 K in the pellet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4a
- **Would settle it:** MR data at 150-200 K.
- **Summary:** Negative MR is shown at 100 K; no data near Tc = 178 K are shown.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
