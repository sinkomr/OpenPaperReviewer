# Review of "Complete Suppression of Thermomagnetic Instabilities in Nb Superconducting Films by Combined Metallic Layers and Ion Irradiation"

| | |
|---|---|
| Paper | arXiv:2608.13699v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 1 um normal-metal overlayers and 350 keV Ar+ irradiation each reduce flux avalanches in Nb films, and that a Cu overlayer on a film irradiated at 5e16 or 1e17 cm^-2 removes them. The central observation holds for the conditions measured: the coated high-fluence films give smooth curves at 2.0 K, and a smooth loop and avalanche-free image at 3.5 K for the 5e16 sample. Irradiation clearly lowers the upper threshold field, and Cu roughly doubles the onset field. Several statements go further than the data. Only Cu clearly shifts the onset among the three metals. The descending branch is not shown at 2 K. The stabilized film carries about half the moment of the Cu-only film near 1 kOe; the paper notes a lower shielding current after irradiation, but its conclusions do not carry that cost. Parts of the description of the jump-size histogram disagree with the plotted histogram. The most consequential point is the combination of lost screening moment and narrow test conditions behind "complete suppression" as a practical route.

**In plain language.** Magnetic field can rush into thin superconducting films in sudden bursts. The paper shows that bombarding niobium films with ions and then coating them with copper stops the bursts in the tests made. The treated film also carries less current, and it was not tested under all conditions where bursts can happen.

## 2. What the paper establishes

- Irradiation lowers the upper boundary of the avalanche region, more at higher fluence (C-01, C-06), while Tc falls steadily (A-06). The behaviour fits a reduced critical current (C-04), a mechanism shown elsewhere for NbN.
- A 1 um Cu overlayer roughly doubles the onset field at 2-3 K, from about 29 to 64 Oe, and gives the smallest instability region of the three metals (B-01, B-04, B-06), without changing Tc (A-04, B-03).
- Low-fluence films with Cu still avalanche (D-01); films at 5e16 and 1e17 with Cu show no jumps on the rising branch at 2.0 K (D-02).
- The Nb/Cu 5e16 sample is avalanche-free in magnetometry and magneto-optical imaging under the conditions shown (D-04, D-07, D-08). Magnetometry and imaging agree, and the set of bare, Cu-coated, irradiated and combined films at one temperature (Fig. 10) is a sound design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Complete" suppression is tested over a narrow set of conditions (D-03)

At 2.0 K only the increasing-field branch of the coated irradiated films is shown (Fig. 9). The return branch and the imaging are at 3.5 K (Figs. 10, 11). By Fig. 8, the irradiated film without Cu is close to the edge of its own instability region there: the region ends near 3.8 K, and at 3.5 K its upper threshold is about 100 Oe, against about 2300 Oe at 2 K. There is one sample per condition and no H-T map of the combined films. What is shown is the absence of resolved jumps on the rising branch at 2.0 K, and in a 600 Oe loop and at 60 Oe at 3.5 K. Full loops at 2 K or below would settle it.

#### I-2: The stabilized film has a much smaller screening moment, and the practical route is argued without that cost (E-02, E-03)

From Fig. 9 at 2.0 K and 1 kOe, |m| is about 18 (Cu only), 9.3 (Cu, 5e16) and 6.4 (Cu, 1e17) x 1e-3 emu. The maxima are about 25, 20 and 14.5. The Cu-only curve is itself lowered by jumps, so the intrinsic loss of critical current is at least this large. The text compares the combined sample with the avalanching pristine film, and against that reference it screens at least as strongly up to about 1 kOe at 2 K and in the 600 Oe loop at 3.5 K. Sec. IV.B states a lower shielding-current density at high fields after irradiation; the summary of the paper does not. Tc also falls to about 8.15 K at 5e16. The motivating applications are qubit circuits, resonators and SQUIDs, and no microwave loss or current-carrying test is made of a film under 1 um of normal metal. The smooth critical state is restored; its strength is not preserved. jc(B) and a resonator or surface-resistance measurement would settle the scope.

#### I-3: The metals do not all suppress the onset (B-02)

Fig. 5 gives onset fields at 2 K of 29 Oe (bare), 29 Oe (Ag), 32 Oe (Au) and 64 Oe (Cu). The abstract and summary attribute onset suppression to "the metallic layers". The supported form is: Cu does, Au slightly, Ag not measurably at 2-3 K. At 4-5 K Ag raises the onset by about 10 % at most. All three lower the upper boundary at 4 K and above.

## 4. Minor and cosmetic points

- Jump histogram (B-11, B-09, B-12, B-08). Bar heights measured from Fig. 4(c):

| sample | events | mean jump (1e-4 emu) | standard deviation | width at half maximum |
|---|---|---|---|---|
| Nb | 144 | 3.24 | 1.89 | 1.8 |
| Nb/Cu | 123 | 3.24 | 1.42 | 3.8 |
| Nb/Ag | 147 | 3.22 | 1.89 | 2.9 |
| Nb/Au | 145 | 3.03 | 1.87 | 2.4 |

  The text says the remaining Cu events are larger. Cu has fewer of the smallest jumps, but also fewer of the largest, and the same mean. Its peak is broader, as the text says, though its overall spread is smaller. Ag and Au show neither fewer events nor a clear upward shift. The modal bin for Cu moves by 32 counts against 29, within counting noise. The model of [34] (abstract) predicts more, smaller events with a more conductive layer. No conclusion in the paper's summary rests on these statements. The jump list and criterion would settle them.

![Histogram of jump sizes for the four films](figures/fig4c_histogram.png)

*What to look at: the red bars (Nb/Cu) have fewer small and fewer large events than the black bars (Nb). From Fig. 4(c) of Carmo et al., arXiv:2608.13699v1; cropped, with stray markers of panel (a) masked.*

- Why the combination works is not shown (E-01). At 2 K, Cu alone is unstable from about 45-65 Oe upward, and irradiation at 5e16 alone up to about 2300 Oe, so in between each fails alone and the pair succeeds. The result itself is shown in Fig. 9. A joint effect is plausible (reduced jc making magnetic braking sufficient) but untested; jc(B) and resistivity of the irradiated films would settle it.
- Sec. II states that the ions fully traverse the film (A-02). No range calculation is given. The reviewer's Monte Carlo (not SRIM) puts about half the ions inside 165 nm (0.42-0.63 for electronic stopping scaled 0.8-1.5). A SRIM or SIMS profile is needed.
- Table II's S values correspond to a 165 nm film; the hybrids are 180 nm, giving about 160, 64 and 10 (B-07).
- "Suggesting stronger pinning" conflicts with the lower moment of the irradiated samples (C-03).
- Ag and Au are not ranked consistently by resistivity and thresholds (B-05); thickness is not varied (B-14); single MOI images fix a graded order weakly (B-13).
- [50] reports complete suppression at 2.55 um of Au on MgB2, not at 1 um (A-03).
- [33] models no thermal contact, so it does not show that metal thermal conductivity suppresses nucleation (E-05).
- Cosmetic: "-2.0" labels in the Fig. 2 legend; "Nb-5E16" in Fig. 10; "Table I" for Table II; "Fig. 4(c)" for 4(b); "below 1" lacks its unit; "Flunce".

## 6. References

[31] supports the braking statement (abstract). [61] supports the reentrant-stability argument (full text, preprint). [58] supports threshold mapping by magnetometry (abstract). [33] and [34] support the braking and conductivity trend, in part. [50] and [62] support in part ([62] concerns MoN). [59] could not be judged for the jump-amplitude statement from its abstract. [32] could not be read.

## 7. Methods

The film comparisons, co-deposited resistivity samples, and the pairing of magnetometry with magneto-optical imaging are sound. Gaps: no ion-range profile; no stated jump criterion, field steps or threshold uncertainties; no replication; no jc or irradiated-film resistivity; return branches only at 3.5 K; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. Full hysteresis loops at 2 K or below, with fine steps, and MOI, on the coated 5e16 sample (I-1).
2. jc(B) of bare, Cu-coated, irradiated and combined films; microwave loss if quantum circuits are the target (I-2).
3. Repeated onset measurements on more than one sample per metal (I-3).
4. Resistivity of irradiated films and a braking-threshold estimate for the combined samples (E-01).
5. The jump list, criterion and distributions behind Fig. 4(c).
6. A SRIM or measured Ar depth profile.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: overlayers raise diamagnetic response and partly suppress | established |
| B-02: metallic layers suppress avalanche onset at low fields | established in part |
| C-01: irradiation lowers the upper threshold | established |
| D-03: the combination completely suppresses instabilities | established in part |
| D-04: Nb/Cu 5e16 is avalanche-free | established |
| E-02: restores stable critical state and preserves screening | established in part |
| E-03: practical route for thin-film technologies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thicknesses | 1 | Supported | none | Medium |
| A-02 | Ions traverse the film | 1 | Unsupported | Minor | Medium |
| A-03 | 1 um overlayers said to be shown effective | 1 | Partially Supported | Minor | Medium |
| A-04 | Overlayers leave Tc unchanged | 1 | Supported | none | High |
| A-05 | Normal-metal resistivities | 1 | Supported | none | High |
| A-06 | Tc falls with fluence | 1 | Supported | none | High |
| A-07 | Film continuity after irradiation | 1 | Supported | none | Medium |
| B-01 | Overlayers raise diamagnetic response, partial suppression | 1 | Supported | none | High |
| B-02 | Metals suppress onset at low field | 1 | Partially Supported | Major | High |
| B-03 | Overlayers do not degrade superconductivity | 1 | Supported | none | High |
| B-04 | Cu lower threshold 65 versus 30 Oe | 1 | Supported | none | High |
| B-05 | Suppression improves with lower resistivity | 2 | Partially Supported | Minor | High |
| B-06 | Cu is most effective | 1 | Supported | none | High |
| B-07 | S values | 1 | Contradicted | Minor | High |
| B-08 | Histogram mode shifts for Cu | 1 | Partially Supported | Minor | Medium |
| B-09 | Cu distribution is broader | 1 | Partially Supported | Minor | Medium |
| B-10 | Fewer jumps with Cu | 1 | Supported | none | Medium |
| B-11 | Remaining events are larger with Cu | 2 | Contradicted | Minor | Medium |
| B-12 | Ag and Au: fewer events, slightly larger | 1 | Contradicted | Minor | High |
| B-13 | MOI: reduction with S | 2 | Partially Supported | Minor | Medium |
| B-14 | Theory: suppression scales with sigma times d, in agreement | 1 | Partially Supported | Minor | Medium |
| C-01 | Irradiation lowers the upper threshold | 2 | Supported | none | High |
| C-02 | Larger low-field jumps after irradiation | 1 | Supported | none | Medium |
| C-03 | Stronger pinning | 2 | Contradicted | Minor | High |
| C-04 | Reduced jc and reentrant stability | 2 | Supported | none | Medium |
| C-05 | Hc2 rises with fluence | 1 | Supported | none | Medium |
| C-06 | Irradiation extends the stable range | 1 | Supported | none | High |
| D-01 | Low-fluence coated samples still unstable | 1 | Supported | none | High |
| D-02 | High-fluence coated samples smooth | 2 | Supported | none | High |
| D-03 | Complete suppression by the combination | 2 | Partially Supported | Major | Medium |
| D-04 | Nb/Cu-I5E16 is avalanche-free | 2 | Supported | none | High |
| D-05 | Cu-coated 2.5 mm film at 3.5 K | 1 | Supported | none | High |
| D-06 | Irradiated only: descending branch | 1 | Supported | none | Medium |
| D-07 | Combined sample smooth in the loop | 1 | Supported | none | High |
| D-08 | MOI: no avalanches in combined sample | 1 | Supported | none | High |
| E-01 | Complementary combination offers the route | 2 | Partially Supported | Minor | Medium |
| E-02 | Restores critical state and screening | 2 | Partially Supported | Major | Medium |
| E-03 | Practical route for thin-film technologies | 2 | Partially Supported | Major | Medium |
| E-04 | First explanation of metal-layer effect and braking | 1 | Supported | none | Medium |
| E-05 | Theory reconciling thermal and electrodynamic roles | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [31] Colauto 2010 | abstract | confirmed |
| C-002 | [32] Baziljevich 2002 | metadata | unverified |
| C-003 | [33] Vestgarden 2013 | full_text | confirmed |
| C-004 | [34] Vestgarden 2014 | abstract | confirmed |
| C-005 | [50] Choi 2004 | abstract | confirmed |
| C-006 | [57] Denisov 2006 | full_text | confirmed |
| C-007 | [58] Colauto 2008 | abstract | confirmed |
| C-008 | [59] Colauto 2007 | abstract | confirmed |
| C-009 | [61] Yurchenko 2007 | full_text | confirmed |
| C-010 | [62] Christen 1987 | abstract | confirmed |
| C-011 | Ziegler et al. 2010, SRIM | metadata | unverified |

## Appendix C: Limits of this review

- [32] and the SRIM paper were not read. [34], [31], [50], [58], [59], [62] were read as abstracts only; [33], [57], [61] as arXiv preprints.
- The ion-range result is the reviewer's own simulation, validated only against recalled values.
- Values read from figures carry reading errors of about 5 % (thresholds), 0.5e-3 emu (Fig. 9) and 1 count (Fig. 4c).
- No raw data or supplementary material exist. Records of [23] and [38] were not checked.
- Reference DOIs used for record checks were supplied by the reviewer.
