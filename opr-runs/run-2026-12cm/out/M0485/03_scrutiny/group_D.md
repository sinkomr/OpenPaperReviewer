# Phase 3: Group D, Circular dichroism and Berry curvature

### D-01: Geometry reduces geometric dichroism

**Claim (verbatim).** "the symmetry-controlled geometry used here is designed to minimize these contributions, particularly at Γ̄" (p. 12; p. 11)

**Internal evidence.** Light lies in the Γ̄-M̄ mirror plane and cuts are along Γ̄-K̄; at Γ̄ this is normal emission.

**Literature.** Cho et al. use the crystal mirror as the experimental mirror [C-004]; Di Sante et al. measure at Γ for the same reason, in a paramagnetic state [C-002].

**Alternatives.** In the magnetized state with moments along c, a vertical mirror reverses the magnetization and is no longer a symmetry, so the cancellation applies only to the nonmagnetic part. Also, mirror symmetry constrains the dichroism but does not remove helicity-induced spin polarization (D-05).

**Standard practice.** Spin-integrated dichroism at Γ̄, which would show the size of any remaining term, is not reported (P-13).

**Strongest reading.** The geometry suppresses the nonmagnetic orbital-geometric part of spin-integrated dichroism at Γ̄.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 11-12; C-002, C-004
- **Would settle it:** Report the spin-integrated C+ − C− spectrum at Γ̄.
- **Summary:** Valid for the nonmagnetic part only; not for helicity-induced spin polarization.

### D-02: Helicity reversal of the spin response

**Claim (verbatim).** "A pronounced reversal of the spin-dependent response is observed upon reversing the photon helicity." (p. 12, Fig. 4b,c; abstract)

**Internal evidence.** Fig. 4c: at -1.2 eV the σz asymmetry is about +7 % with C+ and -6.5 % with C−, coherent over several tenths of an eV; the sign does reverse. Fig. 4b, for the same states, reads +53 % and -65 % at Γ̄ (colour bar ±70 %), about 8 to 10 times larger (7.6 for C+, 10 for C−). Neither panel states whether a Sherman function was applied. If 4b is Sherman-corrected and 4c is raw, S ≈ 0.10-0.13 would be needed; the VESPA design paper uses S = 0.5 [C-009], which would give about 13-14 % from 4c. S during these measurements is not stated. A background subtraction would also raise the values, but reaching 53-65 % from 4c would mean removing about 85-90 % of the counts; none is described. The text (p. 12) states no magnitude, so the sign reversal does not depend on which panel is right.

**Literature.** Helicity-odd spin polarization is reported by Di Sante et al. [C-002].

**Alternatives.** Polarimeter asymmetry does not reverse with helicity, so it does not explain the reversal.

**Standard practice.** State S, corrections and errors, and give one scale for both panels (P-2, P-5, P-10).

**Strongest reading.** The spin asymmetry at Γ̄ near -1.2 eV reverses with helicity; its size is not determined by the paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-009
- **Would settle it:** Sherman function, processing recipe and Fig. 4b recomputed from the same counts as Fig. 4c.
- **Summary:** The reversal is visible; its stated magnitude is inconsistent between two panels by a factor of about 8 to 10.

### D-03: Fig. S4b as the underlying data

**Claim (verbatim).** "These spectra provide the underlying spin- and helicity-resolved data used to obtain the spin-polarization maps and spin-resolved EDCs shown in Fig. 4b,c." (Fig. S4 caption)

**Internal evidence.** The four grey maps have no grey-scale bar or normalization, and each reaches full black, as separately scaled images would. Taken on a common scale they would give an asymmetry of about -15 % (C+) at -1.7 eV, where Fig. 4b,c show about zero; with separate scales the absolute asymmetry is undetermined. The noise of the two spin channels of one helicity is anticorrelated (about -0.7 in the binned pixels), as expected if the channels were reconstructed from total intensity and asymmetry, not raw counts. Both momentum ends are labelled K̄.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Raw counts or a common, labelled scale would allow Fig. 4b,c to be rebuilt (P-5).

**Strongest reading.** The maps show the helicity-exchanged pattern (C+ up resembles C− down).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b
- **Would settle it:** Publish the four arrays in counts with their normalization.
- **Summary:** Without a grey scale the panels cannot be used to check Fig. 4b,c.

### D-04: Calculated Berry curvature in that energy range

**Check.** Fig. 4d,e show nonzero Berry curvature on many bands between -1 and -2 eV. The colour bars have no units, and this is the charge Berry curvature, not the spin Berry curvature (see D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the calculation as stated.

### D-05: Consistency with finite spin Berry curvature

**Claim (verbatim).** "a helicity-dependent spin response consistent with a finite spin Berry curvature" (Abstract; pp. 4, 12)

**Internal evidence.** The evidence is the helicity reversal (D-02). No spin Berry curvature is calculated anywhere, for any band; Figs. 4d,e and S5 give the ordinary Berry curvature only. No state in the calculation is identified with the -1.2 eV feature, and no predicted sign or size is compared with the data.

**Literature.** Di Sante et al. attribute such a signal to spin Berry curvature together with a calculated spin Berry curvature for the identified band [C-002]. Schüler et al. propose spin-resolved dichroism for two-dimensional spin-Chern systems [C-003]; that the conditions carry over to this many-band ferromagnet is not argued.

**Alternatives.** Circularly polarized light produces spin-polarized photoelectrons from nonmagnetic solids through spin-orbit coupling, with sign set by helicity (Fano effect), also observed in ferromagnets [C-005, C-007]. Interference between the s and p matrix elements can set the measured spin direction; Dil's worked case (a topological surface state, normal-incidence circular light, free-electron final state) gives ± the surface normal [C-006]. None of these predicts the size for this material and geometry, but nothing in the paper separates this mechanism from a spin Berry curvature. A mirror-plane geometry does not remove it.

**Standard practice.** At minimum: a calculated spin Berry curvature of the measured bands, and ideally a photoemission calculation or photon-energy dependence showing that the signal follows it (P-4, P-11, P-12).

**Strongest reading.** A helicity-dependent spin response of the type that has been associated with spin Berry curvature was observed. It would also be expected with no spin Berry curvature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002, C-005, C-006, C-007
- **Would settle it:** Computed spin Berry curvature and one-step photoemission spin asymmetry for these states, plus photon-energy dependence of the asymmetry.
- **Summary:** The observation does not discriminate spin Berry curvature from ordinary helicity-induced spin polarization, and none is calculated.

### D-06: Suggestion of local topological character

**Claim (verbatim).** "and suggestive of local topological character" (Abstract; pp. 4, 12)

**Internal evidence.** Inferred from D-05. The text calls the probed features "split hole-like states near Γ̄" (p. 11), but no invariant, spin Berry curvature, gap or calculated band is identified for them. Nonzero Berry curvature appears on a large fraction of bands in Fig. 4d,e; by itself it is common in multiband ferromagnets and does not mark topological character.

**Literature.** Di Sante et al. tie their topological statement to an identified spin-orbit gap in a kagome band structure [C-002].

**Alternatives.** As D-05.

**Standard practice.** A tier-3 statement needs an identified band feature and calculated quantity (P-6, P-12). The paper says the data are not a quantitative determination; its wording remains "suggestive".

**Strongest reading.** None beyond D-02 and D-04.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4, p. 12; C-002
- **Would settle it:** Identify the band crossing or gap, compute its spin Berry curvature and compare with the data.
- **Summary:** No topological feature of the probed states is identified.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
