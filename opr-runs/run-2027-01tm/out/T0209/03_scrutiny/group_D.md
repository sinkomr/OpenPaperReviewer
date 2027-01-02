# Group D: Anomalous Hall conductivity, scaling and origin

### D-01: Temperature-independent sheet conductance below 200 K

**Claim (verbatim).** "Below 200 K, the anomalous Hall conductivity σxyAHE becomes temperature-independent (σxyAHE ≈ 14 µS/sq. ~ const (σxx))" (abstract)

**Internal evidence.** Fig. 3d shows 13–16 µS/sq for σ_xx from 8×10⁻⁴ to 2×10⁻² S, with a fall to about 10 µS above 200 K. Recomputed independently from Figs. 2a and 2d: 12.7 µS at 1.7 K, about 16 µS near 70 K. Presentation faults that do not change the value: the axes are labelled "S·sq" (should be S per square); the conversion on p. 8 prints (ρ_xx+ρ_xy)² where ρ_xx²+ρ_xy² is meant (a few percent at most, since ρ_xy/ρ_xx is below 2%); the arXiv listing abstract prints "S/sq." for µS/sq. No uncertainty is quoted.

**Literature.** A thickness-independent, roughly constant sheet Hall conductance from the FeSi film surface is reported in [C-001].

**Alternatives.** Not needed for the observation.

**Standard practice.** An uncertainty, and more than one film (P-3, P-17).

**Strongest reading.** As claimed, to within about ±20%, for this film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The film's own resistivities give a near-constant 13–16 µS/sq below 200 K.

### D-02: σ_AHE independent of excitation current

**Claim (verbatim).** "σxyAHE, which does not depend on excitation current" (p. 8)

**Internal evidence.** Plotted against σ_xx (Fig. 3d), points at 1 µA, 1 mA and 5 mA agree to about ±20%. But at a nominal 10 K (Fig. S4a) the saturated ρ_xy is about 102 µΩ·cm at 1 µA, 93 at 1 mA and 44 at 5 mA, and the coercivity halves. Both 5 mA values match the 1 µA film near 40 K (Fig. 2d). The simplest reading is self-heating at 5 mA (hypothesis; about 25 mW with R near 1 kΩ). It does not touch this claim, which is about σ_xy, not ρ_xy at a nominal temperature: in Fig. 3d the three currents fall on one line. The 5 mA points there stop near σ_xx = 1.4 mS (about 4.6 mΩ·cm), short of the 0.8 mS reached at 1 µA, as a warmer film would. The heating question is carried to E-07.

**Literature.** None needed.

**Alternatives.** A genuine non-linear Hall response. A 5 mA ρ_xx at the same nominal temperature would separate the two.

**Standard practice.** Report the sample temperature at each current (P-25).

**Strongest reading.** σ_AHE as a function of σ_xx is the same at the three currents; ρ_xy at a fixed nominal temperature is not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 8; Fig. S4a
- **Would settle it:** ρ_xx and ρ_xy against current at fixed bath temperature, with a thermometer on the film or substrate.
- **Summary:** Conductance points at the three currents agree, although resistivity at fixed nominal temperature does not.

### D-03: "Unequivocally" intrinsic, Berry-curvature AHE

**Claim (verbatim).** "unequivocally demonstrating an intrinsic anomalous Hall effect driven by Berry curvature" (abstract)

**Internal evidence.** The support is σ_xy independent of σ_xx. The σ_xx on the axis is the total film conductance. By the paper's own two-channel model (B-05), nearly all of its factor-of-30 variation is the thermally activated bulk channel added in parallel. Hall conductances of parallel channels add. So if a Hall-active channel with constant sheet σ_H sits beside a Hall-inactive bulk of conductance G_b(T), the film shows σ_xy = σ_H and ρ_xy ≈ σ_H/G_total², which is ρ_xy ∝ ρ_xx², whatever microscopic mechanism produces σ_H (derivation; assumes the bulk channel has negligible anomalous Hall response). The test of intrinsic against extrinsic needs the σ_xx of the Hall-active channel to vary. By the paper's model that channel changes only from about 8.6 to 5 mΩ·cm over 1.7–80 K, and above that it cannot be separated.

**Literature.** The σ_xx-independent regime in [9] is stated for single-channel moderately conducting metals (10⁴–10⁶ S/cm); bad metals below 10⁴ S/cm follow a steeper law [C-003]. The film's volume-averaged σ_xx is 10²–5×10³ S/cm, though the volume average is not the channel's value. [C-013] argues intrinsic surface AHE in FeSi crystals from a similar constancy, and [7] finds a surface ferromagnetic channel [C-001]: an intrinsic origin is plausible.

**Alternatives.** Intrinsic AHE of a ferromagnetic surface or interface state; side-jump (also independent of scattering rate); any mechanism in a channel whose own conductivity barely changes. None is separated by the data.

The authors could answer that films of different disorder (datasets 1 and 5–8, Fig. 3b) share one sheet Hall conductance. Their sheet resistances span only a factor of about six and the implied conductances scatter by a comparable factor, so this does not exclude a dependence on σ_xx.

**Standard practice.** Separation of channels (thickness series) and a variation of disorder in the Hall-active channel (P-20).

**Strongest reading.** The data are consistent with a scattering-independent, possibly intrinsic, anomalous Hall channel in parallel with the bulk.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–4, Fig. 3; C-003
- **Would settle it:** A thickness and disorder series giving σ_xy of the surface channel against that channel's σ_xx.
- **Summary:** Constant sheet σ_xy under a changing parallel bulk conductance does not identify the mechanism.

### D-04: "Universal" ρ_xy ∝ ρ_xx² scaling

**Claim (verbatim).** "we discover a universal scaling of ρxyAHE ~ ρxx2" (abstract)

**Internal evidence.** Read from Fig. 3b (about ±30% per axis), the implied sheet conductance ρ_xy/ρ_xx² of crystal dataset 2 is about 135 µS at (13 Ω/sq, 0.02 Ω/sq) and about 2 µS at (5600, 65): a spread of a factor of about 60 within one dataset, against 14 µS for the line. Some amorphous points (dataset 4) lie up to two decades above the line; the paper sets aside compositions with x ≥ 0.55 (p. 5), and the figure does not say which points those are. The eight-decade log axes hide this. The crystal data and this film have opposite AHE signs by the paper's own account (pp. 4–5), and magnitudes are plotted. The sheet conversion needs a thickness: ρ_xy,s/ρ_xx,s² = ρ_xy·d/ρ_xx², proportional to d, so the assumed 1 mm for [22] sets where its points fall, contrary to "not influencing on the overall scaling" (p. 20). Converting a 1 mm crystal to sheet units also presumes that all its conduction and Hall signal are at the surface.

**Literature.** MBE film values in [7] give thickness-independent sheet Hall conductance [C-001], which supports the film subset. [22], [23] could not be opened.

**Alternatives.** Apparent collapse from the range of the axes; a shared order of magnitude of surface Hall conductance in films without a common law.

**Standard practice.** Plot σ_xy against σ_xx with uncertainties, state exclusions, keep the sign (P-4, P-18).

**Strongest reading.** Not a universal law. This film and the MBE FeSi films (datasets 5–8, roughly 5–25 µS/sq as read from Fig. 3b) have anomalous sheet conductances within a factor of a few of each other.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, pp. 4–5 and 20
- **Would settle it:** Tabulated signed σ_xy, σ_xx and thickness for every dataset.
- **Summary:** The plotted literature data scatter by large factors about the line, and the signs differ.

### D-05: Scaling confirms surface-dominated transport

**Claim (verbatim).** "which confirms the existence of surface-dominated electron transport" (abstract)

**Internal evidence.** The low-temperature resistivity plateau four decades below the crystal (B-03) points to surface, interface or grain-boundary conduction. The scaling adds little: it holds equally up to 200 K, where by the paper's own analysis the bulk carries most of the current (pp. 3–4). What it can indicate is that the Hall signal comes from a channel of thickness-independent conductance.

The authors' best reply is that data spanning thicknesses of 10 nm to 1 mm merge in sheet units (Fig. 3b) and not in bulk units (Fig. 3a). The crystal points need assumed or 0.1 mm-scale thicknesses and scatter widely (D-04), and this film has one thickness, so it cannot itself locate the channel.

**Literature.** Surface conduction in FeSi films and crystals is established [C-001], [C-005].

**Alternatives.** Conduction at the FeSi/Si interface or along grain boundaries; leakage into the Si at high T.

**Standard practice.** A thickness series on this growth process (P-10).

**Strongest reading.** A non-bulk channel dominates conduction at low temperature and plausibly carries the AHE.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, pp. 3–4; C-001
- **Would settle it:** Sheet conductance and Hall conductance against film thickness.
- **Summary:** Low-temperature non-bulk conduction is shown; the scaling does not establish that it is at the surface.

### D-06: LHE and AHE have different origins

**Claim (verbatim).** "The different trends in σxyAHE(σxx) and σxyLHE(σxx) point definitely to different origins of AHE and LHE in ε-FeSi thin films" (p. 8)

**Internal evidence.** LHE is the in-plane-field signal, about 5–10% of the AHE, with a different temperature dependence and coercivity (Figs. 3d, S4b), measured in a different cryostat, and current dependent below 80 K.

**Literature.** None.

**Alternatives.** Out-of-plane field from a tilt: B_z = B sin β cos(φ − φ0) has exactly the cos φ form seen. The remanence and coercivity after a minor out-of-plane loop driven by B_z would not copy those of the saturated AHE, so a different temperature dependence does not exclude it. Self-heating (D-02). The paper estimates a 5° tilt and calls it too large, with no measurement of the alignment.

**Standard practice.** Measure the tilt, for example from the ordinary Hall signal at high temperature (P-24).

**Strongest reading.** The in-plane-field signal is not a fixed fraction of the out-of-plane AHE.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, S4b
- **Would settle it:** In-plane loops at several deliberately set tilt angles, at low current.
- **Summary:** Tilt and heating are not excluded.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
