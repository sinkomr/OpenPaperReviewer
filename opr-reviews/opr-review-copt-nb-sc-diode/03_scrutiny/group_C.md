# Group C: Field-free SDE and its angular dependence

Re-read: pp. 5–8, Fig. 1g, Fig. 2a–j (rendered at 110 dpi), Conclusions, Methods.

### C-01: Ic asymmetry at θ = 0°

**Check.** Fig. 1g shows Ic+ ≈ 11 mA and |Ic−| ≈ 10 mA at 5.4 K with no applied field, a difference of ~1 mA (≈ 5%), in line with the ΔIc(0) ≈ +1.2 mA of Fig. 2i. One I–V pair is shown; the Ic criterion and number of repeats are not stated (P-27). The M-dependence of the sign (F-02) shows the asymmetry is not merely an offset of the magnet field. "Pronounced" is a description of a ~5% effect.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Retrapping currents equal

**Check.** In Fig. 1g both branches return to zero voltage at Ir ≈ 1 mA, indistinguishable at the plot scale, while switching currents differ by ~1 mA. The inference that the asymmetry is in the switching, not the retrapping, follows. The large hysteresis (Ic/Ir ≈ 10) indicates strong self-heating in the resistive state, which does not affect this point.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: "Precise control" of the field-free SDE

**Claim (verbatim).** "Here, we demonstrate precise control of the field-free superconducting diode effect in epitaxial [111]-oriented A1-CoPt/Nb heterostructures." (Abstract)

**Internal evidence.** A zero-applied-field diode is shown (C-01, Fig. 2i), its sign is set by device orientation (C-06) and by magnetization (F-02, Fig. 5c,e). "Control" in the sense of selecting sign and presence is shown. "Precise" is not defined or quantified: ΔIc(θ) and η(θ) carry no uncertainties (P-18, P-21), each angle appears to be one device (P-17), the residual at θ = 90° is ≈ −0.3 mA (≈ 25% of the amplitude) where the selection rule predicts zero, and the 0° and 180° magnitudes differ (+1.2 vs −1.5 mA) where symmetry predicts equal magnitudes. The field at the sample is not calibrated against magnet remanence (P-34); Sawicki et al. show that the trapped field of a superconducting magnet is largest near zero nominal field and opposite to the last large field [C-006], relevant here because each run begins with ±1 T. The sign reversal with M argues that the zero-field ΔIc is intrinsic, so remanence does not undo the field-free claim, but it limits any "precise" value of ΔIc(0).

**Literature.** Field-free diodes in F/S systems are established [C-004, C-005]; the novelty is the orientation selection.

**Alternatives.** Remanent magnet field (partly excluded by M reversal); device-to-device variation (see C-08).

**Standard practice.** Uncertainty on ΔIc and η from repeated I–V sweeps and from several devices per orientation.

**Strongest reading.** A field-free SDE of ≈ 5–7% efficiency is demonstrated whose sign is selected by crystal orientation and CoPt magnetization; its precision is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Fig. 2i–j, Fig. 5c,e; C-006
- **Would settle it:** ΔIc(0) with statistical uncertainty from repeated sweeps on several devices per orientation, with the remanent field nulled.

### C-04: Separated vs coincident branches

**Check.** Fig. 2a–g: at 0°, 60°, 120°, 180° the black (Ic+) and red (|Ic−|) curves are visibly offset in field around their peaks (by roughly 5–10 Oe); at 30°, 90°, 150° they overlap within the point scatter. The seven panels show different data (different peak Ic, ≈ 10–13 mA, and different shapes), so P-6 complies. Only one sweep direction (+40 → −40 Oe) is shown (P-36); a sweep-direction artefact would be common to all devices and cannot produce the orientation pattern.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: ΔIc approximately antisymmetric in H

**Claim (verbatim).** "For θ = 0°, 60°, 120° and 180°, ∆IC is approximately antisymmetric with respect to the applied magnetic field, which is a characteristic signature of SDE" (p. 6)

**Internal evidence.** In Fig. 2h the ΔIc(H) traces have one sign on the negative-field side and the other on the positive side, crossing near −3 to +3 Oe, and tend to zero by ±40 Oe. They are not antisymmetric about H = 0 (a field-odd function would vanish at H = 0, and the paper's point is that ΔIc(0) ≠ 0); they are roughly antisymmetric about a small offset field, with unequal lobe amplitudes (e.g. 60°: ≈ +1.5 and −1 mA lobes, read from the plot).

**Literature.** A field-odd ΔIc is the standard signature for an applied-field diode (Hou et al. derive ΔIc ∝ Bz at small fields) [C-003].

**Alternatives.** None needed; this is a descriptive claim.

**Standard practice.** Both sweep directions would show whether the offset is hysteretic (P-36).

**Strongest reading.** ΔIc changes sign with field near zero, approximately antisymmetric about a small offset field.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; C-003
- **Would settle it:** ΔIc(H) for both sweep directions with the symmetry centre stated.

### C-06: Polarity at 0°/120° opposite to 60°/180°

**Claim (verbatim).** "Importantly, the polarity of the diode response for θ = 0° and 120° devices is opposite to that observed at θ = 60° and 180°." (p. 6)

**Internal evidence.** Fig. 2i: ΔIc(0) ≈ +1.2 (0°), −0.9 (60°), +0.85 (120°), −1.5 mA (180°); Fig. 2j: η ≈ +5.8, −4, +4.5, −7 %. Fig. 2h shows the same alternation over the field range. The observation is clear at the plotted scale. Note (Q-2): for one crystal axis, reversing the defined current direction makes ΔIc(θ + 180°) = −ΔIc(θ) automatically, so the 0°/180° pair is a consistency check on device reproducibility, not an independent symmetry test; the informative contrasts are 0° vs 60° (opposite) and 0° vs 120° (same).

**Literature.** n/a (observation).

**Alternatives.** See C-08 for interpretation.

**Standard practice.** Error bars and more than one device per angle (P-17, P-18) would quantify how far the sign pattern exceeds device-to-device scatter.

**Strongest reading.** As written, for this set of devices.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h–j

### C-07: Threefold dependence of ΔIc and η matching SOT

**Claim (verbatim).** "As summarized in Figure 2i, j, both quantities display a pronounced threefold angular dependence, which closely matches that of the field-free SOT switching shown in Figure 1e" (p. 6)

**Internal evidence.** Normalizing Fig. 2i by its 0° value gives 1, 0, −0.75, −0.25, 0.7, 0.13, −1.25; Fig. 1e normalized gives 1, −0.14, −1, 0.07, 1, −0.07, −1. Signs agree at all four low-symmetry angles and both curves are small at the mirror angles, so the patterns match qualitatively. The η values recompute from the ΔIc values: at 0°, 1.2 / (2 × ≈11.2) ≈ 5.4%, plotted ≈ 5.8%, consistent. The SDE data are noisier than the SOT data (90° residual ≈ 25% of amplitude). No error bars or fit statistics are given (P-41, P-42); the cos 3θ curve has one free amplitude, and seven points over 180° (1.5 periods) is a thin but adequate test of a 120° period.

**Literature.** The SOT pattern reproduces [C-001].

**Alternatives.** A single-harmonic process asymmetry (e.g. ion-milling direction) varies as cos(θ − φ0) and would give the same sign at 60° and 0° within ±90° of φ0, and nonzero values at two of the three mirror angles; the data (opposite signs at 0° and 60°, same at 0° and 120°, near-zero at all three mirror angles) fit cos 3θ better.

**Standard practice.** P-40–P-42: state the fit function, amplitude uncertainty and residuals.

**Strongest reading.** As written, qualitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 2i, 2j; C-001

### C-08: Selection rule governed by C3v of CoPt, not device geometry

**Claim (verbatim).** "Such a crystallographic selection rule cannot be accounted for by the device geometry, which is nominally identical for all measured devices. Instead, it demonstrates that the emergence and polarity of the SDE are governed by the intrinsic C3v symmetry of CoPt." (p. 8)

**Internal evidence.** The main-text evidence is one set of seven devices (C-06, C-07); the number of devices per orientation, chips and growth runs is not stated (P-17, P-37, P-38). Replication in an 8 nm sample (C-09) and the Nb/Si control (C-10) are in the missing SI. Device-to-device variation is visible: zero-field Ic ranges ≈ 10–13 mA between devices (Fig. 2a–g), and ΔIc deviates from the selection rule at 90° and in the 0°/180° magnitudes. No uncertainties are given.

**Literature.** Hou et al. show that the two edges of a superconducting strip "could never be identical", and that this fabrication edge asymmetry plus a time-reversal-breaking field gives a diode effect in ordinary films [C-003]; in F/S strips, the stray field of the magnet provides that field [C-004, C-005]. Each CoPt/Nb Hall bar therefore carries a device-specific diode contribution unrelated to crystal axes, whose sign is random from device to device. With one device per orientation, the observed pattern (four alternating signs at the low-symmetry angles and three small values) is unlikely by chance for random device signs (relative to the 0° sign, 1 in 8 for the 60°, 120° and 180° signs if the 180° bar is a separate strip, 1 in 4 if it is the 0° bar measured with reversed current; smaller once the three near-zero mirror values are included) but not excluded at a level a careful paper would accept. A crystal-related but non-interfacial route also fits the symmetry: anisotropic sidewall facets or roughness produced by milling an epitaxial film would inherit C3v and act through edge geometry.

**Alternatives.** (1) Random fabrication edge asymmetry: not excluded by the Nb/Si control, which lacks CoPt edges and stray fields (C-11), nor by repeats in the main text. (2) Crystal-orientation-dependent edge morphology: not distinguished from the interfacial mechanism. (3) Twin variants reducing the effect: not addressed (A-02).

**Standard practice.** P-43: several devices per orientation, or a CoPt/Nb control without in-plane C3v symmetry patterned at the same angles.

**Strongest reading.** In one set of devices, the zero-field ΔIc follows the cos 3θ pattern expected from the C3v magnetic point group and the SOT anisotropy; this makes a crystal-symmetry origin the most plausible reading, but the main text does not show it to be reproducible across devices or exclude fabrication edge asymmetry quantitatively.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–j, p. 8; C-003; C-004
- **Would settle it:** three or more devices per orientation (on more than one growth run) with ΔIc(0) uncertainties, plus a CoPt/Nb control lacking in-plane threefold symmetry.

### C-09: Reproduction in 8 nm CoPt

**Claim (verbatim).** See registry; evidence in Fig. S8, S9.

**Internal evidence.** Not supplied. Whether S8/S9 come from an independent growth run, and how many devices, cannot be checked.

**Literature.** n/a. **Alternatives.** n/a. **Standard practice.** P-38.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. S8–S9 not supplied
- **Would settle it:** the SI figures with device counts.

### C-10: Nb/Si control shows ΔIc ≈ 0

**Check.** The data are only in Fig. S12, not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. S12 not supplied
- **Would settle it:** Fig. S12.

### C-11: Nb control excludes geometry and random fabrication asymmetry

**Claim (verbatim).** "The absence of comparable nonreciprocity in Nb control devices excludes a dominant contribution from device geometry or random fabrication asymmetry." (Conclusions, p. 18)

**Internal evidence.** Rests on C-10 (not available). Even taken at face value, the control is Nb on Si without CoPt: it has no ferromagnet stray field or CoPt edges, a different substrate and a possibly different Nb microstructure. It tests whether Nb strips alone show a diode at ±40 Oe, not whether CoPt/Nb strips have random edge asymmetries. In the paper's own model (Fig. 4, E-04) the diode needs both an edge asymmetry and a time-reversal-breaking field; the Nb/Si control supplies the field only as the applied ±40 Oe, and Hou et al. observed edge-asymmetry diodes in niobium and vanadium films in applied fields as small as 1 Oe [C-003], so an absent effect in S12 would be informative about Nb edges, which makes the control worth having; it still does not reach CoPt-specific edge effects.

**Alternatives.** Random CoPt/Nb edge asymmetry; anisotropic milling of epitaxial CoPt.

**Standard practice.** P-7, P-43.

**Strongest reading.** If S12 shows ΔIc ≈ 0, Nb alone does not produce the effect; random fabrication asymmetry in CoPt/Nb devices is made less likely by the angular pattern (C-07) but not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-10
- **Basis:** paper: Conclusions p. 18; p. 8; C-003
- **Would settle it:** CoPt/Nb devices without in-plane C3v symmetry (polycrystalline CoPt or a (001) film) at the same angles.

### C-12: Common crystallographic origin of SDE and SOT anisotropy

**Claim (verbatim).** "The same threefold symmetry dependence is observed in field-free current-induced magnetization switching in A1-CoPt films, indicating a common crystallographic origin for the superconducting and normal-state transport responses." (Abstract)

**Internal evidence.** Both responses follow cos 3θ with matching signs (C-07). Any time-reversal-odd, current-odd response allowed by the magnetic point group 3m′ must take this form (E-02), so a shared angular pattern indicates a shared symmetry source (the CoPt lattice), which is what "common crystallographic origin" says. It does not show a common microscopic mechanism; the paper does not claim one.

**Literature.** The SOT anisotropy is attributed to interfacial low symmetry in CoPt [C-001, C-002].

**Alternatives.** Coincidence of patterns from unrelated sources (see C-08) applies equally.

**Standard practice.** Independent lines of evidence (P-11) are present: SOT and SDE on different measurements.

**Strongest reading.** As written, read as "common symmetry source".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 2i, 2j; C-001

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-08 (G-01)
- Registry changes made in this phase: none
