# Review of "Valence band, electron correlation, and possible temperature dependent change in the electronic structure near E_F of a candidate of ambient-pressure nickelate superconductors Sr3Ni2O5Cl2"

| | |
|---|---|
| Paper | arXiv:2611.30088, v1 (published as J. Phys. Soc. Jpn. 95, 124711; the published text was not read) |
| Notices on the paper | none found (arXiv listing and Crossref) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports photoemission from Sr3Ni2O5Cl2, compares the valence band with DFT and DFT+U, and follows the spectrum near the Fermi level from 10 to 300 K. The measured spectra, the very low weight at EF, the better match of DFT+U than DFT, and a clear, reversible temperature dependence stand. The value of U is less firm than the summary states, and the link to the superconductivity prediction compares different quantities. Most important, the case for a change in electronic structure rests on a broadening model that has no energy shift: the raw spectra are offset by up to about 28 meV, more than that model reproduces, and allowing a shift removes much of the mismatch.

**In plain language.** The authors shone light on a new nickel compound and measured the electrons that came out, to see how they are arranged. The basic measurements look usable. The paper suggests that something changes inside the material as it warms; much of what it sees could also come from the whole spectrum sliding slightly in energy, which was not tested.

## 2. What the paper establishes

- Ref. [12]'s synthesis, structure and transport are reported in line with its preprint (A-01, A-02).
- At 75 eV there are features near 0.2, 0.5, 1.7, 2.9 and 4.3 eV and very little weight at EF (B-01, B-02); the 0.5 eV peak and low EF weight also appear in hard x-ray data.
- In the calculation, Ni t2g is the largest Ni 3d part of the 0.5 eV peak, which is mixed with O 2p and some 3z2-r2 (B-04).
- The 0.2 eV shoulder is reasonably assigned, within the calculation, to 3z2-r2 (B-05), and Cl p weight sits mainly at 2–3 eV (B-07).
- DFT+U matches the near-EF shape better than DFT (C-01).
- The near-EF spectra change markedly with temperature and recover on cooling (A-03, D-01). Showing a return scan is good practice.
- The paper rightly declines to call the change a pseudogap (D-02), and a width-only Gaussian model does not fit the 300 K data (D-04, D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A rigid energy shift is not considered (D-05)

The inference of a changed electronic structure follows from the failure of Gaussian broadening, but that model cannot move the spectrum in energy. In Fig. 3(b), at equal intensity between about 40 and 100 meV, the 300 K curve sits about 28 meV (±3, reading error) deeper than the 10 K curve, with 5, 12 and 20 meV at 50, 100 and 200 K. Part of this is expected from the Fermi function and broadening, which the paper's model includes; in Fig. 4 the data remain about 13–18 meV deeper than the 150 meV model. Re-fitting the digitised Fig. 4 with a shift of about 20 meV lowers the largest mismatch near EF (−0.1 to 0.15 eV) from 22 to 7.5 image pixels; over a wider window the improvement is smaller and part of the mismatch remains (05_methods, Topic 4). A chemical-potential movement or a surface effect could produce a shift; neither is tested. The data leave a change of line shape open but do not require it.

![Data digitised from Fig. 4 with width-only and shifted models](figures/fig4_shift_refit.png)

*Green: width-only model at 150 meV; black: the wider-window fit (191 meV width, 14 meV shift), which still leaves residuals up to 17 pixels; lower panel: residuals. Data from Fig. 4 of Goban et al., arXiv:2611.30088v1, digitised and redrawn with model curves added by this review.*

#### I-2: U is an estimate within a model, not a measured value (C-02)

The paper gives 3 ±1 eV on p.4 and calls it an estimation in the abstract, but the summary calls it the experimental value. The comparison is by eye. Against the 75 eV curve's peak (0.51 eV), U = 2 and 3 eV do about equally (0.46 and 0.58 eV); the paper's guide line near 0.55 eV favours 3. The peak moves about 0.14 eV per eV of U, so aligning the calculated Fermi level with a non-metallic sample matters at the level of 0.7 eV in U per 0.1 eV, and no magnetic state is stated. "Roughly 2–3 eV in this DFT+U scheme" is what the figure supports.

#### I-3: The link to the superconductivity prediction (C-03, C-05)

The U = 3 eV of ref. [9] is the Hubbard parameter of a FLEX calculation on bands without +U, not a DFT+U value [C-002]. No orbital occupancy is extracted from the data, so the spectra do not test the near-half filling computed in [9].

## 4. Minor and cosmetic points

- Nothing measured marks an ordered phase: only 300 K is modelled, the offsets grow smoothly through 200 K, the kink in [12] is faint and [29] concerns a metallic compound. The paper words this as "might" and says the data are limited (D-06).
- The bands of ref. [9] match the gross valence-band structure; near EF the paper itself needs +U, which they lack (C-04).
- The abstract and summary give 0.6 eV for the peak that the figures and body put at 0.5 eV (B-03).
- Sr3252 (Ni3+) is hole doped, not electron doped, relative to La3Ni2O7 (Ni2.5+) (C-07).
- A, C and D are not clearly reproduced in the hard x-ray spectrum (A-04).
- Attribution of the 5.4 eV hard x-ray structure to Ni 4s needs a simulation including Sr states (B-06).
- The reasons given for the deeper 3z2-r2 level are not shown, and the 50 meV La3Ni2O7 value has no citation (C-06).
- "Sr3253" on p.3; "Ni 4s" in text, "Ni 3s" in the Fig. 1 caption; "2.0 eV" for the 1.7 eV structure.
- Reference list: [22] is Nature Communications; [25] author is "Matthew"; "Lidau" for Lindau; "Narure"; [9] is 2025; [23] repeats [10] and is uncited.

## 6. References

Refs. [22], [28], [29] and [25] support their use. [12] supports structure and transport in part (preprint read). [9] supports the prediction but not the equivalence of U values. [20] supports its use in part (abstract). [24] could not be checked for the 1.5 eV value.

## 7. Methods

Three probing depths and energies, several U values and a temperature-cycle check are strengths. Gaps: no characterisation or air-handling statement for the measured material; no temperature reference for EF or test for shifts; no uncertainties or data statement; no hard x-ray simulation.

## 8. What would settle the open questions

1. **(resolves I-1; bears on D-06)** Positions of a core level and of peak B against temperature, with a photon-flux test and a metal reference.
2. Fit of Fig. 4-type models with width, shift and scale at every temperature, on a fine grid through 200 K.
3. Cross-section-weighted orbital integrals for peaks A and B.
4. A fit for U with energy offset free and the magnetic state stated.
5. Diffraction or composition of the measured batch and its handling.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: peak B mainly Ni t2g | established |
| B-05: shoulder A is 3z2-r2 | established |
| C-01: DFT+U better than DFT | established |
| C-02: experimental value of U | established in part |
| D-01: marked temperature dependence | established |
| D-04: not Gaussian broadening alone | established |
| D-05: change in electronic structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystals, tetragonal | 1 | Supported | none | High |
| A-02 | transport of [12] | 1 | Supported | none | Medium |
| A-03 | no degradation | 1 | Supported | none | High |
| A-04 | bulk states | 1 | Partially Supported | Minor | Medium |
| B-01 | valence structures | 1 | Supported | none | High |
| B-02 | low weight at EF | 1 | Supported | none | High |
| B-03 | peak at 0.6 eV | 1 | Contradicted | Minor | Medium |
| B-04 | B mainly t2g | 2 | Supported | none | Medium |
| B-05 | A is 3z2-r2 | 2 | Supported | none | Medium |
| B-06 | F is Ni 4s | 2 | Unsupported | Minor | Medium |
| B-07 | Cl p in C, D | 1 | Supported | none | Medium |
| C-01 | DFT+U better | 1 | Supported | none | Medium |
| C-02 | experimental U | 2 | Partially Supported | Major | Medium |
| C-03 | supports U of [9] | 2 | Unsupported | Major | High |
| C-04 | theory explains spectra | 2 | Partially Supported | Minor | Medium |
| C-05 | filling supported | 2 | Unsupported | Major | Medium |
| C-06 | why deeper | 2 | Unsupported | Minor | Medium |
| C-07 | electron doping | 1 | Contradicted | Minor | High |
| D-01 | T dependence | 1 | Supported | none | High |
| D-02 | broadening raises EF weight | 1 | Supported | none | High |
| D-03 | gold broadening | 1 | Supported | none | Medium |
| D-04 | not broadening alone | 2 | Supported | none | Medium |
| D-05 | electronic structure change | 2 | Partially Supported | Major | Medium |
| D-06 | ordered phase | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yamane et al. [12] (preprint read) | full_text | confirmed |
| C-002 | Ochi et al. [9] (preprint read) | full_text | confirmed |
| C-003 | Yang et al. [22] (preprint read) | full_text | confirmed |
| C-004 | Yokoya et al. [28] | abstract | confirmed |
| C-005 | Liu et al. [29] (preprint read) | full_text | confirmed |
| C-006 | Takegami et al. [20] | abstract | confirmed |
| C-007 | Takegami et al. [24] | abstract | unverified |
| C-008 | Matthew and Devey [25] | abstract | confirmed |
| C-009 | Wertheim et al. [26] | abstract | confirmed |

## Appendix C: Limits of this review

- The published JPSJ version and the published versions of [9], [12], [22], [29] were not read; publisher pages answered HTTP 403.
- [20], [24], [25], [26], [28] read as abstracts only; [21], [27] and the methods references were not read.
- The digitised re-analysis uses raster figures; it has no statistical uncertainties and shows that a shift is viable, not that it occurred.
- Raw spectra and calculation inputs are not available.
- Checklist items P-13 and P-15 rest on unverified judgement of standard practice.
