# Group C: Interpretation of the first harmonic

### C-01: Why no AHE is expected in CrSb

**Check.** The magnetic point group of CrSb with the Néel vector along c forbids an anomalous Hall vector, with or without spin-orbit coupling [C-002, C-003]. A time-reversal argument for surface states does not apply directly to a magnetically ordered crystal. Refs. 18, 31 and 32 were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Stating the magnetic point group argument.
- **Summary:** The conclusion holds for bulk CrSb, but by magnetic symmetry, even with spin-orbit coupling.

### C-02: Spin-orbit coupling negligible

**Check.** Ref. 43 calls it weak, and finds it splits nodal lines into Weyl points [C-009]; Ref. 57 finds the anomalous Hall conductivity of a canted state comes from spin-orbit-induced gaps [C-008]. Inversion symmetry does not make it small. The paper's main argument (no bulk AHE) does not need this statement (C-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-008
- **Would settle it:** Saying that spin-orbit coupling is weak compared with the exchange splitting.
- **Summary:** Spin-orbit coupling is weak next to the exchange splitting but not negligible for Berry-curvature effects.

### C-03: Contact-region effects are excluded

**Claim (verbatim).** "this effect can only be observable within the bulk spin-relaxation length, i.e. near the contact regions in our experiment. Instead, we demonstrate the anomalous Hall effect for macroscopic (20-80 µm) contact separation" (Sec. IV)

**Internal evidence.** In Fig. 1b the current leaves through one bottom lead and the voltage is read between its two neighbours. Leads are 10 µm wide with 5 µm gaps (Sec. II). The probe-to-probe distance is not the probe-to-contact distance.

**Literature.** Ref. 57 predicts, by first-principles calculation, anomalous Hall and Nernst conductivities for a canted Néel vector and proposes ferromagnetic substrates to cant it [C-008]. The restriction to a spin-relaxation length is the paper's own statement; no length is given.

**Alternatives.** Any effect localized near the Ni drain, including canting of the CrSb order by the Ni beneath it, reaches these probes.

**Standard practice.** A length-dependence or nonlocal test (P-6): needed.

**Strongest reading.** The probes are tens of micrometres apart; nothing shows the signal arises far from the leads.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Sec. II; C-008
- **Would settle it:** The signal versus the distance between the voltage probes and the current leads, or a four-terminal Hall cross with the probes far from both current leads.
- **Summary:** The voltage probes in Fig. 1b flank a current lead, 5 µm gaps away, so contact regions are exactly what is probed.

### C-04: AHE is caused by spin injection from Ni

**Claim (verbatim).** "so the observation of AHE should be a consequence of the spin-polarized current injection from the ferromagnetic Ni contacts" (Sec. III)

**Internal evidence.** Ni and Au devices differ in the flake, its unknown orientation, contact resistance, thermoelectric pairing, and the stray field and magnetoresistance of the leads, besides spin polarization.

**Alternatives.** Each of these; none is excluded. A Ni anomalous Hall or magnetoresistive contribution to current entering the drain lead follows the Ni magnetization and needs no spin injection into CrSb.

**Standard practice.** Spin injection is usually shown by a dependence on injector magnetization or a nonlocal or Hanle-type signal (P-6). Needed.

**Strongest reading.** The signal is associated with Ni-lead devices in this comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 2a
- **Would settle it:** Ni and Au leads on one flake, or a control with a non-magnetic barrier or spacer, and the signal against independently measured Ni magnetization in the same field geometry.
- **Summary:** One Ni-Au contrast on different flakes does not isolate spin polarization from other effects of the lead metal.

### C-05: Charge imbalance in surface states

**Claim (verbatim).** "spin injection from the ferromagnetic Ni contacts leads to the charge imbalance between counter-propagating surface states and, therefore, to the anomalous Hall effect in Fig. 2. The effect is observable for macroscopic distances due to the topological protection" (Sec. IV)

**Internal evidence.** No thickness, nonlocal or spin-sensitive measurement is reported. The flake is about 1 µm thick and metallic (0.5 Ω), so most current is expected in the bulk.

**Literature.** Refs. 43 and 44 report surface states or Fermi arcs by ARPES and calculation [C-009, C-010]. They report no transport and no protection length.

**Alternatives.** Bulk and contact-region conduction.

**Strongest reading.** CrSb is reported to have spin-polarized surface states; their part in this signal is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-009; C-010
- **Would settle it:** A measurement that separates surface from bulk conduction (thickness dependence, nonlocal signal) with a stated surface-current model.
- **Summary:** No measurement identifies surface transport, and Fermi arcs beside a metallic bulk are not protected over tens of micrometres by anything shown.

### C-06: Loop width set by Ni remagnetization

**Check.** The field is normal to 100 nm Ni strips 10 µm wide, their hard direction, where little hysteresis and saturation near µ0Ms (about 0.6 T for Ni; textbook value recalled, not checked) would be expected, whereas the loops close near 0.3 T. Domain structure can alter this, so it is a caveat and not a refutation. The conclusions that depend on it are already rated in C-04.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Magnetization or anisotropic magnetoresistance of the same 100 nm Ni pattern with the field normal to the plane, at 30 mK.
- **Summary:** The Ni leads' magnetization was not measured.

### C-07: Joint bulk-altermagnetic and surface-state origin

**Claim (verbatim).** "We interpret the observed sign inversion and bow-tie hysteresis as the joint effect of the alternating bulk spin splitting and spin-polarized topological surface states in CrSb" (Abstract; Sec. IV; Sec. V)

**Internal evidence.** No flake orientation is given, so no signal can be related to a crystal direction or to the k-dependence of the splitting.

**Literature.** If the two configurations are a proper rotation, the Hall part is invariant (B-07), so the Hall part of a bulk response cannot give a direction-dependent sign (a symmetric term odd in B could, if the magnetic order does not reverse with the field; the paper neither argues nor isolates one, and this is this review's note); if they exchange current and voltage pairs, reciprocity requires the reversal with no material-specific mechanism [C-001]. Ref. 58, cited for the bulk magnetization, is a preprint; its Hall traces are the same four as here [C-007], so only its magnetometry adds separate data.

**Alternatives.** Lead-assignment convention, contact-region current paths, Ni-lead effects.

**Standard practice.** Neither ingredient is isolated by any measurement (P-6).

**Strongest reading.** None narrower: the interpretation may be offered as a hypothesis, and the data do not favour it over the ordinary explanations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Fig. 2; C-001; C-007
- **Would settle it:** Reciprocity-checked Hall data on a crystal-oriented flake, showing a slope reversal under a proper rotation that survives far from the contacts.
- **Summary:** Neither bulk altermagnetism nor surface states are tested; a proper rotation cannot reverse the Hall part, while an exchange of leads must reverse the slope.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
