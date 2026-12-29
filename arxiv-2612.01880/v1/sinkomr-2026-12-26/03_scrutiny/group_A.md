# Group A: Samples and transport

### A-01: Ca raises the host polarizability

**Claim (verbatim).** "partial substitution of Sr by Ca enhances the dielectric polarizability of the host." (p. 1)

**Internal evidence.** None is shown: no permittivity or polarization measurement on any substrate. The one quantity in the paper that senses the substrate permittivity is the back-gate response in Fig. 1d, since dn/dVG = ε0 εr / (e d) for gate charge that enters the channel (d = substrate thickness, not stated). Read from Fig. 1d over 60–100 V, dn/dVG ≈ 1.8, 1.2, 1.5 and 2.85 × 10^15 m^-2 V^-1 for x = 0, 0.01, 0.02, 0.03 (about ±15%). For equal d, x = 0.01 and 0.02 respond no more strongly than x = 0; only x = 0.03 does, and that sample is partly localized at these gate voltages (B-05), where a Hall density is a poor measure of induced charge. Trapping and field-dependent ε could also shift these slopes, so this is a consistency check, not a measurement of ε.

**Literature.** Bednorz and Müller [C-009] (abstract) measured dielectric peaks above x = 0.0018 and, above x = 0.016, rounded peaks from a random-field domain state; two of the paper's samples lie there. Rischau et al. [C-001], Fig. 1b, insulating crystals: around 10–50 K the Ca crystals exceed SrTiO3. Below the Curie temperature small-signal ε' falls: near 7 K x = 0.009 is at about 1.9 × 10^4 and x = 0 at about 2.0 × 10^4 (by eye, ±0.1 × 10^4), though x = 0.0022 is still about twice SrTiO3. The inset P(E) loops at 5 K go the authors' way: at 250 V/mm x = 0.0045 and 0.009 reach about 1.7 times the polarization of SrTiO3 (x = 0.0022, looped to 200 V/mm, is higher too), with hysteresis (switching included). Nothing there for x = 0.02 or 0.03.

**Alternatives.** Ca also brings ferroelectric order, remanent polarization and disorder; each differs from a larger linear susceptibility and none is separated here.

**Standard practice.** ε(T, E) of the substrates, or a cited value at 5 K for each x (P-22).

**Strongest reading.** Small Ca substitution raises the permittivity of bulk insulating SrTiO3 near the ferroelectric transition and, for x ≤ 0.009, the large-field polarization at 5 K. Neither is measured for these samples, none for x = 0.02 or 0.03, and the small-signal ε' of x = 0.009 near 7 K is not enhanced.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-001; C-009
- **Would settle it:** ε(T) and ε(E) at 5 K on the four substrate batches.
- **Summary:** Bulk literature supports enhancement near the transition and in large-field response up to x = 0.009; nothing measured for these samples or x = 0.02–0.03.

### A-02: SrTiO3 sample metallic to 5 K

**Check.** In Fig. 1c, enlarged, the x = 0 curve has a minimum of about 1.24 kΩ/□ near 30 K and rises to about 1.36 kΩ/□ at 5 K, a rise of roughly 10%, far larger than the line width. It is weaker than in the Ca samples, but it is not metallic (dR/dT > 0) down to 5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** The x = 0 R(T) on a linear scale with its gate condition.
- **Summary:** The paper's own curve for x = 0 has a low-temperature upturn.

### A-03: minimum in Ca samples shifts up with x

**Check.** Fig. 1c shows minima at about 35, 43 and 50 K for x = 0.01, 0.02, 0.03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 1c.

### A-04: minimum correlated with ferroelectricity

**Claim (verbatim).** "this minimum can be correlated with the emergence of ferroelectricity." (p. 2)

**Internal evidence.** The trend with x (A-03). No ferroelectric measurement on these samples.

**Literature.** Bréhin et al. [C-003] tie a resistance minimum in Al/Sr0.99Ca0.01TiO3 to a transition seen in polarization and Raman data at about 25 K; Bréhin et al. 2023 [C-004] report the same correlation, with a minimum near 35 K; Rischau et al. [C-001] see a resistivity anomaly at the Curie temperature in bulk.

**Alternatives.** Localization in a disordered film also gives a minimum; x = 0 has a weak one (A-02), and the x = 0.01 minimum here (about 35 K) lies above the 25 K of [C-003].

**Standard practice.** Polarization loops or remanence on the devices (P-23).

**Strongest reading.** The minimum in the Ca samples is consistent with the ferroelectric signature reported elsewhere; it does not by itself show ferroelectricity here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-003
- **Would settle it:** P(E) loops on the same devices.
- **Summary:** Consistent with literature, not measured in these samples.

### A-05: n falls with x

**Check.** Fig. 1d: at every common VG, n is ordered 0 > 0.01 > 0.02 > 0.03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 1d.

### A-06: mobility lower at higher x

**Check.** Fig. 1e: x = 0.02 and 0.03 lie near 8–36 cm²/Vs against 50–106 for x = 0 and 0.01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 1e.

### A-07: resistance rise from fewer carriers and more scattering

**Check.** R = 1/(neµ); both n and µ fall with x (A-05, A-06). The gate voltage of Fig. 1c is not stated, so the two panels cannot be matched point by point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the measured n and µ.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: A-01 marked headline (the abstract's "By enhancing the dielectric polarizability" rests on it)
