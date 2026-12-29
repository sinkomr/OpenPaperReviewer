# Review of "Transforming Native Oxide into a Metallic Platinum–Niobium Alloy for Passivation of Superconducting Niobium Films"

| | |
|---|---|
| Paper | arXiv:2607.00429, v2 (8 Oct 2026) |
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

The paper deposits about 10 nm of Pt on air-oxidized Nb films, anneals at 750 °C for 2 h, and reports that the native oxide is turned into a metallic Pt–Nb alloy that suppresses further oxidation, with Tc and RRR unchanged. Formation of a Pt-containing Nb alloy and preserved DC transport are well shown. Passivation and chemical stability are not: nothing is measured over time or after re-exposure, and the paper's own XPS table still has Nb2O5 in the treated film at about the same fraction of the Nb signal as in the untreated one. There is also no Pt-free annealed control, so what Pt does cannot be separated from what heating does.

**In plain language.** The authors coated oxidized niobium with platinum and heated it. The two metals did mix, and the film still superconducts as before. The experiments do not show that the coating stops the niobium from oxidizing again, and they still detect niobium oxide after the treatment.

## 2. What the paper establishes

- Epitaxial (111) bcc Nb films with Tc of 9.3 K and a room-temperature oxide of 2.6 ± 0.2 nm (A-01, A-03, A-05).
- A continuous cap; the oxygen-rich layer seen by EDX is gone after treatment (B-01, B-03).
- Bulk Nb structure, Tc and resistance ratio survive the treatment (B-04, B-05, E-01).
- Nb–Pt alloying, from new Nb 3d components and a Pt environment that fcc Pt cannot describe (C-05, C-08, E-04).
- A careful data set for the bare film: 11 photon energies fitted together, all spectra and parameters tabulated (C-02, C-07).
- DFT energy trends: Pt binds strongly, takes charge at the interface, and lowers the cost of moving oxygen inward (D-02, D-03, and in part D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Passivation and chemical stability are not demonstrated (F-02, F-03, B-02)

The abstract says the treatment stabilizes Nb against further oxidation and gives a chemically stable layer that suppresses oxide growth. No measurement follows the surface in time, repeats an air exposure, or compares oxide growth with a control. The one stability test mentioned, aqua regia, has no data or method (p. 5). Table S4 gives an Nb5+ fraction of 0.253 at 2000 eV for the treated film, against 0.260 for the untreated one (Table S2), and Nb5+ is the most surface-weighted Nb species in the treated film. These relative fractions do not give absolute oxide amounts, and on their own show no suppression. The strongest evidence the other way is that the O-rich EDX peak of the bare film is gone (Fig. 2b,d), which suggests less oxide when the lamella was examined. It is one time point, with no matched control and a 15–20 at.% O background, and cannot show that growth has stopped. A survey of thin metal caps deposited in situ on Nb found Pt a poor oxygen barrier as deposited, with more oxidation after a 200 °C anneal in air [C-007]; that concerns a different layer and is a reason to test, not a verdict on this one.

*Would resolve it:* oxide areal density against days in air, and before and after a stated chemical treatment, for the treated film and a control.

### 3.2 Major

#### I-2: Oxidized Nb remains in the treated film (F-01, F-08)

At 2000 eV the treated film's Nb2+, Nb4+ and Nb5+ components sum to 0.501 of the Nb 3d signal and the two alloy components to 0.481; the bare film's oxides sum to 0.398. At 5500 eV the oxide sum is 0.246, against 0.123. An alloy is formed, but "conversion of the native oxide" holds only in part. The Fig. 6 caption's statement that oxygen stays dissolved "rather than forming a separate oxide phase" is contrary to these fits. Because Pt attenuates the Nb below it, the absolute amount of oxide may still have fallen; the paper does not quantify it.

![Treated-film Nb 3d spectra and species fractions](figures/fig3def.png)

*What to look at: the red, orange and light-green curves in (d) and (f) are the oxide components left in the treated film. From Fig. 3(d–f) of Chattaraj et al., arXiv:2607.00429v2, CC BY 4.0; cropped and rescaled.*

#### I-3: No Pt-free annealed control (F-09)

The comparison is an unannealed, uncoated film against a coated film annealed at 750 °C. Vacuum heating alone fully reduces Nb2O5 at 400 °C [C-001], and annealing at 650 °C under an Al2O3 cap removes Nb2O5, leaving 1.5–2 nm of suboxide [C-002]. The paper's DFT finds oxygen dispersion unfavourable without Pt (Fig. 4d), but static models do not replace a measured control. Pt may well add alloying and change what happens after air exposure, but the paper cannot show which changes are due to it.

*Would resolve it:* the same anneal on an oxidized film without Pt, then the same air exposure and analysis.

#### I-4: The oxygen has nowhere shown to go (F-07, F-12)

Estimate: 2.6 nm of Nb2O5 holds 2.25×10⁻⁸ mol O/cm², which is 2.3 at.% of 108 nm of Nb. Diffusion at 750 °C (D ≈ 6×10⁻⁸ cm²/s [C-004], extrapolated) would spread it through the film in well under a second. Tc falls about 0.9 K per at.% [C-003], so about 2 K is expected if all of it dissolved, while the measured change is below 0.1 K. At most about 5 % of the oxide's oxygen can be dissolved in the film. The rest remains as oxide, left the film, or went into the substrate; no measurement says which. Oxide held inside the film would fit the paper's wording "into the Nb film", but none is located. The DFT results show that inward motion can cost little in small static models, not that it happened.

*Would resolve it:* an oxygen areal-density budget by NRA or SIMS.

#### I-5: NbPt3 is not "conclusively" the dominant phase (E-05)

NbPt3 fits best of three ordered models, but the NbPt R-factor is also small (0.0082 against 0.0056). The stated windows allow about 18 independent points (20 with the usual +2), while Table S6 reports 29.52 with 14–17 free parameters [C-011]. No mixture or disordered alloy is fitted, although the paper's own GIXRD and DFT point to a disordered layer. An R window about 4 Å wide would give the tabulated 29.5, so the window or the count may be misstated. Pt-rich Nb–Pt coordination stands.

*Would resolve it:* stated windows and constraints, and mixture and disordered-alloy fits.

## 4. Minor and cosmetic points

- Epitaxy is shown; absence of twins and boundaries is not (A-02). RRR of about 64 is good for a film but is not bulk-grade (A-04).
- Intrinsic XPS parameters differ between the two global fits, and two shifts appear carried over without saying so (C-01). A rigid shift of both oxide peaks is not itself reduction (C-06). The fall of Nb2+ above 4000 eV is within scatter (C-09).
- Text shifts +4.17, +2.32, +0.52 eV disagree with Table S1 (C-03, cosmetic).
- The "Nb (mp-75)" GIXRD reference is an fcc pattern, not bcc Nb (E-02). The angle is 0.5° in Methods and 1° in the Fig. S1 caption.
- At 3° incidence EXAFS is not surface-sensitive (E-03); bond-length errors are fit statistics only (E-06); the Nb K edge cannot show that alloying is confined (E-07).
- DFT: long-range charge effect (D-01), electric-field attribution (D-04), the half-and-half energy split (D-05) and NbPt2 blocking Nb transport (D-06) are not isolated by a calculation.
- Sidewall protection is untested; the paper hedges (F-04). Ref. [22] shows the problem for subtractive etching and suggests additive fabrication (F-05). Post-oxidation capping plus annealing has precedent with Al2O3; I found none with Pt (F-06).
- Coherence benefit is a prospect only (F-10). No data for the annealing-time series (F-11).
- Ref. [4] is in Supercond. Sci. Technol. 29, 044001 [C-012], and ref. [5] in Nature Communications 12, 1779 [C-013]. Refs. [27] and [35] are duplicates. The Fig. 2 caption calls the Pt-coated film "bare"; the Fig. 1 caption cites (c) for the region marked in (b).

## 6. References

[12] (C-009), [13] (C-008, preprint) and [28] (C-010) support their use. [22] (C-006) supports in part: it concerns Ta and subtractive etching. [23] (C-014) and [27] (C-015) could not be read, and statements resting on them are unverified. The Introduction notes that vacuum annealing removes or transforms the oxide, and ref. [24] is an earlier study by the group behind [C-001]; the in-situ reduction study [C-001] and the capped-anneal study [C-002] are relevant and not cited.

## 7. Methods

Sound: epitaxial film growth and structural checks; transport on three samples per condition as stated; a global multi-energy XPS fit with full tables; exclusion of fcc Pt by EXAFS. Gaps: no single-variable control; no time or exposure axis; relative XPS fractions only; EXAFS constraints and windows unclear; no oxygen mass balance; a wrong reference pattern; static DFT used for statements about evolution; data only on request.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Treated film and a Pt-free film given the same anneal, measured by XPS (quantified oxide thickness) after set times in air.
2. Before-and-after XPS and EDX for a stated aqua regia or other chemical treatment.
3. Oxygen budget by NRA or SIMS, and O K EELS across the interface.
4. EXAFS refits with stated windows, mixtures and disorder.
5. Microwave loss on resonators; treated etched sidewalls in cross-section.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: native oxide transformed into a metallic Pt–Nb surface alloy | established in part |
| F-02: stabilizes Nb against further oxidation | not established |
| F-03: chemically stable layer | not established |
| A-03: bulk-like Tc of 9.30 ± 0.10 K | established |
| B-05: Tc and RRR preserved | established |
| F-07: oxygen driven into the Nb | established in part |
| F-09: a strategy for a chemically robust alloyed surface | established in part |
| F-12: DFT and experiment establish evolution and driving force | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial (111) Nb | 1 | Supported |  | High |
| A-02 | Single crystal, no defects | 2 | Partially Supported | Minor | Medium |
| A-03 | Bulk-like Tc | 1 | Supported |  | High |
| A-04 | RRR above 63 | 1 | Partially Supported | Minor | Medium |
| A-05 | Native oxide 2.6 nm | 1 | Supported |  | High |
| B-01 | Continuous cap | 1 | Supported |  | Medium |
| B-02 | Aqua regia resistance | 2 | Unsupported | Major | High |
| B-03 | Oxide gone in EDX | 2 | Supported |  | Medium |
| B-04 | Bulk Nb unaffected | 1 | Supported |  | High |
| B-05 | Tc and RRR unchanged | 1 | Supported |  | High |
| C-01 | Single-spectrum fits unreliable; global fit better | 2 | Partially Supported | Minor | Medium |
| C-02 | Bare film: Nb, Nb2O5 and three more species | 1 | Supported |  | High |
| C-03 | Quoted shifts | 1 | Contradicted | Cosmetic | High |
| C-04 | δ+ is dissolved oxygen | 2 | Supported |  | Medium |
| C-05 | Two alloy components | 2 | Supported |  | Medium |
| C-06 | Shift of oxide peaks = partial reduction | 2 | Partially Supported | Minor | Medium |
| C-07 | Bare-film depth profile | 1 | Supported |  | High |
| C-08 | Treated-film depth profile | 2 | Supported |  | High |
| C-09 | Nb2+ at intermediate depth | 2 | Partially Supported | Minor | Medium |
| D-01 | Charges of the oxidized slab | 2 | Partially Supported | Minor | Medium |
| D-02 | Pt binds strongly | 2 | Supported |  | Medium |
| D-03 | Pt takes electrons at the interface only | 2 | Supported |  | Medium |
| D-04 | Oxygen dispersion becomes cost-neutral with Pt | 2 | Partially Supported | Minor | Medium |
| D-05 | Half of alloying energy from charge | 2 | Unsupported | Minor | High |
| D-06 | NbPt2 most stable | 2 | Unsupported | Minor | Medium |
| E-01 | θ–2θ XRD unchanged | 1 | Supported |  | High |
| E-02 | GIXRD shows Nb–Pt alloy | 2 | Partially Supported | Minor | High |
| E-03 | Grazing incidence for surface sensitivity | 1 | Partially Supported | Minor | Medium |
| E-04 | Pt is not fcc Pt | 2 | Supported |  | High |
| E-05 | NbPt3 dominates, conclusively | 2 | Partially Supported | Major | Medium |
| E-06 | Bond lengths | 2 | Partially Supported | Minor | Medium |
| E-07 | Nb bulk intact and alloying confined | 1 | Partially Supported | Minor | Medium |
| F-01 | Oxide transformed into metallic alloy | 3 | Partially Supported | Major | High |
| F-02 | Passivates against further oxidation | 3 | Unsupported | Critical | High |
| F-03 | Chemically stable | 3 | Unsupported | Critical | High |
| F-04 | Sidewalls | 2 | Unsupported | Minor | High |
| F-05 | In situ caps leave sidewalls | 2 | Partially Supported | Minor | High |
| F-06 | Post-oxidation encapsulation is new | 2 | Partially Supported | Minor | Medium |
| F-07 | Oxygen driven into the Nb film | 2 | Partially Supported | Major | Medium |
| F-08 | O dissolved, no separate oxide | 2 | Contradicted | Major | High |
| F-09 | Pt treatment causes the oxide removal | 3 | Partially Supported | Major | High |
| F-10 | Coherence | 2 | Partially Supported | Minor | Medium |
| F-11 | Thermal time evolution | 1 | Unsupported | Minor | High |
| F-12 | DFT gives mechanism and driving force | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Prudnikava et al., In-situ synchrotron x-ray photoelectron spectroscopy study of medium-temperature baking of niobium for SRF application, Supercond. Sci. Technol. 37, 075007 (2024) | full_text | confirmed |
| C-002 | Y. Kalboussi et al., Reducing two-level systems dissipations in 3D superconducting niobium resonators by atomic layer deposition and high temperature heat treatment, Appl. Phys. Lett. 124, 134001 (2024) | full_text | corrected |
| C-003 | H. Hu, Y.-K. Kim, D. Bafia, Impact of nitrogen and oxygen interstitials on niobium SRF cavity performance, arXiv:2509.18564 (2025) | full_text | confirmed |
| C-004 | E. M. Lechner et al., RF surface resistance tuning of superconducting niobium via thermal diffusion of native oxide, Appl. Phys. Lett. 119, 082601 (2021) | full_text | confirmed |
| C-005 | J. Lee et al., Oxygen distribution and segregation at grain boundaries in Nb and Ta-encapsulated Nb thin films for superconducting qubits, arXiv:2601.05326 (2026) | full_text | confirmed |
| C-006 | R. D. Chang et al., Eliminating surface oxides of superconducting circuits with noble metal encapsulation, Phys. Rev. Lett. 134, 097001 (2025) | full_text | confirmed |
| C-007 | T. Banerjee, M. W. Olszewski, V. Fatemi, Fabrication effects on niobium oxidation and surface contamination in niobium-metal bilayers using X-ray photoelectron spectroscopy, arXiv:2601.21953 (2026) | full_text | confirmed |
| C-008 | M. V. P. Altoé et al., Localization and mitigation of loss in niobium superconducting circuits, PRX Quantum 3, 020312 (2022) | full_text | confirmed |
| C-009 | A. Premkumar et al., Microscopic relaxation channels in materials for superconducting qubits, Commun. Mater. 2, 72 (2021) | full_text | confirmed |
| C-010 | S. L. Hemmingson and C. T. Campbell, Trends in adhesion energies of metal nanoparticles on oxide surfaces, ACS Nano 11, 1196 (2017) | full_text | confirmed |
| C-011 | H. Joress et al., Why is EXAFS analysis for multicomponent metals so hard?, arXiv:2303.09539 (2023) | full_text | confirmed |
| C-012 | O. Dial et al., Bulk and surface loss in superconducting transmon qubits, Supercond. Sci. Technol. 29, 044001 (2016) | abstract | confirmed |
| C-013 | A. P. M. Place et al., New material platform for superconducting transmon qubits with coherence times exceeding 0.3 milliseconds, Nature Communications 12, 1779 (2021) | abstract | confirmed |
| C-014 | A. Chattaraj et al., Preventing native oxide formation in niobium thin films through platinum encapsulation, Vacuum, 114850 | metadata | unverified |
| C-015 | K. Naito and T. Matsui, Review on phase equilibria and defect structures in the niobium-oxygen system, Solid State Ionics 12, 125 (1984) | metadata | unverified |

## Appendix C: Limits of this review

- No raw spectra, fit project files or structures were available; no fit was rerun.
- Ref. [23] (prior Pt-encapsulation work, C-014) and ref. [27] (C-015) could not be read; the novelty judgement F-06 is from a limited search.
- Published versions of most sources were not opened; preprints or accepted manuscripts were read (see citations.json).
- The 0.9 K per at.% coefficient is quoted by C-003 from an earlier measurement not opened here; the diffusivity (C-004) is extrapolated above its measured temperature range.
- Values from plots carry the reading uncertainties given in 00_extraction.md.
