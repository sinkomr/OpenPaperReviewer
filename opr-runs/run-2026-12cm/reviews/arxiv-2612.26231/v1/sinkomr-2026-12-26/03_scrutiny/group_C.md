# Group C: Magnetotransport

### C-01: Resistivity

**Check.** Fig. 4a shows metallic ρ(T) with a small rise below about 10 K before the drop at TN2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ρ rises from about 12 to 52 µΩ cm, with a low-T bump at the ordering temperatures.

### C-02: Resistive hysteresis

**Check.** The branches differ between about 2.2 and 2.7 K, by less in temperature than in Fig. 3, with sweep rates unstated; Liu et al. report the same effect [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Heating and cooling branches are separated.

### C-03: MR follows the critical fields

**Claim (verbatim).** "Correspondingly, the magnetotransport exhibits sharp anomalies across the metamagnetic transitions together with clear field-history dependence" (Abstract; III.C)

**Internal evidence.** Fig. 4b: step near 0.40 T, peak 7 % at 0.46 T, drop through zero near 0.72 T; up and down sweeps differ below about 0.5 T. Fig. 4d follows the temperature dependence.

**Literature.** Liu et al. report hysteretic isothermal magnetoresistance for this compound [C-001].

**Alternatives.** Contact misalignment or mixing of ρxy into ρxx would be small against percent-level steps; magnetocaloric heating would not reproduce the same fields as M and Cp.

**Standard practice.** Symmetrization is not stated (P-14); curves look symmetric in B after pairing sweep branches.

**Strongest reading.** As written, for B ∥ c ∥ I.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** For B ∥ c the MR steps, peak and sign change sit at the magnetization features and are hysteretic.

### C-04: MR sequence at 2 K

**Check.** Fig. 4b,c show this sequence, with negative and then slowly increasing MR up to 9 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted curves.

### C-05: Fermi-surface reconstruction

**Claim (verbatim).** "The complex MR(B) behavior may result from a Fermi-surface reconstruction driven by field-induced reorientation of magnetic moments" (III.C, p. 10)

**Internal evidence.** No Fermi-surface measurement or MR calculation. SI S4 says the main features of the bands remain similar regardless of magnetic order.

**Literature.** No source cited.

**Alternatives.** Spin-disorder scattering and domain-wall scattering at metamagnetic transitions give MR steps and negative high-field MR without any Fermi-surface change. Nothing excludes them.

**Standard practice.** A mechanism claim is tested against the simpler scattering explanation.

**Strongest reading.** The MR tracks the magnetic state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.C; SI S4
- **Would settle it:** Quantum oscillations or band calculations for the measured magnetic structures, compared with a spin-disorder scattering estimate.
- **Summary:** Offered as a possibility with no test; the paper's own band calculations find the main features insensitive to magnetic order.

### C-06: MR anomalies versus temperature

**Check.** The low-field peaks are present at 2, 2.2 and 2.4 K and absent at 2.7 and 3 K; the high-field drop persists.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4d shows exactly this.

### C-07: Angle dependence of MR anomalies

**Claim (verbatim).** "As the magnetic field rotates away from the c axis (θ = 90◦ ), the metamagnetic anomalies gradually weaken and evolve into a smoother field dependence for B ∥ ab (θ = 0◦ )." (III.C, pp. 11-12; Fig. 4g)

**Internal evidence.** Peak heights in Fig. 4g are about 9 % (90°), 8 % (60°), 8 % (30°) and 5 % (0°), with peak fields rising roughly as 1/sin θ. θ is measured from the ab plane here but from c in Fig. 2c.

**Literature.** Not needed.

**Alternatives.** Projection of B on the c axis accounts for the shifts.

**Standard practice.** One angle convention throughout.

**Strongest reading.** The anomalies shift to higher total field as B leaves c and are replaced by a broad feature for B ∥ ab.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4g
- **Would settle it:** Plot MR against B sin θ.
- **Summary:** At 60° and 30° the peaks move to higher field with almost unchanged height; only the 0° curve is qualitatively smoother.

### C-08: Hysteretic MR for B ∥ ab

**Claim (verbatim).** "Interestingly, although the magnetization for B ∥ ab does not show pronounced hysteresis, the corresponding MR exhibits a sizeable hysteretic behavior [as shown in Fig. 4(g)]. This suggests that charge transport is particularly sensitive to subtle changes in the magnetic state" (III.C, p. 12)

**Internal evidence.** The 0° curve differs between sweep directions by up to about 5 % of ρ near ±2 T. No up and down M(B) for B ∥ ab is displayed to support "no pronounced hysteresis" beyond the text of SI S2.

**Literature.** Liu et al. report the in-plane transitions to be robust up to 9 T [C-001]; this does not address MR hysteresis.

**Alternatives.** A small tilt projects a c-axis component onto a very anisotropic crystal; magnetic torque can move a sample held by wires and epoxy; sweep-rate heating. None is excluded.

**Standard practice.** Unusual history effects are reproduced on a second mounting.

**Strongest reading.** One mounting showed hysteretic MR for nominal B ∥ ab.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g; Fig. S2f
- **Would settle it:** Repeat on a second crystal with rigid mounting, rotate a few degrees through θ = 0, and record M(B) up and down to 9 T in the same orientation.
- **Summary:** Hysteresis up to several tesla with no magnetic counterpart is shown once; misalignment, torque and protocol are not excluded.

### C-09: AMR and reconstruction

**Claim (verbatim).** "Near the metamagnetic region, the angular dependence deviates noticeably from a simple sinusoidal form and evolves significantly with the magnetic field, indicating that the scattering processes are closely tied to the field-induced magnetic reconstruction." (III.C, p. 12; Fig. 4h)

**Internal evidence.** Fig. 4h is strongly non-sinusoidal at all fields. Projection on the c axis means the critical c-component is reached at a few degrees from ab at 6 T (sin θ ≈ 0.73/6, θ ≈ 7°), which explains the sharp cusps. ρ at θ = 0 depends on sweep history (Fig. 4g).

**Literature.** Not needed.

**Alternatives.** Ising-like projection alone produces field-dependent, non-sinusoidal AMR.

**Standard practice.** Field history stated for hysteretic samples.

**Strongest reading.** AMR follows the magnetic state set by the c-axis field component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g,h
- **Would settle it:** AMR against B sin θ and B cos θ, with a stated field history.
- **Summary:** The shape does change with field, but it stays far from sinusoidal at 3 and 6 T, and the hysteretic θ = 0 reference is not controlled.

### C-10: Linear Hall resistivity at higher T

**Check.** Fig. 4e (B ∥ ab) shows linear 4-10 K curves; symmetrization is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 4-10 K curves are linear within noise.

### C-11: Extra Hall feature at 2 K

**Claim (verbatim).** "Hall resistivity measurements reveal additional features that emerge within the ordered state." (Abstract; III.C; IV)

**Internal evidence.** Fig. 4e: the 2 K curve is concave and crosses the others (about 1.0 against 1.2-1.3 µΩ cm at 9 T). The methods give no antisymmetrization or contact geometry. In the same geometry ρxx has a hysteretic feature of a few percent near 2 T (Fig. 4g), about 0.6 µΩ cm, comparable to ρxy itself, so even partial mixing would matter. There is no temperature between 2 and 4 K.

**Literature.** Parity of ρxx and ρxy under field reversal is the standard way to separate them (unverified judgement).

**Alternatives.** Longitudinal mixing through contact misalignment; anomalous Hall term (C-13). Neither is excluded.

**Standard practice.** Antisymmetrized ρxy (P-14).

**Strongest reading.** At 2 K the measured transverse voltage for B ∥ ab has a field dependence unlike that at 4 K and above.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f; Methods, p. 4
- **Would settle it:** Antisymmetrize the transverse signal between field polarities (pairing opposite sweep branches), show the raw data, and measure temperatures between 2 and 4 K.
- **Summary:** The 2 K transverse signal differs from that at 4 K and above, but it is not shown to be a Hall signal.

### C-12: Orientation dependence of the Hall anomaly

**Claim (verbatim).** "the shape and magnitude of this anomaly evolve significantly with field orientation [Fig. 4(f)], indicating that the Hall response is highly sensitive to the anisotropic low-temperature magnetic state" (III.C, p. 12)

**Internal evidence.** The angle legend of Fig. 4f is undefined; the 0° curve equals the B ∥ ab data of Fig. 4e (about 0.65 µΩ cm at 5 T), so it follows Fig. 4g, where 90° is B ∥ c ∥ I. There the antisymmetric ρxy is zero by Onsager symmetry, at the latest above 1 T where M lies along c. The assignment is confirmed by the steps: at 90° they sit at the B ∥ c fields, at 45° near 1 T (0.72 T/sin 45°). The plotted 90° curve reaches about 0.2 µΩ cm, 30 % of the 0° value, with steps at 0.4-0.8 T where ρxx jumps; the 45° curve is non-zero at B = 0.

**Literature.** Not needed beyond symmetry.

**Alternatives.** Longitudinal mixing or sample misorientation gives exactly such features.

**Standard practice.** A geometry where the signal must vanish is the natural null test (P-5); here it does not vanish.

**Strongest reading.** The transverse voltage depends on field angle; how much of that is Hall response cannot be told.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-11
- **Basis:** paper: Fig. 4f,g; Fig. 4e
- **Would settle it:** Antisymmetrized data with a stated angle convention; the B ∥ I curve should then be zero.
- **Summary:** At 90° the field is parallel to the current, where a Hall signal must vanish, yet 0.2 µΩ cm is plotted as ρxy.

### C-13: Reconstruction rather than multiband

**Claim (verbatim).** "The appearance of this anomaly exclusively below TN2 and its pronounced angular dependence suggest that it originates from a field-induced reconstruction of the low-temperature magnetic state rather than from an ordinary multiband contribution." (III.C, p. 12)

**Internal evidence.** Only 2 K data exist at 45° and 90°, so "exclusively below TN2" is not shown for the angular dependence. The main feature appears for B ∥ ab, where M(B) at 2 K rises smoothly to 7 T (Fig. S2f).

**Literature.** In magnetic conductors ρxy contains a magnetization term, ρxy = R0 H + RS M [C-005]; the paper does not examine it.

**Alternatives.** Anomalous Hall (with RS following ρxx), longitudinal mixing, multiband with T-dependent mobility. None is tested.

**Standard practice.** Separation of ordinary and anomalous terms.

**Severity note.** The paper says "suggest" and that "the microscopic origin of this behavior remains to be clarified" (III.C, p. 12); neither the abstract nor Sec. IV repeats the attribution, and the coupling conclusion rests on the B ∥ c MR (C-14).

**Strongest reading.** The 2 K transverse signal differs from that at higher temperature; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-11, C-12
- **Basis:** paper: Fig. 4e,f; Fig. S2f; C-005
- **Would settle it:** Antisymmetrized ρxy and ρxx at several temperatures across TN2, decomposed as R0 B + RS M with the measured M(B).
- **Summary:** The angle data were taken only at 2 K, anomalous Hall and mixing terms are not considered, and M for B ∥ ab has no field-induced transition.

### C-14: Strong transport-magnetism coupling

**Claim (verbatim).** "These results point to a strong coupling between electronic transport and magnetic reconstruction." (Abstract; III.C; IV)

**Internal evidence.** MR steps of 6-20 % at the metamagnetic fields and resistivity anomalies at both TN.

**Literature.** Agrees with Liu et al. [C-001].

**Alternatives.** The Hall and in-plane items are weak (C-08, C-12) but are not needed.

**Standard practice.** Met by MR plus M and Cp.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The B ∥ c MR alone establishes it.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: splits or merges, or none: none
