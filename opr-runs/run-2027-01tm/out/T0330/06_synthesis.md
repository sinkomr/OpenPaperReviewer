# Review of "Tuning the Fermi surface of MoTe2 by Nb Doping"

| | |
|---|---|
| Paper | arXiv:2601.05197v2 (journal reference on the listing: Phys. Rev. B 114, 225145; published version not opened) |
| Notices on the paper | none found on the arXiv page or in the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses ARPES and DFT to show that replacing 18% of the Mo in MoTe2 by Nb lowers the electron filling. That result holds: a comparison of one band at matched out-of-plane momentum, and a surface-state shift, both give about 0.2 eV, electron pockets are absent in the doped crystal, and Rb on the surface moves states back down. No headline claim failed and no finding is rated above Minor. The clearest error is in the transport appendix and conclusion: the paper states that Nb reduces the in-plane resistance anisotropy, but both its own Fig. 11 and the ratios quoted in its appendix put Ryy/Rxx higher in the doped crystal. It should be corrected; the ARPES and DFT results do not depend on it. A second problem concerns Fig. 8: by the paper's own momentum formula, the two samples compared there at 350 eV sit at different out-of-plane momenta.

**In plain language.** The authors swapped some molybdenum atoms for niobium, which removes electrons from the material, and they saw the expected change in its electron energies. That main result looks sound. One concluding statement about electrical resistance in different directions points the opposite way from the plotted data. One of the side-by-side pictures compares the two crystals under settings that do not probe the same electron states.

## 2. What the paper establishes

- The calculated Fermi contours change in number and shape within a few tenths of an eV (B-01, B-02, B-04, B-05), and match sharp surface features in the undoped crystal.
- Nb substitution produces a downward filling of about 0.2 eV in bulk and surface states (C-01, C-06), with no electron pocket left at x = 0.18 (C-02), and with band shapes and out-of-plane dispersion broadly kept (C-03, C-07). The momentum-matched overlay of Fig. 9(k,l) is the strongest piece of evidence.
- Linear dichroism separates bands of different character, and a doubled out-of-plane period appears, consistent with earlier work (D-01, D-03, D-04).
- Rb deposition shifts the surface states to higher binding energy (E-01, E-02).
- The Td transition is absent at x = 0.18, magnetoresistance falls strongly and the Hall sign reverses (A-04, F-03, F-04).
- Methods done well: momentum calibration from photon-energy scans over many zones, polarization control, and stated limits on the Rb data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Resistance anisotropy (F-02, F-01): the stated reduction is the reverse of the data.** The conclusion (pp. 21–22) says transport confirms "a reduced conduction anisotropy" on Nb substitution. The appendix (p. 26) gives Ryy/Rxx of about 3.5 at 300 K and 2 below 100 K for x = 0, and "close to 3.8" for x = 0.18, which already puts the doped crystal higher. Read from Fig. 11(a,b): x = 0 gives 5.15/2.05 = 2.5 at 300 K and 2.0 at 100 K; x = 0.18 gives 2.6 at 300 K, 3.2 at 100 K and 3.6 at 2 K. As plotted, the doped crystal is the more anisotropic one at every temperature read. These are ratios of four-probe resistances, so without contact geometry neither direction of change in resistivity anisotropy is established. Rated Minor because the abstract makes no transport claim and nothing else rests on the anisotropy; the sentence and the quoted ratios still need correcting.
- **Fig. 8 compares different kz (C-04, C-05; methods topic 1).** With Eq. A2, V0 = 11.3 eV and c = 13.86 Å, 350 eV on x = 0 is 21.5 in units of 2π/c, near a Z plane; for x = 0.18 it is 21.0, a Γ plane. The same formula reproduces the Γ markers of Fig. 7. So the x = 0 Fermi map of Fig. 8(a) should not be matched to kz = 0 DFT contours, and the 0.20 eV from Fig. 8(g) is not a matched-momentum value (the integrated curves give 0.15 eV). The shift itself survives through Fig. 9(k,l). The φ = 4.5 eV used in this recomputation is the reviewer's assumption; ±1 eV does not change the result.
- **Inversion symmetry (A-02).** Sec. II B says Nb substitution breaks inversion symmetry, while the paper's XRD gives centrosymmetric P21/m and Sakai et al. report an inversion-symmetric monoclinic phase at these compositions (read as arXiv:1703.04129v1).
- **Rigid band (A-03).** The cited MoTe2 studies assume it; Ikeura et al. caution that it may fail for 1T' (read as arXiv:1502.05634v1). Hisama et al. was read as an abstract only.
- **pz character (D-05).** Near-EF intensity is not simply suppressed with s light at 553 eV or 350 eV, and a 4π/c period does not identify pz.
- **Light source (E-03).** "p-polarized" 21.22 eV light is not supported for the He lamp named in the methods, which describe no polarizer (that a discharge lamp is normally unpolarized is the reviewer's unverified judgement).
- **Temperature (E-04).** 60 K in the methods, about 50 K in Fig. 10.
- **Wrong band label (D-02).** The first zone of Fig. 7(i) shows β, not δ.
- No uncertainty on the 0.2 eV shift, and no count of crystals or cleaves (methods topics 2, 3).
- The calculations use no on-site U, although an earlier SX-ARPES study of the same material found U necessary near Y(T) (B-02; Xu et al., read as arXiv:1808.08816v1). The "10×10×1" mesh may be a misprint.
- Fig. 10(d) is labelled kx where the text says ky; Fig. 11(b) is called Fig. 1(b); Hall "resistivity" is in mOhm; Fig. 4(d) also has a γ contour the text omits (B-03); a reference number is missing in "Ref. for instance" (Sec. II B).

## 5. Concerns raised at intake

None: standard review.

## 6. References

Xu et al. [C-004] and Qi et al. [C-005] support their use. Sakai et al. [C-001], Ikeura et al. [C-002], Hisama et al. [C-003] and Ono et al. [C-006] support their use in part. Reference records: 88 of 91 looked up match, two differ in year only, one identifier (supplied by the reviewer) did not resolve. Record lookups show corrections on background references [11] [C-009] and [26] [C-010], and a correction and an expression of concern on [36] [C-011] (records only; the notices were not opened); no claim here leans on them.

## 7. Methods

The kz calibration is shown in detail but Fig. 8 does not use it to match samples (topic 1). The shift has three consistent estimates and no uncertainty (topic 2). Samples differ in Te content and low-temperature structure as well as Nb; sample counts are missing (topic 3). DFT is adequate for qualitative use (topic 4). The Rb result is directionally sound with one coverage (topic 5). Transport is clear except for the anisotropy (topic 6). A data archive record exists (unverified, C-008: metadata only); its contents were not examined (topic 7).

## 8. What would settle the open questions

1. Tabulated R(T) with contact geometry for both crystals.
2. The x = 0 Fermi map and X̄ spectra at a Γ-plane photon energy, beside x = 0.18.
3. Fitted band positions with uncertainties for the shift.
4. A DFT+U comparison at matched kz.
5. Polarizer details for the He-lamp data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: electronic structure changes within 0.4 eV | established |
| B-02: several Lifshitz transitions in calculation | established |
| C-01: 18% Nb gives a quasi-rigid shift of about 0.2 eV | established |
| C-02: electron pockets disappear on Nb substitution | established |
| D-03: dichroism indicates mixed orbital character and interference | established |
| E-01: alkali deposition shifts bands as for added electrons | established |
| G-01: multiple electronic regimes accessible | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX composition | 1 | Supported |  | Medium |
| A-02 | inversion symmetry and Nb | 2 | Contradicted | Minor | Medium |
| A-03 | rigid band shown by earlier work | 1 | Partially Supported | Minor | Medium |
| A-04 | no Td transition at x = 0.18 | 1 | Supported |  | High |
| B-01 | changes within 0.4 eV | 1 | Supported |  | High |
| B-02 | Lifshitz transitions in the calculation | 1 | Supported |  | Medium |
| B-03 | µF = 0 contours | 1 | Supported |  | High |
| B-04 | spin and orbital texture | 1 | Supported |  | High |
| B-05 | three surface states | 1 | Supported |  | Medium |
| C-01 | 18% Nb gives ≈0.2 eV shift | 2 | Supported |  | Medium |
| C-02 | electron pockets disappear | 2 | Supported |  | Medium |
| C-03 | x = 0.18 δ contour size | 2 | Supported |  | Low |
| C-04 | x = 0 pockets against DFT at +0.05 eV | 2 | Unsupported | Minor | Medium |
| C-05 | 0.20 eV from X̄ peaks | 2 | Partially Supported | Minor | Medium |
| C-06 | shifted δ dispersion overlaps | 2 | Supported |  | Medium |
| C-07 | shapes slightly altered, 3D coherence | 2 | Supported |  | Medium |
| D-01 | linear dichroism in x = 0 | 1 | Supported |  | Medium |
| D-02 | which contour is in the first zone | 1 | Contradicted | Cosmetic | High |
| D-03 | dichroism shows orbital mixing and interference | 2 | Supported |  | Medium |
| D-04 | 4π/c periodicity in the Nb sample | 2 | Supported |  | Low |
| D-05 | periodicity and suppression support pz | 2 | Unsupported | Minor | Medium |
| E-01 | Rb deposition shifts bands down | 1 | Supported |  | High |
| E-02 | significant electron doping | 2 | Supported |  | Medium |
| E-03 | p-polarized He-lamp light | 1 | Unsupported | Minor | Medium |
| E-04 | temperature of Fig. 10 | 1 | Contradicted | Cosmetic | High |
| F-01 | quoted anisotropy ratios | 1 | Contradicted | Minor | High |
| F-02 | reduced anisotropy on Nb substitution | 1 | Contradicted | Minor | High |
| F-03 | MR suppressed to 2.2% | 1 | Supported |  | High |
| F-04 | carrier sign from Hall | 1 | Supported |  | High |
| G-01 | multiple regimes accessible | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sakai et al. 2016 | full text (arXiv) | confirmed |
| C-002 | Ikeura et al. 2015 | full text (arXiv) | confirmed |
| C-003 | Hisama et al. 2021 | abstract | confirmed |
| C-004 | Xu et al. 2018 | full text (arXiv) | confirmed |
| C-005 | Qi et al. 2016 | full text (arXiv) | confirmed |
| C-006 | Ono et al. 2021 | full text (arXiv) | confirmed |
| C-007 | Strocov 2003 | full text (arXiv) | confirmed |
| C-008 | Zenodo record 23390453 | record page | unverified |
| C-009 | McGlynn et al. 2019 (paper's Ref. [11]), correction notice | record only | unverified |
| C-010 | Guguchia et al. 2017 (paper's Ref. [26]), correction notice | record only | unverified |
| C-011 | Tan et al. 2018 (paper's Ref. [36]), correction and expression of concern | record only | unverified |

## Appendix C: Limits of this review

- The published Phys. Rev. B version was not opened.
- The data archive was not examined (HTTP 429 on download); its record page was read through a fetch agent.
- Sources were read as arXiv preprints; Hisama et al. only as an abstract (repository host refused by the session network).
- Values from figures were read by eye; uncertainties are as stated beside them.
- The kz recomputation assumes a work function of 4.5 eV and, for x = 0, c = 13.86 Å, which the paper does not state.
- The search for uncited prior work was a single web search.
- The notices on Refs. [11], [26] and [36] are known from record lookups only, and the other paper references were checked by record only unless listed in Appendix B.
