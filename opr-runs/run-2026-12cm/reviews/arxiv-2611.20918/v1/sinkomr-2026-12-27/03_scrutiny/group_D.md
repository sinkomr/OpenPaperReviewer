# Group D: slip

### D-01: precise measurement of slip

**Claim (verbatim).** "our technique allows the precise measurement of slip during friction experiments." (Sec. I)

**Internal evidence.** ΔX0 (the fitted force origin) jumps with force drops (Fig. 4F) and in sliding rises at the cantilever speed, lagging by about 7 µm (Fig. 4E): gross slip is clearly tracked. But in SE stick phases, where forward slip cannot be negative, ΔX0 falls by 2-3 µm (e.g. 10.5 to 7.5 µm at x_tip 16-20), and it goes below zero near x_tip 10-11 µm. The shaded fit uncertainty (about ±1 µm) is smaller than these moves.

**Literature.** An annular slip region [C-003] and a shrinking contact area [C-004] are observed under shear before gross sliding. Either would be expected to move the traction centre (an inference; neither source measures it).

**Alternatives.** Contact shrinkage or trailing-edge peeling, finite strain near the contact, or fit covariance with drift (dx, dy) can move X0 without slip. The paper itself attributes stick-phase variations to contact patch changes (D-09).

**Standard practice.** No static or no-slip control, no comparison with near-field tracers or contact imaging, and no stated accuracy of X0 (P-7, P-26).

**Strongest reading.** Slip of several µm and larger is tracked; 'precise' is not established below about 3 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E,F
- **Would settle it:** A bonded (no-slip) contact loaded and unloaded, showing ΔX0 stays at zero within a stated tolerance.
- **Summary:** Gross slip is tracked; the estimator also moves by µm without slip.

### D-02: origin jumps at force drops

**Check.** Fig. 4B and 4F: the large jumps in ΔX0 coincide with force drops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B,F
- **Summary:** Visible in the figure.

### D-03: origin follows the probe in sliding

**Check.** Fig. 4E: ΔX0 rises with slope near 1 beyond x_tip ≈ 10 µm, parallel to the dashed line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4E
- **Summary:** Visible in the figure.

### D-04: soft contacts pre-slip

**Claim (verbatim).** "We find that soft contacts can ‘pre-slip’" (Abstract)

**Internal evidence.** In the AP inset ΔX0 rises from about 0.8 µm (x_tip 3) to 2.3 µm (x_tip 9), before the force maximum: about 1.5 µm. The SE inset shows no rise; it falls from about 1.5 to 0 µm (x_tip 5-10). So one of the two soft contacts shows the drift, of the same size as the backward moves of D-01.

**Literature.** Partial slip before macroscopic sliding is expected and observed for sphere or multi-contact interfaces [C-003], with contact area reduction [C-004]. That makes pre-slip plausible but does not measure it here.

**Alternatives.** A shift of the traction centroid as the contact changes shape; finite-strain error at 2a. Neither is excluded.

**Standard practice.** One loop per material is shown; no replicate or control (P-7, P-17).

**Strongest reading.** In the as-prepared S35:1 loop the fitted origin advances about 1.5-2 µm before the force maximum, which is compatible with partial slip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E insets
- **Would settle it:** Track the contact footprint (or tracers under the contact) and compare with ΔX0 over repeated loops on all samples.
- **Summary:** Shown as a small origin drift in one sample; not separated from other causes.

### D-05: no detectable signature in the force

**Claim (verbatim).** "with no detectable signature in the force signal" (Abstract)

**Internal evidence.** No discrete event is visible in the rising AP force. But the trace is strongly sublinear over the same window: the trace digitised from Fig. 4A has slopes of about 1.1 µN/µm (0-4 µm), 0.9 (4-5), 0.7 (5-7) and 0.3 (7-9). The softening sets in at about 4 µm, about where ΔX0 in the inset of Fig. 4E starts to rise. The paper does not analyse the force curve or set a detection threshold. Its contrast is with discrete events on stiffer contacts (Sec. II.C, "undetectable from the force trace alone"), and in that sense none is seen.

**Literature.** Partial slip gives a smooth, sublinear rise of shear force with displacement; [C-003] states this form for multi-contact interfaces (its Eq. 5), building on the Cattaneo-Mindlin model.

**Alternatives.** The softening may also come from finite strain or contact-area loss; the data do not separate these.

**Standard practice.** A linear-elastic no-slip prediction for the force trace would be needed to say the signal carries no sign (P-9).

**Strongest reading.** The force shows no abrupt drop or kink during initial loading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A,E
- **Would settle it:** Show dFlat/dx_tip against ΔX0 and compare with a no-slip reference.
- **Summary:** No discrete event, but the force curve does soften.

### D-06: unlike stiffer contacts

**Check.** No stiffer contact was measured. Cited PMMA work: precursors cause small shear-force drops in one study [C-010]; another detects them by contact-area imaging [C-009]; the third could not be read [C-011]. These are macroscopic rough or line contacts, a different regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C; C-009; C-010
- **Would settle it:** The same FF-TFM slip analysis on an MPa-range sample.
- **Summary:** Holds for particular macroscopic stiff contacts, not as a like-for-like contrast.

### D-07: slip makes the contact look softer

**Check.** Follows from kinematics: slip adds probe displacement at a given force, so a displacement-based stiffness would be low.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the definition of stiffness.

### D-08: oligomers promote pre-slip

**Check.** Hedged with 'presumably'; no measurement isolates oligomers, and SE and AP differ in modulus and adhesion too.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.C
- **Would settle it:** Slip against sol fraction at matched modulus.
- **Summary:** Speculation without a test.

### D-09: stick-phase variation from contact patch changes

**Check.** Hedged with 'likely'; contact size and shape were not measured during friction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.C
- **Would settle it:** Image the contact footprint synchronously.
- **Summary:** Not measured.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
