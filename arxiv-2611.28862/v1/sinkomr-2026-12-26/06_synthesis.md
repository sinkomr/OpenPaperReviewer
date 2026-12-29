# Review of "Thickness-Dependent Morphology and Electrical Transport in Ultrathin Amorphous MoSi Films"

| | |
|---|---|
| Paper | arXiv:2611.28862v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports AFM roughness of Si-capped Mo50Si50 films, room-temperature sheet resistance from 0.96 to 30 nm, and R(T) for 1.54- and 30-nm films. The measurements themselves largely hold: the capped surfaces are smooth, the 30-nm film superconducts, the 1.54-nm film's resistance rises on cooling, and its 2–20 K conductance is close to logarithmic with a size that fits two-dimensional quantum corrections. The abstract's statement that this "clearly indicates a superconductor-insulator transition" is not shown: there are no data below 2 K, and the paper's own discussion calls the film a diffusive conductor. The thickness story is weaker than written: only the 0.96-nm film departs from 1/d beyond the scatter, one film inside the "1/d" range is absent from two figures, and a constant resistivity with an inactive interface layer of about 0.8 nm also describes the data.

**In plain language.** The authors made very thin metal-alloy films and measured how smooth they are and how well they conduct. The films' surfaces are smooth and the thinnest ones conduct poorly. The data do not show that a thin film turns into an insulator, and do not pin down the thickness at which its behaviour changes.

## 2. What the paper establishes

- The capped stacks have RMS roughness of 0.10–0.19 nm, below both reference surfaces (A-03, A-05); the paper rightly says AFM cannot show MoSi continuity (A-09).
- The 30-nm film superconducts near 2.6 K (C-01, C-02); the 1.54-nm film rises to 1.85 times its room-temperature resistance with no transition above 2 K (C-03, C-05); the two differ qualitatively (C-13).
- The 2–20 K conductance is approximately logarithmic (C-07, C-08), with prefactor 0.76 in units of e²/(πh) (C-09), consistent with quantum corrections (C-10). Hopping and activated forms fit worse; my refit of digitized data confirms this (C-11).
- Tables 3 and 4 recompute, and the stated power-law fit reproduces (B-02, B-06, B-07).
- Transport is strongly thickness dependent in the thinnest films (D-02); the 0.96- and 1.54-nm films, grown at one setting, already differ far more than 1/d predicts.

## 3. Main problems

### 3.1 Critical

#### I-1: A superconductor–insulator transition is claimed but not shown (C-04)

Only two films were cooled, to about 2 K. The 1.54-nm film's conductance falls only from about 172 to 151 µS between 20 and 2 K, and the paper's own fit would reach zero only near 10⁻⁷ K. The Discussion and Conclusions describe it as a strongly disordered diffusive conductor, not an insulator. The Tc(d) laws the paper cites would put a 1.54-nm film's Tc at about 0.70 K [C-001] or 0.39 K [C-002] (Mo-rich films, so indicative only), below the measured range. The film's 6.6 kΩ/sq at 2 K lies near h/4e², but that alone does not identify a transition. To resolve: data below 0.3 K with magnetic field on several thicknesses, or remove the sentence.

### 3.2 Major

#### I-2: Where and why the thickness behaviour changes is not fixed (B-04, B-05, D-03)

Rs·d is 553 µΩ·cm at 1.54 nm and 545 µΩ·cm for one 2.4-nm film, inside the range the paper calls 1/d. So the departure is carried by one film, at 0.96 nm (B-04). For that film a change of material resistivity is not separated from a reduced conducting thickness: Rs = ρ/(d − d0), with ρ = 316 µΩ·cm and d0 = 0.78 nm (my fit), matches the seven films from 0.96 to 5 nm (4.08 nm left out) within about 20% (B-05). That fit leaves only 0.18 nm of conducting layer at 0.96 nm, so a uniform inactive layer is not literally physical there; a patchy or intermixed layer was not tested either. Mo and Si are known to intermix at interfaces [C-011], though that source concerns elemental multilayers. The two thinnest films were also grown at lower sputter power, which confounds the step from 1.54 to 1.92 nm, though not the one from 0.96 to 1.54 nm. That transport depends strongly on thickness is not in doubt. The closing sentence of the Conclusions (D-03) needs narrowing for another reason: the capped surface, not the MoSi layer, is what was shown to be smooth. To resolve: measured thickness and a single-condition series below 2 nm.

![Rs times d against nominal thickness](figures/rsd_vs_thickness.png)

*What to look at. Redrawn by the reviewer from Table 3 of Leha et al., arXiv:2611.28862v1, with the reviewer's fit added; x bars read from the paper's Fig. 4.*

#### I-3: The 1/d range has an exception that two figures omit (B-01)

The 4.08-nm film has Rs·d = 284 µΩ·cm, 35% below the line, and a lower Rs than the 5-nm film. The text discloses leaving it out of the fit, for lack of thickness verification that no film has. Figs. 4 and 5 do not plot it. With all six films from 1.92 to 5 nm the exponent is 1.32 ± 0.26 instead of 1.04. The abstract and conclusions state the range without the exception. To resolve: plot it, and measure that film's thickness.

#### I-4: The non-monotonic roughness rests on one value per thickness (A-04)

Sq differs by 0.07–0.10 nm between neighbouring thicknesses, with no number of areas or spread. What is shown is that these four images differ. To resolve: several areas per sample and a repeat sample.

## 4. Minor and cosmetic points

- No independent ground for calling the 4.08-nm point a sample variation (B-03).
- Erbe et al.'s B = 1.06 is the exponent in Tc·d = A·Rs^(−B), not an Rs(d) exponent (B-08).
- dc = 1.38 nm is below the quoted 1.5–2 nm range, and dc marks vanishing Tc, not a resistivity onset (B-09).
- The size of the thickness uncertainty is not stated or propagated (B-10).
- No sapphire or Si3N4 data are shown (B-11).
- Cooling–warming agreement is shown for one film only (C-06); the "ultrathin regime" statement rests on the 1.54-nm film (C-12); a "progressive" mechanism is not shown (D-01).
- Profile-parameter interpretations come from one line per sample (A-06, A-07); the Si-only reference is not matched (A-08).
- The length scales attributed to Banerjee et al. are a general remark in that paper's abstract (E-01).
- The log fit has systematic residuals of up to about 0.6 µS; "approximately logarithmic" is the right wording (C-07).
- The abstract sentence "shows a strong resistance increase upon cooling clearly indicates" is ungrammatical.
- "Amorphous" is an expectation from the literature, not a measurement, as the Methods state (A-02).

## 6. References

Read in full: refs. 7, 9, 15, 27, 32. Abstract only: 13, 21, 28, 29, 31. All support their use except ref. 27, which does not give an Rs(d) exponent (B-08), and ref. 7, whose length scales are stated more firmly than it measured them (E-01). All 34 records match.

## 7. Methods

Sound: capped stacks with rotation, nominal composition consistent with rates, identical AFM processing with reference surfaces, a stated R(T) scaling, honest statement of what AFM and zero-field data cannot show. Gaps: change of sputter power within the series, no measured thickness or composition, no AFM replication, no Rs uncertainties, no data below 2 K, no data statement.

## 8. What would settle the open questions

1. R(T) below 0.3 K with field on 1.54 nm and neighbouring thicknesses (resolves the Critical finding; this is the smallest set for it).
2. XRR or TEM thickness for the 0.96-, 1.54- and 4.08-nm stacks.
3. A thickness series from 1 to 2 nm at one sputter setting.
4. AFM on several areas per sample.
5. Magnetoresistance to separate localization and interaction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: smooth capped surfaces, RMS < 0.2 nm | established |
| A-04: non-monotonic thickness dependence | established in part |
| B-01: Rs ∝ 1/d for 1.9–5 nm | established in part |
| B-04: deviation below 1.5–2 nm | established in part |
| C-01: 30-nm film superconducts | established |
| C-03: 1.54-nm resistance rises on cooling | established |
| C-04: superconductor–insulator transition | not established |
| C-07: logarithmic conductance | established |
| C-10: consistent with quantum corrections | established |
| D-02: thickness-sensitive transport regime | established |
| D-03: smooth morphology with thickness-driven transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nominal composition | 1 | Supported | — | Medium |
| A-02 | Amorphous state expected | 1 | Supported | — | Medium |
| A-03 | Capped surfaces are smooth | 1 | Supported | — | High |
| A-04 | Non-monotonic roughness rests on one value per thickness | 2 | Partially Supported | Major | Medium |
| A-05 | Stacks smoother than references | 1 | Supported | — | High |
| A-06 | Profile interpretation from single lines | 2 | Partially Supported | Minor | Medium |
| A-07 | 2.4-nm profile features | 2 | Partially Supported | Minor | Medium |
| A-08 | MoSi interlayer and surface evolution | 2 | Partially Supported | Minor | Medium |
| A-09 | AFM cannot show MoSi continuity | 1 | Supported | — | High |
| B-01 | 1/d scaling needs the 4.08-nm exception stated | 1 | Partially Supported | Major | Medium |
| B-02 | Stated fit reproduces | 1 | Supported | — | High |
| B-03 | Exclusion of 4.08 nm not justified | 1 | Unsupported | Minor | High |
| B-04 | Onset at 1.5–2 nm not resolved | 2 | Partially Supported | Major | Medium |
| B-05 | Inactive-layer alternative not excluded | 2 | Unsupported | Major | Medium |
| B-06 | Replicate scatter | 1 | Supported | — | High |
| B-07 | Effective resistivity statistics | 1 | Supported | — | High |
| B-08 | Exponent comparison is not like for like | 2 | Unsupported | Minor | High |
| B-09 | dc values compared with a resistivity onset | 2 | Partially Supported | Minor | High |
| B-10 | Thickness uncertainty not carried through | 1 | Partially Supported | Minor | High |
| B-11 | Unreported substrate data | 1 | Cannot Evaluate | Minor | High |
| C-01 | 30-nm film superconducts | 1 | Supported | — | High |
| C-02 | Tc of the thick film | 1 | Supported | — | Medium |
| C-03 | Resistance rises on cooling | 1 | Supported | — | High |
| C-04 | Superconductor–insulator transition not shown | 2 | Unsupported | Critical | High |
| C-05 | No transition above 2 K | 1 | Supported | — | High |
| C-06 | Sweep agreement shown for one film | 1 | Partially Supported | Minor | High |
| C-07 | Approximately logarithmic conductance | 1 | Supported | — | High |
| C-08 | Fitted slopes | 1 | Supported | — | High |
| C-09 | Prefactor | 1 | Supported | — | High |
| C-10 | Consistent with quantum corrections | 2 | Supported | — | Medium |
| C-11 | Hopping and activated forms disfavoured | 1 | Supported | — | Medium |
| C-12 | Regime statement rests on one film | 2 | Partially Supported | Minor | High |
| C-13 | Thick and thin films differ | 2 | Supported | — | High |
| D-01 | Progressive mechanism not shown | 2 | Partially Supported | Minor | Medium |
| D-02 | Transport is strongly thickness dependent | 2 | Supported | — | Medium |
| D-03 | Smooth MoSi morphology is inferred from the cap | 2 | Partially Supported | Major | Medium |
| E-01 | Structural length scales overstated | 1 | Partially Supported | Minor | High |
| E-02 | Crystallization depends on composition and thickness | 1 | Supported | — | Medium |
| E-03 | 4-nm a-MoSi detector | 1 | Supported | — | High |
| E-04 | Banerjee critical thickness | 1 | Supported | — | High |
| E-05 | Erbe critical thicknesses | 1 | Supported | — | High |
| E-06 | Graybeal and Beasley result | 1 | Supported | — | Medium |
| E-07 | Hopping reported in a-MoSi | 1 | Supported | — | High |
| E-08 | Interaction corrections in 2D | 1 | Supported | — | Medium |
| E-09 | Mo/Si multilayer corrections | 1 | Supported | — | Medium |
| E-10 | Pearl model in MoSi | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Erbe et al. (arXiv:2312.00528) | full_text | confirmed |
| C-002 | Banerjee et al. (doi:10.1088/1361-6668/aa76d8) | full_text | confirmed |
| C-003 | Korneeva et al. (doi:10.1088/0953-2048/27/9/095012) | full_text | confirmed |
| C-004 | Liu et al. (doi:10.1016/j.jpcs.2020.109818) | full_text | confirmed |
| C-005 | Ceccarelli et al. (doi:10.1103/PhysRevB.100.104504) | full_text | confirmed |
| C-006 | Graybeal and Beasley (doi:10.1103/PhysRevB.29.4167) | abstract | confirmed |
| C-007 | Buchstab et al. (doi:10.1103/PhysRevB.50.10063) | abstract | confirmed |
| C-008 | Altshuler, Aronov and Lee (doi:10.1103/PhysRevLett.44.1288) | abstract | confirmed |
| C-009 | Krause et al. (doi:10.1021/acsami.6b12413) | abstract | confirmed |
| C-010 | Lee and Ramakrishnan (doi:10.1103/RevModPhys.57.287) | abstract | confirmed |
| C-011 | Bajt et al. (doi:10.1117/1.1489426) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data: AFM maps and R(T) files are not available. Values from Figs. 4, 6 and 7 were read or digitized by the reviewer (Fig. 7 conductance to about ±0.1–0.2 µS).
- Refs. 13, 21, 28, 29, 31 and C-011 were read only as abstracts.
- Refs. 9, 15 and 32 were read as arXiv versions.
- Other references were checked for their records only.
- Judgements on AFM replication practice and on granular-film transport are unverified field knowledge.
