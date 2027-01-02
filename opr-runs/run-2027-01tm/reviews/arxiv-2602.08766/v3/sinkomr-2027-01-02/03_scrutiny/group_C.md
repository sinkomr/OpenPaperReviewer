# Group C: Spin-valve behaviour

### C-01: size of the field shift

**Claim (verbatim).** "While sweeping from ±100 mT magnetic field, the zero-resistance regions are shifted to finite fields ≈ ∓10-13 mT" (Sec. III.A)

**Internal evidence.** From the vector data of Fig. 3a, dV/dI < 0.05 Ω from −11.0 to −6.0 mT on one sweep and +2.7 to +11.0 mT on the other. The window centres are −8.5 and +6.9 mT; only the outer edges reach 11 mT, and neither window reaches 13 mT. Reading uncertainty ≈1 mT.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Quote centre and width with the sweep step (P-2, P-10).

**Strongest reading.** The windows are displaced to opposite signs by about 7–9 mT, with outer edges at 11 mT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** The tabulated Fig. 3a data.
- **Summary:** Windows are centred near 7 to 9 mT and end at 11 mT.

### C-02: zero resistance at 13 mT

**Claim (verbatim).** "as confirmed by the dV/dI(I) curves in Fig. 3 (b): the differential resistance is finite at zero field value, but there is zero-resistance region at 13 mT magnetic field." (Sec. III.A)

**Internal evidence.** Fig. 3b shows a zero-resistance region at 13 mT. Fig. 3a, the same field orientation and temperature, reads ≈1.17 Ω at +13 mT on both sweeps (and ≈1.2 Ω at −13 mT). So 3b does not confirm 3a; at 13 mT they disagree by the whole resistance. The 13 mT curve of 3b also closely resembles the zero-field-cooled curves of Fig. 2b (features near ±0.65 and ±0.87 mA). At zero field the two panels also differ (1.08 Ω in 3b, 1.22 Ω in 3a).

**Literature.** Not applicable.

**Alternatives.** The two panels may have different field histories, or different runs, so that the window had moved. The paper does not say, and then the position of the window is not reproducible at the few-mT level.

**Standard practice.** State the field history of each trace (P-10, P-12).

**Strongest reading.** In a separately prepared state (caption of Fig. 3: "after magnetization of the sample") the junction is resistive at 0 mT and superconducting at 13 mT, so its window is displaced from zero, as in Fig. 3a. It does not confirm the window positions of Fig. 3a, which end at 11 mT.

**Defence pass.** The different field history announced in the Fig. 3 caption can account for a 2 mT difference in the window edge, so the two panels need not be inconsistent. No conclusion rests on their agreeing: the reversal (C-03) is read from Fig. 3a alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a against Fig. 3b
- **Would settle it:** The field history of Fig. 3b, and a dV/dI(I) series across −20 to +20 mT taken with the same history as Fig. 3a.
- **Summary:** Figure 3b shows a displaced window, but figure 3a is resistive at 13 mT.

### C-03: mirrored hysteresis

**Claim (verbatim).** "For double In-CrSb-In junctions, dV/dI(B) curves are mirrored in respect to zero field for two magnetic field sweep directions" (Abstract)

**Internal evidence.** Fig. 3a: the zero-resistance window moves to opposite signs of B on reversing the sweep, and small dips in the resistive part (near ∓11 mT) mirror each other. The mirroring is approximate: window widths are 5.0 and 8.3 mT. Outside about ±15 mT the traces nearly coincide. Fig. 4b (in-plane) shows a much smaller, mirrored shift of ≈±0.8 mT.

**Literature.** The same group reports the same kind of reversal on Fe3GeTe2 [C-002].

**Alternatives.** This claim is the observation only; origins are judged in C-04.

**Standard practice.** Repeated cycles and more than one device (P-14). Only one cycle of one device is shown per orientation.

**Strongest reading.** The supercurrent window depends on sweep direction and is approximately mirror-symmetric.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sweep-direction reversal is plain in Fig. 3a, approximately mirrored.

### C-04: Josephson spin valve

**Claim (verbatim).** "which is characteristic behavior of a Josephson spin valve." (Abstract)

**Internal evidence.** The only evidence is the sweep-direction dependence of Figs. 3a and 4b. No second magnetic layer is identified or characterized, no magnetization of this flake is measured, and no control device is shown. Any hysteretic local field in or near the junction gives a dV/dI(B) that reverses with sweep direction, so the signature does not identify its source. The 13 mT curve of Fig. 3b recovering the zero-field-cooled shape suggests (speculation) that an applied field of that size cancels a remanent local field, whatever holds it.

**Literature.** Spin-valve junctions do show such reversal [C-003, C-002]. Jeon et al. support theirs with a barrier-thickness series (offsets 0.1–1.5 mT, absent in the normal state) [C-003]; the paper has no comparable test. Offsets from a magnetized layer are also a simple shift [C-005].

**Alternatives.** (1) Flux or vortices trapped in the In leads after the ±100 mT excursion (A-05); a trapped vortex shifts and distorts a junction's Ic(B) [C-009]. (2) Remanence of CrSb surface or impurity moments acting as a single field source, not a two-layer valve. Against (1): the outer parts of Fig. 3a are nearly non-hysteretic, so a uniform rigid offset does not describe the data; inhomogeneous trapped flux, which matters most for the phase-sensitive supercurrent, is not addressed by this. Nothing else in the paper excludes either.

**Standard practice.** Control junction, turning-field dependence, temperature dependence of the hysteresis, repeat devices (P-4, P-5, P-7, P-16). For a first spin valve on an altermagnet these are needed.

**Strongest reading.** The junction has a history-dependent internal field; this is compatible with, but does not show, a spin valve.

The narrower observation is registered separately as C-03; as an identification of the device, this claim does not stand.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3b, 4b, no control; C-003; C-009
- **Would settle it:** The same sweeps on an In junction with a non-magnetic normal metal of the same geometry, plus minor loops with varied turning field on the CrSb device.
- **Summary:** Sweep-direction hysteresis alone does not distinguish a spin valve from trapped flux or simple remanence.

### C-05: in-plane confirmation

**Claim (verbatim).** "While sweeping the magnetic field, the dV/dI(B) curves are clearly mirrored in respect to zero field (see also the regions of finite resistance), confirming the Josephson spin-valve behavior." (Sec. III.A)

**Internal evidence.** In Fig. 4b the two traces differ by a shift of about ±0.8 mT in the edges at ±17 mT. That is the "shift of the position" that the Discussion says flux or remagnetization can produce (C-06, C-07). It cannot confirm a spin valve.

**Literature.** As C-04.

**Alternatives.** Solenoid or sample remanence, trapped flux, or sweep lag of ≈1 mT.

**Standard practice.** State sweep rate and step, and remanence of the magnet (P-3).

**Strongest reading.** A small sweep-direction offset exists in-plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Sec. IV
- **Would settle it:** The same measurement on a non-magnetic control.
- **Summary:** A sub-millitesla rigid shift is not a spin-valve signature.

### C-06: flux cannot explain the reversal

**Claim (verbatim).** "the flux could only shift the zero-resistance region, therefore, it is inconsistent with the dV/dI(B) curves reversal in Fig. 3" (Sec. IV)

**Internal evidence.** A remanent offset whose sign follows the sweep direction shifts one sweep by +B0 and the other by −B0, which is a mirrored pair of curves. So a shift can produce reversal. What the data do count against is a uniform offset of the entire curve, since the outer parts of Fig. 3a nearly coincide; the paper does not make that argument, and it does not cover inhomogeneous flux in the leads.

**Literature.** Hysteretic offsets from magnetization are shifts of exactly this mirrored kind [C-005]; trapped vortices change Ic(B) in more than position [C-009].

**Alternatives.** As C-04.

**Standard practice.** Test flux trapping experimentally (P-5).

**Strongest reading.** A uniform frozen field alone does not describe all of Fig. 3a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 3a; C-005; C-009
- **Would settle it:** Turning-field dependence of the window position.
- **Summary:** A sweep-dependent shift does give mirrored curves, and inhomogeneous flux is not addressed.

### C-07: what remagnetization does

**Check.** Keizer et al. report a sweep-direction offset of Ic(B) of order 45 mT from film magnetization [C-005]; Banerjee et al. report offsets and shape changes with the magnetic state of a trilayer barrier [C-004]. For a uniformly magnetized barrier the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited uniform-magnetization case.

### C-08: effects attributed to CrSb

**Claim (verbatim).** "Since indium is a conventional s-wave superconductor, the observed effects should mainly be associated with the specific properties of the proximized altermagnet CrSb." (Sec. IV)

**Internal evidence.** That In is s-wave excludes unconventional pairing in the leads. It does not exclude field effects of the leads (trapped flux, flux focusing, self-field) or of the contact geometry.

**Literature.** Conventional Nb junctions show nonreciprocity from self-field, shifted to zero field by one trapped vortex [C-009].

**Alternatives.** As above.

**Standard practice.** Control device without CrSb's magnetism (P-4).

**Strongest reading.** Unconventional pairing is not coming from bulk In.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-009
- **Would settle it:** Identical In junctions on a non-magnetic metal.
- **Summary:** The pairing symmetry of indium does not rule out geometric or flux effects.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
