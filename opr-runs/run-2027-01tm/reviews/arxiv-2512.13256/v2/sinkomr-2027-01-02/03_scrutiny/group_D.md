# Phase 3: Group D, Contacts and quantization breakdown


### D-01: Contact n-doping blocks the hole-like channel

**Claim (verbatim).** "In our devices, charge transfer from the contacts into the graphene induces a n-doped region around each contact (Fig. 4a)." (p. 5; Fig. 4a,b)

**Internal evidence.** Fig. 4a,b are schematics. No gate-asymmetry analysis, local probe or contact-resistance measurement establishes n-type doping; Fig. 4d is not analysed for it.

**Literature.** Metal contacts do dope graphene, with sign depending on the stack: Sanchez-Yamagishi et al. report that their Cr/Au contacts tend to p-dope [C-009]. Young et al. raised a contact-induced term near gold contacts that lowers helical conductance [C-004].

**Alternatives.** Edge-channel backscattering, bulk conduction, or damaged graphene from the reactive-ion etch under the contacts.

**Standard practice.** Measure the contact doping, for example from the electron-hole asymmetry of contact transparency in the quantum Hall regime (P-8).

**Strongest reading.** Contact doping is a plausible cause of unequal electron and hole transmission.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b (schematics only); C-009
- **Would settle it:** A transfer-length or gate-asymmetry measurement of doping at these contacts, or contacts with opposite doping showing the reversed asymmetry.
- **Summary:** No measurement of the sign, size or extent of contact doping is shown.


### D-02: Multi-contact device misses the counting values

**Check.** Fig. 4d at 2.4 T reads about 27.5 and 28.8 kΩ (adjacent) and 35.5 kΩ (two segments), ±0.5 kΩ, against 23.7 and 43.0 kΩ expected. The quoted 26.8 kΩ is presumably read at another field; the field is not stated. The words 'consistent with helical edge transport' go beyond these numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** Adjacent segments read about 27-29 kΩ and the two-segment path about 35-36 kΩ.


### D-03: Toy model consistent with the data

**Claim (verbatim).** "This simplified model is consistent with our data: it yields a single-section resistance higher than the expected quantized value, and a two-section resistance lower than the expected value." (p. 6; Fig. 4e)

**Internal evidence.** Eq. (14) for an adjacent pair among 12 contacts is R = (1 - t/12) h/e², between 23.7 and 25.8 kΩ. The measured 26.8 kΩ (text) corresponds to t = -0.46. The two-segment 36 kΩ corresponds to t = 0.59, which predicts 24.5 kΩ for one segment. The review's numerical solution of Eqs. (9)-(13) reproduces Eq. (14), and unequal t_i cannot lift an adjacent pair above h/e² (see B-07). The model gets the direction of both deviations and not their size. The paper calls it a simplified model by which the behaviour 'can be understood qualitatively' (p. 5), and the claim states consistency in terms of direction.

**Literature.** Contact equilibration of counter-propagating modes is treated in [C-011] for fractional quantum Hall edges.

**Alternatives.** Electron transmission below one, inter-helical backscattering, or series resistance (bounded to be small by the 12.9 kΩ plateaus in Fig. 4d).

**Standard practice.** Fit both lengths with one parameter set and report the residual (P-7).

**Strongest reading.** Unequal contact transmission reproduces the signs of the two deviations, not the magnitudes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d,e; Eq. (14)
- **Would settle it:** A model with t_e, t_h (and any bulk term) fitted to all contact pairs of BK41.
- **Summary:** The model gives the direction of both deviations but not their size: an adjacent pair is capped at 25.8 kΩ against 26.8-28.8 kΩ measured.


### D-04: Wider contacts account for the difference

**Claim (verbatim).** "The key difference from the sample in Fig. 4 lies in the width of the contacts, which were 3–4 times larger." (p. 6)

**Internal evidence.** BK41 (3.7 nm spacer, 12 contacts) is compared with BK82 (6.5 nm, 6 contacts); no width series is measured on one sample. BK47, whose side contacts are about 1.0-1.1 µm along the edge against about 1.3 µm for BK82 (read from Fig. S1), and so still well above the BK41 width implied by the paper's factor of 3-4, deviates by up to about 45% in side-contact configurations (Fig. S2c), which the SI attributes to poor hole equilibration. Contact widths of BK41 and BK47 are not stated.

**Literature.** Contact width was found to limit quantum Hall quantization in proximity-gated graphene at millitesla fields [C-005], a different mechanism (cyclotron diameter against width).

**Alternatives.** Spacer thickness and screening strength, etch damage, disorder or device-to-device variation.

**Standard practice.** Vary only the contact width on one flake (P-9).

**Strongest reading.** The device with the widest contacts quantizes best; deviations do not otherwise track width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Figs. 2, 4, S2c
- **Would settle it:** A width series of contacts on a single heterostructure.
- **Summary:** The compared devices also differ in spacer thickness and contact number, and BK47, with contacts much wider than BK41's, deviates at least as much.


### D-05: Contact doping as generic breakdown mechanism

**Claim (verbatim).** "Targeted experiments and simulations identify contact-induced doping, effectively creating unintended chiral-helical interfaces, as a generic mechanism for quantization breakdown" (Abstract; p. 5)

**Internal evidence.** One device (BK41) carries the experimental case. Doping is not measured (D-01) and the analytic model does not fit (D-03). The simulations combine doping and strong contact disorder and include no run with contact width varied at zero doping, so the role of doping is not isolated.

**Literature.** Poor quantization in other QSH systems has several reported causes; this paper tests none of those systems. Bulk conduction and backscattering are also reported [C-004, C-007].

**Alternatives.** Inter-edge backscattering, bulk conduction, etch damage at the contacts.

**Standard practice.** A control where the doping is changed at fixed width (P-8, P-9).

**Strongest reading.** Doped, disordered narrow contacts can spoil two-terminal helical quantization in a model, and may contribute in BK41.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, S6
- **Would settle it:** Contacts whose doping is tuned by a local gate, with the deviation vanishing at neutrality.
- **Summary:** Shown as a possible mechanism in simulation; not isolated experimentally or shown to be generic.


### D-06: Large contacts mitigate the breakdown

**Claim (verbatim).** "which is mitigated by large area contacts that enhance edge-channel equilibration." (Abstract; p. 6)

**Internal evidence.** Fig. 5d and S5b show a rise to the quantized value with width. The experimental side is D-04.

**Literature.** Edge-state equilibration at contacts depends on contact properties [C-011].

**Alternatives.** Other differences between the devices.

**Standard practice.** Width series (P-9).

**Strongest reading.** In the simulated model, wider disordered contacts restore quantization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5d, S5b; Table I
- **Would settle it:** As in D-04.
- **Summary:** Supported in the simulations; the experimental width comparison is confounded.


## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04, D-05
- Registry changes made in this phase: none
