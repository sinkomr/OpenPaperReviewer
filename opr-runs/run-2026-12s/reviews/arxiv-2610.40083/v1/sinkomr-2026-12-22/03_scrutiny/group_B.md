# Group B: Single-junction magnetic response

### B-01: Fraunhofer regularity

**Check.** Fig. 2(a) and S6(b) show a central lobe twice the side-lobe period. A quantitative current-density reconstruction is not given; 'homogeneous' is to be read as approximately uniform.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), S6(b)
- **Summary:** Central lobe, weaker side lobes and periodic zeros are consistent with a roughly uniform junction.

### B-02: Fraunhofer period

**Check.** Recomputed: 2.07e-15 Wb / (5.0e-7 m × 8e-7 m) = 5.2 mT. Leff is a flux-focusing estimate, not an independent measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** Φ0/(500 nm × 0.8 µm) = 5.2 mT, within about 6% of 5.5 mT.

### B-03: Surface-state depth

**Check.** Φ0/0.38 T = 5440 nm² = (46−2z)(140−2z) gives z = 2.8 nm. A 2 nm error in t moves z0 by about 1 nm, so read it as consistent with [29] (≈2.5 nm, C-005), not as a measurement to better than about 1–2 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-005
- **Summary:** Recomputation gives z0 ≈ 3 nm; the value is sensitive to t and L, which carry no uncertainty.

### B-04: Top and bottom critical currents

**Claim (verbatim).** "We find Ic,1 = 225 nA and Ic,2 = 75 nA." (Sec. III, p. 4)

**Internal evidence.** The model curve in Fig. 2(b) peaks at about 0.35 µA with minima at 0.175 µA; for two channels this means Ic,1+Ic,2 ≈ 350 nA and Ic,1−Ic,2 ≈ 175 nA, or about 262 and 88 nA. The measured dV/dI ridge is 0.36 µA at B = 0, 0.29–0.31 at ±1 period and 0.25 at ±2. The zero-resistance (<15 Ω) edge is only 0.21 µA.

**Literature.** The two-channel reading follows [29] (C-005).

**Alternatives.** The envelope decay with |B| is not in the model; Ic depends on whether the ridge or the zero-resistance edge is used.

**Standard practice.** No Ic definition, fit procedure or uncertainty is given (P-6, P-2).

**Strongest reading.** A top/bottom ratio near 3 (as δ = 3) is compatible with the oscillation depth of the ridge; the absolute values are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Extracted Ic(B) points with a stated criterion and a fit with uncertainties.
- **Summary:** The stated currents (sum 300 nA) do not match the plotted model (350/175 nA envelope) or the data ridge (≈360 nA).

### B-05: BI suppression

**Check.** Read from Fig. 2(c): <15 Ω edge 0.31, 0.23, 0.17, 0.11, 0.06 µA at 50–250 mT. The closing field depends on the threshold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** Zero-resistance edge falls about linearly between 50 and 300 mT and closes near 300–400 mT.

### B-06: Mixed field decays faster

**Check.** Fig. 2(d) closes between 300 and 400 mT at a <15 Ω threshold crossing earlier than 2(c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(c,d)
- **Summary:** The zero-resistance region in 2(d) closes at lower field than in 2(c).

### B-07: Asymmetry in Fig. 2(d)

**Check.** Ridge at B = 0: +0.29 / −0.38 µA in 2(d), against +0.38/−0.35 (a), ±0.36 (b), +0.39/−0.35 (c). No field direction exists at B = 0; a bias offset, hysteresis or changed device state is likelier. The dashed curve in 2(d) tends to about −0.035 µA rather than 0, an offset not stated. Fig. S6(d) shows +1.2/−0.93 µA at B = 0 in device 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2(a–d), S6(d)
- **Would settle it:** Zero-field traces before and after the sweep, both current directions, and the stated offset.
- **Summary:** The asymmetry is already present at zero field, so it is not produced by the mixed field, and the model curve is offset to follow it.

### B-08: Semiclassical agreement

**Claim (verbatim).** "We find good agreement with semiclassical simulations for a single TI junction that take into account the top and bottom surface states." (Abstract; Sec. III)

**Internal evidence.** Fig. 2: Fraunhofer and SQUID periods match, and both in-plane decays are reproduced in form. Deviations: the 2(b) envelope decay is absent, the 2(c) curve lies about 30% below the ridge near 100 mT, and 2(d) carries an offset (B-07).

**Literature.** The model follows the semiclassical approach of [32] (C-001), extended to two surfaces.

**Alternatives.** The parameters t, Leff, δ and the amplitude are chosen, so agreement in period is partly by construction; t = 40 nm and L = 134 nm are consistent with AFM/SEM minus z0.

**Standard practice.** No fit statistics or parameter ranges (P-13). The paper calls the agreement 'semi-quantitative' and lists simplifications.

**Strongest reading.** Semi-quantitative agreement, as the body states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Sec. III
- **Summary:** Periods and qualitative shapes agree; the body calls this semi-quantitative and states the model's simplifications.

### B-09: Surface states alone

**Claim (verbatim).** "it confirms that considering only the topological surface state is sufficient to understand the supercurrent signatures in magnetic field, demonstrating again the bulk-insulating nature of our crystals." (Sec. III, p. 4; repeated in Sec. VI)

**Internal evidence.** The SQUID period matches the t × L cross-section, which favours two spatially separated channels at top and bottom. The oscillation is incomplete: the ridge falls only from 0.36 to about 0.21 µA (model minimum half the maximum), so about half of Ic does not oscillate. That part is assigned to top/bottom asymmetry (δ = 3).

**Literature.** [29] (C-005) shows, in one device of this platform, Ic vanishing at minima, which excludes a bulk share there. No such observation is made here. [32] (C-001), in Bi2Se3, needed a Zeeman term besides flux.

**Alternatives.** A non-oscillating bulk or side-wall share produces the same curve as δ > 1; the model was fitted without a bulk channel, so it cannot exclude one. Trivial surface accumulation layers would also give a SQUID period. Neither is addressed.

**Standard practice.** A model comparison with a bulk or side channel, or Ic near zero at a minimum, is the usual way to close this (P-15).

**Defence.** The body (Sec. III, p. 4) says the supercurrent is carried 'predominantly' by surface states, and [29] found no bulk share in a related device. The conclusion and Sec. VI drop that qualifier ('negligible role of possible bulk states'), and no test on this device replaces it.

**Strongest reading.** The in-plane responses are consistent with transport dominated by two top/bottom channels; this is not proof that only topological surface states carry the supercurrent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Sec. III; C-005
- **Would settle it:** Gate-tune the asymmetry to balance surfaces and look for Ic → 0 at half flux, or fit with an added bulk channel.
- **Summary:** The data fit a two-surface model, but that model was not tested against alternatives and nothing measured here shows the surfaces are topological.

### B-10: Zeeman term neglected

**Check.** [32] (C-001): the flux effect dominates, yet 'the ZME contribution needs to be considered' to match its data. The g factor and thickness differ here, so neglect may be fine, but the citation supports only 'smaller', not 'much smaller'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Estimate the Zeeman phase for this device at 1 T.
- **Summary:** The cited work finds the orbital term dominant but the Zeeman term non-negligible, in Bi2Se3.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
