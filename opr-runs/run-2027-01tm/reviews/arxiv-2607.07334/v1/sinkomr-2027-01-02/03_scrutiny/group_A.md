# Group A: Samples and technique

### A-01: Phase and composition from XRD

**Check.** Fig. 1a indexes all marked peaks to P63/mmc, which supports the phase. A powder pattern shown without a refinement or lattice parameters does not determine the Cr:Sb ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** A composition analysis (EDX or WDX) or a Rietveld refinement with occupancies.
- **Summary:** XRD fixes the phase and structure; it does not by itself establish stoichiometry.

### A-02: Contact quality and stability

**Check.** The statement is carried by earlier work on other materials and other lead metals. Contact linearity matters here because a non-ohmic contact produces a second-harmonic voltage (P-2, P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Two-terminal versus four-terminal resistances and I-V linearity for each Ni and Au device.
- **Summary:** No contact resistance, I-V linearity or cycling data are shown for these devices.

### A-03: Frequency independence

**Check.** No trace at a second frequency appears, and the operating frequency of the plotted data is not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Traces of both harmonics at two or three frequencies.
- **Summary:** Stated, not shown.

### A-04: Geometry excludes thermoelectric signals

**Claim (verbatim).** "the contacts configuration from Fig. 1 (b) is specially designed for reliable NLHE measurements, it has been verified to exclude possible admixture of the thermoelectric effects" (Sec. II; Fig. 1b)

**Internal evidence.** In Fig. 1b the two voltage leads sit on either side of one current lead, so a thermal gradient along the probe axis cancels if the two sides are identical. Identity is not shown: the flake edge, contact areas and contact resistances differ from lead to lead.

**Literature.** Ref. 27 uses this layout for WTe2 and Cd3As2 with Au leads [C-006]. It also states that only the magnetic-field dependence separates the nonlinear Hall signal from a thermoelectric one: odd in B for the former, even for the latter. The verification did not include CrSb or Ni leads.

**Alternatives.** Seebeck voltages from asymmetric heating, and rectification at a contact. In Fig. 4b, V2ω rises from its B = 0 value for both field directions (about 4.78 and 4.765 µV at −0.4 and +0.4 T), with a smaller odd part of about ±0.01 µV; a predominantly even field dependence is what Ref. 27 saw in its non-symmetric, thermoelectric case.

**Standard practice.** Current-reversal and lead-exchange tests (P-7) are needed; none is shown.

**Defence.** The Au reference in the same layout is an order smaller and V2ω_xx is small (Figs. 3, 4a); neither tests thermal or rectification voltages at the Ni contacts.

**Strongest reading.** The layout was chosen to reduce thermoelectric pickup.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-006; paper: Fig. 4b
- **Would settle it:** V2ω measured on these Ni devices with the current reversed and the voltage leads exchanged, and its part odd in B separated from its part even in B.
- **Summary:** The symmetric layout limits a thermal gradient between the probes; it does not show exclusion for these Ni-CrSb devices.

### A-05: No heating at 2 µA

**Check.** P = I²R = (2×10⁻⁶ A)² × 0.5 Ω = 2×10⁻¹² W, small even at 30 mK. Contact resistances are not given, which limits the confidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Summary:** Dissipation in the flake is about 2 pW.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
