# Phase 3: Group A: Samples, tips and what g0(r) measures

### A-01: Sample cleaving and measurement conditions

**Check.** A standard preparation. The statement is a procedure and needs no data. Growth method, doping, Tc and the number of crystals are not given (P-37, P-40), which limits reproduction but does not affect the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Pb tips and their superconducting character

**Check.** Fig. 1(c) shows spectral edges at about ±1.4 meV, which is the gap of Pb, so the tip was superconducting in this junction. The verification on a Pb film is asserted, not shown. The number of tips and whether the tip was re-checked after the maps is not stated (P-25, P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Pb substitution suppresses the supermodulation

**Check.** Ref. [42] (Liu et al., Chin. Phys. B 28, 077403) has a record titled 'Evolution of incommensurate superstructure and electronic structure with Pb substitution in Bi2212', which fits the statement [C-010]. The record was confirmed but the article was not opened, so it stays unverified. The paper does not show the suppression in its own data; the topography in Fig. 1(b) shows a slow nanometre-scale background that the text calls 'slowly varying'.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: g0(r) taken as the local Josephson response

**Claim (verbatim).** "the zero-bias differential conductance, g0 (r), was recorded as the local Josephson response." (p. 2, methods paragraph)

**Internal evidence.** g0(r) is defined as the total zero-bias differential conductance. In the inset of Fig. 1(c) the top curve has a zero-bias value of about 37 nS on a floor of about 15 nS measured at ±0.4 mV, so a large part of what is called g0 is not the peak. In Fig. 2(c) the Cu-site values (about 2 nS) equal the diagonal values in Fig. 2(d) (about 1 to 4.5 nS), which the paper itself assigns to 'a residual quasiparticle tunneling background' (p. 4). So g0(r) is a sum of a Josephson peak and a background of the same order as the weaker modulation. No background subtraction or peak-above-floor extraction is described (P-9, P-50).

**Literature.** Naaman et al. [C-001] fit the full I-V of a Pb/Pb junction and note that their pair-tunnelling calculation 'does not account for the quasiparticle tunneling current background'. The concurrent work [C-003] (supplement, Fig. S11) extracts the Josephson signal from the peak structure above a small non-zero background before mapping it. Both treat the floor separately.

**Alternatives.** A quasiparticle contribution at zero bias (thermal quasiparticles in the tip with the nodal sample density of states, which the calculation in Fig. 4(a) puts at its largest above Cu) adds to g0 and is not separated. Nothing in the paper measures it independently (no temperature, field or normal-tip comparison).

**Standard practice.** Standard practice for JSTM is to separate the pair-tunnelling peak from the quasiparticle floor (P-50) and to show that the peak vanishes when the tip or sample is non-superconducting or the temperature is raised (P-6, P-49). Only the first is partly done by eye. The missing temperature or field dependence is the more important gap for this claim.

**Strongest reading.** g0(r) is the total zero-bias conductance, which contains the Josephson peak plus a quasiparticle floor of roughly 2 to 3 nS. After allowing for the floor, the O-site/Cu-site contrast is still a factor of 3 to 4.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset, floor under the peak; paper: Fig. 2(d), p. 4; C-001; C-003
- **Would settle it:** Maps (or spectra at O, Cu and diagonal sites) at two or three temperatures, or in a field that suppresses the Pb tip, showing that the peak above the floor scales as expected and vanishes.

### A-05: Coherence peaks near ±20 meV

**Check.** Fig. 3(e) shows sharp peaks near ±20 on the bias axis (labelled mV). In a Pb-tip junction the peaks sit at ±(Δ_s + Δ_t) = ±(19 + 1.4) = ±20.4 meV for the gaps used in Fig. 4, so the value is consistent with the calculation's 19 meV. No extraction method or spread over positions is given (P-29).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Coherence peaks show a superconducting region, not pseudogap

**Check.** Sharp coherence peaks with a near-zero-bias minimum at 1.6 K are the usual sign of a superconducting spectrum in Bi2212 (the Fischer et al. review [28] is cited elsewhere; not opened here). Doping and Tc are not given (P-40), which is a note and not a reason to lower the verdict, because the claim is only about the region scanned.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
