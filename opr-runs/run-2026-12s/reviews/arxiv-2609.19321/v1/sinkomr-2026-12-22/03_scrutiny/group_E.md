# Phase 3: Group E, Microwave response and kinetic inductance

### E-01: Kinetic inductance value

**Claim (verbatim).** "we extract the sheet kinetic inductance of the CVD 1L-NbSe2 to be 0.71 nH/□" (p. 13)

**Internal evidence.** Fig. 4d-f shows one resonator at 4.118 GHz. The extraction needs the all-Al reference frequency, resonator length, impedance and the number of squares of NbSe2; none is printed, and no uncertainty is given. The paper says it compares with an all-Al resonator but shows no spectrum of it. Order-of-magnitude check on the transport device (another sample): Rs = 150 Ω / (0.65 to 1.6 squares) = 94 to 230 Ω, and Mattis-Bardeen L = hbar Rs/(pi Delta) with Delta = 1.76 kB x 1 K gives 1.38 pH/Ω, so 0.13-0.32 nH/sq.

**Literature.** Ref. 34 gives the model and reports 1.2 nH/sq for hBN-encapsulated exfoliated monolayer [C-005]; the Mattis-Bardeen relation is standard [C-009].

**Alternatives.** Contact or stray inductance, an uncertain number of squares in the flake geometry (Fig. 4b), and MoS2/graphene parallel paths.

**Standard practice.** Quote inputs, control-resonator frequency and uncertainty, and ideally vary length (P-17, P-18).

**Strongest reading.** The termination lowers the resonator frequency and the film has a substantial kinetic inductance; the value 0.71 cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13 and Fig. 4; C-005; C-009
- **Would settle it:** Reference-resonator frequency, geometry and squares, and Rs and Tc of the same film.
- **Summary:** Inputs for 0.71 nH/sq are not given, so it cannot be reproduced.

### E-02: Lower bound for isolated NbSe2

**Claim (verbatim).** "this value likely represents the lower bound for the kinetic inductance of CVD-grown 1L-NbSe2 in isolation due to the presence of the graphene layer" (p. 13)

**Internal evidence.** Asserted with 'likely'. No NbSe2 resonator without graphene is measured.

**Literature.** Ref. 34 finds 1.2 nH/sq without graphene, on a different material source [C-005].

**Alternatives.** If graphene or transfer changes disorder or doping of NbSe2, the isolated value could be lower or higher.

**Standard practice.** Compare with and without graphene (P-5).

**Strongest reading.** A parallel proximitized layer would lower total inductance, so a lower bound is plausible but untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-005
- **Would settle it:** Resonators from the same growth with hBN and graphene covers.
- **Summary:** Plausible parallel-inductance argument with no control.

### E-03: Resonance and internal Q

**Check.** Fig. 4d-f shows data and circle fit; linewidth and depth are consistent with Qi near 3e4. The single-photon value rests on Supplementary Fig. 10, not available, and is not part of this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f
- **Summary:** The plotted fit supports fr and Qi at -110 dBm.

### E-04: Kerr nonlinearity

**Claim (verbatim).** "observe a resonant frequency shift of 400 kHz, which can be attributed to the Kerr non-linearity of the film" (p. 13)

**Internal evidence.** Fig. 4h shows a shift of about -385 kHz by -61 dBm, smooth and monotonic. No power sweep of the Al control is shown here.

**Literature.** Ref. 34 reports no power dependence up to -60 dBm for its Al-only resonator and a Kerr-type shift with NbSe2 [C-005].

**Alternatives.** Heating or quasiparticle generation at high drive; contacts.

**Standard practice.** Show the control resonator sweep from this chip (P-4).

**Strongest reading.** A power-dependent downshift that is most plausibly from the film's nonlinear inductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, h; C-005
- **Summary:** Attribution is worded cautiously and matches the authors' cited control.

### E-05: Definition of the frequency shift

**Claim (verbatim).** "The resonant frequency shift, defined as Δfr = fr (Pin = -130 dBm) - fr (P), plotted as a function of the applied microwave power. The observed downward shift" (Fig. 4h caption)

**Internal evidence.** With the printed definition fr(-130 dBm) - fr(P), a downward shift gives positive values; Fig. 4h plots negative values.

**Literature.** Not needed.

**Alternatives.** Sign convention reversed in the caption.

**Standard practice.** Consistent definition (P-10, P-11).

**Strongest reading.** The frequency falls with power; the definition should read fr(P) - fr(-130 dBm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4h and caption
- **Would settle it:** Swap the two terms in the definition.
- **Summary:** The sign of the definition contradicts the plot.

### E-06: Suitable for high-inductance circuits

**Claim (verbatim).** "making this material suitable for quantum circuits requiring circuit elements with high kinetic inductance" (Abstract)

**Internal evidence.** The NbSe2-terminated resonator works with Qi 2e4-3e4 and a sheet kinetic inductance that is large on either estimate in E-01.

**Literature.** NbSe2 thin films show large kinetic inductance [C-005].

**Alternatives.** Loss from contacts or residues may limit particular uses.

**Standard practice.** A nonlinearity and loss budget for a target circuit (P-7).

**Strongest reading.** Its kinetic inductance is high compared with Al, making it a candidate for such elements.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-005
- **Summary:** High kinetic inductance with a working resonator supports candidacy.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
