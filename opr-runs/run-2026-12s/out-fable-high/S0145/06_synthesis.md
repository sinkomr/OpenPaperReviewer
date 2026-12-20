# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545, version v1 (25 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 25 nm Al-rich Co–Fe–Al films on polyimide show a positive magnetostriction with a strain-rotated easy axis, and a saturation magnetization that rises under compressive and falls under tensile strain; it attributes the second effect, by DFT+U calculations on an ordered Al2CoFe cell, to a strain-driven reversal of the Co moment in an "inverse-Heusler-like local environment". The first result holds: the MOKE data show the easy axis along the stress under tension and across it under compression, which fixes the sign of the magnetostriction. The second holds only as a difference between films: each magnetization value comes from a separate film deposited on a mold of different curvature and then flattened, with no uncertainties or repeats, so strain is not shown to be the cause. The explanation is not established, and the single most important reason is that nothing connects the calculated cell to the films: no measurement of local order is shown, the cell differs from the film in composition and order, the calculation is at strains 4 to 170 times the experimental ones, and its magnetization is 2.6 times below the measured one. The quoted magnetostriction value, 4.8 × 10^-6, does not follow from the plotted data.

**In plain language.** Bending these magnetic films turns the direction in which they prefer to be magnetized, and that part of the paper is well shown. The paper also says that squeezing the film makes it more strongly magnetic and stretching makes it less so, but the "squeezed" and "stretched" samples were different films made on differently curved holders, so the difference may come from how they were made. The computer model offered as the explanation describes a perfectly ordered crystal that was never shown to resemble the real, disordered film. The explanation may be right, but the paper does not demonstrate it.

## 2. What the paper establishes

- **Strain-controlled rotation of the easy axis (B-01, B-02, B-04).** Loops with the field along and across the stress axis at 0, ±0.03, ±0.12 and ±0.25 %, remanence ratios at eleven strains, coercivity against in-plane angle, and domain images agree: tension makes the stress axis easy, compression makes it hard, and the hard-axis saturation field grows steadily with strain (about 10, 30 and 58 mT at +0.03, +0.12 and +0.25 %). The unstrained state is shown in every panel, and one film is taken through curvatures of both signs.
- **Positive magnetostriction (C-01).** The sign follows directly from the direction of the induced easy axis and agrees with the paper's reference [47] for Co2FeAl [C-001].
- **In-plane anisotropy (B-05)** and the strain range reached by bending (A-04).
- **The Co2FeAl reference calculation (D-01, D-02, E-06).** It reproduces the known 5 µB per formula unit and a weak, monotonic strain dependence, in line with an independent calculation [C-003].
- **The reported behaviour of the Al2CoFe cell (D-06, D-08).** In the calculation as reported, each Co and Fe atom has eight Al nearest neighbours, and the Co moment is parallel to the Fe moment at 1 % compression and beyond and antiparallel at zero and tensile strain.
- **The conventional band picture (C-04)** and **the Landau algebra (E-07)**: the picture is as reference [24] states it, and Eqs. (5) to (7) follow from Eq. (1).

Methods that serve the paper well: the MOKE protocol (two geometries, both signs of strain, several magnitudes, domain imaging at one sample location), the inclusion of a stoichiometric reference compound in the calculation, and a phonon check of the model cell.

## 3. Main problems

### 3.1 Critical

#### I-1: The link between the calculated cell and the films is assumed, so the stated origin and the title's local order are not shown (E-01, E-02, F-01)

The title and abstract state that the films have an "inverse-Heusler-like local order" and that first-principles calculations "reveal" the origin of the magnetization response in that environment. The paper and its supplement contain no measurement of local structure: no diffraction, no absorption spectroscopy, no atomic-scale microscopy. The films are described as amorphous (p. 2), without data.

Where the model can be compared with the film, it differs. The cell is Co 25, Fe 25, Al 50 at.% with complete chemical order, in which every Co and Fe atom has only Al nearest neighbours (SM Table S2, Fig. S2). The film is Co 28.8, Fe 18.3, Al 52.9 at.% by EDXS (SM Fig. S5). The cell's moment at zero strain, 1.98 µB per formula unit, corresponds to 4.0 × 10^5 A/m; the film measures 10.2 × 10^5 A/m (Fig. 4a). The calculation covers ±1 to ±5 % strain; the experiment 0.03 to 0.25 %. The mechanism named in the abstract, a competition between exchange splitting and crystal-field effects, is not quantified at any strain. The abstract's closing claim (F-01) adds two things with no data of their own: a role of composition, where only one composition was made and the two calculated cells differ in order as well as composition, and sublattice compensation in the films, where the Co and Fe moments of the films were never measured.

The paper says on p. 4 that the models "do not represent the exact amorphous structure of the experimental films". The title, abstract and summary do not carry that caveat.

What would resolve it: a local-structure measurement on the films; calculations within ±0.3 % strain on cells of the measured composition that include disorder, compared in magnitude with single-film data; and an element-resolved measurement of the Co and Fe moments under strain.

### 3.2 Major

#### I-2: The magnetization "strain dependence" compares seven separately deposited films (C-02, C-09)

The supplement states that all SQUID data are from films deposited on convex or concave molds and then flattened (SM Table S1). Each point of Fig. 4(a) is therefore a different film grown on a mold of 5 to 42 mm radius. The values are −21.6 % and +14.2 % at 0.25 %, −7.4 % and +2.0 % at 0.12 %, and 0 % and −1.5 % at 0.03 %, with no error bars and no repeats. Differences in film thickness or composition between molds, damage or oxidation on flattening, and SQUID geometry effects of several per cent [C-006] are not excluded by any measurement. The absolute value is itself doubtful: a film that is 53 at.% Al shows a larger Ms than a stoichiometric Co2FeAl film (8.2 × 10^5 A/m [C-001]), which points to the volume or the composition used. What stands is that the films differ in Ms in the order of their nominal strain at 0.12 % and 0.25 %. Resolution: Ms of one flat-deposited film measured flat, bent to each curvature of both signs, and flat again.

#### I-3: The "conventional" behaviour that the result is said to invert rests on one calculation (C-03)

Of the three references cited for what is "commonly reported in Heusler alloys", one is a DFT study of Co2FeAl under uniform strain of 1 to 6 % [C-003], one is on the anomalous Nernst effect of Co/Pt multilayers [C-004, abstract only], and one is a review that does not mention Heusler alloys [C-005]. No measurement of Ms against bending strain in a Heusler film is cited, and the paper's own Co2FeAl calculation gives no change under compression and +0.4 % at +5 %. Resolution: the same measurement on a stoichiometric film, or citations of such measurements.

#### I-4: The calculation disagrees with itself and agrees with the experiment in sign only (D-05, E-03, E-05)

Fig. 5(b) shows the model's moment falling from 1.98 µB at zero strain to 1.40 to 1.48 µB under tension. The Co and Fe moments of Table I sum to 1.18 µB at zero strain and 1.41 to 1.89 µB under tension, a rise. The two cannot both describe the same calculation unless 0.8 µB sits outside the Co and Fe atoms at zero strain only. Within each branch the moment is flat, so the whole effect is one step between −1 % and +1 %, with no calculated point inside the experimental range. Against the experiment, the direction agrees and nothing else is compared: strain range, form of the curve and absolute magnetization all differ. The text's electronic argument for tension, that the DOS near the Fermi level sharpens, is the opposite of what the supplementary DOS at +3 % shows. Resolution: a complete table of moments, energies of both magnetic states on a fine strain grid, and the DOS at several tensile strains.

#### I-5: The anisotropy constant and the magnetostriction value do not follow from the data (C-05, C-06)

The plotted Ku, 0.5 to 0.96 × 10^6 J/m³, was obtained from the SQUID hard-axis saturation field, and the SQUID hard axis is the film normal. Its size is that of the shape anisotropy µ0Ms²/2 (0.40 to 0.85 × 10^6 J/m³). The in-plane MOKE loops give a strain-induced anisotropy of 0.4 to 3 × 10^4 J/m³ that rises with strain. The straight line in Fig. 4(c) has a negative slope, and with the supplement's own formula and modulus it gives λ ≈ −2.5 × 10^-4, not +4.8 × 10^-6; a zero-stress anisotropy could account for the sign of the slope but not for a magnitude 50 times the stated one. From the in-plane loops, λ is about +2 × 10^-5. The sign of the magnetostriction (C-01) is unaffected. Resolution: λ from the in-plane anisotropy field of one film against stress.

#### I-6: Reversibility is stated and not shown (C-08)

The summary states that bending gives "reversible tuning of magnetic anisotropy, coercivity, and saturation magnetization". On the MOKE sample, which was fixed on molds of both curvatures, the anisotropy follows the sign of the strain, which is indirect evidence that it is not permanent. No loop after release and no cycling is shown, and Ms was measured only on films whose strain was fixed at fabrication. Resolution: loops and Ms of one film measured flat, bent and flat again over several cycles.

## 4. Minor and cosmetic points

- A-01: "amorphous" is stated with no diffraction data.
- A-02: the composition has no uncertainty; the Co:Fe ratio (about 1.6:1) appears only in a supplementary figure.
- A-03: no image under compressive strain, and none of the flattened films.
- A-05: "reproducible strain states" has no repeat sample behind it.
- B-03: the quoted rise of Mr/Ms "from 0.22 to 0.89" starts from a compressive state; from zero strain the parallel ratio falls from 1.00 to 0.89 under tension, so "increased loop squareness" is not what Fig. 3(a) shows.
- B-05: the field axis of SM Fig. S8 is labelled mT and must be about 100 times larger.
- C-07: the cited experimental λ is 14 × 10^-6, about three times the stated value; the SM's modulus (234 GPa) differs from the cited 243 GPa, and ν is 0.33 in one section and 0.3 in another.
- D-03: the formation energy is not given, and stability against competing phases is not examined.
- D-04: the zero-strain row of Table I lies off the trend of both branches, and no energies show it is the ground state.
- D-07: insensitivity to U is asserted without data.
- E-04: the supplementary DOS shows a shift under compression, not a broadening.
- E-08: the Landau placement of the two compounds is not derived from any fitted or computed quantity; the paper says the model is interpretive.
- F-02: "promising platform" is too vague to test.
- Cosmetic: a duplicated sentence in the methods paragraph (p. 2); "Fig. 2 (b) and (c)" for (b) and (d); the Fig. 1 caption and the text assign convex and concave oppositely; the strain is "uniaxial" in the text and "epitaxial" in two captions; Fig. 3(b) has no angle reference; the stress axis of Fig. 4(c) has no unit; PBE is cited to the PBEsol paper [36]; reference [43] is printed with the wrong journal; "Table I in SM" and the formation energy "in Fig. S3" do not exist in the supplement read; the SM writes "4-Si" for Co2FeAl.

## 5. Concerns raised at intake

None: this is a standard review, and no concerns were given.

## 6. References

Five references were read (`04_references/`).

- [24] Ahmad et al. (full text): supports in part. A calculation for Co2FeAl under uniform strain with the conventional sign; it does not show what is "commonly reported".
- [25] Martinez Outomuro et al. (abstract only): does not support. Co/Pt multilayers and transport, not Heusler magnetization.
- [26] Oh et al. (full text): does not support. A review that does not mention Heusler alloys or a strain dependence of Ms.
- [47] Gueye et al. (full text): supports in part. λ = 14 × 10^-6 for Co2FeAl, same sign, about three times the stated value; it is also the example of the single-film bending protocol.
- [48] Mahfouzi et al. (full text): supports in part. Its experimental Co2FeAl value is that of [47].

Record checks of the other references found one unresolved DOI ([9]), a wrong journal name ([43]), a year mismatch ([41]) and garbled author names ([14]); none of these bears on a claim.

## 7. Methods

1. Strain application: sound for MOKE (one film, both signs); a gap for magnetometry, where separate films stand for separate strains and the two preparation routes are never cross-checked.
2. Composition and structure: a gap. No uncertainty on the composition, no diffraction, no local probe.
3. MOKE loops and domain imaging: sound; the best-supported part of the paper.
4. SQUID magnetometry: a gap. No uncertainties, no sample dimensions, an absolute Ms above that of stoichiometric Co2FeAl, and a mislabelled field axis.
5. Ku and λ: a gap. The anisotropy used is the out-of-plane one, and the fit does not give the stated value.
6. First-principles calculations: basic settings sound, with a reference compound and a phonon check; gaps in the description of the strain, the absence of energies for the competing magnetic states, the untested U, and the disagreement between Table I and Fig. 5(b).
7. Consistency between calculation and measurement: a gap in strain range, magnitude and form.
8. Availability: no data or code statement; the supplement is not posted with the paper.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Critical finding; item 1 alone resolves I-2.

1. Ms and hysteresis loops of one flat-deposited film measured flat, at each curvature of both signs, and flat again, with the film volume fixed and uncertainties stated; the same on a stoichiometric Co2FeAl film.
2. A local-structure measurement on the films, with a diffraction pattern.
3. Calculations within ±0.3 % strain on cells of the measured composition that include chemical disorder, with total energies of the parallel and antiparallel states, a complete table of moments, and results at U = 0; compared in absolute magnetization with the data of item 1.
4. An element-resolved measurement of the Co and Fe moments under strain.
5. λ from the in-plane anisotropy field against stress, with an uncertainty.
6. Films of at least two Al contents made and measured the same way.
7. The supplement posted with the paper, including loops for all films and the formation energy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: easy axis switches by about 90° between tensile and compressive strain | established |
| C-01: positive magnetostriction coefficient | established |
| C-02: Ms increases under compressive and decreases under tensile strain | established in part |
| C-03: opposite to the behaviour commonly reported in Heusler alloys | established in part |
| D-05: the Al2CoFe model shows an inverted strain response | established in part |
| D-06: the Co moment reverses sign under compression in the model | established |
| E-01: the model captures the local order of the films (title: inverse-Heusler-like local order) | not established |
| E-02: first-principles calculations reveal the origin of the response | not established |
| F-01: compositional tuning alters magnetoelastic behaviour; sublattice compensation as a route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films are amorphous | 1 | Unsupported | Minor | High |
| A-02 | Composition about 52 at.% Al by EDXS | 2 | Partially Supported | Minor | Medium |
| A-03 | No cracks, delamination or buckling up to 0.25 % | 1 | Partially Supported | Minor | Medium |
| A-04 | Strain of 0 to 0.25 % by bending | 1 | Supported | none | Medium |
| A-05 | Deposition on pre-bent substrates gives reproducible strain states | 2 | Partially Supported | Minor | Medium |
| B-01 | Easy axis switches by about 90° | 1 | Supported | none | High |
| B-02 | Coercivity rises under tension, parallel geometry | 1 | Supported | none | High |
| B-03 | Mr/Ms from 0.22 to 0.89 and to 0.03 | 1 | Partially Supported | Minor | High |
| B-04 | Domain images show the same trend | 1 | Supported | none | High |
| B-05 | Dominant in-plane anisotropy | 1 | Supported | none | High |
| C-01 | Positive magnetostriction | 1 | Supported | none | High |
| C-02 | Ms rises under compression, falls under tension | 3 | Partially Supported | Major | Medium |
| C-03 | Opposite to behaviour commonly reported in Heusler alloys | 2 | Partially Supported | Major | Medium |
| C-04 | Conventional band picture | 1 | Supported | none | Medium |
| C-05 | Ku quantifies the strain-dependent anisotropy | 2 | Contradicted | Major | High |
| C-06 | λ = 4.8 × 10^-6 from Ku against stress | 2 | Contradicted | Major | High |
| C-07 | λ consistent with previous reports | 1 | Partially Supported | Minor | Medium |
| C-08 | Reversible tuning of anisotropy, coercivity and Ms | 2 | Partially Supported | Major | High |
| C-09 | Inversion indicates a modified magnetoelastic response | 3 | Unsupported | Major | Medium |
| D-01 | Co2FeAl ferromagnetic with integer moment | 1 | Supported | none | High |
| D-02 | Co2FeAl moments vary weakly and monotonically | 1 | Supported | none | High |
| D-03 | Al2CoFe dynamically and thermodynamically stable | 2 | Partially Supported | Minor | Medium |
| D-04 | Antiparallel zero-strain state of Al2CoFe | 2 | Partially Supported | Minor | Medium |
| D-05 | Inverted strain response of the model | 2 | Partially Supported | Major | High |
| D-06 | Co moment reverses sign under compression | 2 | Supported | none | Medium |
| D-07 | Results insensitive to U | 2 | Unsupported | Minor | High |
| D-08 | Al the dominant nearest neighbour in the model | 1 | Supported | none | High |
| E-01 | Model captures the local order of the films | 3 | Unsupported | Critical | High |
| E-02 | Calculations reveal the origin of the response | 3 | Unsupported | Critical | Medium |
| E-03 | Calculated behaviour consistent with experiment | 2 | Partially Supported | Major | High |
| E-04 | Compression broadens DOS features and shifts weight | 2 | Partially Supported | Minor | Medium |
| E-05 | Tension sharpens the DOS near the Fermi level | 2 | Contradicted | Major | Medium |
| E-06 | Co2FeAl DOS insensitive to strain | 1 | Supported | none | High |
| E-07 | Equation 5 | 1 | Supported | none | High |
| E-08 | Al2CoFe near a soft compensation instability | 2 | Unsupported | Minor | Medium |
| F-01 | Compositional tuning; sublattice compensation as a route | 3 | Unsupported | Critical | High |
| F-02 | Promising platform for applications | 2 | Unsupported | Minor | Medium |

Counts: 13 Supported, 13 Partially Supported, 8 Unsupported, 3 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Gueye et al., Appl. Phys. Lett. 105, 062409 (2014); arXiv:1408.0379 (paper's ref. [47]) | full_text | confirmed |
| C-002 | F. Mahfouzi, G. P. Carman, N. Kioussis, Phys. Rev. B 102, 094401 (2020); arXiv:2008.03005 (ref. [48]) | full_text | confirmed |
| C-003 | A. Ahmad, S. K. Srivastava, A. K. Das, J. Phys.: Condens. Matter 32, 415606 (2020); arXiv:2005.04634 (ref. [24]) | full_text | confirmed |
| C-004 | P. Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) (ref. [25]) | abstract | confirmed |
| C-005 | M. Oh, Y. Kim, M. Ha, npj Spintronics 4, 3 (2026) (ref. [26]) | full_text | confirmed |
| C-006 | M. Sawicki, W. Stefanowicz, A. Ney, Semicond. Sci. Technol. 26, 064006 (2011); arXiv:1101.4764 | full_text | confirmed |
| C-007 | B. Meredig et al., Phys. Rev. B 82, 195128 (2010) | abstract | confirmed |
| C-008 | D. E. Newbury, N. W. M. Ritchie, Scanning 35, 141 (2013) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not posted with the paper. It was read as uncompiled TeX and image files from the arXiv source bundle of v1; it may differ from the supplement the authors intend, and three items the main text points to are not in it (the formation energy, a supplementary table of moments, the full set of SQUID loops).
- Values were read from figures, with the reading uncertainties given in `00_extraction.md`. The estimates of the in-plane anisotropy and of λ from the MOKE loops depend on saturation fields read to about ±25 % and on Ms values from different films.
- Reference [25] was read as an abstract only (the publisher's page could not be reached), as were the benchmark sources C-007 and C-008. C-007 concerns oxides and is applied to a metallic alloy by analogy.
- Checklist items P-29, P-30 and P-31 rest on the judgement of this review; no benchmark source was opened for them.
- No data files or calculation inputs are available, so nothing was recomputed beyond the arithmetic shown.
- The paper's other references were checked as bibliographic records only.
- No person has checked this review.
