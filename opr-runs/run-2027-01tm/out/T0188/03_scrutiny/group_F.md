# Scrutiny, group F: Calculations and topology

### F-01: FM band structure

**Check.** Fig. 6b shows bands at EF near T; no Hubbard U is mentioned and the result was not reproduced here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** Bands cross EF near T in the FM calculation.

### F-02: AFM gap

**Check.** Fig. 6a shows a gap; Li et al. give about 0.16-0.18 eV with a different setup [C-009], comparable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; C-009
- **Summary:** Gap of the expected size.

### F-03: Citation of Weyl prediction

**Claim (verbatim).** "predict that FM MnBi2Te4 with the magnetic easy axis along the c direction is a type-II Weyl semimetal [55]" (p.16)

**Internal evidence.** Attributed to fixed lattice constants.

**Literature.** Zhang et al. use LDA+U (U = 3 eV): FM insulator at (a0, c0); type-II Weyl at 1.005(a0, c0) [C-005]. Read as arXiv version.

**Alternatives.** The published version could differ from the preprint read.

**Standard practice.** P-6.

**Strongest reading.** [55] predicts a type-II Weyl state for a slightly expanded lattice.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Check the published version and reword.
- **Summary:** [55] finds a ferromagnetic insulator at the experimental lattice constants; type-II Weyl only with an expanded lattice.

### F-04: Linear MR and Weyl

**Claim (verbatim).** "is consistent with the Weyl semimetal behavior [57]" (p.17)

**Internal evidence.** The paper adds that linear MR is not uniquely indicative.

**Literature.** A search of the full preprint of [57] finds no treatment of magnetoresistance [C-006].

**Alternatives.** Disorder or surface conduction, as the paper notes.

**Standard practice.** P-5.

**Strongest reading.** [57] predicts orientation-dependent Weyl phases; MR is not a test of them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** A magnetotransport signature computed for this case.
- **Summary:** [57] is a theory of Weyl nodes versus moment direction and says nothing about linear magnetoresistance.

### F-05: DFT support for synthesis effect

**Claim (verbatim).** "revealing that magnetic-field-assisted synthesis can effectively reconfigure the ground-state spin order" (Abstract)

**Internal evidence.** Fig. 6 gives band structures for two imposed orders. No energy comparison or synthesis model is shown.

**Literature.** The paper's own cited value has AFM lowest (B-09).

**Alternatives.** Any route to a ferromagnetic-looking signal is compatible with these bands.

**Standard practice.** P-5.

**Strongest reading.** If MnBi2Te4 were ferromagnetic, this DFT setup would predict a metal with a hole band (F-01). That says nothing about whether field-assisted growth produces that state.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Sec. 2
- **Would settle it:** Total energies of candidate orders with the field-grown structure and defects.
- **Summary:** The calculations impose AFM or FM order; they contain no growth field, no total energies and no defects.

### F-06: Fermi surface differs

**Claim (verbatim).** "the Fermi surface of field-grown MnBi2Te4 differs significantly from that of the zero-field-grown MnBi2Te4, which is supported by DFT calculations" (Conclusions)

**Internal evidence.** Hall sign differs (D-06). The paper states its kF and DFT disagree.

**Literature.** Zero-field comparison frequency is from exfoliated flakes [C-004].

**Alternatives.** Composition or doping difference gives the same sign change.

**Standard practice.** P-5, P-8.

**Strongest reading.** The field-grown crystal has different carriers from the zero-field one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; paper: p.16
- **Would settle it:** Quantum oscillations or ARPES on both crystal types.
- **Summary:** Hole-type Hall response shows a different carrier balance; the oscillation and DFT do not establish the Fermi surface.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
