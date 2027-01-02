# Review of "Electronic structure of Sn(1-x)Mn(x)Te semiconducting solid solution: a resonant photoemission study"

| | |
|---|---|
| Paper | arXiv:2601.05061v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resonant photoemission from filed surfaces of Sn0.9Mn0.1Te, with SnTe as a reference, to locate Mn 3d states and to assess how Mn changes the host valence band. The resonance itself is well shown: features near 4 and 7 eV grow across the Mn 3p-3d threshold, the SnTe control does not, and the three constant-initial-state scans follow Fano profiles. The measured alloy spectrum off resonance also differs from SnTe. The largest problem is the last step: no quantity bearing on effective mass, band dispersion or hole-band degeneracy is measured or calculated, yet the abstract says the observed renormalization certainly influences the effective mass. Two statements about the difference spectra are also stronger than Fig. 4: the 4 eV maximum is not dominant in the Mn difference spectrum, and the two difference spectra do not agree near 7 eV.

**In plain language.** The experiment shows where the manganese electrons sit in energy. It also shows that the spectrum of the manganese-containing crystal looks different from that of the pure one. It does not measure how heavy the charge carriers are, so it cannot say that manganese changes that.

## 2. What the paper establishes

- Resonant growth of intensity near 7 and 4 eV in the alloy (C-01), absent in the SnTe control (C-02), and resonance profiles at three energies (C-05, C-06).
- A smaller Fano asymmetry q for the 4 eV states than for the deeper ones (C-08).
- Mn-related resonant intensity reaching the valence-band edge (D-02), maxima near 4 and 7.3 eV (D-05) and broad weight from 7 to 11 eV (D-04).
- Off resonance, the alloy's main 6.4 eV SnTe peak appears near 7.0 eV (E-03) and the upper structure is broader (E-04).
- The Fig. 4a difference spectrum is arithmetically consistent with its parent curves (B-03), and a host crystal was measured as a control.
- The background statements checked against opened sources hold (A-01, A-02, A-03, A-05, A-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Effective mass is not addressed by these measurements (E-10, E-11)

The spectra are angle-integrated EDCs and CIS scans at 0.2 eV resolution on filed surfaces (pp. 3, 5). They give no dispersion or curvature, and the paper presents no transport data or calculation of its own. The abstract nevertheless says the renormalization "certainly influences" the electron effective mass (E-10), and the Summary adds dispersion and hole-band degeneracy (E-11, Major). The body (p. 10) says more cautiously that an influence "can be expected". References 6 and 7 discuss a Mn-induced band convergence and a larger hole mass from transport and DFT [C-001, C-002], so a change of mass is plausible; this paper's data do not show it. Angle-resolved photoemission, or transport on the same crystals, would settle it.

### 3.2 Major

#### I-2: The 4 eV maximum is not dominant in the spectrum the abstract defines (D-03)

The abstract defines the Mn 3d contribution as the on- minus off-resonance difference (Fig. 4a) and says it has a dominant maximum at 4 eV. In Fig. 4a the maxima near 3.9 and 7.3 eV have equal height within about 5 % (digitized). The text on p. 7 calls both main maxima. A 4 eV maximum is dominant only in the alloy-minus-SnTe difference (Fig. 4b). The authors can read "dominant" as referring to the screened part above 6 eV binding energy only, which the abstract does not say. Integrated weights from Fig. 4a would settle it.

![Panels a and b of Fig. 4](figures/fig4ab.png)

*What to look at: in (a), the two maxima of the red curve have equal height; in (b), 4 eV dominates. From Fig. 4 of Guziewicz et al., arXiv:2601.05061v1; cropped to panels (a) and (b).*

#### I-3: Renormalization of host states is not isolated from other causes (E-05, E-08, E-09)

The 48 eV spectra of alloy and host clearly differ. The paper reads this as host states renormalized by Mn. Its reply that Mn emission is negligible at 48 eV holds well for the 4 eV state, and the resonant residual for the deeper states is only about 3 % of the Fano maximum. What is not checked is surface condition, second phases, energy alignment and direct Mn-derived weight. The measured line shape differs; that this is a renormalization of Sn5p and Te5p states that certainly changes the upper band is not shown. Verified-clean surfaces, several off-resonance energies and a calculated alloy spectrum would settle it.

## 4. Minor and cosmetic points

- A-07: what is new relative to reference 8, earlier work on the same composition, is not stated.
- B-02: surface cleanliness is asserted only.
- C-07, D-01: 48 eV is the Fano minimum for the 4 eV state (47.9 eV) but not for 7.5 and 9 eV (about 46.4 eV); the residual is about 3 % of the maximum.
- E-01: the Summary says both difference spectra show similar features at the edge, 4 and 7 eV. The edge and 4 eV agree; at 7 eV Fig. 4a peaks (7.3 eV) while Fig. 4b is rising from a minimum at 6.2 eV. The paper's own description of Fig. 4b (pp. 9-10) is accurate.
- E-07: the assignment of the peak near 11 eV to Te 5s, moved from 12.5 eV, is not supported by any test; neither the abstract nor the Summary relies on it.
- C-10: the 0.45 eV shift and broadening carry no uncertainty.
- C-03, C-09, D-06, D-07: rest on sources not opened; D-06 also shows no model spectrum.
- D-08, E-02, E-06: consistent with the interpretation but not decisive.
- E-12: "might be important" is too vague to test.
- A-04 (cosmetic): thermal conductivity does not set the Seebeck coefficient.
- C-04 (cosmetic): "Sn5p states located between 6 and 8 eV" should read Sn5s.
- Not claims: the arrows in Fig. 2a are near 4, 7 and 10 eV although the text ties the CIS energies 4, 7.5 and 9 eV to them; two CIS scans end at 56 eV, short of the quoted 58 eV.

## 6. References

References 6 and 7 support their use [C-001, C-002], as do the TCI sources read as arXiv versions [C-004, C-005]. Reference 1 carries a published correction (doi:10.1038/ncomms2844), not opened; the claim it supports (A-01) also rests on reference 2. References 8, 15 and 17 could not be read, so the CI comparison, the satellite assignment and the reading of q are unchecked.

## 7. Methods

A direct resonance scan and a host control are sound choices. Gaps: no composition, phase or surface check; no fit uncertainties; no scaling rule for the between-sample subtraction; angle-integrated data used for statements about dispersion and mass; no data statement or replication.

## 8. What would settle the open questions

1. Angle-resolved photoemission, or transport on the same crystals (smallest set for the Critical finding).
2. Integrated weights and the scaling rule for Fig. 4, with an SnTe 51 − 48 eV control.
3. Core-level scans, composition and diffraction on the measured crystals.
4. Off-resonance spectra near 46.5 eV.
5. Fit uncertainties, and a statement of what is new relative to reference 8.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-02: Mn 3d contribution at the VB edge | established |
| D-03: dominant maximum at 4 eV | established in part |
| D-04: wide structure from 7 to 11 eV | established |
| E-05: strong renormalization of Sn5p and Te5p states | established in part |
| E-09: influence on the upper valence band shape | established in part |
| E-10: influence on effective mass | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SnTe as a topological crystalline insulator | 1 | Supported | none | High |
| A-02 | Mn alloying improves Seebeck and ZT | 1 | Supported | none | High |
| A-03 | SnTe and PbTe band offset and thermal conductivity | 1 | Supported | none | Medium |
| A-04 | Cause of the low Seebeck coefficient | 1 | Partially Supported | Cosmetic | Medium |
| A-05 | Report of Mn alloying benefit | 1 | Supported | none | High |
| A-06 | Reported ZT of 1.3 | 1 | Supported | none | High |
| A-07 | Extent of earlier photoemission work | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Crystal growth | 1 | Supported | none | Medium |
| B-02 | Surface cleanliness | 1 | Unsupported | Minor | Medium |
| B-03 | Normalization and background | 1 | Supported | none | Medium |
| B-04 | Fano line shape | 1 | Supported | none | High |
| C-01 | Resonant growth of the 7 and 4 eV features | 1 | Supported | none | High |
| C-02 | SnTe control | 1 | Supported | none | Medium |
| C-03 | Cross sections of host states | 1 | Cannot Evaluate | Minor | Low |
| C-04 | Assignment of the SnTe features | 1 | Contradicted | Cosmetic | High |
| C-05 | CIS resonance profiles | 1 | Supported | none | High |
| C-06 | Quality of the Fano fits | 1 | Supported | none | Medium |
| C-07 | Choice of on- and off-resonance energies | 1 | Partially Supported | Minor | High |
| C-08 | Smaller q at 4 eV | 1 | Supported | none | Medium |
| C-09 | Origin of the smaller q | 2 | Cannot Evaluate | Minor | Low |
| C-10 | Shift and broadening at 4 eV | 2 | Partially Supported | Minor | Medium |
| D-01 | Vanishing Mn emission at antiresonance | 1 | Partially Supported | Minor | High |
| D-02 | Mn 3d weight at the valence-band edge | 2 | Supported | none | Medium |
| D-03 | A single dominant maximum at 4 eV | 2 | Partially Supported | Major | Medium |
| D-04 | Broad structure from 7 to 11 eV | 2 | Supported | none | Medium |
| D-05 | Features of the difference spectrum | 1 | Supported | none | Medium |
| D-06 | Agreement with a CI calculation | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Satellite assignment of the deep part | 2 | Cannot Evaluate | Minor | Low |
| D-08 | Fano parameters and the CI picture | 2 | Partially Supported | Minor | Medium |
| E-01 | Agreement of the two difference spectra | 2 | Partially Supported | Minor | High |
| E-02 | What the 48 eV spectra contain | 2 | Partially Supported | Minor | Medium |
| E-03 | Shift of the 6.4 eV peak | 2 | Supported | none | Medium |
| E-04 | Broader 2 eV structure | 1 | Supported | none | Medium |
| E-05 | Renormalization of Sn5p and Te5p states | 2 | Partially Supported | Major | Medium |
| E-06 | Enhanced edge intensity | 2 | Partially Supported | Minor | Medium |
| E-07 | Nature of the 10 to 12 eV structure | 2 | Unsupported | Minor | Medium |
| E-08 | Modification across the whole valence band | 2 | Partially Supported | Major | Medium |
| E-09 | Shape of the upper valence band | 2 | Partially Supported | Major | Medium |
| E-10 | Influence on effective mass | 3 | Unsupported | Critical | High |
| E-11 | Dispersion and degeneracy from deep Mn states | 3 | Unsupported | Major | High |
| E-12 | Importance of the results | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tan et al., J. Am. Chem. Soc. 137, 11507 (2015) | full_text | confirmed |
| C-002 | Wu et al., Energy Environ. Sci. 8, 3298 (2015) | full_text | confirmed |
| C-003 | Zhou et al., Phys. Chem. Chem. Phys. 16, 20741 (2014) | metadata | unverified |
| C-004 | Hsieh et al., Nat. Commun. 3, 982 (2012) | full_text | confirmed |
| C-005 | Tanaka et al., Nat. Phys. 8, 800 (2012) | full_text | confirmed |
| C-006 | Nadolny et al., Acta Phys. Pol. A 94, 454 (1998) | metadata | unverified |
| C-007 | Orlowski et al., Surf. Sci. 507-510, 155 (2002) | metadata | unverified |
| C-008 | Ueda et al., J. Phys.: Condens. Matter 6, 8607 (1994) | none | unverified |
| C-009 | Davis, Phys. Rev. B 25, 2912 (1982) | metadata | unverified |
| C-010 | Yeh and Lindau, At. Data Nucl. Data Tables 32, 1 (1985) | metadata | unverified |
| C-011 | Kemeny and Cardona, J. Phys. C 9, 1361 (1976) | metadata | unverified |
| C-012 | Fano, Phys. Rev. 124, 1866 (1961) | metadata | unverified |
| C-013 | Ley et al., Phys. Rev. B 35, 2839 (1987) | metadata | unverified |
| C-014 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | metadata | unverified |

## Appendix C: Limits of this review

- References 8, 9, 13, 14, 15, 16 and 17 and the Fano paper were not read; reference 4 was not read, and its numbers were checked against the introduction of reference 6. The publisher of reference 8 is outside this session's network settings.
- References 1, 2 were read as arXiv versions; 6 and 7 as repository manuscripts.
- Values from figures were digitized from the images embedded in the PDF (Fig. 4 is only 917 × 515 pixels) or read by eye; ratios carry about ±0.05.
- Ad hoc checklist items are unverified judgement.
- No raw data were available.
