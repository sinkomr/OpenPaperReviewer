# Phase 3: Group A, Samples, gating and screening


### A-01: Stack and planar contacts

**Check.** Fig. 1c,d show the layers and the planar contact on a representative cross-section; 'representative' means the image is not of a measured channel, which does not matter for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d
- **Summary:** TEM and EELS show the described stack.


### A-02: Linear, non-hysteretic gating

**Claim (verbatim).** "Bi2 Se3 yields a perfectly linear field effect, enabling stable and reproducible electrostatic tuning of the QHTI phase." (p. 3)

**Internal evidence.** Asserted only. No gate-sweep pairs, no n(V_BG) fit and no drift measurement appear in the main text or supplement.

**Literature.** A metallic gate behind hBN is expected to behave as an ordinary capacitor, so the claim is plausible [C-005 reports sharp features with graphite proximity gates; it does not test Bi2Se3].

**Alternatives.** None needed for plausibility.

**Standard practice.** A forward and backward sweep and a fan-diagram fit would be the ordinary demonstration (P-2).

**Strongest reading.** Bi2Se3 served as a usable back gate in the measurements shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (no figure or data cited)
- **Would settle it:** Forward/backward R(V_BG) traces and a Landau fan with the fitted capacitance.
- **Summary:** No forward/backward sweeps, filling-factor linearity fit or drift data are shown.


### A-03: Screening stabilizes the low-field phase

**Claim (verbatim).** "We report robust and reproducible quantized transport in a graphene quantum Hall topological insulator, stabilized at low magnetic fields by screening long-range Coulomb interactions with a metallic Bi2 Se3 back gate." (Abstract)

**Internal evidence.** A conducting plateau at charge neutrality is seen below about 2 T in BK82 and BK47 (Figs. 2, S2), with bottom hBN of 6.5 and 6.0 nm. The paper shows no unscreened or thick-spacer control device; the insulating device shown (Fig. S4) is moiré-gapped, not unscreened. This claim is judged as the attribution of the phase to screening; the words 'robust and reproducible quantized' are judged in B-06.

**Literature.** Screening by SrTiO3 was shown to give the helical phase from about 1 T in thin-spacer devices [C-001], and a graphite proximity gate was reported to give helical quantum Hall transport below 80 mT [C-005]. Without screening or a very large in-plane field the neutral state is insulating [C-004].

**Alternatives.** Residual bulk or trivial edge conduction: the quantized values and their dependence on contact configuration (Fig. 2b) argue against it for BK82. A different origin of the ferromagnet (strain, substrate) is not separately excluded.

**Standard practice.** A spacer-thickness or no-metal-gate control would make the attribution direct (P-9); given the literature it is optional.

**Strongest reading.** Monolayer graphene on thin hBN over Bi2Se3 shows a helical-like neutrality plateau at fields of about 0.3-1.5 T, as expected for a screened device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S2; C-001; C-005
- **Summary:** Low-field conducting neutrality point in Bi2Se3-gated devices agrees with published screening-induced results.


### A-04: Renormalization suppression supported by ab-initio work

**Claim (verbatim).** "This suppression ultimately shifts the energy landscape in favor of spin polarization, as supported by ab-initio calculations [17], stabilizing the topological ferromagnetic phase, that is, the QHTI [12]" (pp. 3-4)

**Internal evidence.** No calculation in the paper addresses the mechanism.

**Literature.** Wei et al. [C-006] study Landau-level mixing to leading order in the fine-structure constant and find a transition from antiferromagnetic to Kekulé order as screening is reduced. The preprint read reports neither an ab-initio calculation nor a screening-stabilized ferromagnetic phase. Veyrat et al. [C-001] offer the suppression-of-renormalization picture explicitly as a conjecture.

**Alternatives.** Not applicable.

**Standard practice.** The mechanism should be worded as a proposal.

**Strongest reading.** Published theory shows that dielectric screening changes the valley anisotropies; that this favours the ferromagnet in these devices is a conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** A calculation for the Bi2Se3/hBN geometry giving the anisotropy energies and the resulting ground state.
- **Summary:** The cited calculation treats an antiferromagnet-to-Kekulé transition in perturbation theory; it does not show a screening-induced ferromagnet.


### A-05: Transition to a charge-density-wave insulator

**Claim (verbatim).** "the QHTI phase transitions at B ∼ 2 T into a valley-polarized insulating phase (see diverging resistance ridge at B ≳ 2 T in Fig. 2a), identified by scanning tunneling microscopy as a sublattice-polarized charge density wave [22]." (p. 4)

**Internal evidence.** Figs. 2c and S2b show the rise of resistance above about 2 T with temperature dependence. Nothing in this paper measures valley or sublattice polarization.

**Literature.** Coissard et al. [C-002] imaged a charge-density wave with partial sublattice polarization in graphene on SrTiO3 at higher fields; this is not a Bi2Se3-gated sample.

**Alternatives.** A canted antiferromagnet or Kekulé insulator would give a similar transport signature; nothing here separates them.

**Standard practice.** State the identification as by analogy.

**Strongest reading.** A field-driven insulating phase appears above about 2 T, plausibly the one imaged in [22].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002
- **Would settle it:** STM on a Bi2Se3-gated device, or a transport probe that separates the candidate orders.
- **Summary:** The insulating transition is seen; the charge-density-wave identity is imported from STM on SrTiO3-screened samples.


### A-06: Transition where magnetic length falls below spacer

**Claim (verbatim).** "This transition is driven by the reduction in screening efficiency at higher magnetic fields, where lB < dBN ." (p. 4)

**Internal evidence.** l_B = sqrt(ħ/eB) = 25.7 nm × (1 T / B)^1/2, so l_B = 18.1 nm at 2 T. l_B < d_BN = 6.5 nm needs B > 15.6 T; for the 3.7 nm device it needs B > 48 T. The transition is near 2 T (Fig. 2c), so it occurs with l_B about 2.8 d_BN. The paper's own statement on p. 3 that screening operates for l_B > d_BN would then place the device in the screened regime at the transition.

**Literature.** Screening through an hBN spacer weakens gradually as l_B approaches d_BN [C-001 gives a factor of ten reduction already at l_B/d_BN = 4 for SrTiO3]; the STM work places its weakly screened charge-density wave at l_B = 7 nm against d_BN = 12 nm [C-002]. Neither makes 2 T satisfy l_B < d_BN here.

**Alternatives.** The transition can still be screening-driven with a threshold at l_B of a few d_BN.

**Standard practice.** Give the threshold ratio observed in each device.

**Strongest reading.** The transition field is where screening has become insufficient, at l_B roughly 3 d_BN for BK82, not below d_BN.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 2c
- **Would settle it:** Transition field against spacer thickness across devices.
- **Summary:** At 2 T the magnetic length is 18 nm, about 2.8 times the 6.5 nm spacer.


### A-07: Misalignment avoids the moiré gap

**Check.** SI D describes the straight-edge alignment and Fig. S4 shows a moiré-gapped device. The SI says 'approximately 15°' where Methods says more than 15°; the achieved angle is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Sec. D, Fig. S4
- **Summary:** An aligned device is shown insulating; the precaution is standard.


### A-08: Bottom hBN of the multi-contact device

**Check.** Fig. 4 caption: 3.3 nm; Table I: 3.7 nm. Methods also states bottom hBN of 5-7 nm, which excludes this device under either value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I (3.7 nm)
- **Would settle it:** A corrected value or statement in a revised version.
- **Summary:** Table I gives 3.7 nm for BK41.


## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
