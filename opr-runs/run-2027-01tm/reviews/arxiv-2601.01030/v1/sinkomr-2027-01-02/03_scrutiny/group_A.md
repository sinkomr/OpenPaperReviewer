# Phase 3: Group A, Samples and electronic structure

### A-01: Source of the Fermi level

**Claim (verbatim).** "angle-resolved photoemission spectroscopy (ARPES) [28] revealed that the Fermi energy 𝜖F is located 15 meV above the bottom of the bulk conduction band" (p. 2, Samples)

**Internal evidence.** The number is asserted. The same ε_F is used on p. 4 to compute P_s = 0.3%, which scales as 1/ε_F.

**Literature.** Ref. [28] (read as arXiv:1209.1016v1) studies the orbital texture of the surface states and states no Fermi level of 15 meV [C-003]. The 15 meV figure appears in the supplement of Ref. [26] as a limit, E_F "less than 15 meV" above the band edge, derived from n_bulk < 5e17 cm^-3 [C-001]. Ref. [27] reports for films grown directly on Al2O3 a surface E_F about 0.33 eV above the Dirac point with the conduction band occupied near the surface [C-002].

**Alternatives.** The published version of Ref. [28], not opened, could report this number; the preprint does not. The paper itself cites Ref. [26] for ε_F on p. 4.

**Standard practice.** A Fermi level used in a quantitative estimate should be traced to a measurement of it (P-9, P-10).

**Strongest reading.** Transport on comparable films bounds the bulk Fermi level below about 15 meV from the band edge [C-001].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001; C-003; C-002
- **Would settle it:** A measured ε_F for these films (ARPES on the same growth, or Hall density with the band model).
- **Summary:** The ARPES attribution is not borne out by the preprint of Ref. [28]; 15 meV is a transport upper bound in Ref. [26], which the paper cites on p. 4.

### A-02: Fermi level above the Dirac point

**Claim (verbatim).** "corresponding to about 0.4 eV above the TSS Dirac point" (p. 2, Samples)

**Internal evidence.** Fig. 2f, read at 300 dpi, shows the crossing at E − E_F ≈ −0.33 ± 0.03 eV. Ref. [27] gives 0.33 eV for films on Al2O3 [C-002].

**Literature.** See C-002.

**Alternatives.** Aging or a different cap could shift E_F between samples; the panel shown is described as from identical samples.

**Standard practice.** P-9: one value per quantity.

**Strongest reading.** E_F lies roughly 0.33 eV above the Dirac point.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f; C-002
- **Would settle it:** State the measured E_F − E_D for the films used.
- **Summary:** The paper's own Fig. 2f puts the Dirac point about 0.33 eV below E_F, and 0.4 eV is not consistent with a 15 meV band-edge offset.

### A-03: TSS vanish above 7% In

**Check.** Brahlek gives a transition at x ≈ 3–7% [C-004], Wu x ≈ 0.06 [C-005], Heide x ≈ 7–10% with full disappearance near 20% [C-006]. The threshold "> 7%" is a fair summary, with the caveat that it is not sharp.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Summary:** The cited works place the topological transition between about 3% and 10%, with surface-state features gone by 20%.

### A-04: ARPES shows gap opening

**Claim (verbatim).** "previous ARPES measurements on samples from the same batch [25] confirm that the TSS bandgap opens for 𝑟 > 7% [Fig. 2(f)-(j)]" (p. 3, Impact of r)

**Internal evidence.** In Fig. 2h–j the Dirac-cone intensity weakens and is absent at 10% and 20%; no gap edge can be read from the images.

**Literature.** Heide et al. (preprint) assign the transition to x ≈ 7–10% [C-006]. Same-batch provenance is not stated in the preprint read.

**Alternatives.** Intensity loss from matrix elements or disorder broadening.

**Standard practice.** P-9.

**Strongest reading.** The surface-state features in ARPES weaken with r and are not visible from 10% on.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f-j; C-006
- **Would settle it:** Energy distribution curves at k = 0 for each r.
- **Summary:** The reproduced panels show the Dirac-like intensity fading at 10–20%; they do not resolve a gap.

### A-05: THz Hall consistency

**Check.** No data in the main text. That r changes the carrier density matters for C-claims and E-08.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Supplemental Section I.
- **Summary:** The data are in supplementary material that was not supplied.

### A-06: Films thinner than 50 nm

**Check.** The sample list (10–50 QL) matches the statement. Whether this suffices to suppress LIA is tested separately in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** All films are at most 50 QL, about 48 nm.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
