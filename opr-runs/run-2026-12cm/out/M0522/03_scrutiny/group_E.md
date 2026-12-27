# Group E

### E-01: Work of adhesion estimate

**Claim (verbatim).** "the order of magnitude for the typical work of adhesion, Fc × b, is approximately 10−12 J, which is about 1000 times smaller than the typical kinetic detachment energy we measured." (§4.3, pp. 10–11)

**Internal evidence.** F_c × b ≈ 14 µN × 65 nm ≈ 9 × 10⁻¹³ J takes the coating thickness as the interaction range. The paper's own capillary law (D.11) integrated from L = b to 25 µm, with its γ and V = 4πR²b, gives 4πγR L_c ln[(L+2L_c)/(b+2L_c)] = 1.5 × 10⁻¹¹ J at 34 nm and 3.6 × 10⁻¹¹ J at 110 nm (L_c = 4b). The 25 µm limit is this review's choice, about V^(1/3); stopping at 2.4 µm still gives 1 × 10⁻¹¹ J at 65 nm, ten times F_c × b.

**Literature.** Liquid bridges persist to separations comparable to grain size [C-001]; a bridge rupture energy πγ√(2 V D) [C-002] (sphere on plane, order of magnitude only) gives about 1 × 10⁻¹⁰ J at b = 65 nm, roughly a sixth of the measured 6 × 10⁻¹⁰ J.

**Alternatives.** If detachment were by brittle fracture with range near b, the estimate could apply; §4.3 and App. D say the mechanism is unknown.

**Standard practice.** Force against separation, integrated (P-16).

**Strongest reading.** F_c × b is not the work of adhesion for a bridge, but a corrected estimate is still below E_detach, so the sentence drawn from it survives in weaker form (E-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D.3, Eq. (D.11); C-001; C-002
- **Would settle it:** Record force against separation during quasi-static pull-off and integrate it.
- **Summary:** The range b underestimates capillary work by one to two orders of magnitude.

### E-02: Dissipation dominates

**Claim (verbatim).** "the detachment process in the CCGM particles is primarily controlled by dissipation rather than the work of adhesion." (§4.3, p. 11)

**Internal evidence.** The paper's only support is the estimate in E-01, which is wrong. Redone with a bridge law, E_detach exceeds static capillary work by 10, 25 and 38 times at 34, 65 and 110 nm with Eq. (D.11), and by about 2, 5.5 and 9 times with a rupture estimate [C-002].

**Literature.** Capillary-bridge rupture estimate [C-002] (sphere on plane, order of magnitude).

**Alternatives.** Volume-controlled capillary work scales as √b: 1.8 from 34 to 110 nm, against a measured factor of 9. Elastic stretching of the film (stored, then lost at rupture), rate-dependent force and viscous flow are not separated; fibre rebound could take a share.

**Standard practice.** Separate reversible from lost energy (P-5, P-16).

**Strongest reading.** Static capillary work is a minority of E_detach at 65 nm and above under both estimates; at 34 nm it may be up to about half. The nature of the dissipation is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3, Eq. (D.11); C-002
- **Would settle it:** Force–separation loops at several speeds up to the catapult range.
- **Summary:** A corrected estimate still leaves most of the energy beyond static capillary work, less so at 34 nm.

### E-03: Film stretching and breaking

**Claim (verbatim).** "this dissipation arises from the stretching and breaking of the polymer film at the interface between the two particles." (§4.3, p. 10)

**Internal evidence.** No observation of the contact during detachment; §4.3 and App. D later call bridge elongation against fracture unresolved.

**Literature.** None.

**Alternatives.** Elastic recoil, interfacial debonding, fracture.

**Standard practice.** Imaging of the neck (P-5).

**Strongest reading.** A plausible mechanism, which the paper itself partly flags as unresolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4.3, p. 11
- **Would settle it:** High-magnification high-speed imaging of the contact.
- **Summary:** Mechanism stated without observation; the paper notes it is unclear.

### E-04: Indefinite escape in the model

**Claim (verbatim).** "At high velocities, the particle detaches and moves away indefinitely from the other grain." (§4.3, p. 11)

**Internal evidence.** Eqs. (D.13) give Ẍ = −2/(X+2) − Y/X with Y ≥ 0 while X increases from zero stress. Hence Ẋ² ≤ V0² − 4 ln[(X+2)/(X0+2)], which reaches zero at finite X ≤ (X0+2) exp(V0²/4) − 2 for any V0: the capillary force falls as 1/L, so its work has no upper limit. Every trajectory turns back eventually.

**Literature.** None.

**Alternatives.** A finite rupture length or a stress that relaxes before turnaround would give escape; the model has neither a rupture criterion nor enough relaxation on millisecond times.

**Standard practice.** A stated rupture distance (P-17).

**Strongest reading.** At high V0 the turnaround lies far beyond any observation time, so the grain is practically free; with a rupture criterion added, the order-of-magnitude comparison (E-05) still holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (D.11), (D.13)
- **Would settle it:** Add a rupture criterion and recompute the threshold.
- **Summary:** The equations as written admit no indefinite escape.

### E-05: Model reproduces the threshold

**Claim (verbatim).** "the model reproduces the order of magnitude of the critical detachment velocity measured in the experiments." (§4.3, p. 11)

**Internal evidence.** I integrated (D.13) with the stated parameters. 'Escape velocity' depends on where the run stops: at 34 and 110 nm it is 0.21 and 0.34 m/s if motion must persist 1 ms, 0.30 and 0.50 for 10 ms, 0.36 and 0.61 for 50 ms. A window of roughly 15–20 ms gives values within about 10 % of Fig. D.11d; no window is stated. All these values, and those with a rupture length of 10–200 µm instead (0.14–0.37 m/s at 34 and 110 nm), stay within a factor of 3 of the measured 0.17 and 0.52 m/s. Panels D.11a–c put the separatrix at V0 = 7, which is 0.16 m/s at 110 nm against 0.55 in panel d, and their V0 = 5 path turns at X ≈ 170 where I get about 5; they appear to use different parameters.

**Literature.** Model basis [10] not opened.

**Alternatives.** The agreement may follow from the chosen window and η; elastic storage (Maxwell λ = 3.8 s against millisecond motion), not viscous loss, supplies most of the resisting stress.

**Standard practice.** Rupture length, window, sensitivity to η, λ (P-10, P-17).

**Strongest reading.** The order of magnitude, which is all §4.3 claims, holds for any of these cutoffs; the plotted values need one the paper does not state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. D.11, Eqs. (D.9), (D.13)
- **Would settle it:** Publish the code, the detach criterion and the parameters of each panel.
- **Summary:** Order of magnitude holds for any reasonable cutoff; the plotted values need an unstated one, and panels a–c do not match panel d.

### E-06: Trend with thickness

**Check.** Fig. D.11d rises with b, and my integrations rise with b for every cutoff tried (10–200 µm length, 1–50 ms), though by different factors. Qualitative only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sign of the trend is robust to the cutoff.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
