# Phase 3: Group E, DFT electronic structure

### E-01: Holes go to dz2

**Claim (verbatim).** "the holes introduced by Sr doping are predominantly doped into the Ni-3𝑑𝑧 2 orbital" (Abstract, p.2)

**Internal evidence.** The paper gives 0.92 (dz2) and 1.08 (dx2−y2), total 2.00, the count for Ni3+ per two Ni. It shows no undoped calculation.

**Literature.** Zhang et al. give a dz2 density of 1.86 (0 GPa, Fmmm) to 1.78 (50 GPa) at three electrons per two Ni [C-004]. So dz2 loses about 0.9 of the one electron removed.

**Alternatives.** The split depends on Wannier choice, U, magnetic state and structure; the cross-study comparison is not same-setup.

**Standard practice.** A La3Ni2O7 reference in the same setup (P-16) would be better.

**Strongest reading.** As written, for the δ = 0 virtual-crystal model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8; C-004
- **Summary:** 0.92 against about 1.8 to 1.86 per two Ni in La3Ni2O7 puts most of the one added hole in dz2.

### E-02: Occupation nearly halved

**Check.** Ref. 61 (read as arXiv v4) gives 1.86 to 1.78, so the ratio is 0.49 to 0.52 [C-004]. State the pressure for 0.92 and that it counts two Ni.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.8; C-004
- **Summary:** 0.92 / 1.86 = 0.49.

### E-03: Large gamma pocket

**Claim (verbatim).** "leading to the appearance of a very large γ pocket on the Fermi surface at ambient pressure" (Abstract, p.2)

**Internal evidence.** The lower dz2 band reaches about +0.5 eV at M (Fig. 4a); γ is large in Fig. 4c.

**Literature.** Luo et al. find a small dz2 hole pocket in pressurised La3Ni2O7 [C-005]. That removing one electron would enlarge it strongly is this review's rigid-band expectation, not a statement of that source.

**Alternatives.** Correlations or magnetism could move the band; nonmagnetic DFT+U only.

**Standard practice.** ARPES is not available for these crystals.

**Strongest reading.** As a DFT result, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Summary:** Fig. 4 shows a large M-centred dz2 sheet at ambient pressure.

### E-04: Pocket types

**Claim (verbatim).** "Figure 4c displays the ambient-pressure Fermi surface, which consists of two electron pockets (α and β) and one hole pocket (γ)." (p.7)

**Internal evidence.** The β band is below E_F at Γ and X and above it at M (Fig. 4a), so the sheet around M encloses unoccupied states.

**Literature.** Some works call α and β 'electron pockets' [C-004, C-005]; the paper follows that usage.

**Alternatives.** A naming convention centred on Γ.

**Standard practice.** Name carriers by the sign of the enclosed states.

**Strongest reading.** Three sheets: α around Γ, β and γ around M. No conclusion changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c
- **Would settle it:** Relabel β as hole-like, or state the convention.
- **Summary:** By Fig. 4a the β sheet encloses empty states around M, so it is hole-like.

### E-05: Alpha and beta intact

**Claim (verbatim).** "whereas the α and β pockets stay nearly intact" (Conclusions, p.8)

**Internal evidence.** Fig. 4 shows only La2SrNi2O7.

**Literature.** The dx2−y2 density of La3Ni2O7 in Ref. 61 is about 3 − 1.86 ≈ 1.14 to 1.22 [C-004], against 1.08 here, so some change in α and β is expected; its size depends on the method.

**Alternatives.** Near-rigid behaviour of dx2−y2 sheets is possible.

**Standard practice.** Overlay the undoped Fermi surface from the same setup.

**Strongest reading.** α and β keep their topology.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Same-setup La3Ni2O7 overlay with sheet areas.
- **Summary:** No undoped Fermi surface is shown, and dx2−y2 filling also changes.

### E-06: Crystal-field origin

**Claim (verbatim).** "This enlargement originates from the aliovalent Sr doping, which raises the nominal Ni valence from Ni2.5+ to Ni3+, reduces the Ni cation ionic radius, and consequently shortens the z-axis of the NiO6 octahedra." (p.7)

**Internal evidence.** No calculation varies filling and structure separately. The nominal Ni3+ assumes δ = 0 (A-06).

**Literature.** None cited.

**Alternatives.** Band filling alone; size effect of Sr on the lattice.

**Standard practice.** Two calculations: doped charge at parent structure and parent charge at doped structure.

**Strongest reading.** Removing electrons from dz2 enlarges γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7; paper: Table 1
- **Would settle it:** The two decoupled calculations.
- **Summary:** Hole doping enlarging γ follows from filling; the part due to bond shortening is not separated.

### E-07: Nesting

**Claim (verbatim).** "manifesting as the marked expansion of the γ pocket ， which renders Fermi-surface nesting less favorable" (p.7)

**Internal evidence.** Fig. 4c only; no χ0(q).

**Literature.** Ref. 44 (not opened) is a theory preprint claiming nearly perfect nesting in hole-doped La3Ni2O7.

**Alternatives.** A larger pocket can nest better or worse depending on shape.

**Standard practice.** Lindhard susceptibility with and without doping.

**Strongest reading.** γ is larger.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Would settle it:** χ0(q) for both fillings.
- **Summary:** No susceptibility or nesting analysis is given.

### E-08: Hoppings under pressure

**Check.** Luo et al. give −0.635 eV for La3Ni2O7 under pressure [C-005]. The 25 GPa structure is defined only as ambient structure with "4% strain"; how that maps to 25 GPa should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp.7-8; C-005
- **Summary:** Magnitude is close to the value published for pressurised La3Ni2O7.

### E-09: Doping-site test

**Claim (verbatim).** "The results of different doping sites are provided in the Supplementary Materials, which shows negligible differences" (p.10)

**Internal evidence.** Not supplied.

**Literature.** None.

**Alternatives.** Virtual-crystal averaging also removes disorder effects.

**Standard practice.** Include the comparison.

**Strongest reading.** None available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10
- **Would settle it:** The supplementary calculations.
- **Summary:** The Supplementary Materials are not supplied.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
