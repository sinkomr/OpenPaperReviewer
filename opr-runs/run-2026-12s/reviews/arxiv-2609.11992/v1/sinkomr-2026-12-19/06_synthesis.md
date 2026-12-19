# Review of "Crystallographic and Electronic Phase Changes in TiTe2 via Atmospheric and Electron Beam Exposure"

| | |
|---|---|
| Paper | arXiv:2609.11992, v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-19; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the full text or abstract of two outside sources was opened (C-001 in full, C-002 abstract of a preprint version); four sources cited by the paper (C-003 to C-006) could not be opened because the publishers' pages returned HTTP 403, and statements resting on them are marked unverified.

## 1. Summary

The paper reports a laboratory study of a Ti-Te crystal made by a sealed-ampule route, with XRD, TEM/SAED/EDS under a 190 kV beam, XPS and room-temperature STM/STS before and after air exposure, and concludes that the surface turns metal-to-semiconductor, forms an adlayer, and becomes "some form of TixTey", and that the crystal goes through a "distorted monoclinic" phase to a polycrystal under the beam. The data do establish that the exposed surface is oxidised (Ti strongly, Te partly; C-06), that the low-bias tunnelling current is strongly suppressed after exposure (D-04, in a narrower form), and that long beam exposure destroys the single-crystal diffraction pattern (B-04). They do not establish the headline interpretations. The central problems are that an 8.22 meV gap cannot be resolved by tunnelling at the stated 298 K, where the thermal width of the spectrum is about 90 meV (D-05), that no composition or structure of a "TixTey" phase is measured, that the "monoclinic" pattern is not indexed and the ethanol, air and beam effects are not separated, and that no conventionally grown crystal is measured, so the claim of a growth-dependent air sensitivity "against convention" is untested.

**In plain language.** The authors grew a titanium-tellurium crystal and found that its surface changes after minutes in air and that a strong electron beam damages it. The surface oxidation is well supported by their X-ray photoelectron spectra. The claims that the surface becomes a semiconductor with a tiny gap, that it forms a new titanium-tellurium compound, or that this crystal is unusually sensitive because of how it was grown, are not shown by what they measured. Several of the key measurements are also not shown at all, such as the STM images.

## 2. What the paper establishes

- A layered phase with a c-axis lattice parameter near 6.4 Å is present, oriented with its c-axis along the surface normal, in agreement with the quoted 1T-TiTe2 value to within 0.6 % (A-03, A-04, partly). Stoichiometry is not shown (A-05).
- After more than 10 min in laboratory air the surface shows dark patches (C-01) and XPS shows Ti 2p dominated by Ti-O components with a smaller grown Te-O component, so the exposed surface is not pure TiTe2 (C-06, Supported; C-04, C-05, partly). The paper's XPS tells a clear story here despite its reference and charging problems, because those issues affect the amount and not the presence of oxide.
- Under a 190 kV beam, an ethanol-treated flake goes from a spot diffraction pattern to a diffuse ring pattern (B-04, Supported), with splitting or elongation of spots on the way (B-06, partly) and an O peak in the EDS (B-09, partly).
- The I-V curve of the surface changes from ohmic to a strongly suppressed low-bias conductance after air exposure (D-03, D-04, as the narrower statement given in the blocks).
- Methods done well: the sample masses, temperatures and cycles of the growth are given; the XRD peak positions recompute to a c-axis value that agrees with the stated one; the Ti 2p/Te 3d comparison is shown for both states with the components marked.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports: each has a narrower form that stands, and these are listed under the Major issues.

### 3.2 Major

#### I-1: A semiconducting gap of 8.22 meV cannot be read from room-temperature tunnelling I-V curves (D-05, D-04)

The paper states that the STM measurements were made at 298 K (Sec. III, p. 3), at which the thermal broadening of a tunnelling spectrum is 3.5 k_B T = 89.9 meV [C-001: FWHM of 3.5 k_B T of the tip, 1.3 mV at 4.4 K, which recomputes]. A gap of 8.22 meV, or the ≈ 17 ± 2 mV wide zero-current window in Fig. 9(b), cannot be resolved at this temperature, and the 3-4 mV wide steps in Fig. 9(b) cannot be features of a density of states. D-05 is Contradicted on this basis. The same figure also lacks dI/dV, set points for the spectra (the current at 22 mV in Fig. 9(b) is 45 nS-equivalent, against 0.9 nS for the nominal set point), spatial or sample statistics, and a tip check. What the curves establish (D-04, Partially Supported) is a strong suppression of low-bias conductance after air exposure, consistent with an insulating or semiconducting surface layer, a tip change, or single-electron charging of a cluster; the "metal-to-semiconductor transition" is a reading that needs dI/dV at low temperature. Would resolve it: dI/dV on many spots below 10 K with a stated set point.

#### I-2: The "TixTey" surface and the "possible superlattice" are not identified (E-01, B-07, D-09)

The surface is said to be "some form of TixTey" (E-01) from the argument that a gap of 8.22 meV is far smaller than those of TiO2 and TeO2. That argument fails (I-1), and the XPS in Figs. 7-8 shows oxidised Ti and Te, not a binary telluride of a different composition; no Ti:Te ratio of the surface layer is measured. The "super periodic structure" rests on one spot with three lobes in one SAED pattern (Fig. 3(b) inset) with no spacing, no indexing and an untested "confirmed as not relating to the aberration" (B-07), on an ethanol-sonicated flake damaged by the beam; the statement that STM adlayers produce SAED spots from oxide planes (D-09) has no indexed spot, and the two experiments used different preparations. The narrower statement that stands is that the exposed surface is oxidised (C-06). Would resolve it: angle-resolved XPS composition and an indexed diffraction or lattice image of an air-exposed (not beam-damaged) surface.

#### I-3: Growth-dependent air sensitivity "against convention" is not tested (E-05, E-03, E-04, A-05)

The title-level framing is that crystals grown "at high pressure" are more air-sensitive than conventional TiTe2. No conventionally grown crystal was measured; the baseline is asserted from three references that could not be opened (E-03, Cannot Evaluate), an uncited sentence (E-04) and a photoemission paper (C-005, not opened). The crystals themselves differ from conventional ones in an uncontrolled way that is an ordinary explanation of enhanced oxidation: the charge was Te-deficient (Te/Ti = 1.47 from the stated masses, close to Ti2Te3), the product composition was never measured (A-05), the STM flakes are mono- to few-layer, and the XPS "before" sample had been in air. "Rapidly" is not timed (t > 10 min only). The narrower statement that stands (E-05, Partially Supported) is that this crystal's surface is oxidised after more than 10 min in air. Would resolve it: a conventionally grown and a composition-controlled crystal, exposed identically with timed XPS/STS.

#### I-4: The beam-induced "monoclinic" phase and the ethanol-hydroxide mechanism are not demonstrated (B-03, B-08)

Fig. 3(b) is not indexed, shows no lattice parameters, and the dose is not given; bending, grain rotation, multiple scattering and amorphisation/nanocrystallisation are not excluded, and no XRD of a beam- or air-exposed sample exists although the abstract cites XRD (B-03, Partially Supported; the narrower statement is loss of long-range order, B-04). The attribution to ethanol (B-08, Unsupported) has no no-solvent control; the strongest low-energy EDS peak, labelled "Cu", lies at the carbon K energy (0.25-0.28 keV read, against 0.277 keV for C K and ≈ 0.93 keV for Cu L; the energies are from recollection), suggesting hydrocarbon deposition, which is not discussed. The paper attributes the O to "ethanol" in a flat sentence and carries "exposure to solvents" into its Summary (Sec. V, p. 7), although it hedges elsewhere ("solvent and/or air"). Would resolve it: an indexed, dose-resolved series with calibrated FFTs and a flake prepared without ethanol, with quantified EDS including carbon.

#### I-5: The STM roughness and adlayer are asserted without images (D-01, D-02)

The abstract's "clear change in surface roughness" rests on two RMS values (27.23 and 12.52 nm) with no image, scan size, flattening or uncertainty (D-01), and 27 nm is hard to reconcile with a "mono to few-layer" flake (one layer is 0.64 nm). The adlayer inference (D-02, Partially Supported) is supported only through the XPS oxide, not by STM. Would resolve it: the topographs over equal areas with the layer number.

#### I-6: Reversibility and preserved bulk crystallinity are asserted (D-07, D-08)

No spectrum of the re-exfoliated surface is shown and no count of the cycles is given (D-07). Even if shown, tape exfoliation removing the modified layer shows only that the modified layer is removable, not that the crystallinity beneath is preserved: no diffraction after exposure was taken (D-08). Would resolve it: spectra of each cycle and XRD or diffraction of an exposed crystal.

## 4. Minor and cosmetic points

- A-01: "CVT" is used for a sealed-ampule reaction with no named transport agent, and "high pressure" is defined only as above 1 atm.
- A-02: the colour of conventionally grown TiTe2 is stated without a source, and the paper later calls the same dark colour what "conventional 1T-TiTe2 looks like".
- A-03, A-04: (00l) peaks give c-axis orientation, not single-crystallinity; a and b are literature values; (001) gives c = 6.28 Å, 2 % low, uncommented.
- B-01, B-02, B-06, B-09, B-11: qualitative changes without a measurement, unnormalised EDS spectra (the Cu peak itself halves), no uncertainties on fringe spacings.
- B-10: the printed HR-TEM spacing of 0.35 nm is about 9 % above d(002) = 3.21 Å from the paper's own c and above the 0.32 nm fringe period measured in Phase 7 against the figure's own 10 nm scale bar; a mislabel after which the qualitative change in fringes (B-11) stands.
- B-12: "domains with different chemical composition" without a composition map.
- C-02, C-03, C-04, C-05, C-08: XPS without charge referencing (C 1s main peak ≈ 288 eV), fit parameters or quantification; the "before" sample already in air; the "new" Auger lines also appear in the "before" trace.
- C-07, C-09: the Auger discussion has no content; O 1s main components at 535.8 and 537.5 eV are unassigned.
- D-03, D-06, D-10: ohmic I-V shown, not a density of states; the carrier-type claim has no band edge in the data and the zero-current window is symmetric; the missing atomic resolution is asserted, not shown.
- E-02: partial oxidation is supported by the XPS, not by the gap argument.
- E-06: the background sentence gives "< 1.5 K", "above 5 K" and "TCDW = 92 K"; these are not shown to be inconsistent, but the sources [23, 42] could not be checked (Cannot Evaluate).
- E-07, E-08: application statements without measurements.
- Cosmetic: "190 kV" and "190 keV" for a JEM-2100 (normally 200 kV); analyser "resolution of 0.02 eV" for Mg Kα XPS; "satellite peaks" for chemically shifted oxide components; "transition metals" for Ti and Te; "(001)" is labelled but the (00n) text says "n"; no scale bars on Fig. 3(b,c).
- No data or code availability statement.

## 6. References

- [35] (arXiv version of Rajaji et al.) supports an 8 GPa pressure-induced hexagonal-to-monoclinic transition (C-002, abstract), not the beam-induced change (B-05).
- [34] (5.4 GPa), [24], [23], [43] could not be opened (HTTP 403 at the publishers); E-03, E-04 and the 5.4 GPa value are therefore unverified (C-003 to C-006). Their titles do not make them evidently relevant to bulk TiTe2 air stability ([23], [43]).
- Records of 41 of 45 references matched; [22], [32], [41], [42] were not checked (no identifier found). No notices were found.

## 7. Methods

Growth (a sealed ampule, masses and cycles given, no composition), XRD (a clean (00l) series, no in-plane or post-exposure scan), TEM/SAED/EDS (a clear qualitative beam-damage sequence, no dose or controls), XPS (a clear Ti-O result, no reference or charge calibration), STM (no images) and STS (one I-V per state, at a temperature where the claimed gap cannot be resolved). The five techniques were applied to different preparations, with no stated common sample. See 05_methods.md.

## 8. What would settle the open questions

Smallest set resolving the findings above is marked (*).

1. (*) Low-temperature (below 10 K) dI/dV of fresh and air-exposed surfaces with stated set point and spatial statistics (I-1).
2. (*) A conventionally grown and a composition-controlled crystal, exposed identically to timed air exposure, with XPS and STS (I-3).
3. (*) Quantitative composition of the as-grown crystals (EDS with standards or ICP) (I-3, A-05).
4. Angle-resolved XPS of the exposed surface with a UHV-cleaved reference and charge referencing (I-2).
5. An indexed, dose-resolved SAED series with calibrated FFTs on an ethanol-free flake, with quantified EDS including carbon (I-4).
6. The STM topographs over equal areas and layer counts, and the re-exfoliated spectra (I-5, I-6).
7. XRD after air exposure and after beam exposure (I-4, I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: The grown material "is indeed TiTe2" | established in part |
| B-03: transition to "a distorted monoclinic-like structure" under the beam | established in part |
| B-04: more than 2 min of beam turns the crystal polycrystalline | established |
| C-06: the exposed surface is not pure TiTe2 but has oxides and hydroxides | established |
| D-02: the roughness change indicates an adlayer | established in part |
| D-04: metal-to-semiconductor transition on air exposure | established in part |
| E-01: the surface becomes "some form of TixTey" | established in part |
| E-05: the surface rapidly decomposes in air "against convention" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVT at high pressure | 2 | Partially Supported | Minor | Medium |
| A-02 | Conventional TiTe2 is "grayish-black" | 1 | Unsupported | Minor | Medium |
| A-03 | Strong (00n) peaks show single crystals along c | 1 | Partially Supported | Minor | High |
| A-04 | Lattice parameters match 1T-TiTe2 | 1 | Partially Supported | Minor | High |
| A-05 | "This confirms that the grown material is indeed TiTe2" | 2 | Partially Supported | Major | Medium |
| B-01 | Mass loss under the beam | 1 | Partially Supported | Minor | Medium |
| B-02 | Fig. 3(a) is a "perfectly ordered" hexagonal pattern | 1 | Partially Supported | Minor | Medium |
| B-03 | Hexagonal to "distorted monoclinic-like" to polycrystalline | 3 | Partially Supported | Major | Medium |
| B-04 | More than 2 min makes the crystal polycrystalline | 1 | Supported | none | Medium |
| B-05 | Pressure-induced hexagonal to monoclinic at 5.4 and 8 GPa | 1 | Partially Supported | Minor | Medium |
| B-06 | Multiple lobes at each diffraction spot | 1 | Partially Supported | Minor | Medium |
| B-07 | The lobes indicate a super-periodic structure, not aberration | 2 | Unsupported | Major | Medium |
| B-08 | Ethanol hydroxyl forms TiO2 / Te(OH)6 under the beam | 2 | Unsupported | Major | Medium |
| B-09 | Ti and Te reduce in favour of O | 1 | Partially Supported | Minor | Medium |
| B-10 | Inter-layer separation is about 0.35 nm | 1 | Contradicted | Minor | High |
| B-11 | Spacing varies from 0.35 to 0.47 nm after exposure | 1 | Partially Supported | Minor | Medium |
| B-12 | Domains with different chemical composition | 2 | Unsupported | Minor | Medium |
| C-01 | Black patches after more than 10 min in air | 1 | Supported | none | Medium |
| C-02 | Ti 2p peak positions and oxide components | 1 | Partially Supported | Minor | Medium |
| C-03 | Te 3d peak positions and oxide components | 1 | Partially Supported | Minor | Medium |
| C-04 | Ti core-level intensity falls in favour of TiO2 | 2 | Partially Supported | Minor | Medium |
| C-05 | Oxygen prefers Ti to Te; TiO2-rich surface | 2 | Partially Supported | Minor | Medium |
| C-06 | The surface is not pure TiTe2 but has oxides and hydroxides | 2 | Supported | none | Medium |
| C-07 | Auger emission plays a significant role in relaxation | 1 | Unsupported | Minor | High |
| C-08 | New Auger peaks appear after exposure | 1 | Partially Supported | Minor | Medium |
| C-09 | Auger lines show oxygen bonding to the metals | 1 | Unsupported | Minor | High |
| D-01 | RMS roughness falls from 27.23 nm to 12.52 nm | 2 | Unsupported | Major | High |
| D-02 | The roughness change indicates an adlayer | 2 | Partially Supported | Major | Medium |
| D-03 | Fresh surface is metallic with flat-band conditions | 1 | Partially Supported | Minor | Medium |
| D-04 | Metal to semiconductor on air exposure | 2 | Partially Supported | Major | Medium |
| D-05 | Band gap of about 8.22 meV | 2 | Contradicted | Major | High |
| D-06 | n-type in vacuum, p-type after exposure | 2 | Unsupported | Minor | High |
| D-07 | Metallic behaviour returns on re-exfoliation | 2 | Unsupported | Major | High |
| D-08 | Reconstruction only at the surface; bulk crystallinity preserved | 2 | Unsupported | Major | Medium |
| D-09 | Adlayers explain the super-periodic structure in SAED | 2 | Unsupported | Major | High |
| D-10 | Disorder prevents atomic resolution in STM | 1 | Unsupported | Minor | High |
| E-01 | The exposed surface turns into "some form of TixTey" | 3 | Partially Supported | Major | Medium |
| E-02 | The surface is not oxidised uniformly | 2 | Partially Supported | Minor | Medium |
| E-03 | TiTe2 grown conventionally is "inert to ambient air" | 2 | Cannot Evaluate | Major | Low |
| E-04 | Normal-pressure crystals are stable for days | 2 | Unsupported | Major | Medium |
| E-05 | The surface decomposes rapidly in air, against convention | 3 | Partially Supported | Major | Medium |
| E-06 | CDW and low-temperature semiconducting phase of TiTe2 | 1 | Cannot Evaluate | Minor | Low |
| E-07 | A logic gate can be fashioned from the transition | 2 | Unsupported | Minor | High |
| E-08 | Possible chemical-sensing applications | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gruber, Weismann, Berndt, The Kondo resonance line shape in scanning tunnelling spectroscopy: instrumental aspects, arXiv:1807.09082 (2018) | full_text | confirmed |
| C-002 | Rajaji et al., arXiv:1709.00815 (preprint version of ref. [35]) | abstract | confirmed |
| C-003 | Zhou et al., Phys. Rev. B 99, 125104 (2019) (ref. [34]) | metadata | unverified |
| C-004 | Park et al., ACS Appl. Mater. Interfaces 9, 29255 (2017) (ref. [24]) | metadata | unverified |
| C-005 | Rossnagel et al., Phys. Rev. B 63, 125104 (2001) (ref. [43]) | metadata | unverified |
| C-006 | Claessen et al., Phys. Rev. B 54, 2453 (1996) (ref. [23]) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists and none is referred to; none was missing.
- Publishers' pages (APS, ACS, others) returned HTTP 403 in this environment, so refs. [34], [24], [43], [23] and the published version of [35] were not opened. Statements resting on them are unverified (E-03, E-04, the 5.4 GPa value in B-05).
- Binding energies, X-ray line energies (C K, Cu L), the oxide gaps and the thermodynamic stability of TiO2 versus TeO2 mentioned in the review are from recollection or from the paper's own citations and were not opened; no verdict rests on them as outside evidence. The thermal-broadening factor, which does carry a verdict (D-05), was read in C-001.
- Values read off figures (e.g. the zero-current window of Fig. 9(b), EDS peak heights) have reading uncertainties of about ± 2 mV and ± 10 arbitrary units; the EDS energies were read to ± 0.03 keV.
- A request for the author page of the paper on arXiv was sent by mistake while looking for literature; it returned "not found" and nothing from it was read or used. The review contains no information about the authors.
- The 0.32 nm fringe period in B-10 was measured in Phase 7 by Fourier analysis of the embedded Fig. 4(c) image against its scale bar, taken to be 10 nm as labelled; six windows gave 0.309-0.321 nm.
- No other review of the paper was consulted.
- Phase 7 was run by a fresh sub-agent started with the default model setting (no override); it reported itself as Claude Sonnet 5.5 but could not confirm its reasoning-effort setting, so the "high" recorded for phase 7 in run.json is the parent session setting and is unconfirmed for that sub-agent.
