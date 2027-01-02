# Phase 3: group C

### C-01: intrinsic rather than light-induced

**Claim (verbatim).** "This confirms that the observed Ising AFM behavior at ν = −4/3 is repeatable and intrinsic to the doped moiré devices, rather than a transient light-induced effect." (p. 7)

**Internal evidence.** Switching fields are the same at delays from 3 ps to 1.2 ns (ED Fig. 6), and static reflectance without a pump shows the window (ED Fig. 7g-l). The static and transient switching fields read from ED Fig. 7 are similar but no numbers are given. The probe is present in every measurement, and its power dependence is not shown (P-10). The authors can point to ED Fig. 2g-l, where a sixfold change of pump fluence leaves critical fields similar; that varies the below-gap pump, not the probe, which was fixed at 22 µJ cm⁻².

**Literature.** Circularly polarized light near the AP resonance orients the valley polarization in tMoTe2 and changes the hysteresis loops at tens to hundreds of nW ([23], C-006; [27], C-007).

**Alternatives.** Probe-induced orientation or a probe-reduced coercive field: not excluded. Mirror-symmetric behaviour for the two probe helicities (Fig. 2) argues against orientation alone setting the sign.

**Standard practice.** Loops at two or more probe powers (P-10).

**Strongest reading.** The window is not a pump-induced transient. An influence of the probe light on switching fields is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 6, 7; Methods 7; C-006; C-007
- **Would settle it:** Hysteresis loops with the probe power varied over two decades down to a few nW.
- **Summary:** Pump-transient origin is excluded; probe-light influence is not.

### C-02: pulse-to-pulse reproducibility argument

**Check.** The signal is accumulated over many pulse pairs at 400 kHz, so it cannot show whether a domain pattern repeats from pulse to pulse. A better argument exists in the data: equal domains of both signs would give signal in both helicities, and none is seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Methods 4
- **Would settle it:** Spatial imaging of the valley polarization in the window.
- **Summary:** Averaged data cannot test pulse-to-pulse reproducibility.

### C-03: optical switching ruled out

**Claim (verbatim).** "…we also rule out optical switching of the Chern number by using the optical power four orders of magnitude below the switching threshold (Methods)." (p. 7)

**Internal evidence.** Methods 7 compares a 10 s threshold fluence of another experiment (10¹⁸ cm⁻²) with the fluence of one probe pulse here (10¹⁴ cm⁻²). Recomputed (P-10). The probe power is given inconsistently: 200 nW is stated, but the stated pulse energy (1.5×10⁻⁷ µJ at 400 kHz) is 60 nW, and 22 µJ cm⁻² on a 1 µm-diameter spot is about 70 nW. Either way the average power is 0.6-2× the 100 nW quoted for the switching experiment, not 10⁴ lower. The quoted threshold flux is about 100× too low: 100 nW on a 1 µm radius at 1.12 eV is about 2×10¹⁹ cm⁻² s⁻¹, not 10¹⁷, so 10 s is about 2×10²⁰ cm⁻², not 10¹⁸. Over 10 s the probe delivers 4×10⁶ × 10¹⁴ = 4×10²⁰ cm⁻², about twice the corrected threshold fluence (400× the fluence as the paper states it). The per-pulse comparison assumes each pump-probe pair re-initiates the magnetic state, but the measured loops are hysteretic, so the state keeps memory between pulses. The authors can reply that only part of the 50 nm-wide probe is resonant with the AP, which lowers the effective power; Methods 7 does not make or quantify this argument.

**Literature.** [27] (preprint, C-007) reports direct switching above about 600 nW on an about 2 µm spot; [23] (C-006) finds that loops are unaffected only at a few nW or less, with switching thresholds of a few tens of nW. Both concern ν = −1 and −2/3, with different light sources.

**Alternatives.** Not applicable.

**Standard practice.** A probe-power series (P-10).

**Strongest reading.** The probe power is within about an order of magnitude of, or above, reported switching thresholds; that the loops are nevertheless unaffected may be true but is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods 4, p. 14; Methods 7, p. 17; C-006; C-007
- **Would settle it:** A probe-power series of the loops.
- **Summary:** The paper's own numbers put its probe near the quoted threshold, not 10⁴ below.

### C-04: critical temperature of about 4 K

**Check.** Fig. 3b2 and ED Fig. 8 show at 4 K a zero window with hysteretic switching, noisier but wider than at 1.6 K; at 6 K (Fig. 3b3) only weak steps remain. The data put the disappearance between 4 and 6 K, above the stated value, and sample temperatures are said to exceed mount readings (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; ED Fig. 8
- **Would settle it:** Temperature points between 4 and 6 K.
- **Summary:** The window survives at 4 K; it is lost between 4 and 6 K.

### C-05: critical displacement field of order 0.1 V/nm

**Check.** ED Fig. 8a-h: the flat window of D = 0 is lost at −0.1 V/nm and strongly altered at +0.1 V/nm. "Of order" is supported; there are no intermediate values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The window is lost or altered at ±0.1 V/nm.

### C-06: absent for all other correlated states

**Claim (verbatim).** "This behavior is notably absent for all other correlated states in tMoTe2" (Abstract)

**Internal evidence.** Gate maps covering the correlated fillings at 0 and −6 mT (Fig. 1c-h; ED Fig. 3a-l, D1) show CD appearing at −6 mT only at ν = −4/3; D2 gate maps at −6 mT are in ED Fig. 3m-x. At ν = −2 a sweep to ±50 mT shows nothing (ED Fig. 10). Full field sweeps at other fractions are not shown (P-3); that is a further control, not a gap in the comparison made.

**Literature.** Not tested against the whole literature.

**Alternatives.** A state switching only above 6 mT, or only after another field history, would be missed by a two-field comparison.

**Standard practice.** Field sweeps at each correlated filling would strengthen the statement.

**Strongest reading.** At the field scale of this behaviour no other filling in D1 gains CD.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-h; ED Figs. 3, 10
- **Would settle it:** Field sweeps at ν = −4/5, −3/2, −5/3 and −2/3 in D1 and D2.
- **Summary:** Gate maps at 0 and −6 mT show the switching only at −4/3; few fillings are swept.

### C-07: disappearance at 4.0° and 3.3°

**Claim (verbatim).** "…and also disappears for ν = −4/3 at higher or lower twist angles (θ = 4.0o or 3.3o)." (Abstract)

**Internal evidence.** Fig. 3c: D3 shows a ferromagnetic loop and D4 a weak loop without a zero plateau. One device per angle; the title of ED Fig. 9 mentions field dependence but only gate maps are shown. ν in D3 and D4 is extrapolated (A-05). The devices also differ in dielectric thicknesses (P-3, P-8).

**Literature.** Not applicable.

**Alternatives.** Disorder, screening geometry, spot choice or filling error could remove the window independently of twist angle; ED Fig. 4 shows large spot-to-spot variation.

**Standard practice.** More than one device or several spots per angle.

**Strongest reading.** The window was not seen in the one 4.0° and one 3.3° device measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Methods 1, 3; ED Figs. 4, 9
- **Would settle it:** Gate-voltage and spot series on D3 and D4, and further devices at these angles.
- **Summary:** One device per angle; twist angle is not isolated.

### C-08: novelty of Ising AFM behaviour

**Check.** A statement about the whole literature; this review did not run a systematic search, and the term is used here in a momentum-space sense defined by the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8
- **Would settle it:** A systematic literature search.
- **Summary:** Priority was not searched.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07
- Registry changes made in this phase: none
