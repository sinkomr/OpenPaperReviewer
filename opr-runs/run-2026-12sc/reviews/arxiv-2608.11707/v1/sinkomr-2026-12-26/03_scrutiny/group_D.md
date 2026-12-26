# Phase 3: Group D, Bilayer transport and recovery

### D-01: Bilayer Tc0 values

**Check.** Fig. 4b gives the three Tc0 values and onsets near 87 K. S3 has a kink marked 73.5 K, a two-step transition the text does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4a, 4b
- **Summary:** The values match the marks in Fig. 4b.

### D-02: Circuit reaches zero resistance

**Check.** Fig. 4b shows both traces reaching about 1e-5 of the 280 K value (62.3 K and 18.7 K). This is a statement about the circuit; what it implies for the top layer is D-03 and D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** The V3 circuit does reach the noise floor for S3 and S4.

### D-03: Recovery (abstract)

**Claim (verbatim).** "superconductivity is re-established in transport measurements when the insulating (Cu,C)-1234 layer is coupled to superconducting YBCO" (Abstract)

**Internal evidence.** The evidence is zero resistance of the V3 circuit for S3 and S4. V3- is on bare YBCO and V3+ on the top layer above YBCO. See B-02: below the YBCO transition the YBCO carries the current and fixes the potential under V3+, so the circuit reads zero even if the 18 nm layer stays insulating. Fig. 3a shows the bilayer read from the top behaving as YBCO. The S3 zero (62.3 K) lies below the 78 K of the YBCO arm in Fig. 3d, but an overlayer in parallel cannot make a superconducting path resistive: the difference points to the YBCO in this path differing from that arm, not to the top layer superconducting.

**Literature.** Cuprate proximity effects have been reported with other geometries [C-010]; that does not show one here.

**Alternatives.** (a) YBCO short, not excluded. (b) The top layer on YBCO is not the same material state as the 18 nm film on LAO (different substrate surface), so it could be superconducting by itself; not excluded.

**Standard practice.** A test needs a supercurrent that must pass through the top layer, or a probe local to it (tunnelling, diamagnetic response), and a non-superconducting control overlayer (P-7, P-16).

**Strongest reading.** The bilayer circuit superconducts; nothing shown locates superconductivity in the (Cu,C)-1234.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3a, 4c
- **Would settle it:** A control bilayer with an insulating overlayer, and a measurement that senses only the top layer.
- **Summary:** A zero reading is expected from the YBCO underlayer alone, whatever the top layer does.

### D-04: Recovery by proximity

**Claim (verbatim).** "the superconductivity in (Cu,C)-1234 totally recovered because of the induction of proximity effect between (Cu,C)-1234 and YBCO." (Sec. 4, p. 12)

**Internal evidence.** S3 resembles S1 and S2 in Fig. 4a: all three are linear YBCO-like normal states with onsets near 87 K. Resemblance is what a YBCO-dominated reading gives for any top layer.

**Literature.** The cited proximity studies are on other geometries or systems.

**Alternatives.** YBCO shunting; growth of a superconducting top layer on YBCO unlike on LAO; neither excluded. A proximity length estimate is not given: 18 nm along the a axis of the top layer is many in-plane coherence lengths, a recollected scale not verified here.

**Standard practice.** No probe of the top layer's order (P-9).

**Strongest reading.** None for the top layer.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 1e, 3a, 4
- **Would settle it:** Local or layer-resolved probe of superconductivity in the top film.
- **Summary:** Neither recovery in the top layer nor proximity as its cause is measured.

### D-05: Independent layers in S1 and S2

**Claim (verbatim).** "In this situation the two layers are largely independent and the curves turned out to be simply the superposition of YBCO and (Cu,C)-1234 layers." (Sec. 4, p. 12)

**Internal evidence.** S1 and S2 in Fig. 4a are linear metals; the isolated top films are flat at 90 to 200 Ω. No parallel or series combination is worked out.

**Literature.** No outside source.

**Alternatives.** The curves are what the YBCO gives by itself in this circuit.

**Standard practice.** A circuit model with both arms' measured R(T) (P-4).

**Strongest reading.** The bilayer curves resemble the YBCO arm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 3g, 4a
- **Would settle it:** A quantitative superposition model.
- **Summary:** No superposition is computed, and the curves look like YBCO alone.

### D-06: Suppression at 1.2 nm

**Claim (verbatim).** "As the (Cu,C)-1234 thickness is further reduced to approximately 1.2 nm, the recovered superconductivity is strongly suppressed." (Abstract)

**Internal evidence.** Fig. 4b: S4 reaches zero at 18.7 K against 62.3 K for S3, with a broad transition. Its resistance also rises on cooling from 280 to 87 K (Fig. 4a), unlike every other YBCO-containing curve. A 1.2 nm overlayer in this circuit cannot by itself turn a metallic 150 nm YBCO path insulating-like, so the S4 YBCO, or its contacts, appears to differ.

**Literature.** No outside source.

**Alternatives.** Damaged or oxygen-poor YBCO under S4; bad contact. Neither is excluded because S4's YBCO arm is not shown.

**Standard practice.** Show the matching YBCO arm and repeat the sample (P-7, P-12).

**Strongest reading.** The S4 circuit superconducts only below 18.7 K, with a different normal state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** S4 YBCO-arm R(T) and a repeat growth.
- **Summary:** S4's circuit has a much lower Tc0, but that cannot be assigned to recovered superconductivity in the 1.2 nm layer.

### D-07: Argument against simple injection

**Claim (verbatim).** "The non-monotonic minor change of Tc0 of S1-S3 supports that the recovery of superconductivity was not simply induced by injection of Cooper pairs in YBCO" (Sec. 4, p. 12)

**Internal evidence.** Tc0 values 67.5, 60.0, 62.3 K come from three growth runs; Fig. 3d shows one YBCO arm at 78 K.

**Literature.** No outside source.

**Alternatives.** Run-to-run YBCO quality gives such a non-monotonic sequence. The paper adds (p. 12) that injection would put Tc0 nearer 78 K and act more strongly in thinner films; both steps take each circuit's YBCO to match Fig. 3d, which is not shown.

**Standard practice.** Replicates and error bars (P-12).

**Strongest reading.** The three circuits have Tc0 between 60 and 68 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 4b
- **Would settle it:** Replicate bilayers with their YBCO arms.
- **Summary:** Scatter between one sample each, with unmeasured YBCO under each, cannot discriminate mechanisms.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
