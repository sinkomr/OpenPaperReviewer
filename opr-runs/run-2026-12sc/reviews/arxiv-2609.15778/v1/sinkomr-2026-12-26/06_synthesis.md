# Review of "Induced superconductivity in selective-area grown SnTe devices"

| | |
|---|---|
| Paper | arXiv:2609.15778v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity in SnTe nanowire Hall bars and loops grown by selective-area epitaxy on InP, attributes it to indium from the substrate forming a thin InxSn1−xTe layer, and reports Little-Parks oscillations without the half-period shift it associates with topological superconductivity. The observations stand: zero differential resistance, field suppression, and flux-quantum oscillations whose periods follow loop area in seven loops. The explanations do not. No indium is detected, no control sample removes it, and the superconducting In-doped SnTe cited for comparison has a Tc several times higher than the devices. The absence of a π shift cannot show that trivial channels dominate, because the shift is not expected from every sign-changing order parameter in every loop. The single most important reason for doubt is that both interpretive headline claims rest on things that were not measured.

**In plain language.** Tiny wires of tin telluride lose all electrical resistance near absolute zero, and rings made from them respond to a magnetic field in the regular way superconducting rings should. The paper proposes that indium leaking from the material underneath causes this, but it does not detect the indium or test a sample without it. It also looks for a particular sign of an unusual "topological" superconductor and does not find it, but that test can come up empty even when such a state is present.

## 2. What the paper establishes

- **Superconductivity** in SnTe nanowire devices on InP (A-01), with an upper critical field of 100–150 mT in the Hall bar (A-05).
- **Fluxoid quantization in loops** (E-03, E-01): h/2e periodicity in all seven loops, both current directions, with periods following loop area over about a factor of ten. Every loop is shown with its raw map, which is unusually complete.
- **No π shift in the two 250 nm loops** (part of E-04).
- **The contacts are very unlikely to be the source** (B-01). The reviewer's estimate from the paper's numbers gives a Thouless temperature ħD/(kB L²) of about 0.5 mK for L = 5 µm, far below the measurement temperature.
- **The peaks do not follow a multiple-Andreev-reflection series** (D-02).
- **Materials facts:** ordered lattice in the wire (A-06), a normal-state carrier density of order 2e20 cm⁻³ (A-04), and an EDX null for indium stated with its limit (C-03).
- A strain or misfit-dislocation mechanism is reasonably called unlikely (B-08), and In-doped SnTe does superconduct above about 2 % In (C-06) [C-001] [C-004].

## 3. Main problems

### 3.1 Critical

#### I-1: The indium explanation is not tested (C-04, C-05)

No measurement finds indium in the wire or an InxSn1−xTe layer at the interface; the EDX discussion (pp. 4, 16–17) itself declines to claim diffusion because of In-L/Sn-L overlap. The "few percent" detection limit lies above the 1.7 % threshold for superconductivity [C-001], so EDX neither shows nor excludes the needed amount. The case is one of elimination, with no sample on an indium-free substrate and no variation of growth. Indium remains a candidate; nothing favours it over untested alternatives (an interfacial reaction phase, inclusions, a locally raised hole density). The abstract's "likely" does not supply the missing observation, and it states the layer's formation as part of the same explanation.

**Would resolve it:** the same growth and processing on an indium-free (111) substrate measured to the same base temperature; atom-probe, SIMS or EELS across the interface at the 1 % level.

#### I-2: The missing π shift does not show that trivial channels dominate (E-06, E-05, E-07)

The half-quantum shift from sign-changing order parameters arises when a loop contains an odd number of π junctions at grain boundaries [C-008]; in single-crystal rings the preprint of the paper's ref. [62] argues it needs a two-component order parameter [C-009]. The odd-parity states that the source on In-doped SnTe retains (those keeping the lattice symmetry) belong to one-dimensional representations [C-005]. A 0-ring can therefore occur with or without topological superconductivity, and the paper does not characterize the grain structure of its loops or separate bulk, surface and interface transport. The platform statement (E-07) rests on this and on the unobserved layer.

**Would resolve it:** a prediction for these loop geometries and candidate order parameters, or a probe that separates surface from bulk (tunnelling, gate or field-angle dependence).

### 3.2 Major

#### I-3: Tc is not shown, and the comparison with In-doped SnTe disagrees (A-03, C-02)

No resistance-versus-temperature data appear in 26 pages, and three values are quoted: 350 mK (pp. 3–4), 100–200 mK (p. 14) and about 200 mK (p. 15). Erickson et al. find no superconductivity down to 0.35 K below x = 1.4 % and Tc of 0.8 K or more above x = 1.7 % [C-001]; at x = 4.5 %, Tc = 1.2 K [C-005]. Devices at 0.1–0.35 K are therefore not "comparable" to the reported onset. A proximity-suppressed thin layer might lower Tc, but the paper neither argues nor quantifies this.

**Would resolve it:** R(T) with a stated criterion for each device; reference InxSn1−xTe films at known x.

#### I-4: Location of the superconductivity is not measured (C-07)

That the top surface is proximitized rather than intrinsically superconducting is inferred only from the EDX null. No measurement distinguishes top from bottom.

#### I-5: The vortex picture of the resonances is not established (D-01, D-03, D-04)

The peaks are driven by current at zero applied field in a wire of width w = 120 nm, with the paper's ξD ≈ 160 nm. Vortices crossing a strip under current are the established picture for strips much wider than ξ [C-018], and the paper's citation [59] simulates strips of 6ξ–20ξ under applied field [C-006]. Coherence lengths estimated from Hc2 are shorter (about 50–80 nm), which raises w/ξ from below 1 to about 1.5–2.3, still short of that regime; the confidence on D-03 is Medium for this reason. Phase-slip centres, the usual source of current-driven steps in narrow wires [C-007], are not considered. The "plateaus" of Fig. 3b are local minima, and the fifth (4.6 kΩ) exceeds the normal-state value (about 2.85 kΩ).

**Would resolve it:** temperature, length and width dependence of the peak positions against phase-slip and vortex predictions.

#### I-6: Field zero limits the phase claim for the larger loops (E-04, E-08)

The paper argues from the symmetry of the data that zero field is accurately known. A re-fit of the plotted traces by this review gives these offsets of the |Ic| maximum from B = 0 (fraction of a period; 0 is a 0-ring, 0.5 a π-ring):

| Loop | positive current | negative current | mean |
|---|---|---|---|
| B (250 nm) | 0.06 | 0.00 | 0.03 |
| E (250 nm) | 0.06 | 0.00–0.02 | 0.03 |
| A (500 nm) | 0.18–0.21 | 0.11–0.13 | 0.16 |
| F (500 nm) | 0.31–0.34 | 0.17–0.21 | 0.25 |
| G (500 nm) | 0.14–0.19 | 0.27–0.32 | 0.21–0.25 |

![Background-subtracted oscillations of five loops near zero field, both current directions](figures/loop_zero_field.png)

*What to look at. From Figs. on pp. 24–26 of Kamphuis et al., arXiv:2609.15778v1; cropped to −25 to +25 mT, a red line added at B = 0. In the negative-current panels the plotted value is negative, so a maximum of |Ic| appears as a minimum. The 250 nm loops (B, E) have their |Ic| maximum close to zero; in loop F, positive current, |Ic| is near a minimum at zero.*

The 500 nm loops are offset by 0.16 to 0.25 period on average, at or approaching the quarter period where 0 and π are equally far. If the offset of about 1.3 mT common to the 250 nm loops is remanent field, they become 0-rings; the paper does not establish that. The 750 nm loops are undetermined (the paper excludes them, p. 6), yet p. 7 says no shift was seen "in any of the loop devices". The reading uncertainty of this re-fit is about ±1 mT. A second extraction from the embedded page images, made during verification, gave the same offsets within that uncertainty.

**Would resolve it:** zero-field cooling with a co-measured s-wave reference ring, and the raw Ic(B) arrays.

## 4. Minor and cosmetic points

- A-02: stated device counts (7, 8, 12) disagree; re-entrance is not shown for 12.
- B-02: a 7.8 kΩ two-terminal line cannot reveal whether a metal lead is superconducting.
- B-03: rf frequency given as 4.4 GHz, arrow near 3.5 GHz; no reference junction.
- B-04: the Josephson exclusion uses the superconductor's ξD where the normal-metal length applies (about 0.2 µm at 50 mK, 0.5 µm at 8 mK); the conclusion survives for long wires.
- B-05: bulk Ti superconducts at 0.39 K [C-013]; "below 300 mK" is not a general bound.
- B-06: the cited 120 nm is a phase-coherence or proximity length [C-010].
- B-07: the two passages on Sn vacancies frame the density differently, and no predicted Tc at the measured density is given.
- C-01: published Tc at 2 % In is about 1 K or lower, not "several Kelvins" [C-001] [C-003] [C-002].
- E-02: one slope fixes only the product C·Φ0; Fig. 4j lacks the dashed h/e line its caption describes; "1/mT" values are in 1/T.
- Loop areas in the table on p. 22 are printed in nm² where 1e3 nm² is evidently meant.

## 6. References

[20], [21], [24] and [44] support that In-doped SnTe superconducts from about 2 % In, but not "several Kelvins" at 2 % or values comparable to these devices. [16] reports a length from weak antilocalization and induced superconductivity, not the superconducting coherence length of SnTe. [59] simulates vortex strips much wider than these wires, under applied field. [62], read as its preprint, sets conditions for a π shift that the paper does not mention. [42] concerns misfit dislocations in (001) heterostructures. [34], [35], [37] and [38] were not read. Sources brought in by the review: Arutyunov et al. on phase slips [C-007], Bulaevskii et al. on vortex crossing in current-biased strips [C-018] and Li et al. on where half-quantum shifts appear [C-008].

## 7. Methods

- **Transport:** sound for showing superconductivity; no R(T), so Tc is unsupported.
- **STEM-EDX:** the null is reported cautiously; sensitivity is insufficient for the doping level in question.
- **Controls:** the length argument against the contacts is strong; the indium hypothesis has no control.
- **Resonances:** raw maps and the Andreev test are sound; phase-slip centres and the width needed for vortex crossing are not addressed.
- **Little-Parks:** periodicity analysis is sound and documented per device; field zero has no independent calibration.
- **Phase test:** its ability to discriminate is not established.
- **Reporting:** device counts and units need correction; no data availability statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. The same devices on an indium-free substrate, measured to the same base temperature.
2. A probe of pairing symmetry or transport location that does not rely on junction statistics, with a stated prediction for the loop crystallography.
3. Composition profile across the interface at the 1 % level (atom probe, SIMS, EELS).
4. R(T) for every device, with the criterion.
5. Zero-field cooling with an s-wave reference ring; deposit raw Ic(B).
6. Temperature and geometry dependence of the dV/dI peaks against phase-slip-centre theory.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: superconductivity in SAG SnTe nanowire devices | established |
| C-04: it likely originates from substrate indium | not established |
| C-05: a thin InxSn1−xTe layer forms at the interface | not established |
| E-03: Little-Parks oscillations in the loops | established |
| E-04: no half-period shift | established in part |
| E-05: sign-changing order parameters give a π shift | established in part |
| E-06: absence explained by dominant trivial channels | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Superconductivity observed | 2 | Supported | none | High |
| A-02 | Re-entrant peaks in all 12 devices | 1 | Partially Supported | Minor | High |
| A-03 | Tc = 350 mK | 2 | Unsupported | Major | High |
| A-04 | Hall density about 2e20 cm^-3 | 1 | Supported | none | Medium |
| A-05 | Hc2 of 100-150 mT | 1 | Supported | none | High |
| A-06 | Good crystalline quality | 1 | Supported | none | Medium |
| B-01 | Contacts are not the source | 2 | Supported | none | Medium |
| B-02 | Leads shown not superconducting | 1 | Unsupported | Minor | Medium |
| B-03 | No Josephson signatures | 2 | Partially Supported | Minor | Medium |
| B-04 | Coherence length rules out Josephson transport | 2 | Partially Supported | Minor | Medium |
| B-05 | Ti Tc below 300 mK | 1 | Partially Supported | Minor | Medium |
| B-06 | Longest coherence length 120 nm | 1 | Partially Supported | Cosmetic | Medium |
| B-07 | Sn vacancies excluded | 2 | Partially Supported | Minor | Medium |
| B-08 | Interface mechanism unlikely | 2 | Supported | none | Medium |
| C-01 | 2 % In gives several kelvin | 1 | Contradicted | Minor | High |
| C-02 | In-SnTe at 2 % matches the devices | 2 | Contradicted | Major | High |
| C-03 | No In detected above a few per cent | 1 | Supported | none | High |
| C-04 | Origin is indium from the substrate | 2 | Unsupported | Critical | Medium |
| C-05 | Thin InxSn1-xTe interface layer | 2 | Unsupported | Critical | High |
| C-06 | In-SnTe superconducts above 2 % In | 1 | Supported | none | High |
| C-07 | Top surface is proximitized | 2 | Unsupported | Major | High |
| D-01 | Type-II flux flow | 2 | Unsupported | Major | High |
| D-02 | Not multiple Andreev reflection | 2 | Supported | none | High |
| D-03 | Resonances are vortex channels | 2 | Unsupported | Major | Medium |
| D-04 | Plateaus rise linearly, sequential channels | 2 | Partially Supported | Major | High |
| E-01 | Period scales with inverse area | 1 | Supported | none | High |
| E-02 | Fit gives C = 1.06 and h/2e | 1 | Partially Supported | Minor | High |
| E-03 | Little-Parks oscillations observed | 1 | Supported | none | High |
| E-04 | No half-period shift | 2 | Partially Supported | Major | Medium |
| E-05 | Sign-changing order parameter gives a pi shift | 2 | Partially Supported | Major | High |
| E-06 | Absence explained by trivial channels | 3 | Unsupported | Critical | High |
| E-07 | Platform for topological superconductors | 2 | Unsupported | Major | Medium |
| E-08 | Zero field accurately determined | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Erickson, Chu, Toney, Geballe, Fisher, Enhanced superconducting pairing interaction in indium-doped tin telluride, Phys. Rev. B 79, 024520 (2009), doi:10.1103/PhysRevB.79.024520 | full_text | confirmed |
| C-002 | Balakrishnan, Bawden, Cavendish, Lees, Superconducting properties of the In-substituted topological crystalline insulator SnTe, Phys. Rev. B 87, 140507 (2013), doi:10.1103/PhysRevB.87.140507 | full_text | confirmed |
| C-003 | Zhong et al., Optimizing the superconducting transition temperature and upper critical field of Sn1-xInxTe, Phys. Rev. B 88, 020505 (2013), doi:10.1103/PhysRevB.88.020505 | full_text | confirmed |
| C-004 | Zhong, Li, Ku, Tranquada, Gu, Indium substitution effect on the topological crystalline insulator family (Pb1-xSnx)1-yInyTe, Crystals 7, 55 (2017), doi:10.3390/cryst7020055 | full_text | confirmed |
| C-005 | Sasaki, Ren, Taskin, Segawa, Fu, Ando, Odd-parity pairing and topological superconductivity in a strongly spin-orbit coupled semiconductor, Phys. Rev. Lett. 109, 217004 (2012), doi:10.1103/PhysRevLett.109.217004 | full_text | confirmed |
| C-006 | McNaughton, Pinto, Perali, Milosevic, Causes and consequences of ordering and dynamic phases of confined vortex rows in superconducting nanostripes, Nanomaterials 12, 4043 (2022), doi:10.3390/nano12224043 | full_text | confirmed |
| C-007 | Arutyunov, Golubev, Zaikin, Superconductivity in one dimension, Phys. Rep. 464, 1 (2008), arXiv:0805.2118 | full_text | confirmed |
| C-008 | Li, Xu, Chien, Observation of half-quantum flux in the unconventional superconductor beta-Bi2Pd, Science 366, 238 (2019), doi:10.1126/science.aau6539 | full_text | confirmed |
| C-009 | Almoalem et al., Evidence of a two-component order parameter in 4Hb-TaS2 in the Little-Parks effect (published as: The observation of pi-shifts in the Little-Parks effect in 4Hb-TaS2, Nature Communications 15, 2024), arXiv:2208.13798 | full_text | confirmed |
| C-010 | Klett et al., Proximity-induced superconductivity and quantum interference in topological crystalline insulator SnTe thin-film devices, Nano Letters 18, 1264 (2018), doi:10.1021/acs.nanolett.7b04870 | full_text | confirmed |
| C-011 | Tang, Fu, Strain-induced partially flat band, helical snake states and interface superconductivity in topological crystalline insulators, Nature Physics 10, 964 (2014), doi:10.1038/nphys3109 | full_text | confirmed |
| C-012 | Oliveira et al., Anomalous metallic phase and reduced critical current in superconducting nanowires due to inverse proximity effect (2025), arXiv:2512.02828 | full_text | confirmed |
| C-013 | Sillanpaa, Hakonen, Titanium single electron transistor fabricated by electron-beam lithography (2001), arXiv:cond-mat/0107199 | full_text | confirmed |
| C-014 | Steele, Hein, Superconductivity of titanium, Phys. Rev. 92, 243 (1953), doi:10.1103/PhysRev.92.243 | metadata | unverified |
| C-015 | Wang et al., Electron-beam evaporated superconducting titanium thin films for antenna-coupled transition edge sensors, IEEE Trans. Appl. Supercond. 28 (2018) | none | unverified |
| C-016 | Hulm, Jones, Deis, Fairbank, Lawless, Superconducting interactions in tin telluride, Phys. Rev. 169, 388 (1968), doi:10.1103/PhysRev.169.388 | metadata | unverified |
| C-017 | Allen, Cohen, Carrier-concentration-dependent superconductivity in SnTe and GeTe, Phys. Rev. 177, 704 (1969), doi:10.1103/PhysRev.177.704 | metadata | unverified |
| C-018 | Bulaevskii, Graf, Batista, Kogan, Vortex-induced dissipation in narrow current-biased thin-film superconducting strips (2011), arXiv:1102.5130 | full_text | confirmed |

## Appendix C: Limits of this review

**Citation verification** is partial. Sources used for verdicts were read mostly as arXiv preprints; published versions may differ. The paper's refs. [34], [35], [37] and [38] were not read (no open copy found by the searches made), and many background references were not opened. The offsets in I-6 come from re-fitting rendered figures, not raw data. No raw data or code are available. No person has checked this review.
