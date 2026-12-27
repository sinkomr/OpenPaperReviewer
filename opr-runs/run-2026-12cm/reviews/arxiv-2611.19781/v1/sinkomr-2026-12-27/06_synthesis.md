# Review of "Charge-Transfer Energy Governed by f–d Coulomb Interaction in Rare-Earth Systems"

| | |
|---|---|
| Paper | arXiv:2611.19781v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper writes the rare-earth charge-transfer energy as ∆′ = ∆(0) + Ufd nd and applies this to the valence transition of YbInCu4. It concludes that the change of ∆′ across the transition is governed by the change in 5d occupation, and that Ufd is about 2.8 eV. The algebra holds, and calculations with the stated parameters follow the main spectral changes qualitatively. The attribution to nd is not established: nd is not measured, its change is obtained by assuming that the whole fitted change in ∆′ comes from it, the paper's own band calculation shows no difference between the phases, and a hybridization change also moves the spectra. The value of Ufd is plausible, but the data fix it only for one, partly unstated, set of other parameters.

**In plain language.** A metal compound changes abruptly near 42 K, and X-ray measurements see the change. The authors say a particular electrical repulsion between two kinds of electrons controls it. The formula they write is sensible, but the measurements do not show that this repulsion, rather than another cause, produces the change.

## 2. What the paper establishes

- A-01: within a mean-field treatment with a fixed 5d occupation, the f–d repulsion adds Ufd nd to the charge-transfer energy.
- C-05, C-06: the calculated Yb 5d density of states is nearly the same in both structures, and earlier work reports a Fermi-level shift near a pseudogap. The paper states openly that its band calculation does not reproduce that shift.
- C-07: moving the Fermi level by 0.5 eV barely changes the calculated HERFD-XAS, so these spectra do not constrain it.
- A-05, E-01: the absolute 5d occupation depends on how it is defined; within the model the Ufd nd term is present with or without a first-order transition.
- B-01: an impurity model with the stated parameters follows the growth of the Yb2+ photoemission peak at low temperature and its small shift.
- In part (C-02, D-06): the same parameters follow the positions and transfer of weight of the two valence features in HERFD-XAS.

## 3. Main problems

### 3.1 Critical

#### I-1: The 5d occupation is not shown to govern ∆′ (D-05)

δnd is computed as δ∆′/Ufd after assuming ∆(0) and Ufd constant (p. 4). That step presupposes that nd accounts for all of δ∆′, so the result cannot show it. No measurement of nd is presented. The WIEN2k 5d density of states is nearly identical in the two phases (Fig. 3(b)); the paper suggests many-body effects, which are not calculated. ∆(0) contains the ligand level, which a Fermi-level or band shift could move. Jarrige et al. [C-002] report a change in 5d states near the Fermi level, which makes some change in nd plausible without sizing its effect. p. 5 words the mechanism as one that "may affect" ∆′, and that much is a reasonable hypothesis; the conclusion and the title state it as a result.

What would resolve it: nd in both phases from a calculation that reproduces the transition (for example DFT+DMFT) or from an orbital-resolved measurement, with a bound on the change in ∆(0).

### 3.2 Major

#### I-2: The change in ∆′ is not separated from a change in hybridization (B-05, D-01, D-02, D-03)

The fits change ∆′ (0.6 to 0.7 eV) and Vcf (0.275 to 0.24 eV) together, without fit criterion or uncertainties. The paper states that similar XPS changes can be reproduced by Vcf alone, depending on ∆(0) and Ufc (p. 5), and asks that both be considered "on an equal footing"; the abstract and conclusion nevertheless describe the evolution through ∆′. A minimal impurity model run for this review, without multiplets and with an assumed band position, gives about 20–45% of the calculated change in Yb2+–Yb3+ separation from the Vcf change alone (05_methods.md, Topic 2). This is indicative only. p. 5 argues from the size of Ufd that it "cannot be neglected"; but Ufd sets only the energy per unit change of nd, not the size of that change. A shift of the chemical potential bears on this too. Utsumi et al. report Cu and In core levels moving by 30–40 meV below the transition [C-003]. A rigid shift of that kind cannot change the Yb2+–Yb3+ separation, but it could be part of the Yb2+ shift, and if the ligand level is referred to the Fermi level it would change ∆(0), which is held fixed. So δ∆′ ≈ 0.1 eV and δnd ≈ 0.04 are conditional values.

What would resolve it: a χ² surface in (∆′, Vcf) for both phases and the core-level energy reference checked against Cu and In lines.

#### I-3: Ufd ≈ 2.8 eV is fixed only for one, partly unstated, set of parameters (C-04; C-03)

With all other parameters fixed, the lowest calculated features move about 1 eV per eV of Ufd (Fig. 3(c)), and the 2.8 eV calculation in Fig. 3(a) places them on the measured peak. Within that set, then, 2.8 eV is a reasonable best value, although Fig. 3(c), where the best agreement is stated, holds no measured spectrum and no fit criterion is given (C-03, minor).

![Calculated HERFD-XAS for several values of Ufd](figures/fig3c.png)

*Only calculated curves appear; the lowest features move about 1 eV per eV of Ufd. From Fig. 3(c) of Sasabe et al., arXiv:2611.19781v1; cropped and resized.*

Because the main visible effect of Ufd is to move these features, other final-state terms that move them are correlated with it. The 2p core-hole potentials are not stated; L3 analyses involve Ufc and Udc as well as Ufd [C-007]. The size is reasonable: about 3.0 eV has been reported for CeO2 by a similar analysis [C-008].

What would resolve it: all final-state parameters, the data overlaid on the scan, and a residual surface in Ufd and the 2p core-hole potential.

#### I-4: The HERFD-XAS data have no usable provenance (C-01)

The spectra are introduced with reference [44]. The abstract of [44] is a study of β-YbAlB4 and does not mention YbInCu4 [C-004]; its full text was not read. The paper gives no sample, beamline, emission line or processing for the YbInCu4 spectra, only temperatures and resolution; the acknowledgments list SPring-8 proposals. If the spectra are new, this needs saying and describing; if not, the source needs correcting.

#### I-5: What the framework adds is overstated (A-03, A-04)

Shifting the f level by the interaction times the conduction occupation is the mean-field term already explicit in the extended periodic Anderson model, where the valence transition is set by εf + Ufc n̄c [C-005]. In the fits only ∆′ and Vcf appear, so no observable distinguishes "∆(0) + Ufd nd" from a refitted ∆. The paper calls ∆′ the "counterpart" of the lattice f level and says it establishes a direct connection, but ∆′ also contains nUff and a ligand level, and no parameters are mapped. What may be new is writing this decomposition into the impurity analysis of core spectra (A-02, which this review could not evaluate without a literature survey).

What would resolve it: a prediction that differs from a conventional fit, and an explicit parameter mapping.

## 4. Minor and cosmetic points

- A-02: the statement that the initial-state role of Ufd is largely unexplored in impurity models is given without a survey. No counterexample was found, without a systematic search.
- B-01 (supported): the measured 10 K spectrum lies well above the calculation between about 1521 and 1525 eV and is broader at the Yb2+ peak (Fig. 2(a)); no residuals or fit measure are given.
- D-06: "consistent with the HERFD-XAS analysis" is a consistency check only. The XAS calculation takes ∆′ and Vcf from the XPS fit (p. 4), and no other δ∆ is tried.
- B-03: from Fig. 2(b), the Yb2+ step between 30 and 50 K is about 0.10 eV, not 0.15 eV; δXPS steps by about 0.14 eV. A rigid chemical-potential shift [C-003] could contribute to the Yb2+ step, though not to δXPS. A further 0.05 eV Yb2+ change occurs gradually between 50 and 120 K, where [29] gives a constant valence. No error bars; the Yb3+ points scatter by 0.05 eV.
- B-04: one 20 K interval across the transition cannot show that it is first order, which is known from other work.
- B-02: the fitted valences (2.924, 2.803) differ from those of the source of the spectra [29] (about 2.90 and 2.74), though the change is close to bulk values (2.96 to 2.83, quoted in [43]). Three decimals are not justified without uncertainties.
- C-02: calculated HERFD-XAS positions agree; the lineshape above 8947 eV does not.
- D-04: δnd ≈ 0.04 and δnf ≈ 0.12 agree only in sign.
- E-02, E-03: no compound other than YbInCu4 is analysed and no critical property is calculated.
- The dashed TV line in Fig. 2(b) sits near 46 K; the text gives 42 K.

## 6. References

[43] (accepted manuscript) supports the pseudogap and Fermi-level statement. [45] (preprint) supports the structures. [6] (preprint) and [8] support the role of the interaction in lattice models. [29] (abstract) is the source of the XPS data and gives different valences. [42] (abstract) supports a shift and also reports core-level shifts the paper does not discuss. [9] and [12] (abstracts) support the use of Ufd in L3 analyses. [44] (abstract) concerns β-YbAlB4. Valence values in [39] and [40] could not be checked from their abstracts; [41] could not be read.

## 7. Methods

No uncertainties, fit criteria, data or code statement, or sample and beamline description are given. The IAM parameters held fixed for XPS are stated clearly, and the Ufd scan is a useful sensitivity display. Band position, Vcf normalisation, 2p core-hole terms and DFT settings are missing.

## 8. What would settle the open questions

1. (Critical) nd in both phases from an independent calculation or measurement, with a bound on the change in ∆(0).
2. Joint (∆′, Vcf) error surfaces for both phases.
3. Ufd residuals against measured HERFD-XAS with all 2p final-state terms stated.
4. Methods and source of the HERFD-XAS spectra.
5. Peak positions with uncertainties, checked against Cu and In core levels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ∆′ contains Ufd nd | established |
| A-02: initial-state Ufd largely unexplored | cannot be evaluated here |
| A-03: ∆′ is the lattice f level | established in part |
| A-04: more than a reparameterization | established in part |
| B-01: IAM reproduces XPS evolution | established |
| C-04: Ufd ≈ 2.8 eV | established in part |
| D-01: evolution interpreted by ∆′ | established in part |
| D-02: δ∆ ≈ 0.1 eV | established in part |
| D-03: δnd ≈ 0.04 | established in part |
| D-05: nd governs ∆′ | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ∆′ contains Ufd nd | 1 | Supported | none | High |
| A-02 | Initial-state Ufd largely unexplored | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | ∆′ is the renormalized f level | 2 | Partially Supported | Major | Medium |
| A-04 | Not merely a reparameterization | 2 | Partially Supported | Major | High |
| A-05 | nd depends on projection | 1 | Supported | none | Medium |
| B-01 | IAM reproduces the XPS evolution | 2 | Supported | none | Medium |
| B-02 | Fitted valences | 1 | Partially Supported | Minor | Medium |
| B-03 | Abrupt change of 0.15 eV | 2 | Partially Supported | Minor | High |
| B-04 | First-order nature | 1 | Partially Supported | Minor | High |
| B-05 | Peak shift supports nd control of ∆′ | 2 | Unsupported | Major | High |
| C-01 | HERFD-XAS spectra and reference [44] | 1 | Cannot Evaluate | Major | Medium |
| C-02 | Calculated HERFD-XAS reproduces the evolution | 2 | Partially Supported | Minor | High |
| C-03 | Best agreement at 2.8 eV | 2 | Partially Supported | Minor | Medium |
| C-04 | HERFD-XAS yields Ufd ≈ 2.8 eV | 2 | Partially Supported | Major | Medium |
| C-05 | DOS nearly identical | 1 | Supported | none | High |
| C-06 | Fermi level and pseudogap | 1 | Supported | none | Medium |
| C-07 | 0.5 eV shift has a minor effect | 1 | Supported | none | High |
| D-01 | Consistent interpretation through ∆′ | 2 | Partially Supported | Major | High |
| D-02 | δ∆ ≈ 0.1 eV | 2 | Partially Supported | Major | High |
| D-03 | δnd ≈ 0.04 | 2 | Partially Supported | Major | High |
| D-04 | Consistent with δnf | 2 | Partially Supported | Minor | High |
| D-05 | ∆′ governed by 5d occupation and pseudogap | 3 | Unsupported | Critical | High |
| D-06 | Consistent with HERFD-XAS | 2 | Partially Supported | Minor | Medium |
| E-01 | Not restricted to first-order transitions | 1 | Supported | none | High |
| E-02 | Unified perspective | 2 | Unsupported | Minor | High |
| E-03 | Basis for quantum valence criticality | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sato et al. 2004 [29] | abstract | confirmed |
| C-002 | Jarrige et al. 2015 [43] | full_text | confirmed |
| C-003 | Utsumi et al. 2011 [42] | abstract | confirmed |
| C-004 | Kawamura et al. 2017 [44] | abstract | confirmed |
| C-005 | Watanabe et al. 2009 [6] | full_text | confirmed |
| C-006 | Watanabe and Miyake 2010 [8] | abstract | confirmed |
| C-007 | Kotani et al. 1987 [9] | abstract | confirmed |
| C-008 | Tonai et al. 2017 [12] | abstract | confirmed |
| C-009 | Tsutsui et al. 2016 [45] | full_text | confirmed |
| C-010 | Karp et al. 2021 [33] | abstract | confirmed |
| C-011 | Cornelius et al. 1997 [39] | abstract | confirmed |
| C-012 | Dallera et al. 2002 [40] | abstract | confirmed |
| C-013 | Kotani 2012 [41] | metadata | unverified |

## Appendix C: Limits of this review

- Read as abstracts only (for [8], a preprint's abstract and model section): [8], [9], [12], [29] (the XPS source), [39], [40], [42], [44]. [33] was checked at the level of its preprint abstract. [41] was not read. The session network does not allow hiroshima.repo.nii.ac.jp or escholarship.org, and the [44] publisher refused automated access.
- [6], [43] and [45] were read as preprint or accepted versions, [6] in its relevant sections only.
- Books cited by the paper and most background references were not opened. References [7] and [32] were not located at the DOIs tried.
- The impurity model used here omits multiplets and assumes the band position and hybridization convention; its numbers are indicative.
- Values from plots were read from 400 dpi crops.
- No novelty search beyond the cited works was made.
