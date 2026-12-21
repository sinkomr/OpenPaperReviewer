# Group C: Field dependence at 10 K

### C-01: hysteretic switching and zero-field remanent emission

**Claim (verbatim).** "At 10 K, sweeping the magnetic field parallel to the easy plane yields hysteretic switching and zero-field remanent emission" (Abstract; Figs. 1c, 2a,c)

**Internal evidence.** Fig. 2c shows the field-odd peak amplitude against field from +7 to -7 T and back, with solid and open symbols for the two sweep directions: a clear hysteresis loop with two non-zero values at B = 0 of opposite sign, saturating at about +4.5 and -4.5 (a.u.). Fig. 1c shows the 0 T waveform separately as a raw trace (about 40% of the 7 T peak). The two figures agree. The data are single-film, a.u., without error bars or repeat scans (P-12, P-13), but the loop is large compared with any visible scatter.

**Literature.** Remanent Hall and Nernst signals of the Mn3X family are well established [9]; a zero-field THz signal in a single-layer film of this family would be new, which is why it is a headline.

**Alternatives.** A field-even crystal-locked contribution cannot make the loop, since the loop is built from the field-odd part. A net-moment origin of the loop is not excluded (D-05).

**Standard practice.** Raw and processed data are shown for the key traces (P-10); repeat scans and uncertainties are not.

**Strongest reading.** The claim as written: the field-odd THz emission from the film at 10 K with the field in the easy plane is hysteretic with non-zero remanence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: coercive field and remanence ratio

**Check.** Reading Fig. 2c: remanent value about 1.5 against about 4.5 at 7 T gives 1.5/4.5 = 33%, in agreement with "about 34%". The 0.4 T coercive field is consistent with the zero crossing of the loop, which cannot be read to better than about 0.1 T from the figure. The ratio is taken relative to the 7 T value, not a saturation value, since the signal still rises above 2 T (C-04). No uncertainty is given (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: 180 degree switching of the octupole by Zeeman coupling

**Claim (verbatim).** "Reversing the external field drives 180◦ switching of the magnetic octupole via Zeeman coupling to the weak net moment [9, 28]." (p. 3)

**Internal evidence.** The hysteresis loop of the emission (C-01) is the only evidence. There is no magnetization or Hall loop of the film to show that the loop in Fig. 2c tracks the octupole.

**Literature.** [9] (record only [C-017], abstract not retrieved) is the original anomalous Nernst study on Mn3Sn. [28] (abstract [C-006]) reports that the anomalous Hall conductivity of Mn2.4Ga "exhibits a sign reversal with the rotation of a small magnetic field" ascribed to field-controlled chirality, supporting the idea of field switching in this material at room temperature, at a different composition.

**Alternatives.** The loop tracks the net moment (or any hysteretic field-odd quantity). Because the weak moment and the octupole are locked in these materials, the loop cannot distinguish them.

**Standard practice.** An independent loop of Hall or magnetization on the same film at 10 K (P-26).

**Strongest reading.** The emission switches hysteretically with the field; the interpretation as 180 degree octupole reversal is the natural one given the cited work but is not independently shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-006
- **Would settle it:** a Hall or magnetization loop on this film at 10 K, compared with the loop of Fig. 2c.

### C-04: continued rise above 2 T

**Check.** Fig. 2c shows the field-odd amplitude rising from about 3.7 at 2 T to about 4.5 at 7 T (about 20%). The attribution to "residual pinned domains" and a "small field-linear background" is offered without a test; ordinary Nernst, canting-induced signal (as in C-05) and domains are all candidates, and the three are not separated. The slope above 2 T is positive (about +0.16 per T) whereas the hard-axis slope (Fig. 2d) is negative (about -0.35 per T), which could be due to a different tensor element.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a field-dependent magnetization of the film, or the ordinary-Nernst response of a nonmagnetic reference film of the same stack.

### C-05: hard-axis observation

**Check.** Fig. 2b shows the field-odd map with the main peak at 0.8 ps and a sign opposite to Fig. 2a; Fig. 2d shows the peak amplitude falling about linearly from about +2.4 at -7 T to about -2.4 at +7 T through the origin, with no visible hysteresis. This matches the text. The field-even component is flat at about 1.8, comparable to the field-odd peak at 7 T, so any plot of raw data in this geometry (Figs. 3, 4b) contains it. The time point used for the "peak amplitude" differs between the two geometries (t = 0 and 0.8 ps), which the text states in the Fig. 2 caption.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: hard-axis linear response from spin canting

**Claim (verbatim).** "whereas a field along the hard c axis produces a linear response via spin canting." (Abstract; p. 3 argument)

**Internal evidence.** The linear, non-hysteretic, field-odd response is shown (C-05). Its cause is inferred from a model: a hard-axis field cants the sublattice spins to give a scalar spin chirality and a Berry curvature proportional to the field [6, 40]. No measurement tests canting (no hard-axis magnetization or Hall data) and the delayed peak is described as "suggests slower transient dynamics", with no test.

**Literature.** [40] (abstract [C-012]) reports a field-linear anomalous Hall effect and Nernst signal in Mn3Sn, a different member of the family, attributed to canting-induced spin chirality. So the proposed mechanism has a precedent in dc transport in Mn3Sn. [32] (full text [C-003]) shows that the ordinary photo-Nernst effect in nonmagnetic metals emits THz in the same type of setup, odd and monotonic in field up to 7 T at 10 K ("sublinear deviation" at high field in Pt). A response that is linear through the origin with no remanence is also what an ordinary Nernst term gives.

**Alternatives.** (1) Ordinary (Lorentz) photo-Nernst emission of the metallic film (and its W cap) at 7 T; the paper rules out this only for the zero-field signal (B-06). (2) Anomalous Nernst emission from a field-induced net moment along the field (ferromagnetic-like, ANE ∝ ∇T x M), which would also be linear in B. (3) Dipole emission from demagnetization of the induced moment. The opposite sign and different waveform in the two geometries and a negative slope against a positive slope suggest anisotropy, which argues against a simple isotropic ordinary Nernst term, but does not identify canting-induced Berry curvature.

**Standard practice.** A nonmagnetic reference of the same stack, or a Hall/Nernst dc measurement of the same film, would separate these (P-7, P-26).

**Strongest reading.** A field-odd, linear, non-hysteretic, delayed response exists for the field along c. A canting-induced anomalous Nernst origin is plausible and has a precedent in Mn3Sn, but is one of several consistent options.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d, p. 3; C-003; C-012
- **Would settle it:** a dc anomalous Nernst or Hall measurement of the same film with the field along c, and a nonmagnetic reference film of the same stack in the THz setup.

### C-07: field-even component

**Check.** Fig. 2c,d: grey Eeven is flat against field at about 0 (easy plane, window background level) and about 1.8 (hard axis). The statement is as shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: origin of the crystal-locked signal

**Claim (verbatim).** "The crystal-locked signal likely arises from an off-diagonal Seebeck current [41] enabled by minority tilted grains, as indicated by the weak (022̄3) peak in Fig. 1b, or by low-temperature magnetoelastic distortion [42, 43]." (p. 3)

**Check.** The sentence offers two origins and tests neither. [41] (abstract [C-013]) is about layered conducting oxides grown on off-cut substrates, where the electronic anisotropy gives an in-plane current from an out-of-plane gradient; the mechanism is cited correctly in kind but the film here is a different material and the tilted-grain population is not quantified. [42] and [43] concern distortion in other compositions. The field-even signal is not needed for the main results in the easy-plane geometry but matters in the hard-axis geometry and in Figs. 3a and 4b (D-01, E-02).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** temperature dependence of Eeven alongside XRD of tilted-grain fraction.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01), C-07 (D-04)
- Registry changes made in this phase: none
