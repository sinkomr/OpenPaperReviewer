# Phase 3: Group E

### E-01: AlN roughness

**Check.** Values are given in text with no image; no outside value contradicts them for 50 nm films. [3] reports 0.4 nm for a 20 nm AlN buffer [C-003], a different thickness and power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported AFM values, images not shown.

### E-02: roughness explains resistance

**Claim (verbatim).** "The increased surface roughness of the AlN compared to thermal SiO2 could explain the increased sheet resistance of the films deposited on a buffer layer." (Sec. III)

**Internal evidence.** Only the bare AlN and SiO2 surfaces were measured. The same buffer recipes raise Rsq by 15-23% in NbN and 58-73% in NbTiN, which roughness alone does not explain. No film morphology, thickness check or resistivity model is given.

**Literature.** [3] [C-003] found a similar 10 nm NbN increase (281 to 346 Ω/sq) on an AlN buffer of 0.4 nm rms, equal to the SiO2 value here, judged that roughness not likely to matter, and suggested strain. Schmidt [C-005] and Shiino [C-001] report lower resistivity with AlN buffers.

**Alternatives.** Different grain size or boundaries, strain, different true film thickness (deposition on AlN against SiO2), oxidation; none is tested.

**Standard practice.** A roughness mechanism needs a measured roughness-resistivity link or film morphology (P-7, P-24).

**Strongest reading.** Roughness is one untested possibility; the data do not favour it, and the authors' own earlier data weigh against it for NbN. The paper words it as "could explain", leaves its effect to future work (Sec. III), and builds no conclusion on it (Sec. IV).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Table III; C-003
- **Would settle it:** Resistivity on AlN buffers of differing roughness at fixed thickness, with TEM thickness and grain size.
- **Summary:** Roughness is not linked to the rise and cannot account for the NbN/NbTiN difference.

### E-03: not primarily lattice matching

**Claim (verbatim).** "These results suggest that, for low-temperature deposition, the benefit of an AlN buffer layer does not arise primarily from lattice matching." (Abstract; Sec. III)

**Internal evidence.** The case is D-04: nominally matched and unmatched buffers give equal gains. The buffer textures at 50 nm (C-02) and the superconducting films' structure (C-04) are not shown, and the NbN pair may not share a buffer thickness (C-01).

**Literature.** The lattice-match attribution is common [C-001], [C-002]; [C-005] already argues that a non-ideal AlN buffer helps mainly as a diffusion stop.

**Alternatives.** Local epitaxy on (002) grains present in both buffers; similar NbN (111) growth on any AlN surface by another templating route; the two buffers having similar texture at 50 nm. None is excluded by measurement.

**Standard practice.** Needs buffer texture, film structure and an interface image (P-21, P-22).

**Strongest reading.** For room-temperature growth, the results suggest a long-range (002) template may not be needed; they do not yet show that lattice matching is a minor contributor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Table III; C-001; C-005
- **Would settle it:** Buffers with XRD-verified, strongly different texture, TEM of the NbN/AlN interface, replicated TC.
- **Summary:** The inference rests on textures and film structure that are not shown.

### E-04: consistent with a barrier

**Claim (verbatim).** "the results are consistent with the buffer layer acting as a barrier that suppresses interfacial reactions between the superconducting film and the underlying amorphous silicon dioxide" (Abstract; Sec. III)

**Internal evidence.** The TC gain fading with thickness fits an interface effect. No chemical or structural interface measurement is made, which the paper says it leaves to future work. Rsq at 10 nm is higher with the buffer, not lower as removal of a resistive reacted layer alone would suggest; the paper ascribes this to roughness (E-02, not established).

**Literature.** Filatova [C-008] (abstract) shows PVD TiN scavenging oxygen from SiO2, stopped by a thin Al2O3 layer, so the reaction is plausible for Ti. Angelkort [C-011] was not read beyond its record. Ivry [C-010] relates lower TC to higher Rsq at fixed thickness, the opposite pairing to Table III. [3] itself saw heated films on bare substrates degrade and AlN prevent it [C-003], which this paper does not use.

**Alternatives.** Strain, nitrogen stoichiometry, nucleation and grain structure on a nitride surface would also give interface-weighted, thickness-dependent gains.

**Standard practice.** A mechanism claim normally has a depth-resolved measurement (P-25).

**Strongest reading.** The TC data are compatible with a barrier effect but do not separate it from other interface effects; it remains a hypothesis, as the body text calls it. The claim asserts only that compatibility ("consistent with"; "We hypothesize"; a test left to future work, Sec. III), and the TC gain and its fading with thickness bear it out. The higher sheet resistance does not exclude a barrier acting alongside another effect.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Table III; C-008; C-010
- **Would settle it:** XPS depth profiles or TEM-EELS of 10 nm films with and without buffer.
- **Summary:** Compatible with the TC trend as claimed; the mechanism itself is untested and not specific.

### E-05: thickness trend fits

**Check.** A barrier at the lower interface would matter less in thicker films, and Table III shows that. The sentence claims consistency only; many interface effects share it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent, though not discriminating.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
