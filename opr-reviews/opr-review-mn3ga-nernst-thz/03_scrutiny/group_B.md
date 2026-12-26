# Group B: Emission and mechanism

### B-01: THz emission from single-layer Mn3Ga films

**Claim (verbatim).** "Here, we demonstrate terahertz (THz) emission from single-layer epitaxial Mn3 Ga thin films with out-of-plane kagome planes." (Abstract)

**Internal evidence.** Fig. 1c shows a field-dependent THz transient from the film (peak about 4 a.u. at 7 T, 1.5 a.u. at 0 T) against a much weaker, differently shaped MgO-substrate trace; Fig. 1f shows it reverses with field. The film carries an MgO(2 nm)/W(1 nm) cap, so "single-layer" means a single magnetic layer; B-08 addresses the cap's role as a spin-to-charge converter. The orientation rests on A-02.

**Literature.** Not needed for the observation.

**Alternatives.** Emission from the substrate or windows: the MgO control (Fig. 1c) is weak and the film signal reverses with field. Emission from the cap: B-08 (ISHE) and C-05 (ordinary Nernst in the cap) discuss what is and is not excluded; the 0-T remanent signal cannot come from a nonmagnetic cap.

**Standard practice.** The bare-substrate control is the normal minimum; a cap-only control would be the complete one (P-28, P-45), optional for this claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,f

### B-02: Clear pulse at 7 T, finite signal at 0 T

**Check.** Fig. 1c shows both; the 0-T peak (about 1.5 a.u.) is about 38% of the 7-T peak, consistent with the remanence in Fig. 2c (C-01). The 0-T trace is a single raw waveform; the magnet's remanent field near zero is not stated (P-35), but a superconducting split coil's remanent field is far below the 0.4 T coercive field, so this does not affect the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Bare-MgO background is weak and field independent

**Claim (verbatim).** "Exciting a bare MgO substrate under identical conditions yields only a weak, field-independent background from the parasitic nonlinear response of the cryostat windows [32]." (p2L; Fig. 1c)

**Internal evidence.** Fig. 1c shows the MgO trace at 7 T only: small near t = 0 (about ±0.5 a.u.) with a larger echo near 3 ps. "Weak" is shown. "Field-independent" is not shown: no MgO trace at another field or at -7 T is given. The bare substrate also lacks the MgO/W cap of the real sample.

**Literature.** [32] (C-007) reports that, under identical conditions, the bare substrate emission is a negligible background from parasitic emission of the cryostat windows in the same apparatus, so the attribution to the windows is supported by the authors' related work; the field independence is not quantified there in a way that transfers to this sample.

**Alternatives.** A field-odd background from the windows would cancel in Eodd only if field independent; a field-dependent window or cap response would enter Eodd.

**Standard practice.** Showing the control at ±B (or its Eodd) is the direct way to establish field independence (P-6). This is a gap in the shown evidence for one word of the claim.

**Strongest reading.** The bare substrate gives a weak background at 7 T, attributed to the windows; its field independence is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-007
- **Would settle it:** Eodd of the bare substrate (ideally with the MgO/W cap) at ±7 T.

### B-04: Spectrum 0.1-2.5 THz

**Check.** Fig. 1d shows the 7-T spectrum peaking near 0.85 THz and falling to near zero by about 2.5 THz, consistent with the stated range for 2-mm ZnTe detection.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Insensitivity to pump polarization

**Check.** Fig. 1e: LP, LCP and RCP main pulses overlap within the line width up to about 2 ps; the inset shows the peak amplitude flat (about 4.5 to 4.3 a.u., a slight monotonic decrease) over LP angles 0-90°. The difference among traces after 2.5 ps is in the window echo region.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Polarization insensitivity rules out optical rectification, photogalvanic and helicity-dependent currents

**Claim (verbatim).** "This polarization insensitivity rules out optical rectification, the photogalvanic effect [33], and the helicity-dependent photon-drag currents reported in Mn3 Sn [24]." (p2L)

**Internal evidence.** Rests on B-05. Optical rectification and the linear photogalvanic effect depend on the linear-polarization angle (typically as 2θ), so a 0-90° scan covers a full half-period; circular-polarization-dependent currents would differ between LCP and RCP. Both are absent within the plotted precision.

**Literature.** Hamara et al. [C-009] report helicity-dependent photocurrents in an 80-nm Mn3Sn film at room temperature; the absence of LCP/RCP differences here excludes a comparable contribution at 10 K, 7 T. Pettine et al. [33] was not opened.

**Alternatives.** Polarization-independent optical currents (for example a polarization-independent photon-drag term) are not excluded by this test, but these would not reverse with magnetic field, and the field-odd analysis (B-07, C-01) removes them.

**Standard practice.** Polarization and helicity scans are the standard exclusion; done here.

**Strongest reading.** As written, for the field-odd emission.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-009

### B-07: Field reversal inverts the waveform

**Check.** Fig. 1f shows ±7-T waveforms that are mirror images for both pump directions; Fig. 2a shows the whole Eodd waveform changing sign. Magnetic origin of the field-odd part is established.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Polarity preserved on flipping excludes cap ISHE

**Claim (verbatim).** "switching the pump between the film side and the substrate side at a fixed field preserves its polarity. This invariance excludes interfacial spin-to-charge conversion from the capping layer" (p2R; Fig. 1f)

**Internal evidence.** Fig. 1f: at +7 T the main peak is negative-then-positive in both the substrate-side (earlier, at about -2.9 ps) and film-side traces; polarity is preserved. Amplitudes are similar (about 5.3 and 4.9 a.u. peak). The test is shown at ±7 T, apparently in the easy-plane configuration; it is not shown for the hard-axis configuration or at 0 T.

**Literature.** Feng et al. [C-001] confirm that inverse-spin-Hall (and AHE-type interface) emission reverses on sample flipping, so a preserved polarity excludes a dominant ISHE contribution from the cap.

**Alternatives.** None for the exclusion stated.

**Standard practice.** Sample flipping is the standard test for interfacial spin-to-charge conversion (P-28); done.

**Strongest reading.** In the configuration tested, a dominant cap ISHE contribution is excluded.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-001

### B-09: Bulk temperature gradient fixed by pump direction

**Claim (verbatim).** "laser absorption produces a bulk longitudinal temperature gradient ∂z T (t) ẑ fixed by the pump propagation direction regardless of sample orientation [35]." (p2R)

**Internal evidence.** The argument is that 30 nm exceeds the penetration depth (A-04). No thermal model, thickness series or pump-direction reversal is shown. The flip result in Fig. 1f is consistent with this regime but, as below, also with other mechanisms.

**Literature.** The cited Feng et al. [C-001] treat the gradient as a competition between a "bulk" part along the pump direction and an "interface" part pointing away from the substrate, with a critical thickness set by the penetration depth and thermal properties. For Fe (penetration depth about 17 nm at 800 nm) they find the interface regime below about 20 nm and the bulk regime above about 40 nm. Mn3Ga at 30 nm, with a penetration depth of about 22 nm for Mn3Sn [C-002], lies at about 1.4 penetration depths, inside the range where for Fe the two contributions compete. The cited source therefore does not by itself place a 30-nm Mn3Ga film in the bulk regime; that would need Mn3Ga's own optical and thermal parameters.

**Alternatives.** An interface-dominated or mixed gradient would make the ANE polarity invert, or partly cancel, on flipping; the observed preserved polarity then points either to the bulk regime or to a non-ANE mechanism that keeps polarity on flipping (ultrafast-demagnetization dipole radiation, B-11).

**Standard practice.** The benchmark for establishing the regime is reversing the pump direction at fixed sample orientation, or a thickness series, as in [C-001] (P-43, P-44). Neither is reported.

**Strongest reading.** The bulk-gradient regime is plausible for 30 nm but is assumed, not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p2R, Fig. 1f; C-001; C-002
- **Would settle it:** THz emission with the pump direction reversed at fixed sample orientation (bidirectional pump), or a thickness series through the penetration depth.

### B-10: Zero-field emission excludes ordinary Nernst

**Check.** A Lorentz-force (ordinary) Nernst current vanishes at B = 0; the zero-field, branch-dependent signal (Figs. 1c, 2c) therefore cannot come from it. The exclusion is limited to the zero-field signal, as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-11: Demagnetization-driven dipole radiation is negligible

**Claim (verbatim).** "because the nearly compensated 120◦ spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p2R)

**Internal evidence.** No magnetization of this film is reported (no M-H loop, no value), and no estimate compares the expected dipole radiation with the observed amplitude, which is in arbitrary units with no reference emitter. The paper's own symmetry tests do not separate the two: dipole radiation from demagnetization reverses with field, is polarization independent, keeps its polarity on sample flipping, and has the same z × M geometry as Eq. (1) when M is locked to the octupole.

**Literature.** Feng et al. [C-001] state that demagnetization-induced emission keeps its sign on flipping and that flipping alone "is insufficient to distinguish" ANE emission from it. The magnitude of the net moment is composition and form dependent: Song et al. [C-006] report 0.002-0.05 µB per formula unit in Mn2.4Ga crystals; Raju et al. [C-005] report up to about 0.042 µB/Mn in ab-axis Mn3Ga films, "several times larger" than bulk; and Song et al. [C-008], cited by this paper, find that in Mn-rich bulk Mn3-xGa (the film here has x = 0.14) the antiferromagnetic configuration below a temperature Td is suppressed, "resulting in ferromagnetic-like behavior". The cited [27] and [28] concern other compositions or bulk samples. [38] and [39] were not opened.

**Alternatives.** Ultrafast demagnetization of a weak moment locked to the octupole would reproduce the field-reversal, flip, polarization, hysteresis and azimuthal behaviour; only its size distinguishes it. A moment enhanced in the film, or a ferromagnetic-like low-T state, would make it larger.

**Standard practice.** Bounding the demagnetization contribution normally needs the film's magnetization (P-47, P-41) and either a pump-direction reversal (P-43) or a quantitative comparison with a reference emitter.

**Strongest reading.** Demagnetization radiation is plausibly smaller than in ferromagnets because the net moment of Mn3X is small, but its share of the signal in this film is not determined.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p2R, no magnetometry; C-001; C-005; C-008
- **Would settle it:** Bidirectional-pump measurement at fixed sample orientation, together with M(H) and M(T) of the same film.

### B-12: Symmetries identify a bulk anomalous Nernst current

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract)

**Internal evidence.** The three symmetries are shown (Fig. 1e,f) and establish: the emission is optical-polarization independent (B-06), field-odd and tied to magnetic order with zero-field remanence (B-07, B-10, C-01), and not dominated by cap ISHE (B-08). They do not establish the remaining step: the specific mechanism. Two steps on which the identification rests are not shown: the bulk-gradient regime (B-09) and the exclusion of demagnetization radiation (B-11).

**Literature.** The cited methodological source [C-001] shows that sample flipping cannot separate bulk-gradient ANE emission from demagnetization emission (both keep polarity) and introduces pump-direction reversal for that purpose. Large ANE from the octupole in Mn3Sn is well established [C-003], so ANE emission is a natural candidate.

**Alternatives.** (i) Ultrafast-demagnetization dipole radiation of the weak moment: same symmetries; not excluded by a measurement. (ii) Interface-gradient ANE: would flip polarity on sample flipping; disfavoured by Fig. 1f if dominant. (iii) Cap ISHE: excluded (B-08). (iv) Optical rectification, photogalvanic, helicity-dependent currents: excluded (B-06). (v) Ordinary Nernst: excluded at zero field (B-10), not at 7 T.

**Standard practice.** The benchmark for identifying ANE emission in a single magnetic film is the four-configuration (pump direction × sample side) test or a thickness series [C-001] (P-43, P-44), and a second independent line such as a comparison with the dc ANE of the same film (P-13). None is shown.

**Strongest reading.** The emission is a magnetic, pump-polarization-independent bulk response of the Mn3Ga layer, tied to its switchable order and not to cap ISHE; an anomalous Nernst current is consistent with all the data but is not singled out over demagnetization-driven dipole radiation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f; C-001
- **Would settle it:** Reversing the pump direction at fixed sample orientation (bidirectional pump), as in the cited method source.

### B-13: Emission polarized orthogonal to gradient and octupole

**Check.** Eq. (1) is the standard phenomenological form of the ANE current (j ∝ ∇T × K, with K transforming like a magnetization) and the far field of an in-plane current is polarized along it. As a statement of the model it is correct; whether the data follow it is judged in Group D.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 9 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-11 (D-07), B-12 (C-05, F-03)
- Registry changes made in this phase: none
