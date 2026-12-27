# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545, v1 (25 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 25 nm Al-rich (≈ 52 at.% Al) amorphous Co–Fe–Al films on polyimide show a strain-switched in-plane easy axis with a positive magnetostriction, and a saturation magnetisation that rises under compression and falls under tension. It attributes the Ms trend, through DFT+U on an ordered Al2CoFe cell, to a strain-driven reversal of the Co moment in an "inverse-Heusler-like" local environment. The anisotropy result holds: MOKE loops and Hc(φ) show a clear 90° easy-axis switch whose direction fixes λ > 0 (B-08, B-11). The rest stands in narrower forms. The Ms trend is visible in Fig. 4(a), but as seven unreplicated points without uncertainty or controls, with an absolute Ms equal to that of stoichiometric Co2FeAl (C-01). The quoted Ku and λ values cannot be reconciled with the in-plane loops shown, although no conclusion depends on them (B-10, B-12). The DFT agrees with the data in sign only, from strains four times larger than any measured, and its own table and figure disagree under tension (E-01, D-06). The most important reason is that the title's "inverse-Heusler-like local order" is never measured in films the paper itself calls amorphous. The mechanism therefore rests on a model whose link to the films is assumed (A-06, D-02, E-02).

**In plain language.** The authors bent thin magnetic films on plastic and found that bending switches which in-plane direction the magnetisation prefers. That part is clearly shown. They also report that the films' total magnetisation goes up when squeezed and down when stretched, and explain it with a computer model of a particular atomic arrangement. The magnetisation data are a single set of points without error bars or checks against measurement artefacts, and the atomic arrangement in the model was never observed in the real films.

## 2. What the paper establishes

- **Strain-switchable in-plane anisotropy (B-01, B-03, B-04, B-05, B-08).** Tension along the easy axis raises Hc from about 1.5 to 4.5 mT and makes the perpendicular axis hard (Mr/Ms ⊥ 0.03); compression makes the strain axis hard (Mr/Ms ∥ ≈ 0.22) and the perpendicular axis easy (≈ 0.94); Hc(φ) lobes rotate by about 90° between ±0.12%. The strain series of Fig. 3(a), with many small strain steps of both signs, is a good way of showing that the switch happens at small strains of either sign.
- **Positive λ (B-11).** With E_ME = (3/2)λσ sin²θ, the observed rotation direction fixes λ > 0, in line with positive λ for stoichiometric Co2FeAl on Kapton [C-001].
- **Reference DFT for Co2FeAl (D-01).** The calculation gives 5.000 µB with parallel Co and Fe moments, as the Slater–Pauling rule requires [C-007], which is a useful check of the set-up.
- **Model moments (D-04, partly D-05, D-07).** In the reported Al2CoFe calculations the Co moment is antiparallel to Fe at 0% and under tension and parallel under ≥ 1% compression, with a much larger total moment in the latter.
- **Landau algebra (E-05).** Eqs. (5)–(6) follow from Eqs. (3)–(4).

## 3. Main problems

### 3.1 Critical

#### I-1: The inverse-Heusler-like local order is a modelling assumption, not an observed property of the films (A-06, D-02)

The title and abstract describe the films as having "inverse-Heusler-like local order". The paper states that "The deposited CFA films are amorphous" (p. 2) and that its ordered models "do not represent the exact amorphous structure of the experimental films" (p. 4). No local-structure measurement (EXAFS, PDF, Mössbauer, XMCD) appears in the main text. The only basis is the choice to model ≈ 52 at.% Al with one ordered Al2CoFe cell, whose Co:Fe = 1:1 is not shown to match the film (the film's Co:Fe ratio is not given). The paper states the limitation, but the abstract and summary still say the calculations "reveal" the origin of the measured effect, so the conclusions do not carry the limitation through. The structural analysis is in SM Figs. S4–S5, which are not available. If they hold a local-structure probe, this finding would change, hence Medium confidence. Resolved by EXAFS at the Co and Fe K edges (or PDF) compared with the model's first-shell coordination, and by testing the DFT conclusion on disordered (SQS or amorphous) cells of the measured composition.

### 3.2 Major

#### I-2: The Ms inversion is not separated from measurement artefacts, and the absolute Ms is out of line with the composition (C-01, A-01)

Fig. 4(a) gives −22% at +0.25% and +14% at −0.25% (|d ln Ms/dε| ≈ 56–88). These are seven points, one per strain, with no error bars, no stated number of films, no raw loops, no unbent remeasurement, no reference film and no second probe of the moment. The strain states may come from separate depositions (pre-bent substrates, p. 2) or from one piece bent in the magnetometer, and the paper does not say which. For mm-size samples, geometry and centring alone give systematic errors of several per cent in a SQUID magnetometer [C-008]. A curved sample's geometry flips between convex and concave mounting, which can produce a sign-dependent artefact. The absolute value, ≈ 1.02 × 10^6 A/m at zero strain, is what stoichiometric Co2FeAl gives (≈ 9.9 × 10^5 A/m for 5 µB/f.u.). It is 2.5 times the paper's own Al2CoFe model (≈ 4.0 × 10^5 A/m), and needs 2.7–3.3 µB per Co or Fe atom at 48 at.% transition metal. Either the composition or the volume normalisation is in question; the EDXS evidence for 52 at.% Al is only in the SM (A-01). Resolved by one piece measured flat → convex → flat → concave → flat with geometry corrections, repeated on a second film, alongside an identically mounted reference film, and by a composition with uncertainty and Co:Fe ratio.

#### I-4: The contrast with "commonly reported" Heusler behaviour, and the role of composition, are not shown (C-02, C-04, F-01)

Two of the three sources cited for the usual behaviour are not about Heusler alloys: [25] is the anomalous Nernst effect of Co/Pt multilayers, which in fact rises under compression [C-005], and [26] is a review with no Heusler content and no Ms(ε) [C-006]. The abstract of [24] concerns spin polarisation, not moments [C-004]. Only one composition was measured, so "local compositional tuning can fundamentally alter magnetoelastic behavior" rests on a comparison between two ordered DFT models. The paper's own Co2FeAl DFT gives a constant 5.000 µB under compression, i.e. no trend at the measured strains. Resolved by Ms(ε) measured the same way on a stoichiometric or lower-Al reference film, and by citing measurements of Ms(ε) in Heusler films.

#### I-5: The DFT strain response is a switch between magnetic solutions whose energies, U dependence and consistency are not shown (D-05, D-06, D-07, D-08)

In Fig. 5(b) the Al2CoFe moment jumps between 0% and ±1% and is then flat to ±5%: a switch between an antiparallel and a parallel Co–Fe solution. No configuration energies are given, the starting moments are not stated, and "any change in the U parameters … does not impact the results significantly" (p. 2) is unsupported. UFe = 4.5 eV is about 1 eV above the cRPA effective value for Fe in Co2FeAl [C-003]. Table I and Fig. 5(b) disagree. The Co + Fe sum in Table I is lowest at 0% (1.18 µB) and higher at every tensile strain (1.41–1.89 µB), contradicting the "tensile strain suppresses" result of Fig. 5(b) (1.98 → 1.40 µB/f.u.). Reconciling them would require an Al plus interstitial moment swinging from +0.8 to −0.5 µB. The strain type is "uniaxial" in Fig. 5 and "epitaxial" in Table I. Resolved by energies of both configurations at strains from 0 to ±1% in small steps, at U = 0 and at cRPA values, with one consistent table of site and total moments.

#### I-6: Model and experiment agree only in sign, so the mechanism and the sublattice picture are proposals (E-01, E-02, E-03, D-12, F-02)

The model has no point inside the measured range (≤ 0.25%); its change is a step completed by 1%, against a graded measured change. In A/m it gives ≈ 4.0 × 10^5 (0%) and ≈ 6.3 × 10^5 (compressed) versus 1.02–1.17 × 10^6 measured. The exchange vs crystal-field competition is argued from a PDOS that is only in the SM (Fig. S9), with no splitting quantified. The argument that a sharper DOS at EF suppresses the moment runs against the usual Stoner reasoning (reviewer's recollection, not verified here). The Landau model is "not fitted to the DFT data" (p. 5). The films' sublattice moments are not measured, so "strain-controlled sublattice compensation" is a feature of the model only. Resolved, most directly, by XMCD at the Co and Fe L edges under ±0.25% strain, which would test whether the Co moment reverses relative to Fe, and by DFT points within the measured strain range.

#### I-7: Reversibility and the application claims are not demonstrated (B-09, F-03)

"Mechanical bending enables reversible tuning of magnetic anisotropy, coercivity, and saturation magnetization" (p. 6) has no supporting measurement: no flat-after-bent data for any quantity. The platform claim rests on the anisotropy switch, which is known for other flexible films such as stoichiometric Co2FeAl on Kapton [C-001]. Resolved by bend–unbend cycles with loops and Ms recorded.

## 4. Minor and cosmetic points

- I-3 (B-10, B-12; Major in the draft, lowered to Minor in Phase 7 because the abstract and the summary on p. 6 use only the sign of λ, which stands on the rotation direction, B-11): the anisotropy constants and the λ value do not fit the in-plane loops. Fig. 4(b) gives Ku ≈ 0.5–0.96 × 10^6 J/m³. With Ku = µ0MsHk/2 and Ms from Fig. 4(a), this means µ0Hk ≈ 1.2–1.7 T, whereas the in-plane loops of Fig. 2 change within ±30 mT (the zero-strain hard-axis loop saturates near 10–15 mT, i.e. Ku ≈ 6 × 10^3 J/m³). Ku also falls under tension while the hard-axis loop of Fig. 2(c) gets harder. Fig. 4(c) has no stress unit. Its slope (−4.4 × 10^3 J m^-3 per unit) gives λ ≈ 2.9 × 10^-3 if the stress is in MPa, or 2.9 × 10^-6 only if the Ku axis is ×10^3 rather than ×10^6. It never gives 4.8 × 10^-6, and its sign is negative, while λ is stated as positive. Its implied modulus (≈ 21.5 GPa for MPa) is about a tenth of the 243 GPa used for CFA by Gueye et al. [C-001]. The sign of λ (B-11) stands on the rotation direction alone. Resolved by stating Hk, Ms and the formula for each Ku, the axis Ku refers to, the stress unit and modulus, and a fit with uncertainty. The paper does not say which axis is the hard axis; if Ku was read from out-of-plane loops (pp. 2–3, SM Fig. S8, not available), fields of 1–2 T would be of the right order, so the in-plane mismatch is not a contradiction.
- B-02: "increased loop squareness" under tension is contradicted by Fig. 3(a), where Mr/Ms ∥ falls from ≈ 0.97 to ≈ 0.89.
- A-03: no radii of curvature or strain formula; a sentence is duplicated (p. 2); the text pairs tension with concave molds while Fig. 1 pairs it with convex bending.
- B-03: "Fig. 2 (b) and (c)" should be (b) and (d).
- B-05: the strain-axis angle is not marked in Fig. 3(b).
- B-13: λ is 3–6 times below the Co2FeAl values of [47] and [48] [C-001, C-002]; "consistent" holds for sign and order only.
- C-03: the band-width picture is not stated by the cited sources.
- D-09: UFe = 4.5 eV is above the cited cRPA effective value [C-003].
- D-10: a non-integer moment rules out half-metallic Slater–Pauling behaviour but does not by itself show "Stoner-type" magnetism.
- D-03: a negative formation energy alone does not establish thermodynamic stability.
- E-04: the measured total-Ms inversion is describable with one order parameter; two are needed only for the DFT sublattice result.
- E-06: within Eq. (7), increasing aCo raises the net moment in the antiparallel (tensile) state; only the J route gives the stated reduction.
- E-07: the placement in Landau parameter space is qualitative, as the paper says.
- A-02, A-04, A-05, B-06, B-07, D-03, D-11: evidence only in the missing SM.
- Cosmetic: "increase in the increase in" (p. 4); "inverse-Huesler" (p. 2); Fe–Co–Al and Co–Fe–Al used interchangeably; the Table I caption mentions bold that is not visible; Fig. 4(c) stress axis has no unit; "H ‖ E" for H ∥ ε; PBE is cited to both [35] and the PBEsol paper [36]; [27] is a placeholder; [41] has no title and its record year is 2008, not 2011; [43]'s venue is Adv. Funct. Mater., not Adv. Electron. Mater.; [14]'s author list is garbled; [4] (de-wetting of Cu coatings on carbon) is cited for strain-dependent magnetism; "the updated SM SI9" refers to an SM that is not public.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [47] Gueye et al. [C-001]: supports in part. Positive λ ≈ 14 × 10^-6 for stoichiometric Co2FeAl on Kapton; same sign, about three times the paper's value. Also used as the method benchmark (E = 243 GPa, σ = Et/2R).
- [48] Mahfouzi et al. [C-002]: supports in part. DFT λs ≈ 17–30 ppm for ordered Co2FeAl; same sign, 3.5–6 times larger.
- [40] Şaşıoğlu et al. [C-003]: supports in part. cRPA U_LDA+U = 3.00 (Co) and 3.43 eV (Fe) for Co2FeAl; UCo matches, UFe = 4.5 eV is above.
- [24] Ahmad et al. [C-004]: could not access beyond the abstract, which concerns spin polarisation, not moments.
- [25] Martinez Outomuro et al. [C-005]: does not support. Co/Pt multilayers, anomalous Nernst effect, same sign as the paper's trend.
- [26] Oh et al. [C-006]: does not support. A review with no Heusler content and no Ms(ε).
- Record checks: 46 of 47 identified references match their Crossref records; [41] differs in year; [43]'s venue is wrong. No correction or retraction notices were found.

## 7. Methods

- Samples and structure (Topic 1): one composition, no Co:Fe ratio, structure only in the SM; no local-structure probe. Gap.
- Strain (Topic 2): standard bending, plausible range, but radii, formula and modulus not given. Gap.
- SQUID Ms (Topic 3): no geometry corrections, replicates or controls described for a few-tens-of-per-cent effect. Gap.
- MOKE and anisotropy (Topic 4): the loops and Hc(φ) establish the easy-axis switch and the sign of λ (sound); the Ku and λ magnitudes are inconsistent (gap).
- DFT+U (Topic 5): sound reference calculation for Co2FeAl; for Al2CoFe, no configuration energies, no U test, no points in the measured range, and inconsistent tables. Gap.
- Experiment vs model (Topic 6): sign agreement only; Landau algebra correct apart from the Eq. (7) remark.
- Statistics and availability (Topic 7): no uncertainties or replicates anywhere; no data statement; SM not public. Gap.

## 8. What would settle the open questions

1. **(Resolves the Critical finding, I-1.)** EXAFS (Co and Fe K edges) or PDF on the films, compared with the Al2CoFe model, plus the DFT strain response recomputed on a disordered cell of the measured composition.
2. SQUID of one film piece flat → convex → flat → concave → flat, with geometry corrections, on two films and an identically mounted reference film (I-2, I-7).
3. XMCD at the Co and Fe L edges under ±0.25% strain to test the predicted Co reversal (I-6).
4. Configuration energies of parallel vs antiparallel Co–Fe states from 0 to ±1% in small steps, at U = 0 and cRPA values, with one consistent table of moments (I-5).
5. Ms(ε) of a stoichiometric or lower-Al reference film measured the same way (I-4).
6. The Hk, Ms, formula, Ku axis, stress unit and modulus behind Figs. 4(b)–(c), and λ with uncertainty (B-10, B-12).
7. Composition with uncertainty and Co:Fe ratio; the SM made public (I-2, Appendix C).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: films with inverse-Heusler-like local order | not established |
| B-08: strain rotates the in-plane easy axis | established |
| B-11: positive magnetostriction, consistent with the rotation | established |
| C-01: Ms rises under compression, falls under tension | established in part |
| C-02: opposite to behaviour commonly reported in Heuslers | established in part |
| E-01: DFT inversion consistent with experiment | established in part |
| E-02: response originates from exchange vs crystal-field competition in an inverse-Heusler-like environment | established in part |
| E-03: sublattice-dependent state with Co/Fe reconfiguration | established in part |
| F-01: compositional tuning can fundamentally alter magnetoelastic behaviour | established in part |
| F-02: establishes strain-controlled sublattice compensation as a route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al content ≈ 52 at.% by EDXS | 1 | Cannot Evaluate | Major | Medium |
| A-02 | films are amorphous | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | 0–0.25% uniaxial strain by bending | 1 | Partially Supported | Minor | Medium |
| A-04 | pre-bent deposition gives reproducible strain states | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | no cracks or buckling up to 0.25% | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | inverse-Heusler-like local order in the films | 3 | Unsupported | Critical | Medium |
| B-01 | tensile strain raises the coercivity along the strain axis | 1 | Supported | none | High |
| B-02 | tensile strain increases the loop squareness along the strain axis | 1 | Contradicted | Minor | Medium |
| B-03 | compression makes the strain axis hard and the perpendicular axis easy | 1 | Supported | none | High |
| B-04 | Mr/Ms values along and across the strain axis | 1 | Supported | none | Medium |
| B-05 | about 90° switch of the anisotropy axis from Hc(φ) | 2 | Supported | none | Medium |
| B-06 | domain imaging shows the same switching | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | SQUID confirms in-plane anisotropy | 1 | Cannot Evaluate | Minor | Medium |
| B-08 | strain rotates the easy axis, showing strong magnetoelastic coupling | 2 | Supported | none | Medium |
| B-09 | the tuning is reversible | 2 | Unsupported | Major | High |
| B-10 | Ku values and their strain dependence | 2 | Unsupported | Minor | Medium |
| B-11 | positive magnetostriction, from the direction of the easy-axis rotation | 2 | Supported | none | High |
| B-12 | λ = 4.8 × 10^-6 | 2 | Unsupported | Minor | Medium |
| B-13 | λ consistent with previous reports | 1 | Partially Supported | Minor | High |
| C-01 | Ms rises under compression and falls under tension | 3 | Partially Supported | Major | Medium |
| C-02 | the Ms trend is opposite to that commonly reported in Heusler alloys | 2 | Partially Supported | Major | Medium |
| C-03 | the conventional band-width picture | 1 | Partially Supported | Minor | Medium |
| C-04 | the inversion shows a fundamentally modified response in the Al-rich regime | 3 | Unsupported | Major | High |
| D-01 | Co2FeAl is ferromagnetic with ≈ 5 µB, as Slater–Pauling predicts | 1 | Supported | none | High |
| D-02 | ordered cells represent the amorphous films | 2 | Unsupported | Major | High |
| D-03 | Al2CoFe is dynamically and thermodynamically stable | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | antiparallel Co–Fe moments and a reduced total moment at zero strain | 2 | Supported | none | Medium |
| D-05 | compression enhances the total moment of Al2CoFe | 2 | Partially Supported | Major | Medium |
| D-06 | tension suppresses the total moment of Al2CoFe | 2 | Contradicted | Major | Medium |
| D-07 | compression flips the Co moment parallel to Fe | 2 | Partially Supported | Major | Medium |
| D-08 | results insensitive to U | 2 | Unsupported | Major | High |
| D-09 | U values within the literature range | 1 | Partially Supported | Minor | Medium |
| D-10 | non-integer moment means Stoner-type magnetism | 1 | Partially Supported | Minor | Medium |
| D-11 | Al nearest neighbours weaken d–d exchange | 2 | Cannot Evaluate | Minor | Medium |
| D-12 | PDOS mechanism, compression stabilises and tension suppresses the moment | 2 | Cannot Evaluate | Major | Low |
| E-01 | the DFT inversion is consistent with the experiment | 2 | Partially Supported | Major | High |
| E-02 | the response originates from exchange vs crystal-field competition in an inverse-Heusler-like environment | 3 | Partially Supported | Major | Medium |
| E-03 | a sublattice-dependent state with strain-induced reconfiguration of Co and Fe moments | 2 | Partially Supported | Major | High |
| E-04 | a one-order-parameter Landau theory cannot capture it | 1 | Partially Supported | Minor | High |
| E-05 | Eq. (5) and the role of the free-energy curvature | 1 | Supported | none | High |
| E-06 | tension can reduce the net moment by increasing aCo or through J | 1 | Partially Supported | Minor | High |
| E-07 | Co2FeAl in a robust basin, Al2CoFe near a soft compensation instability | 2 | Partially Supported | Minor | Medium |
| F-01 | compositional tuning can fundamentally alter magnetoelastic behaviour | 3 | Partially Supported | Major | High |
| F-02 | strain-controlled sublattice compensation as a route to programmable functionality | 2 | Partially Supported | Major | High |
| F-03 | a promising platform for strain-programmable applications | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Gueye et al., Bending strain-tunable magnetic anisotropy in Co2FeAl Heusler thin film on Kapton, Appl. Phys. Lett. 105, 062409 (2014) (paper's [47]) | full_text | confirmed |
| C-002 | F. Mahfouzi, G. P. Carman, N. Kioussis, Magnetoelastic and magnetostrictive properties of Co2XAl Heusler compounds, Phys. Rev. B 102, 094401 (2020) (paper's [48]) | full_text | confirmed |
| C-003 | E. Şaşıoğlu, I. Galanakis, C. Friedrich, S. Blügel, Ab initio calculation of the effective on-site Coulomb interaction parameters for half-metallic magnets, Phys. Rev. B 88, 134402 (2013) (paper's [40]) | full_text | confirmed |
| C-004 | A. Ahmad, S. K. Srivastava, A. K. Das, J. Phys.: Condens. Matter 32, 415606 (2020) (paper's [24]) | abstract | confirmed |
| C-005 | P. Martinez Outomuro et al., Tailoring the Anomalous Nernst Effect of Co/Pt Multilayers Grown on Strained Flexible Substrates, Adv. Electron. Mater. 12, e70423 (2026) (paper's [25]) | abstract | confirmed |
| C-006 | M. Oh, Y. Kim, M. Ha, Strain-decoupled magnetism in flexible spintronic sensors, npj Spintronics 4, 3 (2026) (paper's [26]) | full_text | confirmed |
| C-007 | I. Galanakis, P. H. Dederichs, N. Papanikolaou, Slater-Pauling behavior and origin of the half-metallicity of the full-Heusler alloys, Phys. Rev. B 66, 174429 (2002) | full_text | confirmed |
| C-008 | M. Sawicki, W. Stefanowicz, A. Ney, Sensitive SQUID magnetometry for studying nanomagnetism, Semicond. Sci. Technol. 26, 064006 (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (sections S1, S3, S4, S8, S9; Figs. S1, S3–S9; Table S2) was not available: no ancillary files on arXiv, no published version, and [27] is a placeholder. Nine claims are Cannot Evaluate for this reason, and the Critical finding (I-1) carries Medium confidence because the SM might contain structural data.
- No raw data were available; all plotted values were read from figures cropped at 400 dpi, with reading uncertainties stated in 00_extraction.md.
- [24] was read at abstract level only; [38], [39] and the other references were checked as records only.
- Statements in this review based on the reviewer's recollection rather than an opened source (the Stoner argument in D-12; the band-width picture in C-03; formation energy versus hull stability in D-03) are marked as such and do not carry any verdict on their own.
- Atomic densities of 7–8.5 × 10^28 m^-3 used in I-2 are assumptions (bracketing ordered Co2FeAl), not values from the paper.
