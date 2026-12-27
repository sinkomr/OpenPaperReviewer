# Review of "Reentrant Superconductivity in Strontium Titanate Micropillars Under Elastic Stress"

| | |
|---|---|
| Paper | arXiv:2611.36638v1 |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2611.36638v1) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper loads one Nb-doped SrTiO3 micropillar with a scanning SQUID sensor and reports a diamagnetic signal that weakens at low load and then grows well beyond its pre-contact value. It attributes this to a 90° reorientation of tetragonal domains, and says this explains earlier conflicting compression experiments and supports soft-mode models. The non-monotonic signal against scanner voltage is clearly seen at eight temperatures. The explanation is not established: the pillar's crystal direction is not stated, no domains are observed, and the low-load stage starts near or before contact at some temperatures and is not isolated from heating or coupling changes. The reconciliation with earlier work is argued, not tested: no bulk sample or size series is measured.

**In plain language.** The authors squeezed a tiny pillar of a superconducting crystal and saw its magnetic signal first weaken and then strengthen. That observation is interesting. The paper's reason for it, that regions inside the crystal flipped direction, has not been checked directly. Its account of why earlier experiments disagreed is not yet supported.

## 2. What the paper establishes

- A FIB-milled pillar can be loaded with a scanning SQUID sensor while both susceptibility and a force signal are recorded (A-01, A-02, G-01 in its narrower form).
- At low temperature the diamagnetic signal is non-monotonic through contact and loading and ends 3 to 4 times its earlier extremum (B-01, B-03, B-04).
- A titanium pillar shows only small contact-related changes over its own load range (D-02, D-05).
- A signal at high load persists slightly above the range of the pre-contact one (C-01, C-03).
- All raw traces at each temperature are plotted, which made the checks here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The reconciliation of earlier experiments is not shown (F-01)

The abstract says the result "explains previous contradictory experiments". No bulk sample, size series or domain measurement is reported (pp. 12–13). The proposed account is that bulk crystals are suppressed under compression because reorientation is incomplete. Reference [37], on bulk crystals of the same doping, reports a fall in Tc followed by a recovery to about the unstrained value, and attributes it to a polar transition [C-001]; the paper does not discuss that recovery. The text on pp. 12–13 words the account as a suggestion; the abstract does not. To resolve: compare pillars and bars of one crystal and orientation at matched strain.

### 3.2 Major

#### I-2: The domain mechanism rests on no domain or orientation data (E-02, E-03, E-01)

The pillar axis direction is not given. Without it, one cannot say that any tetragonal axis lies along the load. No measurement images domains. The stress "steps" are one zoomed trace with features of a few MPa (Fig. S1). Ramps at eight temperatures repeat the sequence, which would need the domain state to reset each time; this is not discussed. Alignment of c perpendicular to [001] stress is established [C-007], so reorientation is a reasonable candidate. To resolve: orientation, domain imaging, and pillars along [100] and [111].

#### I-3: The low-load "suppression" is not tied to stress or isolated from other causes (B-01, C-04, B-06, D-03)

At 247–328 mK the signal turns near 3.6 V, before the stated 4 V contact, with the stress trace at its floor (digitized from Fig. 2). The half-recovery stress ranges from about 3 to 59 MPa between temperatures. The "no stress" reference is the turning point of a height-dependent approach curve. The Ti control stops near 40 MPa and, being a metal, does not test heating of an oxide pillar by the sensor. To resolve: fixed-load temperature sweeps, load–unload cycles, thermometry at contact and a coupling model.

#### I-4: The suppressed Tc and superfluid-density statements exceed the data (C-02, C-05)

p. 7 gives a low-load Tc of about 250 mK. At 356 mK the low-load signal is still about half the reference (Fig. 4a), so screening persists there. The signal is also positive at 247–328 mK, which removing screening cannot produce. No conversion from mutual inductance to superfluid density is made, and the penetration depth (about 0.87 µm at optimal doping [C-017]) is not small against the 3 µm radius.

*Calculation (scale check).* At 5 MPa and E = 100 GPa the strain is 5×10⁻⁵. The largest coupling plotted in [C-003] (combined value 476 K) gives |ΔTc| ≈ 476 K × 5×10⁻⁵ ≈ 24 mK; linear scaling of the tensile data in [C-002] (45 % at about 0.04 %) gives about 21 mK. The claimed drop is 130 mK. Both estimates assume linearity and uniform strain; a local stress concentration would change them.

#### I-5: Support for soft-mode models is a conditional sign match (E-07)

The signs agree only if the domain assignment holds. No Tc against measured strain and no quantitative comparison is given.

#### I-6: The mesoscopic-sample rule is a generalization from one pillar (F-05)

No size dependence is measured. Higher mobility near free surfaces is reported for PbZrTiO3 films [C-011], not for this system.

#### I-7: Advantages of the technique are stated beyond what is shown (G-01)

Loading and sensing together works. "Homogenous" and "huge" strains are not shown: the maximum is about 100 MPa (strain at most about 0.1 %), the force calibration is mentioned but not described, and homogeneity is not measured.

## 4. Minor and cosmetic points

- B-02: at 356 mK the suppression is about 50 %, outside the 70–100 % stated "for all other temperatures".
- F-02: [37] shows no Tc clearly above the unstrained value, but does show a rise after a dip; p. 13 should say so.
- B-03: "400%" enhancement does not follow from Fig. 4a (ratios 2.3–4.5).
- B-07: Figs. 2 and 4a differ by factors near 1.2 and 1.3 at 247 and 282 mK.
- B-05: saturation is seen only from 13 to 247 mK.
- C-03: the 405 mK signal rests on one ramp.
- A-03, A-05: contact point and force calibration have no uncertainty.
- D-01: the control was not loaded to the same stress.
- D-04: hcp titanium is not isotropic.
- E-06: [4] does not treat c-axis strain; in [11] the sign under uniaxial compression depends on couplings.
- F-03: [41] is plastic deformation.
- F-06: [82] does not address defect statistics against sample size.
- p. 3: sample ground to about 30 µm but about 35 µm milled away.
- References [2] and [25] are the same work.
- p. 7 refers to "Fig. 1" where Fig. 2 is meant.

## 6. References

[36] and [66] support their uses. [37] supports the carrier density, and the p. 13 sentence only in part. [11] and [4] support soft-mode pairing only in part for the c-axis statement. [41] concerns plastic deformation. [82] does not support its sentence. [40], [78] and [16] support theirs. [65] and [39] could not be read; [72] and [91] were read as abstracts only.

## 7. Methods

Sound: simultaneous force and susceptibility recording, all traces shown, SEM before and after, a non-oxide control. Gaps: no background treatment or coupling model; no described force calibration; no thermometry under contact; no orientation or domain data; one pillar; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding is item 4 together with items 1 and 2.

1. State the pillar orientation and image the domains unloaded and loaded.
2. Temperature sweeps at fixed load, with load–unload cycles and thermometry.
3. A second orientation ([111]), where reorientation should not be driven.
4. Pillars and bars from one crystal at matched measured strain; discuss the recovery reported in [37].
5. Force calibration, coupling model and background subtraction; deposited traces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: suppressed at low stress, enhanced at high | established in part |
| C-04: the behaviour is reentrant superconductivity | established in part |
| E-02: origin is a 90° domain reorientation | established in part (only as a candidate) |
| E-07: supports soft-mode models | established in part (conditional sign match) |
| F-01: explains earlier contradictory experiments | not established |
| G-01: unique advantages of the technique | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pillar fabrication | 1 | Supported | none | High |
| A-02 | No deformation after loading | 1 | Supported | none | Medium |
| A-03 | Contact point | 1 | Partially Supported | Minor | Medium |
| A-04 | Strain scale | 1 | Supported | none | Medium |
| A-05 | Maximum stress | 2 | Partially Supported | Minor | Medium |
| B-01 | Two regimes against stress | 2 | Partially Supported | Major | High |
| B-02 | Size of the suppression | 1 | Partially Supported | Minor | High |
| B-03 | Size of the enhancement | 2 | Contradicted | Minor | High |
| B-04 | Instability at low load | 1 | Supported | none | High |
| B-05 | Saturation at high stress | 1 | Partially Supported | Minor | High |
| B-06 | Pre-contact reference | 2 | Partially Supported | Major | High |
| B-07 | Fig. 4a reproduces Fig. 2 | 1 | Contradicted | Minor | High |
| C-01 | Unstressed Tc | 1 | Supported | none | Medium |
| C-02 | Tc suppressed at low stress | 3 | Contradicted | Major | High |
| C-03 | Tc enhanced at high stress | 2 | Partially Supported | Minor | Medium |
| C-04 | Reentrant superconductivity | 3 | Partially Supported | Major | Medium |
| C-05 | Superfluid density | 2 | Unsupported | Major | Medium |
| D-01 | Same procedure on the control | 1 | Partially Supported | Minor | High |
| D-02 | Small features in the control | 1 | Supported | none | Medium |
| D-03 | Artefacts excluded | 2 | Unsupported | Major | Medium |
| D-04 | Titanium isotropy | 1 | Partially Supported | Minor | Medium |
| D-05 | Titanium Tc | 1 | Supported | none | High |
| E-01 | Stress steps indicate domains | 3 | Unsupported | Major | Medium |
| E-02 | Origin is a 90° reorientation | 3 | Partially Supported | Major | Medium |
| E-03 | Initial single domain | 2 | Unsupported | Major | Medium |
| E-04 | Stress aligns c perpendicular | 1 | Supported | none | Medium |
| E-05 | Sign of strain after reorientation | 1 | Supported | none | High |
| E-06 | Models predict c-compression lowers Tc | 2 | Partially Supported | Minor | High |
| E-07 | Support for soft-mode models | 3 | Partially Supported | Major | Medium |
| F-01 | Contradictions explained | 3 | Unsupported | Critical | Medium |
| F-02 | No enhancement in Herrera or HR33 | 2 | Partially Supported | Minor | Medium |
| F-03 | Compression results in the literature | 1 | Partially Supported | Minor | High |
| F-04 | Tensile strain raises Tc | 1 | Supported | none | High |
| F-05 | Mesoscopic samples enhance | 3 | Unsupported | Major | Medium |
| F-06 | Defect statistics | 1 | Unsupported | Minor | High |
| F-07 | Debye to Fermi ratio | 1 | Supported | none | High |
| G-01 | Technique advantages | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Herrera and Sochnikov 2020 [37] | full text | confirmed |
| C-002 | Herrera et al. 2019 [36] | full text | confirmed |
| C-003 | Dunnett et al. 2018 [11] | full text | confirmed |
| C-004 | Edge et al. 2015 [4] | full text | corrected |
| C-005 | Rowley et al. [40] | full text | confirmed |
| C-006 | Hameed et al. 2022 [41] | full text | confirmed |
| C-007 | Chang 1972 [66] | abstract | confirmed |
| C-008 | Müller et al. 1970 [65] | metadata | unverified |
| C-009 | Pfeiffer and Schooley 1970 [39] | metadata | unverified |
| C-010 | Huang et al. 2016 [82] | full text | confirmed |
| C-011 | Gao et al. 2014 [78] | full text | confirmed |
| C-012 | Gastiasoro et al. 2020 [16] | full text | confirmed |
| C-013 | Thiemann et al. 2018 [77] | full text | confirmed |
| C-014 | Li et al. 2021 [72] | abstract | confirmed |
| C-015 | Lytle 1964 [54] | abstract | confirmed |
| C-016 | Uwe and Sakudo 1976 [91] | abstract | confirmed |
| C-017 | Collignon et al. 2017 | full text | confirmed |
| C-018 | Franklin et al. 2021 [17] | abstract | confirmed |
| C-019 | Pfeiffer and Schooley 1967 [42] | abstract | confirmed |

## Appendix C: Limits of this review

- References [65] and [39] were not read; several others only as abstracts. Most background references were not checked.
- Raw data were not available. Values were digitized from the figures (about ±2 Φ0/A before magnification, ±0.05 V, ±1 MPa).
- The stress calibration, orientation and sensor geometry are not given, so size estimates are approximate.
- The only supplementary item is Fig. S1.
- Pfeiffer's sample HR33 could not be checked at source.
- Whether the experiment's temperature under contact differed from the stage cannot be judged from the paper.
