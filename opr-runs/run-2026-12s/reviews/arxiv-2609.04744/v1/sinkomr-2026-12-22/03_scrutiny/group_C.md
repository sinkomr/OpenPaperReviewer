# Group C: (In,Fe)As magnetism and mechanism

### C-01: Negative hysteretic MR

**Check.** Negative MR is visible from 400 mK to 5 K (hysteresis small at 5 K). No 300 mK curve is shown, and the supplement states 400 mK as the lowest temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. S2
- **Would settle it:** Correct the range or show the 300 mK data.
- **Summary:** The behaviour is shown from 400 mK, not 300 mK.

### C-02: MR peaks split below 1 K

**Check.** Visible in Fig. 4(a); the excess over R(0) is small, at most about 0.5 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Maxima of about +0.3 to +0.5 % near +/-0.1 T appear at 0.4 and 0.68 K.

### C-03: Magnetization process changes

**Claim (verbatim).** "These results suggest that the magnetization process of (In,Fe)As changes markedly below 1 K, a behavior that has not been reported previously." (p. 7)

**Internal evidence.** Hysteretic peak positions move from 0 to about 100 mT (+/-25 mT).

**Literature.** No exhaustive search for prior reports was made.

**Alternatives.** Low-temperature quantum-interference or multi-carrier magnetoresistance adds a positive low-field term and can shift apparent peaks; the hysteresis argues that magnetism is involved.

**Standard practice.** Magnetometry or anomalous Hall data at the same temperatures (P-8).

**Strongest reading.** The magnetotransport of this layer changes markedly below 1 K, likely with a magnetic component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b)
- **Would settle it:** Sub-1 K magnetometry or Hall hysteresis.
- **Summary:** The transport response changes below 1 K; magnetization itself is not measured, and novelty was not searched exhaustively.

### C-04: Easy-axis reorientation

**Claim (verbatim).** "The easy magnetization axis of the (In,Fe)As layer may be changed from in-plane (T > 1.5 K) to perpendicular (T < 1.5 K)." (p. 7)

**Internal evidence.** MR was measured only with B perpendicular.

**Literature.** Analogies in other materials, not opened.

**Alternatives.** Domain pinning or coercivity growth without reorientation.

**Standard practice.** In-plane and out-of-plane loops.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; only perpendicular-field data
- **Would settle it:** M-H or MR with field in-plane and out-of-plane across 1.5 K.
- **Summary:** No in-plane or angle-dependent data are shown; offered as a possibility.

### C-05: Stray field too small

**Claim (verbatim).** "the stray field emerging from (In,Fe)As is too small to account for the observed decrease in Bc." (p. 7; Supplement sec. 3)

**Internal evidence.** The uniform-slab number checks: at the centre of a current loop with half-sides a = 4 mm, b = 2 mm carrying I = M t = 4e4 A/m x 15 nm = 6e-4 A, mu0 I sqrt(a^2+b^2)/(pi a b) = 0.13 uT. Such a slab has little field away from its edges by construction.

**Literature.** None needed.

**Alternatives.** Non-uniform magnetization (domains, or the Fe-rich regions the supplement mentions) produces local fields at the interface that can reach a sizeable fraction of mu0 M, about 50 mT (order-of-magnitude estimate), decaying over the size of the inhomogeneity; these can exceed the 0.3-0.65 mT perpendicular drops.

**Standard practice.** Model a domain or cluster distribution, or measure the local field.

**Strongest reading.** The stray field of a uniformly magnetized layer, far from its edges, is negligible. That narrower statement is established; the claim for the real layer is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supplement sec. 2 and 3; Fig. S3
- **Would settle it:** Magnetic imaging of the layer, or a stray-field estimate for a realistic domain and cluster size.
- **Summary:** Negligible only for a uniformly magnetized slab; local fields from domains or the Fe-rich regions the supplement describes are not bounded.

### C-06: Al/EuS exchange fields

**Check.** C-003 reports a total Zeeman field of about 4.4 T for 2.4 nm Al and field and temperature dependence; C-002 gives inverse-thickness dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-003
- **Summary:** The opened sources report tesla-scale fields that depend on thickness, applied field and temperature.

### C-07: 1/d^2 exchange estimate

**Claim (verbatim).** "Considering the 1/𝑑𝑠2 dependence, the exchange field in our case could be substantially reduced, possibly to the range of several tens to hundreds of milliTesla" (p. 8; Eq. (2))

**Internal evidence.** Eq. (2) has G_s = sigma A/d_s in the denominator, so (G_phi/G_s)(hbar D/d_s^2) scales as d_s/d_s^2 = 1/d_s.

**Literature.** C-001, the source of Eq. (2), defines G_S = sigma A/d_S and states that the field was found to scale as 1/d_s, in agreement with its equation. C-002: the exchange field "is inversely proportional to the thickness of the Al".

**Alternatives.** 1/d^2 would need G_s held fixed while d_s changes, which is not the physical case. Calculation: scaling 4.4 T at 2.4 nm (C-003) to 20 nm gives 0.53 T with 1/d and 63 mT with 1/d^2.

**Standard practice.** Use the 1/d law.

**Strongest reading.** A smaller interface mixing conductance than in EuS/Al could still make the field small; thickness alone supplies a factor of 2 to 8, not 4 to 64. The correction raises the thickness-scaled estimate, so it does not by itself count against a proximity reading, and no statement in the abstract or Conclusion rests on the number: hence Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); C-001; C-002
- **Would settle it:** Tunneling spectroscopy of these Al films to measure the Zeeman splitting.
- **Summary:** G_s is itself proportional to 1/d_s, so Eq. (2) gives 1/d_s, as the cited theory and the Al/EuS experiment both state.

### C-08: Exchange size matches Bc drop

**Claim (verbatim).** "the spin-mixing conductance in Al/(In,Fe)As may also be smaller. This reduction could be consistent with the range from several-mT to several tens of mT of the decrease in Bc" (p. 8)

**Internal evidence.** The text compares the size of an exchange field with the size of a Bc drop, which are different quantities.

**Literature.** C-002: the EuS/Al exchange field acts only on spins and causes no observable orbital depairing.

**Alternatives.** Calculation: the Pauli limit mu0 Hp = 1.764 kB Tc/(sqrt(2) muB) is about 2.6 T at Tc = 1.4 K. A uniform exchange h added to 0.37 T applied changes spin pair breaking by ((h+0.37)^2 - 0.37^2)/Hp^2: about 0.6-1.2 % for h = 0.05-0.1 T, and about 10 % for h = 0.53 T (C-003 scaled as 1/d, an EuS-like interface), against drops of up to 11 % (#15 in-plane) and 10 % (#15 perpendicular). So the size is neither shown to fit nor excluded; it depends on the unknown mixing conductance. Assumes weak spin-orbit scattering and a uniform field.

**Standard practice.** A pair-breaking calculation with the estimated field.

**Strongest reading.** An order-of-magnitude possibility. The paper itself calls the interpretation "semi-quantitative" and asks for theory and experiment (p. 8), and no conclusion rests on the magnitude: hence Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 2(b,c); C-002; C-003
- **Would settle it:** A calculation of Bc(T) including the exchange field, or a measurement of the field.
- **Summary:** No model connects an exchange field to a Bc shift, and the mixing conductance is unknown; the required size is neither demonstrated nor excluded.

### C-09: Bc drop from magnetic proximity

**Claim (verbatim).** "The decrease in Bc below 0.5 K may be related to the enhancement of magnetization in (In,Fe)As, which could induce a magnetic proximity effect to the superconducting Al layer." (Conclusion; Abstract)

**Internal evidence.** Fig. 4(b): the coercive field rises between 1.7 and 0.68 K and is 100 mT at both 0.68 and 0.4 K (+/-25 mT), while Bc turns down only below 0.4-0.5 K; nothing was measured on (In,Fe)As at 0.3 K. A coercive field is not a magnetization. MR was measured only for the #10 type, yet the largest in-plane drop is in #15, whose (In,Fe)As the paper calls insulating at low temperature.

**Literature.** C-001 and C-002 give 1/d scaling (C-07), which leaves room for an exchange field large enough to matter (C-08). Tesla-scale fields are known for EuS/Al (C-06).

**Alternatives.** Remanence or domain fields (C-05), thermometry, the extraction criterion, or ordinary saturation of thin-film Bc(T). No Al film on a non-magnetic layer is measured (P-5).

**Standard practice.** A non-magnetic control, a spin-split density of states, or a dependence of the Al properties on field history (P-7).

**Strongest reading.** Magnetic coupling to (In,Fe)As is an untested candidate explanation of the low-temperature shortfall; the data do not link the shortfall to an enhancement of magnetization or show any effect on the Al. The paper words the reading as "may", calls it semi-quantitative and asks for further work (p. 8; Conclusion), so the claim survives in that weaker form (Major, not Critical). The abstract's "possibly reflecting magnetic coupling" should be read the same way.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 2(b,c), p. 8; C-001; C-002
- **Would settle it:** Al on Fe-free InAs/(In,Al)As measured below 0.5 K, and tunneling spectroscopy or field-history dependence on the magnetic stacks.
- **Summary:** Stands only as an untested candidate: no non-magnetic control or probe of the Al, and the measured coercive field is unchanged from 0.68 to 0.4 K.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09
- Registry changes made in this phase: none
