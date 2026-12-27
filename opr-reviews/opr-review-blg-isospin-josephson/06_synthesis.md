# Review of "Isospin-polarized Josephson junctions in bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2612.15635, v1 (9 Dec 2026), main text and bound-in Supplemental Information |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts Bernal bilayer graphene, tuned by two gates into its interaction-driven isospin-polarized phases, between superconducting MoRe leads. It reports supercurrent in two partially polarized phases (PIP1, PIP2). In PIP1, the magnetic-field interference pattern loses and regains its central lobe as density changes. The paper reads this as a ballistic 0-π transition driven by isospin-split Fermi surfaces, and infers that PIP1 is a π-junction phase that breaks time-reversal symmetry and occupies both valleys. The measurements are dense, systematic across density and displacement field, and shown raw as well as processed. The supercurrent in gate-tuned isospin phases and the anomalous evolution of the interference pattern at PIP1's boundary are well documented (B-02, C-02, C-05, F-01). The π-junction identification and everything built on it is only partly established (C-03, D-01 to D-03). The single most important reason is that the π phase is inferred from the shape of single-junction Ic(B) patterns alone. There is no phase-sensitive measurement, no temperature dependence and no estimate of the pair momentum. Non-uniform current distributions, which the paper itself finds elsewhere in PIP1, can also remove the central lobe. Supporting claims about ballistic transport (G-02) and edge supercurrent (E-05) are not shown, or are at odds with the paper's own reconstruction.

**In plain language.** The authors made a superconducting junction from two-layer graphene whose electrons can spontaneously line up their spin and "valley" labels. They see a supercurrent pass through these lined-up states. They also see a magnetic-field pattern that, in their model, means the superconducting wave flips sign across the junction, a so-called π junction. That reading is plausible but not proven: the measurement they used cannot tell a flipped sign from an unflipped one, and other current patterns can mimic the signal. The further conclusions about which way the electrons line up depend on that reading.

## 2. What the paper establishes

- **Device and measurement.** A dual-gated, hBN-encapsulated BLG junction with MoRe edge contacts, measured with careful filtering and thermometry (A-01, A-04, A-05; SI I-III). Its restriction to the hole-doped, negative-D quadrant to limit pn-junction effects is sound (A-04).
- **Supercurrent across the phase diagram.** Ic is finite over most of the (n, D) map and absent in the fully polarized IF state (B-02, B-03), as expected if a singlet pair needs two occupied flavors (F-03).
- **Systematic interference evolution.** At the high-density edge of PIP1 the pattern goes from conventional, to a suppressed central lobe, to a single central lobe again (C-02; Figs. 2c-f, S3), with a mirror-image feature on the low-density side (C-05). The features recur across many displacement fields (Fig. S5), and raw data are shown beside processed maps (Fig. 4a vs 4d).
- **Anomalous pattern in PIP2.** A central-lobe minimum persists across most of PIP2 (F-01; Fig. S6).
- **Correct symmetry argument within the model.** Time-reversal-invariant order gives Πθ = 1 and leaves the Josephson response unchanged (F-04); the algebra was checked.
- **D-06** (PIP2 believed spin-polarized) agrees with [45].

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each stands in a narrower form.

### 3.2 Major

**The π-junction phase is not demonstrated (C-03, C-04, C-07; affects D-01, D-03, D-04, G-01, G-03, G-04).** The evidence is the shape of |Ic(B)| near the PIP1 boundary compared by eye with a model (Fig. 2b). A single junction's Ic(B) cannot distinguish a uniform 0 junction from a uniform π junction, so the claim that the interior of PIP1 is π (C-04, p.4: the pattern "returns to a conventional Fraunhofer pattern") rests only on having passed one node. Alternatives that also remove the central lobe are not excluded: non-uniform current (the paper finds strongly non-uniform current at n = -2.90, Fig. 4b-c) and domain coexistence at a first-order boundary (no sweep-direction data). No temperature dependence is given, although the canonical SFS demonstration used a temperature-driven Ic cusp (Ryazanov et al., C-006). No pair momentum is estimated. A rough reviewer estimate from the Fermi-surface fractions suggested by [45] (majority fraction 0.85-0.95 at n ≈ 3.5 × 10¹¹ cm⁻²) gives QW ≈ 11-15π for W = 300 nm. The paper's own SCHF Fermi surfaces (Fig. S8) imply momentum mismatches of the same order. If so, most of PIP1 would sit many nodes deep, not in a single π phase; the paper does not address this. The model of Fig. 2b uses illustrative parameters (L/W = 2.5, not the device's 2.9 or 6.7) and concentric Fermi surfaces, and its derivation is deferred to an unpublished paper with a placeholder identifier (C-01). *Resolution:* an asymmetric SQUID or CPR measurement across n = -3.9 to -3.5 × 10¹¹ cm⁻², Ic(T) across the transition, and QW computed from measured Fermi surfaces.

**TRSB and the order-parameter constraint are conditional (D-01, D-02, D-03).** TRSB follows from the 0-π reading within the model (F-04 is correct), so it inherits C-03's status. Excluding a fully valley-polarized state (D-02) requires that the supercurrent flow through PIP1 (B-04) and that the etched edge contacts conserve valley. SI VII assumes "atomically smooth" contacts; neither premise is tested. The "either SP-IVC or SVP" list is not exhaustive by the paper's own next sentence (FSP), and [55] (C-002) lists further orders. *Resolution:* as above, plus a bound on interface valley mixing and an independent TRSB probe (e.g. hysteretic anomalous Hall signal) in PIP1.

**Phase identification and coexistence rest on resemblance (B-01, B-04).** The phases are labelled by comparing a two-terminal RN map with [45]. No fermiology is measured in this device, and the phase on the low-density side of PIP1 at D = -1.2 V/nm is not identified (C-06). That the supercurrent is carried by the polarized bulk, rather than by edges or fringe regions, is plausible from the systematic pattern evolution but not shown. *Resolution:* quantum oscillations at the same (n, D); a current-distribution reconstruction across PIP1.

**Ballistic transport is assumed, not shown (G-02; affects G-01, G-04, C-01).** The interpretation uses a ballistic model throughout, and the abstract calls the setting ballistic. No Fabry-Pérot oscillations, mean free path or Sharvin comparison is given for this device. A reviewer estimate of the Sharvin resistance for PIP1 (≈ 150 Ω) against the measured RN of several hundred Ω is consistent with ballistic or diffusive transport. Ballistic MoRe-graphene junctions are conventionally identified by Fabry-Pérot oscillations (C-007, C-008). [45] reports a 5 µm mean free path in another device, which makes ballistic transport plausible (C-001). *Resolution:* Fabry-Pérot oscillations of RN or Ic in the symmetric phase.

**Significance claims outrun the results (G-01, G-03, G-04).** "Subsumes a variety of phenomena" and "a promising route to ... topological Josephson junctions" go beyond one device in which finite-momentum and edge features are partly established. No spin-orbit coupling or topological signature is measured. The cited proposal [72] (C-005) concerns a different setting: intrinsic superconductivity in BLG/WSe2 with an applied in-plane field.

## 4. Minor and cosmetic points

- **Edge transport and the Dynes-Fulton reconstruction (E-04, E-05, E-06).** Fig. 4c places the two current peaks 1.1 µm apart, about 0.45 µm inside each end of the 2 µm lead, while the text says the reconstruction "suggests that supercurrent is primarily transported along the edges" (E-05, Contradicted). Missing odd lobes can come from edge channels with inter-edge coupling ([64], C-004). In that case the standard h/2e inversion is invalid and would put peaks at about half the edge separation, which is what Fig. 4c shows. Either way the reconstruction is not independent evidence for edges. The flux calibration is not stated.
- **Sharp transitions (E-01, E-02, E-03).** The field-independent steps in Fig. 4d are attributed to intrinsic isospin transitions that "disperse with density and displacement field (see Supplemental Information)". No SI analysis of that dispersion was found, and gate charge switching is not excluded (no sweep reversal).
- **Non-monotonic Q (C-06).** That Q decreases as polarization decreases on the low-density side assumes a less-polarized neighbour. The paper's own Fig. S7 caption calls that side "the IF side", the fully polarized phase. The text needs to identify the phase there.
- **PIP2 "not easily understood" (F-02).** A non-uniform current with a relative π shift, the paper's own explanation elsewhere, is not examined.
- **Fabrication reproducibility (A-02).** "Highly reproducible" fabrication is asserted from one device; yield is not stated.
- **AH fits and temperature (A-06, A-07).** Only four fits are shown, without residuals or uncertainties. The main text gives 20-30 mK, the SI 10-50 mK, which reaches below the 15 mK SET bound that the SI calls an underestimate. The Fig. S7 caption says AH "underestimates Ic by ∼ 1.6" without a reference.
- **Buffer regions (A-03).** Their disorder-buffering role is asserted, not tested.
- **Citations.** D-07: [45] says "one (or possibly more)" minority surfaces, and the paper's Fig. S8 shows six pockets. D-05: [55] finds SP-IVC among BLG HF states but does not assign it to PIP1 in the text read. [36] concerns a Zeeman-split HgTe 2DEG, not "a single-valley ferromagnet" (p.4).
- **SCHF (F-05).** Fig. S8 shows Fermi surfaces for one seeded order without energies of competing orders.
- **Cosmetic.** SI VI and the Fig. S7 caption refer to "Fig. 3c" for J(y) (it is Fig. 4c); SI VII writes "S-IVC" for SP-IVC; SI Ref. 7 is "arXiv:XXX.XXXX"; theory L/W = 2.5 does not match the stated geometry; the lock-in frequency, time constant and amplitude convention of the 400 pA excitation are not stated.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Four references were read in full (Phase 4):

- [45] Zhou et al. 2022 (C-001): supports in part. It gives the phase diagram and PIP2 spin polarization as cited, but "one (or possibly more)" minority Fermi surfaces for PIP1.
- [55] Koh et al. 2024 (C-002): supports in part. It finds SP-IVC among BLG HF ground states with Hund's coupling but does not label it PIP1.
- [36] Hart et al. 2017 (C-003): supports in part. The lobe-merging signature holds for Zeeman-split concentric surfaces with externally set Q; it also shows that nodes recur at every odd multiple of π/2.
- [64] Baxevanis et al. 2015 (C-004): supports in part. An even-odd effect from edge channels requires inter-edge coupling and implies an h/e component outside the standard Dynes-Fulton inversion.

Abstracts were read for [72] (C-005, supports in part), Ryazanov et al. 2001 (C-006), Calado et al. 2015 (C-007) and Borzenets et al. 2016 (C-008), used as benchmarks. Dynes and Fulton 1971 (C-009) and Ambegaokar and Halperin 1969 (C-010) were confirmed only as records; the APS pages could not be opened, so both are unverified. No verdict rests on them. All 24 reference records checked with `verify_citations.py` matched. One background reference ([49]) carries a correction notice; no claim leans on it.

## 7. Methods

- Interferometry (Topic 1): high-quality, dense, systematic maps. As a π-junction probe it is not phase-sensitive, and no temperature dependence or Q estimate is given.
- Device and phases (Topic 2): one device; phases assigned by resemblance to [45].
- AH extraction and thermometry (Topic 3): thermometry and filtering described well; the fits are under-documented and the temperatures are inconsistent between main text and SI.
- Processing (Topic 4): Fig. 4a normalization is described and shown alongside raw data. The S6f mask is undescribed. The Dynes-Fulton flux calibration is unstated and its h/2e kernel is questionable for the pattern it is applied to.
- Theory (Topic 5): the time-reversal argument is correct. The full theory is unpublished, the parameters are not device-matched, and the model's Fermi surfaces differ from the paper's own SCHF.
- Calibration (Topic 6): the n, D scale uncertainty is acknowledged but not quantified; the field-to-flux conversion is not given.
- Replication (Topic 7): many D values give internal replication; there are no sweep reversals and no second device.
- Availability (Topic 8): data on request; no code.

## 8. What would settle the open questions

There are no Critical findings. The most decisive steps, first to last:

1. **A phase-sensitive test of the π state:** an asymmetric SQUID with a conventional reference junction, or a CPR measurement, across n = -3.9 to -3.5 × 10¹¹ cm⁻² at D = -1.2 V/nm, and inside PIP1 (C-03, C-04, D-01).
2. **Ic(T) across the transition**, looking for the temperature-driven cusp of SFS junctions (C-03).
3. **QW estimated from measured Fermi surfaces** across PIP1, compared with the node conditions π/2, 3π/2, ... (C-03, C-04, C-06).
4. **Quantum oscillations in the same device** at the (n, D) used, to fix the phase boundaries and the low-density neighbour of PIP1 (B-01, C-06).
5. **A current-distribution reconstruction or imaging across PIP1 and PIP2**, with stated flux calibration and an h/e term allowed (B-04, E-04, E-05, F-02).
6. **Fabry-Pérot oscillations or a mean free path** in this device (G-02).
7. **Sweep-reversal maps of the sharp transitions** versus n and D (E-01).
8. **Release of SI Ref. 7**, recomputation of Fig. 2b with device geometry and the Fig. S8 Fermi surfaces, and a second device (C-01, A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: induced superconductivity coexists with isospin order in PIP1 and PIP2 | established in part |
| C-03: an interaction-driven π-junction phase identified by interferometry | established in part |
| D-01: 0-π oscillations imply PIP1 breaks time-reversal symmetry | established in part |
| D-02: PIP1 has occupied states in both valleys | established in part |
| D-03: compatible orders are SP-IVC or SVP | established in part |
| G-01: versatile platform for unconventional pairing in a ballistic, tunable setting | established in part |
| G-03: platform subsumes SC-semiconductor and SC-ferromagnet phenomena | established in part |
| G-04: promising route to topological JJs via intrinsic TRSB | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device architecture, MoRe leads 700 nm apart | 1 | Supported | none | High |
| A-02 | Fabrication highly reproducible | 2 | Unsupported | Minor | High |
| A-03 | Single-gated regions buffer disorder | 2 | Partially Supported | Minor | Medium |
| A-04 | Quadrant choice minimizes pn junctions | 1 | Supported | none | Medium |
| A-05 | Capacitance-scale uncertainty does not affect assignment | 1 | Supported | none | High |
| A-06 | AH theory captures data; median Teff 25 mK | 1 | Partially Supported | Minor | Medium |
| A-07 | Electron temperature 20-30 mK | 1 | Partially Supported | Minor | High |
| B-01 | RN map reproduces BLG phase diagram | 2 | Partially Supported | Major | Medium |
| B-02 | Ic finite over almost the whole phase diagram | 1 | Supported | none | Medium |
| B-03 | IF resistive, no supercurrent | 1 | Supported | none | Medium |
| B-04 | Superconductivity coexists with isospin order (PIP1, PIP2) | 2 | Partially Supported | Major | Medium |
| B-05 | Injected pairs become inter-valley pairs | 1 | Supported | none | Medium |
| C-01 | Model: lobe merging at QW ≈ π/2 | 2 | Partially Supported | Major | Medium |
| C-02 | Lobe merging observed at PIP1 high-density edge | 1 | Supported | none | High |
| C-03 | π-junction phase identified | 2 | Partially Supported | Major | Medium |
| C-04 | Interior of PIP1 is π with conventional pattern | 2 | Unsupported | Major | Medium |
| C-05 | Lobe splitting on low-density side | 1 | Supported | none | Medium |
| C-06 | Q non-monotonic, decreasing on exit | 2 | Unsupported | Minor | Medium |
| C-07 | 0-π on both sides; π interior | 2 | Partially Supported | Minor | Medium |
| D-01 | 0-π implies TRSB | 2 | Partially Supported | Major | Medium |
| D-02 | PIP1 occupies both valleys; FVP excluded | 2 | Partially Supported | Major | Medium |
| D-03 | Compatible orders SP-IVC or SVP | 2 | Partially Supported | Major | Medium |
| D-04 | Spin-singlet SP-IVC or SVP more likely | 2 | Partially Supported | Minor | Medium |
| D-05 | SP-IVC predicted for PIP1 [55] | 1 | Partially Supported | Minor | Medium |
| D-06 | PIP2 believed spin-polarized [45] | 1 | Supported | none | Medium |
| D-07 | [45] established one majority and one minority FS | 1 | Partially Supported | Minor | High |
| E-01 | Sharp features are intrinsic isospin transitions | 2 | Unsupported | Minor | Medium |
| E-02 | Interference reveals sub-dominant orders | 2 | Unsupported | Minor | Medium |
| E-03 | Transition winds Q into 0 or π state | 2 | Unsupported | Minor | Medium |
| E-04 | Missing odd lobes indicate edge transport | 2 | Partially Supported | Minor | Medium |
| E-05 | DF reconstruction shows edge transport | 2 | Contradicted | Minor | Medium |
| E-06 | Two in-phase regions 1.1 µm apart | 1 | Partially Supported | Minor | Medium |
| F-01 | Anomalous pattern throughout PIP2 | 1 | Supported | none | Medium |
| F-02 | PIP2 behaviour not conventionally understood | 2 | Unsupported | Minor | Medium |
| F-03 | Singlet supercurrent needs two flavors | 1 | Supported | none | Medium |
| F-04 | TR-invariant order invisible to Josephson current | 2 | Supported | none | Medium |
| F-05 | SCHF reproduces Sym → IF → PIP1 | 1 | Partially Supported | Minor | Medium |
| G-01 | Versatile ballistic, tunable platform | 2 | Partially Supported | Major | Medium |
| G-02 | Ballistic metallic ferromagnet | 2 | Unsupported | Major | Medium |
| G-03 | Subsumes SC-semiconductor and SFS phenomena | 2 | Partially Supported | Major | Medium |
| G-04 | Route to topological JJs | 2 | Partially Supported | Major | Medium |

Counts: 12 Supported, 20 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate (41 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., Science 375, 774 (2022) [45] | full_text | confirmed |
| C-002 | Koh et al., PRB 110, 245118 (2024) [55] | full_text | confirmed |
| C-003 | Hart et al., Nat. Phys. 13, 87 (2017) [36] | full_text | confirmed |
| C-004 | Baxevanis et al., PRB 91, 041409(R) (2015) [64] | full_text | confirmed |
| C-005 | Xie et al., PRL 131, 146601 (2023) [72] | abstract | confirmed |
| C-006 | Ryazanov et al., PRL 86, 2427 (2001) [31] | abstract | confirmed |
| C-007 | Calado et al., Nat. Nanotechnol. 10, 761 (2015) (SI [2]) | abstract | confirmed |
| C-008 | Borzenets et al., PRL 117, 237002 (2016) (SI [1]) | abstract | confirmed |
| C-009 | Dynes and Fulton, PRB 3, 3015 (1971) [65] | metadata | unverified |
| C-010 | Ambegaokar and Halperin, PRL 22, 1364 (1969) [56] | metadata | unverified |

## Appendix C: Limits of this review

- SI Ref. 7 (the full theory) is unpublished with a placeholder identifier; the calculation of Fig. 2b could not be checked beyond the steps in SI VII.
- The "forthcoming study" of PIP2 is not available.
- The SI material on dispersion of the sharp transitions, cited on p.6, was not found in the SI.
- Raw data and code are not available ("upon request"); values were read from figures.
- C-009 and C-010 could not be opened (publisher pages blocked); they remain unverified, and no verdict rests on them.
- [45] and [55] were read in their arXiv versions, not the published versions.
- The QW and Sharvin-resistance estimates are the reviewer's order-of-magnitude calculations under stated assumptions (circular single-flavor Fermi surfaces), not results of the paper; they inform confidence, not verdicts by themselves.
- No sub-agents were used; the whole review ran in one agent (see 07_verification.md).
