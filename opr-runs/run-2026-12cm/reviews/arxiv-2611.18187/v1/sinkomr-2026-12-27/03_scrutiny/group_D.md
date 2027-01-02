### D-01: no commensurate moiré expected

**Check.** A rectangular and a hexagonal lattice with unrelated constants (3.50 and 4.75 Å against 3.15 Å [C-006, C-011]) are not expected to form a commensurate two-dimensional moiré. Near-matching of one spacing does occur (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lattice geometry supports the statement.

### D-02: WS2 quenching increases as twist angle decreases

**Claim (verbatim).** "the twist angle-dependent WS2 PL quenching shows an overall increase when θ decreases to 0º." (p. 7, Fig. 4c)

**Internal evidence.** Fig. 4c: six points from 7.8° to 26.7°, factor 0.92 to 0.71, not strictly monotonic (20.4° 0.79, 20.8° 0.82). Error bars are shown on two points only and are within-device spatial spread. Remaining HS intensity (1 - factor, if that is the definition) varies from about 0.08 to 0.29. The paper says the values are sensitive to fabrication and that 'most' devices follow the trend.

**Literature.** None needed.

**Alternatives.** Interface cleanliness, CrSBr and hBN thickness, doping and excitation power vary between devices; with about one device per angle these are not separated from twist. Devices not following the trend are not shown.

**Standard practice.** Repeated devices per angle, a stated definition and exclusion rule (P-15, P-17).

**Strongest reading.** Among the plotted devices, WS2 quenching falls with increasing angle over 8-27°; 'most' indicates that others differ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 7
- **Would settle it:** Several devices per angle, all reported, including near 0° and 30°.
- **Summary:** A correlation in a small, partly selected set, not shown to reach 0°.

### D-03: devices from 0 to 30 degrees

**Check.** Fig. 4c has points from about 7.8° to 26.7° only. The text mentions other devices in supplementary figures, which were not available and may include the end angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Correct the range or add the end-point devices.
- **Summary:** The plotted data cover 8-27°; devices at 0° or 30° are not shown.

### D-04: no obvious twist dependence in CrSBr

**Check.** Fig. 4c lower panel: 0.45-0.73 with error bars up to ±0.23; no resolved trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The null is stated within the large errors.

### D-05: anisotropic dispersion enables stacking control

**Claim (verbatim).** "the highly anisotropic electronic dispersion in CrSBr enables stacking-dependent control of interlayer interactions, as inferred from a twist-angle dependence of PL quenching." (Abstract)

**Internal evidence.** The only evidence is the D-02 correlation and the sketch in Fig. 4d; no calculation of transfer rates and no measurement of dispersion.

**Literature.** CrSBr anisotropy is established [C-005, C-006]; its role in twist-dependent transfer here is not.

**Alternatives.** Device-to-device variation; thickness, doping, interface gap; energy transfer with dipole-orientation dependence on the anisotropic CrSBr [C-003].

**Standard practice.** A control of extrinsic variables and a model that predicts the angular dependence (P-9, P-13).

**Strongest reading.** WS2 quenching varies with stacking angle among the devices shown; that CrSBr band anisotropy causes it is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** A rate calculation including zone folding, compared with time-resolved data on more devices.
- **Summary:** The twist correlation is observed; its attribution to band anisotropy is not shown.

### D-06: large K to Γ mismatch at 30 degrees

**Claim (verbatim).** "The photoexcited carriers in WS2 will need to overcome the large momentum mismatch from 𝐾 to 𝛤, which can lead to the observed slower charge transfer rate" (p. 7)

**Internal evidence.** The argument compares the WS2 K point with CrSBr Γ in the extended zone without adding CrSBr reciprocal-lattice vectors. Bloch momentum is conserved only modulo those vectors. With WS2 a = 3.153 Å [C-011], |K| = 4π/(3a) = 1.329 per Å. With CrSBr b = 4.75 Å [C-006], 2π/b = 1.323 per Å. At θ = 30° a K corner lies along the b axis, so it folds to |K| - 2π/b = 0.006 per Å from CrSBr Γ. At θ = 0° the nearest folded image is about 0.47 per Å from Γ (along a).

**Literature.** Lattice constants: CrSBr 3.50 and 4.75 Å [C-006]; 3.5 and 4.7 Å computed [C-007].

**Alternatives.** Interlayer matrix elements for that reciprocal vector may be small; this is not computed. With b = 4.70 to 4.76 Å and a = 3.10 to 3.19 Å the mismatch at 30° stays below about 0.04 per Å. The conduction offset of about 1.2 eV (Fig. 1d) also leaves many CrSBr states reachable.

**Standard practice.** A matching argument must include folding (P-23).

**Strongest reading.** Momentum matching depends on angle, but by folding it is near-perfect to Γ at 30°, not worst there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 7; C-006; C-011
- **Would settle it:** Tunnelling matrix elements and transfer rates against angle, including umklapp terms.
- **Summary:** Zone folding puts WS2 K almost on CrSBr Γ at 30°, contrary to the stated large mismatch.

### D-07: flat CrSBr conduction band

**Check.** Strong conduction-band anisotropy with a heavy mass along a is reported by calculation and photoemission [C-005, C-006]. The sketched 3.1 and 0.2 m_e carry no source and differ from those works (7.3 and 0.14; 12.3 and 0.48 measured); the qualitative statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The anisotropy is established in the literature.

### D-08: efficient Γ-Γ hole transfer regardless of twist

**Claim (verbatim).** "We therefore expect efficient 𝛤 − 𝛤 charge transfer from CrSBr to WS2 regardless of the twist angle" (p. 7)

**Internal evidence.** The expectation uses the WS2 Γ valley; Fig. 4c shows no resolved CrSBr trend (D-04).

**Literature.** A computed WS2 Γ-K separation is 173 meV [C-010], small against the offset in Fig. 1d, so 'only slightly lower' is not needed for the argument.

**Alternatives.** A real dependence could hide within error bars of up to ±0.23; energy transfer can also set the CrSBr quenching.

**Standard practice.** Transfer rates were not measured (P-9).

**Strongest reading.** The data do not require a twist dependence of CrSBr quenching; efficient Γ-Γ transfer itself is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Time-resolved hole-transfer rates at several angles.
- **Summary:** Consistent with a weakly constrained null, not a demonstration.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
