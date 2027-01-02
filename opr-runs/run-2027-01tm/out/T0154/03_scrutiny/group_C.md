# Group C

### C-01: Spin-orbit gap at Γ in bulk DFT

**Check.** Fig. 1b,c shows an inverted gap of roughly 0.1 eV at Γ near E_F in both phases, as Li et al. also calculate [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c; C-001
- **Summary:** Matches independent calculation.

### C-02: AFM order opens a 100 meV gap at Γ in the surface calculation

**Claim (verbatim).** "The results show that the onset of AFM order induces a 100 meV gap at the Γ point near the experimental EF" (Sec. II, p. 9)

**Internal evidence.** Fig. 4d shows a light region at Γ from roughly −90 to −230 meV that is absent in Fig. 4b, near the arrow at about −140 meV; its size is of order 100 meV. 'Near the experimental E_F' needs an energy shift. The paper says the DFT needs a rigid shift for hole doping (p. 7) and quotes about 180 meV from ARPES (p. 3). Calculation: −140 + 180 = +40 meV, near E_F.

**Literature.** Li et al. find an ARPES shift of about 0.18 eV [C-001].

**Alternatives.** The difference between panels may partly reflect how the PM phase was modelled, which is not described.

**Standard practice.** Stating the shift on the figure and the PM treatment would help.

**Strongest reading.** As written: the calculation gains a gap at Γ with AFM order. It is local in momentum and does not by itself give a gap in the density of states; that bears on D-03, not on this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d, pp. 3, 7; C-001
- **Summary:** Gap at Γ is visible; the paper's quoted shift puts it near E_F.

### C-03: Bulk M-point states overlap the Γ gap

**Check.** Fig. 4a,c and 1b,c show states near M down to about E_F. Cuono et al. find EuSn2As2 semimetallic in GGA+U but gapped with a hybrid functional, in a ferromagnetic configuration with U = 7 eV rather than the paper's PM or AFM-b [C-004]; Li et al. report a continuous gap [C-001]. The statement is correct for this calculation and may be a functional artefact, which the paper partly acknowledges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c, Fig. 4; C-004
- **Summary:** True of the calculation shown; functional-dependent.

### C-04: Van Hove peak corresponds to the dI/dV peak

**Claim (verbatim).** "Furthermore, the calculations reveal a high DOS immediately above the gap, arising from a van Hove-like singularity at Γ. This feature directly corresponds to the gap-peak structure observed in the dI/dV spectra." (Sec. II, p. 9)

**Internal evidence.** Flat bands above the Γ gap are visible in Fig. 4d near −70 meV. The dI/dV peak is near +30 meV, so the correspondence needs a shift of about +0.1 eV. With the roughly 180 meV the paper quotes from ARPES (p. 3) the band lands near +110 meV, about 80 meV high. No integrated DOS shows that a peak survives momentum averaging.

**Literature.** No outside source bears on it.

**Alternatives.** Other flat bands or local states could give the peak.

**Standard practice.** Integrated DOS with stated alignment (P-15).

**Strongest reading.** The calculation has a flat band edge that could contribute to a peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 3a
- **Would settle it:** Integrated DOS compared with the spectrum.
- **Summary:** No integrated DOS or applied alignment shows the correspondence.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: C-02 set to not headline: the abstract depends on D-03, which C-02 supports
