# Scrutiny, group C: Superconductivity and in-plane field

### C-01: Several superconducting states

**Claim (verbatim).** "We observe several superconducting states localized to a single surface state." (Abstract; Figs. 2b, 3, 4, S6, S7)

**Internal evidence.** SC1-SC4 each show a drop of R_xx on cooling, a dV/dI dip with a critical current and suppression by small B⊥ (about 1 mT for SC3, SC4, a few mT for SC2, about 10 mT for SC1 in field). Resistance stays finite: about half the normal value in SC1 and about two thirds in SC2-SC4. Trajectories follow single gates (Figs. 3a, 4a).

**Literature.** The same non-zero saturation and single-gate pinning are reported for R8G [C-001].

**Alternatives.** Non-superconducting low-resistance states (e.g. a Fermi-surface reconstruction) would not give critical-current behaviour destroyed by millitesla fields. Localization on one surface is inferred from gate tracking and capacitance, not from a surface-resolved transport measurement.

**Standard practice.** Zero resistance, Fraunhofer interference or Meissner signal are absent, and transport superconductivity is from one device (Device 2, where labelled); P-13, P-16. These are notes: the criteria used are the field's usual ones.

**Strongest reading.** Several superconducting pockets exist, each tracking one surface.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b,c, S6b,c, S7b,c
- **Summary:** Temperature onset, non-linear dV/dI and suppression by millitesla fields are shown for SC1-SC4; single-gate tracking ties them to one surface.

### C-02: SC1 tied to a transition on a single surface

**Check.** Fig. 3a shows SC1 along a diagonal of constant v_b (or v_t) between D ≈ 0.28 and 0.40 V/nm, as the text says; the wording 'consistent with' matches the evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The SC1 line runs along a constant single-gate voltage.

### C-03: In-plane field enlarges the SC1 domain

**Check.** Fig. 3a (right) and 3d show the extension and the widening; dV/dI at 0.9 T (Fig. 3b,c) shows the field-induced state is superconducting-like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,d
- **Summary:** The low-resistance line extends to larger D and widens in n with field.

### C-04: Low-resistance state persists into the single-surface regime

**Check.** The line in Fig. 3a (right) reaches D ≈ 0.5 V/nm; the regime boundary is taken from Fig. 1 (a different device) and is not drawn on Fig. 3a, so the reading has limited precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The 0.75 T line continues towards D ≈ 0.5 V/nm.

### C-05: Critical temperature at most about 100 mK

**Check.** Read from Fig. 2d: apex 90 ± 5 mK, consistent with the caption and with 'never exceeds 100mK'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** The dome apex in Fig. 2d is at 90 ± 5 mK.

### C-06: SC1 exceeds the Pauli limit at least fivefold

**Claim (verbatim).** "Given the low maximum transition temperature Tc ≲ 100mK, SC1 violates the Pauli limit by a factor of at least 5." (p. 6)

**Internal evidence.** B_p = 1.86 T/K × T_c (the convention stated in Fig. S6) gives 186 mT at 100 mK and 167 mT at 90 mK; SC1 persists to 1 T (Fig. 3d), a ratio of 5.4-6. Using the maximum T_c makes the bound conservative.

**Literature.** Field-induced or enhanced superconductivity beyond the Pauli limit is reported for bilayer graphene and WSe2-proximitized trilayer [C-007, C-008].

**Alternatives.** A reduced g-factor is not expected in graphene; orbital effects of B∥ act against, not for, persistence.

**Standard practice.** T_c at zero field does not exist at this D; the paper handles this by bounding with the maximum.

**Strongest reading.** SC1 exceeds the weak-coupling Pauli field by at least about five.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; p. 21 (B_p = 1.86 T_c)
- **Summary:** 1 T divided by 1.86 T/K × 0.1 K is 5.4, using the largest T_c seen.

### C-07: Caption: Pauli field 140 mT exceeded sevenfold

**Claim (verbatim).** "TC never exceeds 100mK, implying a Pauli limiting field of Bp ≈ 140mT which is exceeded by at least a factor of 7 at the maximum field available." (Fig. 3 caption)

**Internal evidence.** 1.86 T/K × 0.100 K = 0.186 T. 1 T / 0.186 T = 5.4. The caption's 140 mT corresponds to T_c ≈ 75 mK, below the quoted maximum of 90 mK. The body text on the same page says 'at least 5'.

**Literature.** The 1.86 T/K convention is the usual weak-coupling value [C-008].

**Alternatives.** Another convention (1.76 k_BT_c gap with √2 μ_B) gives the same 1.84-1.86 T/K, so no convention choice recovers 140 mT at 100 mK.

**Standard practice.** One Pauli convention throughout.

**Strongest reading.** The violation factor is about 5, as the body text states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 body text (factor of at least 5); Fig. S6 caption (B_p = 1.86 T_c)
- **Would settle it:** Correct the caption to B_p ≈ 186 mT and a factor of about 5.
- **Summary:** With the paper's own formula, T_c = 100 mK gives B_p = 186 mT and a factor of 5.4, not 140 mT and 7.

### C-08: All the superconductors violate the Pauli limit

**Claim (verbatim).** "These superconductors appear on the unpolarized side of the density-tuned spin transitions, and show strong violations of the Pauli limit" (Abstract (second half: Pauli violation))

**Internal evidence.** SC1 persists to 1 T (Fig. 3d), SC2 to about 1 T with zero-field T_c 45 ± 10 mK (B_p ≈ 84 mT), SC3 to about 0.6-0.75 T with T_c 55 ± 10 mK (B_p ≈ 102 mT) (Fig. S6d,e). These are factors of about 5 to 12. SC4 is characterized only at B∥ = 0 (Fig. S7). The registry judges the 'unpolarized side' half of this sentence separately (C-09).

**Literature.** Pauli violation in rhombohedral and proximitized graphene is established [C-006, C-008].

**Alternatives.** SC4 could be Pauli-limited, as one pocket in R3G is [C-006].

**Standard practice.** Measure or show SC4 against B∥ (P-17).

**Strongest reading.** SC1-SC3 strongly violate the Pauli limit; SC4 is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7 (SC4: no in-plane-field data); Fig. 3d; Fig. S6d
- **Would settle it:** R_xx of SC4 against n and B∥, with T_c at zero field.
- **Summary:** Shown for SC1, SC2 and SC3; no in-plane-field measurement of SC4 is presented.

### C-09: Pockets sit on the unpolarized side of spin transitions

**Claim (verbatim).** "These superconductors appear on the unpolarized side of the density-tuned spin transitions" (Abstract; Figs. 3d,e, 4, S6f, S7d)

**Internal evidence.** Fig. 3e shows SC1 on the unpolarized side of the transition line, and Fig. S6f the same for SC2. SC3 has no distinct C_pen line in Fig. S6f; its placement rests on the Fig. 4c,d magnetization steps of Device 1. SC4 is placed by the boundary marked in Fig. S7d.

**Literature.** R3G shows superconductors on both sides of isospin transitions [C-006], so the placement is informative.

**Alternatives.** A gate offset between devices could move SC3 relative to its step; the two-step structure of Fig. 4d and its symmetry in D make this unlikely.

**Standard practice.** Same-device overlays for all four pockets would remove the cross-device step (P-10).

**Strongest reading.** The pockets lie on the side where the relevant surface is not spin polarized.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; Fig. S6f; Fig. S7d
- **Summary:** Same-range capacitance shows this for SC1 and SC2; magnetometry is consistent for SC3 and SC4.

### C-10: SC1 emerges from an unpolarized normal state

**Check.** Fig. 3d,e: SC1 sits between the transition line and lower n, on the side identified as unpolarized; the field motion of the line has the sign expected for a spin-polarized phase gaining area.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Fig. S3
- **Summary:** The superconducting domain lies on the symmetry-unbroken side of the transition.

### C-11: Finite resistance reported in other thick devices

**Check.** Kumar et al. state that resistance does not reach zero in any of their pockets [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited R7G/R8G work reports resistance saturating below 100 Ω.

## Group C summary

- Verdicts: 9 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-08
- Registry changes made in this phase: none
