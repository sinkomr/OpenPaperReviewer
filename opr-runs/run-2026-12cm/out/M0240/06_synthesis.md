# Review of "The impact of electron doping on the magnetotransport of half-metallic Ca2-xLaxMnRuO6 double-perovskites"

| | |
|---|---|
| Paper | arXiv:2612.15814, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium. Claude Haiku 5.5 (claude-haiku-5-5), medium, for record lookups in Phase 4 |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports structure, X-ray spectroscopy, magnetometry, transport and DFT+U for Ca2−xLaxMnRuO6 (x = 0, 0.5, 1.0) and concludes that La doping first fills Mn 3d states, raising TC while keeping full spin polarization, then drives a non-half-metallic, narrow-gap insulator and a wide- to narrow-bandwidth crossover controlled by Mn eg–Ru t2g hybridization. The measured trends stand: opposite Mn and Ru dichroism, TC of about 206, 291 and 192 K, growing coercivity, hysteretic negative magnetoresistance at x = 0 and 0.5, and insulating resistivity at x = 1.0. The interpretations are weaker than written. Half-metallicity and full polarization are calculations, not measurements. The paper's own multiplet numbers give the same Mn3+ fraction at x = 0 and 0.5. The 42 % magnetoresistance quoted for x = 1.0 has no plotted data behind it (the panel is labelled 2 T, against 5 T in its caption, and gives about 9 %). The most important reason is that the electron-counting and bandwidth story rests on analyses that do not carry it.

**In plain language.** The authors swapped some calcium for lanthanum in a manganese-ruthenium oxide and measured how its magnetism and conductivity change. The measurements of magnetic ordering temperature and resistance trends look sound. The explanation of where the added electrons go and why conduction changes is not yet shown, and one quoted number cannot be found in the plotted data.

## 2. What the paper establishes

- Refined cell volume rises with La, with peak shifts to match (A-01, A-03, A-05); grains are finer at x = 1.0 (A-08).
- The Mn L-edge shifts in the direction of Mn reduction (B-02).
- XMCD shows Mn and Ru dichroism of opposite sign in all three samples, using element-resolved measurements with reference compounds (C-01). Together with M(T) and M(H) this supports ferrimagnetism at x = 0 (F-02).
- TC values and their rise at x = 0.5, 170 K per nominal electron (C-02); coercivity and M(5 T) rise with x (C-06).
- At x = 0 and 0.5, negative hysteretic MR of about 18 % and 35 % at 2 K and 5 T, consistent with spin-dependent intergrain transport (D-01, D-02). Activation energies reproduce from the insets (D-07).
- Within one DFT+U model, the antiparallel configuration is lowest and x = 0 and 0.5 come out half-metallic; the computed moment trend matches the measured one in direction (E-01, E-02, E-05). The paper states the limits of DFT gaps and of its supercell.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Where the doped electrons go is not shown (B-03, B-05, B-06)

Table II gives Mn4+ fractions of 64.2, 64.0 and 47.0 %, so Mn3+ is 35.8, 36.0 and 53.0 %. From x = 0 to 0.5 nothing changes (the rise is all at x = 1.0), against the text's statement that the rise supports the XAS result and the abstract's statement that 25 % La primarily fills Mn 3d states. With these Mn values and six oxygens, charge neutrality puts Ru at 4.36, 3.86 and 3.53, not fixed at 4+ (calculation from Table II, assuming Mn:Ru = 1:1 and six oxygens; the paper allows for some Ru5+ and oxygen vacancies and does not rule out Ru3+). The second line of evidence, µeff rising from 4.3 to 5.7 µB, is larger than the spin-only change for complete Mn4+ to Mn3+ conversion (4.80 to 5.64 µB); the paper's own fractions give at most 0.14 µB of rise (the µeff point alone is Minor, since the Mn reduction also rests on XAS). A qualitative Mn reduction is still indicated by the L-edge shift. **Resolve with** Mn K-edge and Ru L-edge XANES with standards, independent multiplet fits with uncertainties, and measured oxygen and cation contents.

#### I-2: No plotted data give the 42 % magnetoresistance at x = 1.0 (D-03)

The text quotes about 42 % at low temperature. Fig. 7(c) is labelled H = 2 T (caption: 5 T), its curves stop near 100-110 K, and comparing them at equal temperature between 109 and 119 K gives about −9 ± 2 %. A mistyped legend would not supply the missing 42 %. No MR(H) loop for x = 1.0 is shown. **Resolve with** the 5 T data and the temperature at which 42 % was taken.

![Fig. 7(c): resistivity of x = 1.0 at 0 and 2 T](figures/fig7c.png)

*Look at the legend (H = 2 T) and the small separation of the curves. From Fig. 7 of Silva et al., arXiv:2612.15814v1; CC BY 4.0; cropped and resized.*

#### I-3: Half-metallicity and full spin polarization are predicted, not measured (D-04, F-01, F-03)

The evidence is a collinear DFT+U density of states without spin-orbit coupling, and butterfly-shaped MR loops. Hysteretic intergrain MR appears for any non-zero spin polarization, so it cannot show that the polarization is complete. The authors' earlier paper calls its Ru XMCD a first indication only (C-002). The supportable statement is that calculation predicts half-metallicity and transport is consistent with spin-polarized conduction. **Resolve with** point-contact Andreev reflection or spin-resolved photoemission.

#### I-4: The insulating state, the bandwidth crossover and the hybridization mechanism are not isolated (D-10, F-04, F-05, F-06)

Resistivity evolves from milliohm-cm at x = 0 to strongly insulating at x = 1.0; that is measured. No bandwidth is measured or computed, and grain size changes at the same time. The paper argues that x = 0.5 may be intrinsically metallic behind grain boundaries. For x = 1.0, with the finest grains, it says grain size also contributes, but does not separate that from an intrinsic gap. The x = 0.5 I–V non-linearity, read as an intermediate bandwidth, appears only near 100 mA (about 45 mW at 350 K); Joule heating and contacts are not excluded (the paper puts this reading tentatively, so on its own it is Minor). The eg–t2g path is compatible with the antiparallel moments by the Goodenough-Kanamori-Anderson rules, but no orbital-resolved result shows that it controls transport or polarization. **Resolve with** pulsed I–V, an intrinsic gap measurement (optics or photoemission) and orbital-resolved hopping integrals for the three compositions.

#### I-5: The bond-angle trend is not established (A-06)

Angles are given to ±0.01° from Cu Kα data, although the paper says oxygen positions are uncertain. The authors' earlier refinement of x = 0.5 (arXiv:2410.01980v2) gives 152.27° and 153.23°, described there as smaller than in Ca2MnRuO6; here x = 0.5 is 154.11°, larger than x = 0, although that preprint also quotes 154.11° as its experimental average. The paper warns that oxygen positions are uncertain, yet its discussion relies on the trend. **Resolve with** neutron powder refinement.

## 4. Minor and cosmetic points

- Table I: a = 5.55256 Å at x = 1.0 gives 236.44 Å3, not 235.29; 5.52556 reproduces V (A-04).
- Fig. 7(g)-(l): the legends appear exchanged. As printed, H = 0 is the non-linear curve in (h), against the text, and panel (j) implies positive MR, against Fig. 7(a) (D-09).
- µcalc is 5.3, 5.4, 5.6 µB in the text and 4.6, 5.1, 5.6 in Table II (B-07).
- Table III gives 1.10 µB for x = 0; Table IV and the half-metal integer condition give 1.00 (E-04).
- "Complete anti-site disorder" goes beyond XRD (A-02); the volume increase comes mainly from B-site, not A-site, radius (A-07, partly from recalled radii); the Mn/Ru ratio is unmeasured (A-09).
- Ru valence cannot be resolved by M-edge XAS, as the paper says (B-01); multiplet parameters are in a missing supplement (B-04).
- The 113 K anomaly has an unmentioned alternative: the Ricciardo et al. abstract reports phase separation with a G-type antiferromagnetic state near 95 K at this composition, and TC ≈ 230 K against 206 K here (C-04). Curie-Weiss fits are not shown (C-05); the XMCD intensity explanation is untested (C-07).
- Neutron work on x = 1.0 (Granado et al. 2004) reported a ferromagnetic (Mn,Ru) structure with no antiferromagnetic component; the paper cites it only for stoichiometry and structure (C-01).
- Grain boundaries are plausibly important, but the trend with x does not demonstrate it (D-05). The x = 1.0 increase in ρ is not "logarithmic" (D-06). Linear I–V does not show a wide-bandwidth metal (D-08); the breakdown-like curve may be heating (D-11).
- No DFT gap value for x = 1.0 (E-03); the "settles the debate" statement is not backed by a discriminating test (F-07); micrometre grains are not shown to lower TC (F-08).
- The comparison with Sr-based TC benchmarks (C-03) could not be checked: the 70 K/e and 140 K/e values were not accessible.
- Wording: "Mn M2,3" should be L2,3; "Figs. 7(h) and (k)" for x = 0 should be (g) and (j); Fig. 8 panels are cited as (a)-(c); Fig. 8(d) legend says Ru-5d; TC is 191 and 192 K; the supplement link is "???". Ueff is 3.2/2.2 eV, from Ref. [22], against 5.5/3.0 eV in Ref. [15]; sensitivity is not shown.

## 6. References

Granado et al. and Silva et al. were read as preprints. Granado et al. supports what it is cited for but reports ferromagnetism at x = 1.0. Silva et al. supports the x = 0.5 half-metal prediction; its quoted bond angles (which it gives inconsistently) and Ru estimate differ. Mishra et al. (abstract) predicts half-metallicity. Ricciardo et al. (abstract) reports a higher TC and phase separation at x = 0. Navarro et al. (abstract) confirms a rise of about 70 K for La-doped Sr2FeMoO6, but not the value per electron. The Sr2FeReO6 value (Blasco et al.), the line-shape statement citing Terai et al. and the condition citing Zhang et al. could not be checked from what was accessible.

## 7. Methods

Diffraction gives a sound volume trend but weak oxygen information. XAS/XMCD with references is a strength; the multiplet analysis lacks parameters and uncertainties. M(T) and M(H) are clear; Curie-Weiss fits are absent. ρ(T) and MR(H) for x = 0 and 0.5 are consistent; I–V lacks heating checks and has legend problems. DFT+U is a reasonable model with untested sensitivity to U and disorder realization. There is no data-availability statement.

## 8. What would settle the open questions

Smallest set for the major points: (1) Mn and Ru hard-edge XANES with oxygen and cation analysis; (2) the x = 1.0 data behind 42 % and corrected Fig. 7 legends; (3) a direct spin-polarization measurement; (4) pulsed I–V and a gap measurement; (5) neutron refinement.

Further: show Curie-Weiss fits; test U and SQS sensitivity and spin-orbit coupling; supply the supplement and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Ca2MnRuO6 is half-metallic | established in part |
| F-02: Mn–Ru antiparallel, ferrimagnetic below 206 K, intergrain MR | established |
| B-05: 25 % La primarily fills Mn 3d | established in part |
| C-02: TC ≈ 291 K at x = 0.5 | established |
| F-03: full spin polarization preserved | established in part |
| F-04: x = 1.0 non-half-metallic narrow-gap insulator | established in part |
| F-05: wide- to narrow-bandwidth crossover | established in part |
| F-06: Mn eg–Ru t2g hybridization controls transport and polarization | established in part |

For F-06 only the compatibility of that exchange path with the magnetic order is established, not its control of transport.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase Pnma for all compositions | 1 | Supported |  | Medium |
| A-02 | Mn and Ru fully disordered | 2 | Partially Supported | Minor | Medium |
| A-03 | Cell volume grows with La | 1 | Supported |  | High |
| A-04 | Lattice parameter a for x = 1.0 | 1 | Contradicted | Minor | High |
| A-05 | Mn/Ru–O bond length increases | 1 | Supported |  | Medium |
| A-06 | Mn–O–Ru angle increases monotonically | 2 | Unsupported | Major | Medium |
| A-07 | Volume expansion explained by A-site radius | 1 | Partially Supported | Minor | Medium |
| A-08 | Grain size changes across the series | 1 | Supported |  | Medium |
| A-09 | Mn/Ru off-stoichiometry not the driver | 2 | Unsupported | Minor | High |
| B-01 | Ru stays nearly tetravalent | 2 | Partially Supported | Minor | Medium |
| B-02 | Mn L edges shift to lower energy with La | 1 | Supported |  | Medium |
| B-03 | Multiplet fit: Mn3+ rises with x | 2 | Partially Supported | Major | High |
| B-04 | x = 0 multiplet fraction | 2 | Cannot Evaluate | Minor | High |
| B-05 | 25 % La primarily fills Mn 3d | 2 | Partially Supported | Major | Medium |
| B-06 | µeff as evidence for Mn reduction | 2 | Unsupported | Minor | High |
| B-07 | Calculated effective moments | 1 | Contradicted | Minor | High |
| C-01 | Mn–Ru antiparallel from XMCD | 2 | Supported |  | Medium |
| C-02 | TC values | 1 | Supported |  | High |
| C-03 | TC enhancement exceeds Sr-based benchmarks | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | 113 K anomaly from Mn–Mn interaction | 2 | Unsupported | Minor | Medium |
| C-05 | Curie-Weiss temperatures | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | M(5 T) and coercivity rise with x | 1 | Supported |  | High |
| C-07 | XMCD intensity and delocalization | 2 | Unsupported | Minor | Medium |
| D-01 | x = 0 transport: intergrain tunneling | 2 | Supported |  | Medium |
| D-02 | MR magnitude for x = 0 and 0.5 | 2 | Supported |  | High |
| D-03 | MR magnitude for x = 1.0 | 2 | Unsupported | Major | High |
| D-04 | Butterfly loops show half-metals | 2 | Partially Supported | Major | Medium |
| D-05 | HC and MR show grain-boundary role | 2 | Partially Supported | Minor | Medium |
| D-06 | x = 1.0 insulating, logarithmic increase | 1 | Partially Supported | Cosmetic | High |
| D-07 | Activation energies | 1 | Supported |  | Medium |
| D-08 | Linear I–V as wide-bandwidth metal | 2 | Partially Supported | Minor | High |
| D-09 | I–V non-linear only at 5 T (x = 0.5) | 1 | Contradicted | Minor | High |
| D-10 | Non-linearity indicates intermediate bandwidth | 2 | Unsupported | Minor | Medium |
| D-11 | Breakdown-like I–V at x = 1.0 | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Ground state among five configurations | 2 | Supported |  | Medium |
| E-02 | DFT half-metal at x = 0 and 0.5 | 2 | Supported |  | Medium |
| E-03 | DFT narrow gap at x = 1.0 | 2 | Partially Supported | Minor | Medium |
| E-04 | Computed moment for x = 0 | 1 | Contradicted | Minor | High |
| E-05 | DFT reproduces the moment trend | 2 | Supported |  | High |
| F-01 | Ca2MnRuO6 is half-metallic | 2 | Partially Supported | Major | Medium |
| F-02 | AFM coupling, ferrimagnetism and intergrain MR at x = 0 | 2 | Supported |  | Medium |
| F-03 | Full spin polarization preserved at x = 0.5 | 3 | Partially Supported | Major | Medium |
| F-04 | x = 1.0 non-half-metallic narrow-gap insulator | 2 | Partially Supported | Major | Medium |
| F-05 | Wide- to narrow-bandwidth crossover | 2 | Partially Supported | Major | Medium |
| F-06 | Mn eg–Ru t2g hybridization controls transport | 3 | Partially Supported | Major | Medium |
| F-07 | Debate on hybridization pathways settled | 3 | Unsupported | Minor | Medium |
| F-08 | Grain size and bonds explain resistivity and TC at x = 1.0 | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Granado et al. 2004 | full_text (preprint) | confirmed |
| C-002 | Silva et al. 2024 | full_text (preprint) | confirmed |
| C-003 | Terai et al. 2008 | abstract | confirmed |
| C-004 | Navarro et al. 2001 | abstract | confirmed |
| C-005 | Blasco et al. 2009 | metadata | unverified |
| C-006 | Mishra et al. 2012 | abstract | confirmed |
| C-007 | Ricciardo et al. 2010 | abstract | confirmed |
| C-008 | Zhang et al. 2015 | abstract | confirmed |
| C-009 | Piamonteze et al. 2009 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (multiplet parameters, sum rules) was not available; no arXiv ancillary files.
- Silva et al. and Granado et al. were read as preprints; Mishra, Ricciardo, Terai, Navarro and Zhang from abstracts only; Blasco and Piamonteze from records only. Other cited works (for example [9], [58], [68], [77]) were not opened.
- Values were read from figures; no raw data are available.
- Shannon radii used in A-07 and textbook intergrain-MR reasoning in D-04 are recalled, not opened.
