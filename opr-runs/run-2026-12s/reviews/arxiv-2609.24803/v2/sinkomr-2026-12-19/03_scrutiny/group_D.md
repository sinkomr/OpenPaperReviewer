# Group D: Transport observations

### D-01: Smooth devices show no switching at 2 K

**Check.** Fig. 4(b), right axis: the ΔR of the smooth device is within ± 0.0015 Ω of zero across ± 150 mT; Fig. S1(b), (d), 2 K traces: flat within about ± 0.3 mΩ at 0.077 and 0.0698 Ω. Three smooth devices (Ni 20, 30, 35 nm) are shown, and the text says "all devices" without a count. The same devices show the expected 10 K MR peaks of 0.4-0.55 mΩ (Fig. 3d, S1b, d), so the field axis and the Ni switching are seen. The 2 K noise floor of about 0.3 mΩ is 0.4 % of the device resistance. Which devices were made and measured, and the choice of those shown (P-21), are not disclosed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Three smooth devices show no 2 K step above about 0.3 mΩ, as read from Fig. 4b and S1.

### D-02: Rough devices show switching at 2 K

**Check.** Fig. 4(a), (b): a plateau in ΔR of 0.42 ± 0.02 Ω between about -51 and +46 mT (± 3 mT) on top of a sloping background; Fig. S2(c): +0.27 and -0.13 Ω; S2(d): about +0.22 Ω. The step positions (about +42 and -48 mT) sit near the 10 K switching peaks of the same device (-29 and +24 mT, Fig. 3b) at a lower temperature. The paper does not give the bias current, the measurement scheme or the number of rough devices, and the device of Fig. 4 is not identified with a device elsewhere. The raw R(H) of Fig. 4(a) also contains a roughly linear field-odd background falling from 0.62 to 0.10 Ω between -150 and +150 mT on both branches (larger than ΔR), not discussed (Q-3).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hysteretic steps of 0.2-0.4 Ω at the Ni switching fields are shown in at least three rough devices.

### D-03: "A clear signature of a spin valve"

**Claim (verbatim).** "More importantly, the direction of resistance switching was opposite during the forward and the reverse field sweeps, which is a clear signature of a spin valve behavior." (pp. 3-4)

**Internal evidence.** Fig. 4(a): the forward branch steps up at about +42 mT (0.02 to 0.20 Ω) and the reverse branch steps down at about -48 mT (0.66 to 0.43 Ω), so the resistance is higher for one sign of M_Ni than for the other at a fixed current. That is what Fig. 4(c) describes.

**Literature.** A resistance odd in both the current and the magnetisation is also the signature of the unidirectional magnetoresistance of spin-Hall heavy-metal/ferromagnet bilayers (Avci et al., C-007, opened: R "changes when reversing the polarity of the current or the sign of the magnetization" in Pt|Co).

**Alternatives.** (i) A normal-state origin with the same symmetry (the source is for in-plane current at room temperature and gives a signal of milliohm scale, so this is a point about symmetry, not an explanation of a 0.4 Ω step); (ii) a non-reciprocal response of electrode material in its transition to the Ni stray field (see E-01); (iii) a field-sweep artefact. The paper does not discuss (i) or (ii).

**Standard practice.** A spin valve needs two magnetic elements switched independently; here the second is a postulated current-induced moment, so the two-state behaviour cannot by itself distinguish the mechanisms (P-23).

**Strongest reading.** At fixed bias current the resistance depends hysteretically on the sign of the Ni moment, and the dependence reverses with the current sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), (d); C-007
- **Would settle it:** the current-magnitude dependence of ΔR and a measurement of the same device above the Nb Tc with ± bias.
- **Severity note (Phase 7):** first rated Major; lowered to Minor. The finding is that the sign pattern is not specific to a spin valve. If it is right, the sentence is weakened to consistent with a spin valve and every conclusion of this claim as a description stands: Fig. 4(a) shows opposite step directions in the two sweeps and Fig. 4(d) shows the step reversing with current (p. 4: "upon reversal of the bias current the resistance switching direction also reverses"). The damage that non-specificity does to the paper's mechanism is the finding of E-01 (Critical) and E-05 (Major), and is not counted again here.
- **Summary:** The two-state, current-reversing resistance is shown; the sign pattern alone is not specific to a spin valve.

### D-04: Current reversal and reproducibility

**Check.** Fig. 4(d): +I gives +0.42 Ω and -I gives -0.32 Ω at 2 K (± 0.02), so the effect reverses but with a 25 % smaller magnitude. Fig. S2(c): +0.27 and -0.13 Ω (a factor of two), with small opposite-sign lobes near the edges; S2(d), +I only: a +0.22 Ω plateau at |H| < 15 mT and lobes of about -0.13 Ω at -45 to -33 mT and near +30 mT, i.e. not a single two-state plateau. The captions do not say which devices (c) and (d) belong to, and the caption says (d) shows both polarities. The bias current is not given. "Multiple devices across various thicknesses of Ni layer" (p. 4) is two (Ni 20 and 40 nm) at most. Sign reversal with current is therefore shown, reproducibility of the shape and size is limited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), S2(c), (d)
- **Would settle it:** the bias current and the identity of each device, and ± I data for every device.
- **Summary:** Sign reversal with current is shown; amplitudes differ by 25-50 % and one device shows a sign-changing shape.

### D-05: Temperature dependence

**Check.** Fig. 4(d): the +I plateau falls from 0.42 Ω at 2 K to about 0.32, 0.22 and 0.09 Ω (labelled 4 K) at the intermediate curves (± 0.02 Ω); only 2 K and 4 K are labelled, and two near-identical 2 K curves are not explained. The statement of a strong decrease holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ΔR falls from about 0.42 to 0.09 Ω between 2 and 4 K in Fig. 4(d).

### D-06: Enhancement over the earlier devices

**Claim (verbatim).** "an order of magnitude enhancement in the resistance difference between the parallel and antiparallel states" (p. 2); "the resistance difference between the parallel (P) and antiparallel (AP) configurations was approximately 1 mΩ ... a resistance difference of approximately 400 mΩ" (p. 5)

**Internal evidence.** The Introduction and the Discussion disagree: 400 mΩ / 1 mΩ = 400, log10 = 2.6 orders, not one. Fig. 4(b) gives 0.42 ± 0.02 Ω, i.e. about 420 times the 1 mΩ.

**Literature.** The earlier work [34] (C-004, opened) gives |ΔR| of about 1-1.7 mΩ (read from its Fig. 4c) at 4.8 K, 150 µA, in a Nb/Pt(5)/Ni(20)/Nb device with one Pt layer; it does not call that device smooth. The present paper's own ΔR at 4 K is about 0.09 Ω, 50-90 times that value, again in a different stack and with an unstated current.

**Alternatives.** The comparison mixes stack, temperature, bias and measuring window; the 2 K readout of the present devices is made on a broad transition whose electrode state is not known (their R(T) falls gradually from 8.3 K to about 3 K, so the 4-7 K window used in [34] is not barrier-dominated for them; whether the plateau below 2.7 K is, is not shown), the earlier one deliberately in a barrier-dominated window.

**Strongest reading.** The present rough devices show a ΔR of order 0.1-0.4 Ω at 2-4 K against about 1-2 mΩ in an earlier different stack at 4.8 K; the enhancement is of the order of 10^2, and cannot be assigned to roughness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 5, Fig. 4(b); C-004
- **Would settle it:** the two stacks at the same temperature and bias current, and the roughness varied in one stack.
- **Summary:** The enhancement is about 400-fold by the paper's own numbers, not one order, and compares different stacks and conditions.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04, D-05 (E-01, E-02, E-05, E-06)
- Registry changes made in this phase: none
