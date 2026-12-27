# Review of "Determination of Burgers-vector directions of threading edge dislocations in GaN by phase-contrast microscopy"

| | |
|---|---|
| Paper | arXiv:2610.07837, v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); effort: none exposed (Phase 7 sub-agent, same model) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper claims that, in phase-contrast microscopy (PCM) images of c-plane GaN, rotating the direction from the dark minimum to the bright maximum of a point-like dislocation contrast by 90° counterclockwise gives the in-plane Burgers-vector direction of a threading edge dislocation (TED), and that the contrast mainly reflects the in-plane dilatation εxx + εyy through the photoelastic effect. The rule is read correctly from the figures for the readable cases on an ammonothermal wafer (b1, b2, b3, b5 against X-ray topography, XRT), the six contrast types on an HVPE chip follow the rule's symmetry, and one HVPE dislocation was checked by TEM and LACBED. What does not hold as written is the breadth: "verified" rests on one dislocation of one of six types, the rate of agreement and the number of dislocations analysed are not reported, two of the six directions (b4, b6) are unreadable in the calibration, and the sign convention behind "counterclockwise" is not stated. The mechanism is hedged by the authors and is only partly supported (same symmetry, no test of polarity, magnitude or profile).

**In plain language.** The authors show that a fast optical microscope picture of a dislocation in gallium nitride looks like a bright-and-dark pair, and that the direction of that pair tells which way the dislocation's lattice shift points. They checked this against X-ray images on one crystal and against an electron-microscope measurement of a single dislocation on another. The idea looks sound and useful, but it is shown for a handful of examples, so it is not yet known how often it is right.

## 2. What the paper establishes

- A-01, A-02, A-03, A-07: the sample, XRT geometry and honeycomb-defect description are consistent with the cited work and recompute (the XRT angles reproduce from the lattice constants).
- B-01, B-02, B-03, B-06: on the ammonothermal wafer, the b1, b2 and b3 dislocations (bundle and isolated) and the b5 dislocation show a dipole whose boundary is parallel to b and whose dark-to-bright direction, rotated by 90° counterclockwise, gives the XRT b. The paper states honestly that b4 and b6 are unreadable and that inclination is tied to b in this wafer.
- C-02, C-04, C-06, C-07, C-08: on the HVPE chip six contrast types follow the same rule, with iv–vi the polarity reverse of i–iii. For the TEM dislocation, the labelled node counts reproduce (n = 0, 4, −5 for b = 1/3[112̄0]; the nodes themselves could not be counted in the rendered figure) and the weak-beam images agree that b has no c component.
- E-02: for the readable examples shown, the stated rule holds.
- D-01, D-06: the photoelastic algebra is correct under its assumptions; the estimated phase (7.6 × 10⁻³ rad) is far below 1 rad and robust to errors in the photoelastic coefficients.
- E-03, E-04: rapid, nondestructive detection of GaN TDs is supported by Ref. 24, and no b-direction relationship was found in the cited abstracts.

Methods done well: the paper states where the method fails (b4 and b6), names the b–inclination confound, uses a second sample to try to break it, makes a prediction on the HVPE chip before the TEM, and checks the TEM result with two independent methods (weak-beam invisibility and LACBED node counts). The numbers in the Supplement reproduce.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The TEM "verification" covers one dislocation (C-10)

The abstract says the Burgers vector predicted from the phase contrast "was verified" by weak-beam dark-field TEM and LACBED. The evidence is one FIB specimen from one pit in array v (Figs. 3–4), one of six types. For that dislocation the axis of b agrees with the prediction, and so does the sign under a convention that is not stated (C-09). Types i–iv and vi have no TEM check, and the match between a feature imaged 36 µm below the surface and the chosen surface pit rests on one arrow among several pits in Fig. 3(c). The authors could reply that the abstract sentence is singular and that the single pit is disclosed (p. 7, Fig. 3(c), (d)); that is true, but the paper offers it as the verification of the six-type prediction ("To verify this prediction, representative dislocations were analyzed", p. 7; "Thus, the Burgers vector of a threading edge dislocation can be determined", p. 8), and only one dislocation is reported. A random assignment among the six signed directions would match the axis with probability 1/3 and the axis and sign together with probability 1/6, so one agreement is real but small evidence. This is the weak point because the ammonothermal calibration has the b-versus-inclination confound (B-06) and the HVPE check is the only independent test. What would resolve it: TEM or XRT Burgers vectors for at least one dislocation of each type, with the number of agreements and failures counted, and the convention (line sense, face viewed, registration of the LACBED pattern) stated.

#### I-2: The method claim has no accuracy, coverage or sign convention (E-01)

The headline claim is that the direction "can be determined". The evidence shows feasibility on two samples (one ammonothermal wafer, one HVPE chip). It does not give the number of dislocations analysed per type, how the "representative" examples were chosen, the fraction in agreement, or the fraction that fit none of types i–vi ("At least six types"). In the calibration, four of six directions are established (B-03, B-07). The sign of b, which the rule "counterclockwise" depends on, needs the line sense and the viewed face; the paper gives a two-dimensional schematic only (Supp. Fig. 1; A-04, C-09). In the HVPE chip, the inclination of the dislocations of types i–vi is not measured, and the argument that line direction and b are uncorrelated rests on arrows in Supp. Fig. 2(b) whose assignment is not described and on a b that is not independently known there (C-05). The authors could reply that the abstract scopes the rule to "the threading edge dislocations examined" and that the b4/b6 failures and the b–inclination confound are stated (pp. 6, 11); that scope covers the rule sentence (E-02), not "we demonstrate ... can be determined" or the closing method claim, and the stated limits do not cover the missing counts, the single TEM dislocation or the sign convention. The strongest supported statement is feasibility for point-like TEDs with a clear dipole on two samples. What would resolve it: a table of counts and agreements per type from at least two HVPE samples with independent b, the measured inclination per type, and the stated convention.

## 4. Minor and cosmetic points

- A-04, A-05: the XRT images are not shown here; the isolated dislocations are assumed to be edge dislocations in Ref. 20, which argues that c+a character is improbable for those matched to a bundle and says only that the remaining isolated dislocations "may include c+a dislocations".
- A-06, C-03: "unchanged with focal position" is stated for both samples with no image at another focal position.
- B-05: the inclination explanation for the streaks of b4–b6 is untested at 3–4.5° (Ref. 24 has dots against lines at about 8°); it is confounded with b.
- B-07, C-01, C-05, C-09, C-11: each holds in a narrower form (four of six directions; inclination of types i–vi not measured; arrows in Supp. Fig. 2b undefined; sign convention; arrays checked by eye).
- C-12: "misfit dislocations" is an unsupported suggestion; lineups of edge dislocations in GaN, with a calculation for parallel Burgers vectors, are reported in the Ref. 37 abstract and are not discussed.
- D-03: the counterclockwise Raman rule could not be checked (abstracts only; Ref. 33 title only).
- D-04, D-05: the dipole orientation cannot tell εxx + εyy from εxx alone; for the stated theoretical p's (p11 + p12 > 0) and a positive-phase-contrast objective, Eq. (12) appears to predict the opposite polarity to the Raman-matched rule (a conditional calculation: it depends on the sign of p11 + p12, which the paper says is uncertain, and on absorption). The model uses a 2-D lateral PSF of σ = 0.17 µm, while the observed dipole lobes are separated by about 1.3 µm. Raw contrast is not reported, so the 7.6 × 10⁻³ rad estimate cannot be compared with the data.
- E-05: Refs. 21–22 and 24 report PCM discrimination of dislocation types; the statement holds only for Burgers-vector direction.
- E-06: the 3 × 10⁶ cm⁻² density at which dislocations are resolved is not in Ref. 24 (7 × 10⁵ cm⁻² sample).
- Cosmetic: c-axis tilt 1.3° (p. 6) against 1.2° in Ref. 20; Ref. 24 attributes detection to in-plane shear and this paper to εxx + εyy without comment; g = 1̄1̄20 in the text and 112̄0 in the Fig. 4 caption; Ref. 19 volume 640 (record: 650); stray "20)" in Ref. 28; Ref. 20 has no title or year and is now published (Appl. Phys. Lett. 129, 161903); n0 is not given for Eq. (12).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Ref. 20 (full text): supports in part. The b1–b6 and the inclination inputs are there; isolated dislocations are assumed edge; c-axis tilt is 1.2°.
- Ref. 24 (full text): supports rapid nondestructive detection and the dot-versus-line contrast; it does not contain the 3 × 10⁶ cm⁻² density, and it attributes detection to in-plane shear and reports TED/TSD/TMD discrimination.
- Refs. 32–35 (Raman): abstracts support Raman dipoles that specify b; the counterclockwise rule could not be checked and Ref. 33 was reached by title only.
- Davydov and Tikhonov (photoelastic constants), Ref. 31, Ref. 37, Refs. 21–23: abstracts only; consistent with their use, with the points in D-02, C-12 and E-05.
- Refs. 26–30 (LACBED method) and Ref. 36 (textbook): only the abstract of Ref. 28 (Cherns and Preston) was opened; the others were not (records only or none).

## 7. Methods

Eight topics (see `05_methods.md`). Sound: the XRT geometry, node counts, phase estimate and photoelastic algebra reproduce; the paper reports its failures and its confound. Gaps: unadjusted contrast and focal series, sign convention and registration, counts and selection, independent inclination, polarity and profile test of the model, raw data.

## 8. What would settle the open questions

1. (Smallest set for the Major findings.) TEM or XRT Burgers vectors for a counted set of HVPE dislocations of every type, with agreements and failures, the stated line sense and face, and the registration of the LACBED pattern.
2. A table of measured inclination per contrast type, and a sample tilt series at fixed b.
3. Raw images, unadjusted contrast, a focal series, and the polarity compared with Raman and with the sign of p11 + p12, including a 3-D defocused profile model.
4. The full text of Ref. 33 and Ref. 35 for the Raman rotation rule.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-10: predicted b verified by TEM and LACBED | established in part (one dislocation of one type) |
| E-01: in-plane Burgers-vector direction of TEDs can be determined from the contrast | established in part (feasibility on two samples; accuracy and coverage not shown) |
| E-02: dark-to-bright rotated 90° counterclockwise gives b | established (for the readable examples shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The threading-dislocation density was approximately 3 × 10⁴ cm−2, allo… | 1 | Supported | none | High |
| A-02 | The X-ray wavelength was λ = 1.4 Å, with an incidence angle α = 5° and… | 1 | Supported | none | High |
| A-03 | Honeycomb defects have been reported to consist of threading-edge-disl… | 1 | Supported | none | Medium |
| A-04 | the Burgers-vector direction can be uniquely determined from the brigh… | 2 | Partially Supported | Minor | Medium |
| A-05 | isolated dislocations whose XRT bright/dark contrast and trace directi… | 1 | Partially Supported | Minor | Medium |
| A-06 | The arrangement of bright and dark dislocation contrast did not change… | 1 | Unsupported | Minor | Medium |
| A-07 | Only brightness and contrast adjustments were applied to the images; n… | 1 | Supported | none | Medium |
| B-01 | For b1, both the dislocation bundle and the isolated dislocation exhib… | 2 | Supported | none | High |
| B-02 | The same relationship was also observed for b2 and b3. | 2 | Supported | none | High |
| B-03 | The Burgers vector could still be determined for b5, whereas for b4 an… | 1 | Supported | none | High |
| B-04 | The resulting dislocation-line inclinations relative to the optical ax… | 1 | Supported | none | Medium |
| B-05 | thus, the larger inclinations for b4–b6 account for the superimposed l… | 2 | Partially Supported | Minor | Medium |
| B-06 | this sample alone cannot distinguish whether the phase-contrast patter… | 1 | Supported | none | High |
| B-07 | The relationship was first established for threading edge dislocations… | 2 | Partially Supported | Minor | Medium |
| C-01 | In this crystal, threading edge dislocations are generally nearly para… | 1 | Partially Supported | Minor | Medium |
| C-02 | At least six types of bright/dark contrast arrangements, labeled i–vi,… | 1 | Supported | none | Medium |
| C-03 | The bright/dark arrangement of the point-like contrast was confirmed t… | 1 | Unsupported | Minor | Medium |
| C-04 | Types ii–vi are similarly predicted from their bright/dark arrangement… | 2 | Supported | none | Medium |
| C-05 | an HVPE-grown GaN sample in which no correlation was observed between … | 2 | Partially Supported | Minor | Medium |
| C-06 | The resulting pits approximately coincide with the phase-contrast feat… | 1 | Supported | none | Medium |
| C-07 | The dislocation contrast disappears in Fig. 4(b) but remains visible i… | 1 | Supported | none | Medium |
| C-08 | Solving these equations gives b = 1/3[112̅0] | 1 | Supported | none | Medium |
| C-09 | which coincides with the direction obtained by rotating the direction … | 2 | Partially Supported | Minor | Medium |
| C-10 | The Burgers vector predicted from the phase contrast was verified by w… | 2 | Partially Supported | Major | Medium |
| C-11 | the Burgers vectors of the dislocation arrays labeled i–vi in Fig. 2(a… | 1 | Partially Supported | Minor | Medium |
| C-12 | This is difficult to reconcile with a simple low-angle grain-boundary … | 1 | Unsupported | Minor | Medium |
| D-01 | Therefore, the change in the average refractive index is proportional … | 1 | Supported | none | High |
| D-02 | Assuming a straight edge dislocation with its line nearly parallel to … | 1 | Supported | none | Medium |
| D-03 | Specifically, rotating the direction from the minimum of the low-waven… | 2 | Cannot Evaluate | Minor | Low |
| D-04 | This agreement suggests that phase-contrast microscopy and Raman spect… | 2 | Partially Supported | Minor | Medium |
| D-05 | Analysis based on the photoelastic effect further suggests that the ph… | 2 | Partially Supported | Minor | Medium |
| D-06 | an order-of-magnitude estimate using reported theoretical photoelastic… | 1 | Supported | none | Medium |
| E-01 | Here, we demonstrate that the in-plane Burgers-vector direction of thr… | 2 | Partially Supported | Major | Medium |
| E-02 | For the threading edge dislocations examined, the direction obtained b… | 2 | Supported | none | Medium |
| E-03 | Phase-contrast microscopy enables rapid, nondestructive observation of… | 1 | Supported | none | High |
| E-04 | the relationship between dislocation contrast and the Burgers vector h… | 2 | Supported | none | Medium |
| E-05 | no method for dislocation classification has been reported | 2 | Partially Supported | Minor | Medium |
| E-06 | Phase-contrast microscopy, however, provides higher spatial resolution… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ishikawa et al., arXiv:2606.27744 (Appl. Phys. Lett. 129, 161903) | full_text | corrected |
| C-002 | Ishikawa et al., Appl. Phys. Express 19, 041003 (2026) (read as arXiv:2511.08989) | full_text | confirmed |
| C-003 | Kokubo et al., Appl. Phys. Express 11, 111001 (2018) | metadata | unverified |
| C-004 | Kokubo et al., Appl. Phys. Express 11, 061002 (2018) | abstract | confirmed |
| C-005 | Kokubo et al., Jpn. J. Appl. Phys. 58, SCCB06 (2019) | abstract | corrected |
| C-006 | Kokubo et al., Jpn. J. Appl. Phys. 60, SAAD03 (2021) | abstract | confirmed |
| C-007 | Davydov and Tikhonov, Semiconductors 31, 698 (1997) | abstract | confirmed |
| C-008 | Kirste et al., Materials 15, 6996 (2022) | abstract | confirmed |
| C-009 | Gmeinwieser and Schwarz, Phys. Rev. B 75, 245213 (2007) | abstract | corrected |
| C-010 | Hattori et al., Appl. Phys. Express 11, 075501 (2018) | abstract | confirmed |
| C-011 | Hattori et al., Solid State Phenom. 376, 47 (2025) | abstract | confirmed |
| C-012 | Cherns and Preston, J. Electron Microsc. Tech. 13, 111 (1989) | abstract | confirmed |
| C-013 | Cherns and Morniroli, Ultramicroscopy 53, 167 (1994) | metadata | unverified |
| C-014 | Kirste et al., Materials 14, 5472 (2021) | abstract | confirmed |
| C-015 | Ishikawa et al., APL Mater. 14, 021104 (2026) | abstract | confirmed |
| C-016 | Tanaka et al., J. Electron Microsc. 29, 408 (1980) (Ref. 26) | none | unverified |
| C-017 | Tanaka et al., J. Electron Microsc. 40, 211 (1991) (Ref. 27) | none | unverified |
| C-018 | Morniroli, LACBED (2002) (Ref. 30) | none | unverified |
| C-019 | Anderson, Hirth and Lothe, Theory of Dislocations (2017) (Ref. 36) | none | unverified |
| C-020 | Harada and Murayama, J. Cryst. Growth 650, 127982 (2025) (Ref. 19; record only) | metadata | unverified |

## Appendix C: Limits of this review

- Full texts of Refs. 21–23, 31–35, 37, the photoelastic source and the LACBED references were not read; only abstracts or records (the abstract of Cherns and Preston was read in Phase 7; Refs. 26, 27, 30 and 36 were not opened). The counterclockwise Raman rule (D-03) could not be checked, and the values p11 = 0.031 and p12 = 0.008 were not verified.
- Refs. 20 and 24 were read as full text (re-read in Phase 7); the figures of Ref. 20 (the XRT images) were not inspected. The LACBED nodes in Fig. 4(d) could not be counted in the rendered figure; only the arithmetic from the labelled counts was checked.
- The review looked at the figures of the paper as rendered; profile axis labels are too small to read values from, so no profile value is used apart from the position of the minimum and maximum in Fig. 2(b) type i.
- The statement that photoelastic constants of GaN have not been measured was not checked in the literature beyond one search that found none.
- The positive-phase-contrast sign convention used in D-04 is from general microscopy knowledge and was not opened in this run.
- The paper's data are images only; no raw data were available.
