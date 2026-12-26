# Group A: Selection rules, tensors and modes

### A-01: PAM selection rule

**Check.** Substituting the helicities into the stated rule gives lphn = +1 for (−1,+1) with N = 1, and lphn = −1 for (+1,−1) with N = −1. Fig. 2a prints the photon labels as "l_phn(i)" and "l_phn(s)" where l_pht is meant, a labelling error that changes nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** Follows from threefold pseudo-angular-momentum conservation.

### A-02: 1LG control spectra

**Claim (verbatim).** "the G phonons in 1LG exhibit Raman signals exclusively under the σ+σ− and σ−σ+ configurations" (p.3, Fig. S1)

**Internal evidence.** Only asserted in the main text; Fig. S1 was not available.

**Literature.** The selection rule itself is established for in-plane E modes under threefold symmetry.

**Alternatives.** Imperfect polarisation optics would show as co-circular leakage, which this control would measure.

**Standard practice.** This is the key instrumental control (P-3, P-9); it is needed at each excitation energy used in Figs. 4 and 5.

**Strongest reading.** The rule is expected to hold; the measurement cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3
- **Would settle it:** Supplementary Fig. S1 with co- and cross-circular spectra at every laser line.
- **Summary:** The control spectra are only in the unavailable supplement.

### A-03: Prior report cited for the control

**Claim (verbatim).** "This observation is fully consistent with PAM conservation and prior reports[38], confirming the validity of our experimental setup for probing phonon chirality." (p.3)

**Internal evidence.** The observation referred to is in Fig. S1, unavailable.

**Literature.** [38] (C-002, abstract read) is a study of monolayer MoS2 excitonic resonances. It states the usual opposite-helicity rule for the E′ mode and reports apparent same-helicity features. It does not report graphene.

**Alternatives.** Not applicable.

**Standard practice.** A same-material reference would be expected.

**Strongest reading.** The general selection rule for a degenerate in-plane mode is supported; a prior graphene report is not supplied by [38].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: p.3
- **Would settle it:** Cite a helicity-resolved Raman measurement of the graphene G mode.
- **Summary:** Ref. [38] is about monolayer MoS2, not graphene.

### A-04: Chiral-phonon Raman tensors

**Check.** The R± combination and the resulting intensities 2|c ± ie|^2 in the two cross-circular channels, with zero co-circular intensity, were recomputed from Eq. 2 and the Jones vectors of p.5 and agree with the paper. The E-mode tensor forms of Eq. 2 were checked by solving the C3 and D3 invariance conditions numerically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4-5, Eq. 2
- **Summary:** Recomputed; consistent with the tabulated C3 and D3 E tensors.

### A-05: DoCP from the tensor elements

**Check.** |c+ie|^2 − |c−ie|^2 = 4 Im(c e*) and the sum is 2(|c|^2+|e|^2), giving Eq. 3. D3 forces e = 0 and so DoCP = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3
- **Summary:** DoCP = 2 Im(c e*)/(|c|^2+|e|^2) recomputed.

### A-06: Localisation of C modes

**Claim (verbatim).** "Due to the absence of C2 symmetry at the twisted interface in t(m+n)LG (unlike t(n+n)LG), the vibrational amplitudes of C phonons are no longer correlated between the mLG and nLG constituents." (p.3, Fig. 1b)

**Internal evidence.** Fig. 1b shows a small layer-3 amplitude in t(2+1) and mirrored amplitudes in t(2+2).

**Literature.** [24] (C-001, full text of the arXiv version) finds C modes mainly localised in the constituents and only weakly affected by the interface coupling, in symmetric and asymmetric stacks alike; in t(2+2) the two bilayer modes combine into a Davydov pair.

**Alternatives.** Frequency mismatch (a monolayer has no shear mode) and the weak interface force constant explain localisation without any symmetry argument.

**Standard practice.** No frequencies or eigenvectors are tabulated (P-10).

**Strongest reading.** In t(2+1), C2,1 is mainly a bilayer mode, and the symmetric pairing seen in t(n+n) is absent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p.3, Fig. 1b
- **Would settle it:** Show the linear-chain eigenvectors for t(2+1) and t(2+2) with frequencies.
- **Summary:** Localisation comes from weak interface coupling and unequal constituents, not from C2 loss as such.

### A-07: Model reproduces 1LG response

**Claim (verbatim).** "These results reproduce the experimental HRRS behavior shown in Supplementary Fig. S1 and validate the proposed theoretical framework for chiral phonons." (p.5)

**Internal evidence.** The 1:1:0:0 ratio is correct for E2g in D6h; the experiment it is compared with is in Fig. S1.

**Literature.** Standard.

**Alternatives.** The same ratio follows from angular-momentum conservation without the model.

**Standard practice.** An asymmetric-stack prediction with independently computed c and e would test more.

**Strongest reading.** The model gives the standard 1LG ratio.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** Fig. S1.
- **Summary:** Compared data are not available; a symmetry rule alone is a weak validation.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-05
- Registry changes made in this phase: none
