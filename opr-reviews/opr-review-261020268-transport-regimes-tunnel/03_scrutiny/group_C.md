# Group C: Sample B (30-nm Nb interlayer)

Re-read: Sec. III p.4, Fig. 2 (p.5, viewed as an image), Table I, Sec. IV p.6, Suppl. II (Figs. S1–S3, pp.12–14, Fig. S1 viewed as an image).

### C-01: IcRN = 1.1 mV, 30 % below the reference

**Check.** Table I gives 1.1 mV (Sample B) and 1.6 mV (Nb SIsS), and Fig. 2(b) shows the same low-T values. (1.6 − 1.1)/1.6 = 31 %, so "approximately 30 %" is right. Table I is internally consistent: 30 A/cm² × 3.6 kΩ µm² = 3×10⁻⁷ A/µm² × 3.6×10³ Ω µm² = 1.08 mV. No uncertainty is given (P-18). The value is a direct single-device measurement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: the reduction is caused by the ferromagnetic layer

**Claim (verbatim).** "the ferromagnetic layer already reduces Ic RN" (Sec. III, p.4)

**Internal evidence.** The only evidence is the comparison with one Nb SIsS reference (C-01). That reference differs from Sample B in more than the Py layer (A-02). Its RNA is 1.0 kΩ µm² against 3.6, its jc 160 A/cm² against 30, and its area 13 µm² (circular) against 100 µm² (10 µm square). Its 2Δ/e is 2.6 mV against 2.5. One device of each kind is reported (P-15, P-27), so device-to-device spread in IcRN is unknown.

**Literature.** In the SIsFS theory [46] (C-001), a Py-induced reduction of IcRN in mode (1) is expected when the sFS critical current is not much larger than the SIs one. The attribution is therefore physically reasonable.

**Alternatives.**
1. *Magnetic flux from Py.* A magnetized Py layer threads flux through the junction and lowers Ic at zero applied field. That is how SIsFS memory cells work [33]. A rough estimate, taking μ0Ms ≈ 1 T for Py (a recollection, not verified in this run): fully in-plane-magnetized 3-nm Py across a 10-µm junction carries about 1 T × 3 nm × 10 µm ≈ 3×10⁻¹⁴ Wb ≈ 15 Φ0. Even a small remanence could therefore suppress Ic by tens of percent. The paper reports no Ic(H) pattern and no magnetic history (P-29, P-31), so it cannot be checked whether Ic was measured at the Fraunhofer maximum. Sample A is a partial counter-argument: it has the same Py thickness and shows no reduction. But its geometry, interlayer and interface differ, and its magnetic state is not reported either.
2. *Different barrier.* The factor 3.6 in RNA shows a different barrier. In ideal AB theory IcRN does not depend on RNA, so this alone probably does not explain 30 %, but the paper does not show that.
3. *Sample spread.* Not assessed.

**Standard practice.** Attributing a reduction to a layer normally takes a reference that matches the device in barrier and geometry, plus Ic(H) to show that Ic is the maximum supercurrent (P-6, P-28, P-31).

**Strongest reading.** At 10 mK Sample B's IcRN is 31 % below that of one Nb SIsS reference with a different barrier and geometry. This is consistent with Py-induced suppression of the interlayer, but neither magnetic-flux suppression nor sample spread has been excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(b); Sec. II; C-001
- **Would settle it:** Ic(H) Fraunhofer patterns of Sample B and of a geometry- and barrier-matched SIsS reference at base temperature, with the Py magnetic state stated, on several devices

### C-03: T* ≃ 6 K for an isolated 30-nm Nb film

**Claim (verbatim).** "An isolated 30-nm Nb film has a critical-temperature scale close to 6 K [62]; we therefore denote T ∗ ≃ 6 K as the intrinsic pairing scale of the intermediate Nb layer." (Sec. III, p.4)

**Internal evidence.** The value is taken only from [62]. It is not measured on the films of this paper, though the authors measured Hc2 on a 400-nm electrode film (Suppl. V). It is then used as Tc,s = 6 K for both Nb interlayers, the 10-nm one included (Table S1). In the data, IcRN(T) and Vgap(T) of Sample B show no feature at 6 K (Figs. 2(b), S1(b)). The Sample-B self-consistent profile in Fig. S1 fits smoothly through 6 K.

**Literature.** For [62] (C-003) only the abstract could be read. It concerns vortex-lattice instability in Nb/Py bilayers with varying Py thickness and does not state a Tc for an isolated 30-nm Nb film. The publisher PDF and the institutional repository copy could not be reached. See `04_references/ref_62.md`.

**Alternatives.** A 30-nm sputtered Nb film may have a Tc above 6 K, depending on growth. If it did, the tail above "T*" in C-04 would not need a separate explanation.

**Standard practice.** A key model input normally comes from a measurement on a film grown under the same conditions (P-23).

**Strongest reading.** T* = 6 K is a literature-based model input for which this review could not confirm the source.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. III p.4; Table S1; C-003
- **Would settle it:** a resistive Tc measurement of a 30-nm (and 10-nm) Nb film grown in the same system on the same AlOx/Nb base

### C-04: correlations from SR sustain the tail above T*

**Claim (verbatim).** "These correlations sustain the high-temperature current tail above the T ∗ scale, while Py simultaneously produces pair breaking." (Sec. III, p.4)

**Internal evidence.** The data (Fig. S1(b)) show a smooth IcRN tail from about 0.5 mV at 5 K down to zero near 7.5–7.8 K. The self-consistent calculation reproduces it (RMSE 15 µV, Table S1). Figs. S2 and S3 show that in the model Fs and Δs(0) stay finite above 6 K through coupling to SR. The mechanism is therefore a property of the fitted model. It depends on (i) Tc,s = 6 K (C-03), (ii) the sample-specific parameters dF/ξD,F = 0.35, heff = 1.0, γB = 2, ζI = 0.73, and (iii) a heff that is two orders of magnitude below the bare-Py estimate hbare ≈ 92 (Suppl. V). The paper gives no uncertainties or correlations for these parameters (P-21, P-24) and does not show whether a model with a higher Tc,s and no SR-sustained tail would fit as well (P-23).

**Literature.** C-001 shows that residual pair potential in the s layer can come from proximity to the right S electrode ("Unsuppressed residual value of the pair potential is due to the proximity with the right S-electrode"). The mechanism is therefore established in theory.

**Alternatives.** If the interlayer's own Tc is above 6 K (see C-03), the tail is simply intrinsic interlayer superconductivity weakened by inverse proximity. Nothing measured rules this out.

**Standard practice.** A mechanism inferred from a fit needs evidence that the competing parameterization fits worse (P-21, P-23).

**Strongest reading.** Sample B's IcRN persists smoothly up to about 7.5 K. Within the fitted model, taking Tc,s = 6 K, this tail is carried by correlations transmitted from SR through Py. The model is consistent with the data but has not been tested against an alternative with a higher interlayer Tc.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. S1; Figs. S2–S3; Table S1; Suppl. V; C-001
- **Would settle it:** an independent Tc of the 30-nm interlayer, plus refits with Tc,s free that show whether the SR-sustained tail is required

### C-05: Vswitch deviation as an independent signature

**Claim (verbatim).** "The progressive deviation of the temperature dependence of the switching voltage Vswitch from the SIsS value as T approaches T ∗ [Fig. 2(c)] provides an independent signature of the same crossover." (Sec. III, p.4)

**Internal evidence.** In Fig. 2(c) Sample B's Vswitch (open magenta) stays near 2.3–2.4 mV up to about 4 K, then drops to about 1.8 mV at 5 K and to below 1 mV at 5.5–6 K. The reference's Vswitch stays near its gap up to about 6 K. The deviation is real and begins near 4–5 K. But Vswitch is the voltage on the I–V branch where the junction lands after switching at Ic. For a hysteretic junction it depends on Ic, damping and the subgap branch, so it is not independent of the reduced Ic. The paper itself says, for Sample C, that Vswitch "is a dynamical quantity affected by the tunnel barrier, damping, and the full spectral structure" (p.7).

**Alternatives.** Sample B's lower Ic(T) is enough to produce a lower Vswitch, with no change in the interlayer state. The two devices also differ in area and capacitance.

**Standard practice.** Comparing switching dynamics needs comparable Ic, capacitance and damping (P-33).

**Strongest reading.** Vswitch departs from the reference above about 4 K, consistent with the IcRN reduction. It is not an independent probe.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Sec. IV p.7
- **Would settle it:** a comparison of Vswitch at matched Ic (or modelling of the switching branch with the measured C and R)

### C-06: exponential decay of IcRN

**Claim (verbatim).** "the temperature dependence evolves from a tunnel-like behavior consistent with the Ambegaokar-Baratoff relation [50, 51] to an exponential decay of the Ic RN product, characteristic of weak-link transport." (Sec. I, p.3)

**Internal evidence.** No exponential fit and no logarithmic plot is shown for Sample B. Fig. S1(b) has six or seven points between 5 and 8 K that fall to zero near 7.5–7.8 K, a shape that ends at a finite temperature. The Sec. IV text and the conclusions do not repeat the word "exponential" for Sample B. The low-temperature part (flat up to about 2 K, Fig. S1(a)) is tunnel-like, which supports the first half.

**Alternatives.** Not applicable: the claimed form is not demonstrated.

**Standard practice.** A functional-form claim needs a fit or a log-scale plot (P-5, P-10).

**Strongest reading.** IcRN is flat at low T and falls with a concave-up tail above about 5 K. Whether that tail is exponential is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); Fig. S1
- **Would settle it:** IcRN(T) on a log scale with an exponential fit over the stated range

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-05), C-02 (F-01, F-07), C-03 (C-04, E-03), C-04 (F-01)
- Registry changes made in this phase: none
