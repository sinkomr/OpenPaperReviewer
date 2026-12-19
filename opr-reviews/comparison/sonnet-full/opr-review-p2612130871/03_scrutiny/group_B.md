# Group B: Emission and its mechanism

### B-01: THz emission from the film

**Claim (verbatim).** "Here, we demonstrate terahertz (THz) emission from single-layer epitaxial Mn3 Ga thin films with out-of-plane kagome planes." (Abstract)

**Internal evidence.** Fig. 1c shows a clear field-dependent pulse from the film at 10 K, roughly an order of magnitude above the bare-substrate spectral amplitude (Fig. 1d). The film carries a MgO(2 nm)/W(1 nm) cap, so "single-layer" means a single magnetic layer. Epitaxy and orientation are judged in A-01 and A-02.

**Literature.** No earlier THz study of this film type was found (F-01).

**Alternatives.** Emission from the cap, substrate or windows is addressed in B-04 and B-08.

**Standard practice.** The control and signal-to-noise are adequate for the existence statement.

**Strongest reading.** The film emits field-dependent THz radiation well above the substrate background; the descriptors "epitaxial" and "out-of-plane kagome planes" are judged in A-01 and A-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d

### B-02: pulse at 7 T and signal at 0 T

**Check.** Fig. 1c shows both waveforms and Fig. 2c shows a remanent value of about 1.7 of 4.5 units at 0 T, matching the 0 T pulse.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: zero-field emission is not an ordinary Nernst effect

**Check.** An ordinary (Lorentz) Nernst effect vanishes at zero field. The 0 T signal is hysteretic (Fig. 2c) and rotates with the crystal (Fig. 3a), so it comes from the sample's own order. The residual field of the superconducting magnet at "0 T" is not stated (P-33), but a rotating-with-crystal signal is not a field artefact. The inference to "spontaneous magnetic order" stands for the easy-plane geometry where Eeven is at background (Fig. 2c); at other azimuths a field-even crystal-locked signal also exists at 0 T (C-06, C-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: bare-substrate control

**Check.** Fig. 1c, 1d show a bare MgO substrate at 7 T giving a weak signal. The claim also says the background is "field-independent", but only 7 T is shown for the substrate. [32] documents window-related background in the same set-up [C-007]. The cap on the Mn3Ga film is not controlled separately (no capped bare substrate), a small gap.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** substrate waveforms at 0 and -7 T, and a capped-substrate control.

### B-05: polarization independence

**Check.** Fig. 1e: LP, LCP and RCP waveforms overlap; the inset amplitude varies by a few percent over 0 to 90 degrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: exclusion of optical rectification, photogalvanic and photon-drag signals

**Check.** Pump-polarization independence removes mechanisms that depend on polarization or helicity. In addition the signal is field-odd, and at normal incidence bulk photon drag is not expected [C-008]; the D019 structure is centrosymmetric, so bulk rectification is forbidden. [33] was not opened (record only).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: field reversal inverts the waveform

**Check.** Fig. 1f shows the two waveforms with opposite sign at +/-7 T for both pump sides; the odd component is then isolated in Fig. 2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: sample flipping preserves polarity

**Check.** In Fig. 1f the film-side and substrate-side waveforms at +7 T have the same sign sequence (negative lobe before positive). Amplitudes (about 4.3 and 3.9 against 5.3 and 3.3) and lobe ratios differ; the paper does not discuss this. The two traces are offset in time by about 2.5 ps, as expected from the substrate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: exclusion of interfacial spin-to-charge conversion from the cap

**Check.** In a magnetic layer with a heavy-metal cap, the spin current flows into the cap and reverses in the laboratory frame when the sample is flipped, so the inverse-spin-Hall sign reverses; a preserved sign argues against that route. This is the narrow statement made; it does not exclude demagnetization emission or other flip-symmetric routes (B-11). The W cap is 1 nm and air-oxidized, which also makes it a weak converter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-10: a bulk gradient fixed by the pump direction

**Claim (verbatim).** "Since the 30-nm thickness of Mn3 Ga exceeds the typical optical penetration depth of hexagonal Mn3 X metals at 800 nm [37], laser absorption produces a bulk longitudinal temperature gradient ∂z T (t) ẑ fixed by the pump propagation direction regardless of sample orientation [35]." (p. 2)

**Internal evidence.** The only number is the thickness. No optical constants of the film, no absorption profile and no two-temperature or heat-flow model are given. The observed preserved sign on flipping (Fig. 1f) is the paper's real evidence for a pump-direction gradient.

**Literature.** [37] reports a penetration depth of 22 nm for a Mn3Sn film, chosen thinner than that depth [C-005]; 30 nm is 1.4 times it, so about 26% of the pump intensity (exp(-30/22) = 0.26) reaches the back surface. [35] finds, for Fe (penetration depth 17.3 nm), a bulk-ANE window at 45 to 90 nm (2.6 to 5.2 depths) and an opposite-symmetry interface contribution in thinner films [C-001]. No value for Mn3Ga is cited.

**Alternatives.** An interface-driven gradient (heat flow into MgO) with the opposite flipping symmetry; ultrafast demagnetization emission, which also keeps its sign on flipping; a mixture. A preserved sign shows only that the bulk-like or demagnetization term dominates.

**Standard practice.** P-39, P-15: cite a measured penetration depth for the same material or compute the absorption profile; show pump-direction reversal where possible.

**Strongest reading.** The preserved sign on flipping is consistent with a gradient set by absorption along the pump direction and dominant over interface heat flow; 30 nm is thicker than the quoted Mn3Sn depth by a small margin, and the argument is not independent evidence. The sign observation stands whatever the depth, so a failure of this claim would not change a substantial conclusion (Minor).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-005
- **Would settle it:** an optical measurement of the film's absorption at 800 nm and a thickness series.

### B-11: identification of a bulk anomalous Nernst current (headline)

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract)

**Internal evidence.** The three symmetries are shown (B-05, B-07, B-08). Eq. (1) gives the ANE form (B-13). There is no waveform analysis, no fluence dependence (the saturation fluence in the authors' own [32] is about 52 microjoules per cm2, against 250 microjoules per cm2 used here, P-40), no estimate of the expected ANE amplitude from the dc Nernst coefficient (P-43), and no pump-direction reversal.

**Literature.** [35] states that flipping the sample alone cannot separate bulk ANE from ultrafast-demagnetization (magnetic-dipole) emission, because both keep their sign [C-001]. [22] reported magnetic-dipole emission in single-layer Mn3Sn [C-006, abstract only]. Magnetic-dipole radiation from an in-plane moment has the same polarization as the ANE of Eq. (1) at normal incidence and is odd in field, independent of pump polarization and sign-preserving on flipping. The weak moment of Mn3Ga is up to 0.05 muB per formula unit [C-004], about eight times the Mn3Sn value of 0.002 muB per Mn quoted in [9] when both are expressed per formula unit (0.05 against about 0.006) [C-010].

**Alternatives.** (1) Magnetic-dipole radiation from ultrafast demagnetization of the weak moment: same symmetries, not excluded (B-12). (2) Interface ANE or heat flow: partly excluded by the preserved sign. (3) Ordinary Nernst: excluded at 0 T only. (4) Spin-current routes inside the film: not addressed.

**Standard practice.** P-32 and P-39: a mechanism claim in this field normally uses at least one test that separates ANE from demagnetization.

**Strongest reading.** The emission is magnetic-order-odd, independent of pump polarization, preserves sign on flipping, and is consistent with a thermally driven bulk ANE; demagnetization emission from the weak moment, which shares those symmetries, is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** C-001; C-006; paper: p. 2, no waveform, fluence or quantitative analysis
- **Would settle it:** pump-direction reversal as in [35], a fluence series, and a comparison of the THz amplitude with the dc Nernst coefficient and an estimate of the demagnetization contribution.

### B-12: magnetic-dipole radiation is negligible

**Claim (verbatim).** "In Mn3 Ga, because the nearly compensated 120◦ spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p. 2)

**Internal evidence.** None beyond the statement. No moment is quoted, no demagnetization amplitude measured, no estimate made.

**Literature.** [28] reports 0.002 to 0.05 muB per formula unit [C-004]; [27] gives "a small formula moment" [C-003]. [38] and [39] have titles about ferromagnetic films; they were not opened (record only), and by title do not address antiferromagnets [C-012, C-013]. [22] observed magnetic-dipole emission in Mn3Sn, a compound with a comparably small moment [C-006]. [35] finds demagnetization present at all thicknesses in Fe and dominant only above about 90 nm [C-001].

**Alternatives.** The statement may well hold in size: emission scales with the second time derivative of the moment, and a 0.05 muB moment is far below that of a ferromagnet. But a ratio of that kind has to be estimated, because the ANE emission also depends on a small coefficient.

**Standard practice.** P-8, P-32: exclude the main competing mechanism by measurement or a quantitative estimate.

**Strongest reading.** Plausibly small; not shown to be negligible relative to the observed signal.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-004; C-006; paper: p. 2, no estimate
- **Would settle it:** a quantitative estimate with the measured moment and demagnetization time constant, or a fluence and waveform separation of the two terms.

### B-13: the ANE relation

**Check.** j proportional to the gradient times (z cross K) is the standard symmetry form of an anomalous Nernst current in the geometry used, with the Berry-curvature vector set by the order parameter. K and the weak moment obey the same symmetry relation in these compounds, so the equation holds equally with the moment in place of K. As a statement of the model it is accepted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 9 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-11, B-12 (D-07, F-02); B-08, B-10 (B-11)
- Registry changes made in this phase: none
