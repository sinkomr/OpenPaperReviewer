# Review of "Magnetic structure and switching in amorphous Sm0.17Co0.83/TbxCo1−x bilayer films"

| | |
|---|---|
| Paper | arXiv:2612.36932, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary material referred to in the paper was not available. Several outside sources were read only as abstracts.

## 1. Summary

The paper reports that a 20 nm amorphous SmCo underlayer changes the anisotropy and switching of amorphous TbCo films, and uses element-specific XMCD and micromagnetics to describe the coupling. The qualitative results hold: the underlayer raises the TbCo thickness needed for perpendicular remanence, lowers the coercivity of Co-dominated TbCo, and couples the net moments parallel below and antiparallel above compensation. The numbers and several extensions are weaker. The critical thicknesses come from linear extrapolations in 1/D whose cited basis has the opposite trend, three of eight tabulated values do not match the plotted fits, the uniaxial in-plane state of thin bilayers is not measured, the proposed compensation shift rests on extrapolated crossovers, and the simulations disagree clearly with experiment at intermediate thickness above compensation.

**In plain language.** Stacking one magnetic film on another changes how the top film's magnetization points and how hard it is to flip, and the data show this. The exact thickness at which the change happens is less certain than the table suggests. The computer model matches the general picture but not all the measured curves.

## 2. What the paper establishes

- Single TbCo films of 4.5–5 nm are perpendicular with µ0Hc of 0.44–1.14 T (x = 0.18, 0.19), while bilayers of 7.0–7.3 nm have almost none (at most 0.06 T): the underlayer raises the onset thickness (part of A-03; A-10).
- Perpendicular loops appear above that thickness (A-02).
- Bilayer coercivity is several times lower than in single films at comparable thickness for x = 0.18 and 0.19 (A-06), giving new combinations (D-01).
- The Sm-edge switching step changes sense relative to the dominant sublattice across compensation, which is direct evidence for parallel and antiparallel net moments as expected from Co-Co exchange (C-01, C-02). Using the element present in only one layer is a well-chosen test.
- Compositions are reported with RBS uncertainties, and the paper states limits on its large-thickness extrapolation and on the simulations' saturation field and loop tilt.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Critical thickness values rest on an unsupported extrapolation (A-03, A-04)

The fits assume Hc "proportional to D−1" and cite refs. 39–41. Refs. 40 and 41 concern exchange-biased bilayers where coercivity rises as the layer thins [C-001] [C-002], and ref. 39 a limiting exchange field [C-003] (abstracts). The paper's lines fall with 1/D and have large intercepts, so Hc is not proportional to 1/D. Each intercept uses 2–4 points without uncertainty; the x = 0.19 film line uses the 2 nm film that the text calls definitely in-plane; the x = 0.19 film line gives 1384 mT at 7 nm, below the more than 1425 mT the text reports for thick films. Table I also disagrees with the plotted lines (A-05, listed in section 4): 6.6 not 6.2, 7.7 not 7.2, and 2.7 not 2.4 nm. With Table I values the x = 0.18 ratio is 1.94, not "more than double"; with the plotted lines it is 2.03. "2–3 nm" excludes the tabulated 3.2 nm. The increase itself is clear; its size is not established to the quoted precision. **Would resolve it:** loops at 1 nm steps through the transition and Dc with uncertainty from a justified criterion.

#### I-2: Uniaxial in-plane anisotropy of thin bilayers is inferred, not measured (A-01)

Below Dc the evidence is the absence of perpendicular remanence. The body says this anisotropy is expected by analogy with bare SmCo; the abstract says the measurements show it. A multidomain or spiral state, or in-plane order without a uniaxial axis, would look the same in PMOKE. **Would resolve it:** in-plane loops against azimuth on bilayers below Dc.

#### I-3: Separate tuning is not shown (A-09)

One underlayer is compared with none. That changes coercivity at fixed TbCo composition and thickness, so it is a further handle, but no underlayer variable moves one quantity while holding another. The paper's "these parameters" follows a sentence naming coercivity and a possible shift of xcomp, and that shift is not shown (A-08, section 4). **Would resolve it:** a SmCo thickness or composition series showing coercivity, xcomp and Dc moving independently.

#### I-4: The simulations match polarities and trends but not the switching at 8–10 nm above compensation (C-04)

For x = 0.25 the simulated Tb coercivity is about 0.49, 0.57 and 0.63 T at 8, 9 and 10 nm; measured values are about 0.2 T or less, 0.13 and 0.22 T (read from Fig. 6, ±0.05 T). The measured Co loops at 9 and 10 nm are butterfly-shaped and the simulation has no such shape. The paper reports differences in saturation field, coercivity and tilt, and attributes tilt to domains, but keeps the conclusion that the model describes switching. Parameters differ between compositions and were adjusted to the data, and the XMCD coercivities on MgO differ from PMOKE on Si. The depth profile for 20 nm bilayers remains a plausible picture. **Would resolve it:** domain-capable simulations with a parameter sensitivity study, or depth-resolved measurements.

![Tb loops, experiment and simulation, x = 0.25](figures/fig6_tb.png)

*Compare the 8–10 nm loops: narrow in experiment (left), wide in simulation (right). From Fig. 6 of George et al., arXiv:2612.36932v1; cropped to the Tb row, with the field axis of the same figure placed below it.*

## 4. Minor and cosmetic points

- A-05: three Table I entries differ from the fit lines of Fig. 4.
- A-07: the Tb-dominated reversal rests on extrapolated lines. For x = 0.24 the bilayers exceed only the extrapolated film line (no single film above 9.5 nm); for x = 0.26 the direct comparison at 20 nm has the film higher (508 against 483 mT). The paper's caveats on pp. 8–9 cover much of this.
- A-08: the upward shift of xcomp, worded as a possibility, rests on those crossovers. A shift is plausible from work on Co underlayers [C-004] (abstract); net moment against x around 0.22 would test it.
- B-01: "definitely in-plane" for the 2 nm film rests on amplitudes not shown, and the same loop enters the perpendicular fit.
- B-03, B-04, B-05: bare SmCo azimuthal data, domain images and GIXRD are not shown or not supplied.
- C-03: the negative interlayer coupling was set by hand, so it is not something the simulations reveal; Co-Co exchange dominates on both sides of compensation.
- C-05: the simulated rotation depth is not independent of the fit, and compares x = 0.25 with x = 0.24.
- C-06: uniform extended layers have no interlayer dipolar coupling.
- C-08: ref. 13 gives a second Ku value (x = 0.23) and anisotropy fields against composition [C-005].
- C-10: KuSmCo contributes only 0.02–0.04 T to the simulated saturation field, against 0.65 T from µ0Ms (interlayer coupling also acts); an isolated SmCo layer would need Ku of at least 3×10^5 J/m^3 to reach 1.9 T.
- C-11: domain explanation of loop tilt cannot be checked.
- The abstract gives TbCo thickness 5–20 nm; the methods give 2–20 nm.
- "Paramagnetic" (Fig. 3 caption) is used for a hard-axis linear response; "TbCO" in the Fig. 1 caption.

## 6. References

Refs. 13 and 47 were read in full and support their uses. Ref. 13 also supplies anisotropy values the paper says it could not find. Refs. 39–41 (abstracts) do not provide the fitted law. Ref. 20 (abstract) supports that a Co underlayer moves the compensation point. Refs. 4 and 5 support the general statements in their abstracts; numbers attributed to refs. 5, 12 and 42 could not be checked. Ref. 37 shows MgO luminescence but is not a description of the detection method. The thesis noted on Fig. 7 (ref. 43) could not be reached [C-013].

## 7. Methods

Element-specific XMCD with substrate luminescence reaches the buried layer and gives the key evidence. Weak points: extrapolated Dc (Topic 1), no in-plane loops of bilayers (Topic 2), unsaturated and end-point-normalised XMCD traces with no background description and an unexplained difference from PMOKE coercivities (Topic 3), a hand-tuned one-sublattice model (Topic 4), and no data statement (Topic 5).

## 8. What would settle the open questions

1. A finer thickness series with Dc uncertainties and the fit inputs (I-1).
2. Azimuthal in-plane loops on 5 and 7 nm bilayers (I-2).
3. PMOKE on the MgO XMCD samples, and a bare SmCo/MgO XMCD loop.
4. A SmCo thickness series (I-3), and films and bilayers of x = 0.24, 0.26 at 15–25 nm (A-07, A-08).
5. Simulation sensitivity study with domains, or depth-resolved reflectometry (I-4).

There are no Critical findings; items 1, 2, 4 and 5 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: in-plane uniaxial below Dc ≈ 6–8 nm | established in part |
| A-02: perpendicular above Dc | established |
| A-03: more than double single films (2–3 nm) | established in part |
| A-06: lower coercivity in Co-dominated bilayers | established |
| A-09: separate tuning | established in part |
| C-01: parallel below compensation | established |
| C-02: antiparallel above compensation | established |
| C-04: simulations give a credible model | established in part |
| D-01: new coercivity and moment combinations | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In-plane uniaxial below Dc | 2 | Partially Supported | Major | Medium |
| A-02 | Perpendicular above Dc | 1 | Supported |  | High |
| A-03 | Dc more than double | 2 | Partially Supported | Major | High |
| A-04 | Hc ∝ 1/D basis | 2 | Contradicted | Major | High |
| A-05 | Table I from Fig. 4 | 1 | Contradicted | Minor | High |
| A-06 | Lower coercivity, Co-dominated | 2 | Supported |  | High |
| A-07 | Higher coercivity, thick Tb-dominated | 2 | Unsupported | Minor | High |
| A-08 | xcomp shift | 2 | Unsupported | Minor | High |
| A-09 | Separate tuning | 2 | Partially Supported | Major | Medium |
| A-10 | Factor two to four | 2 | Supported |  | Medium |
| B-01 | 2 nm film in-plane | 1 | Unsupported | Minor | Medium |
| B-02 | No preferred in-plane direction | 1 | Supported |  | Medium |
| B-03 | SmCo uniaxial | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | µm domains | 1 | Cannot Evaluate | Minor | High |
| B-05 | Amorphous | 1 | Cannot Evaluate | Minor | High |
| C-01 | Parallel below xcomp | 2 | Supported |  | Medium |
| C-02 | Antiparallel above xcomp | 2 | Supported |  | High |
| C-03 | Simulations reveal coupling | 2 | Partially Supported | Minor | High |
| C-04 | Credible switching model | 2 | Partially Supported | Major | Medium |
| C-05 | Rotation depth matches Dc | 2 | Partially Supported | Minor | Medium |
| C-06 | Dipolar favours parallel | 1 | Unsupported | Minor | Medium |
| C-07 | Ku near literature | 1 | Supported |  | Medium |
| C-08 | One literature Ku | 1 | Contradicted | Minor | High |
| C-09 | Ferromagnet approximation | 1 | Supported |  | Medium |
| C-10 | Hs set by Ku | 1 | Contradicted | Minor | High |
| C-11 | Tilt from domains | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | New combinations | 1 | Supported |  | Medium |
| D-02 | No prior study | 1 | Supported |  | Low |
| D-03 | TM-TM exchange dominates | 1 | Supported |  | Medium |
| D-04 | xcomp ≈ 0.22 | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Leighton et al. (2002) | abstract | confirmed |
| C-002 | Tang et al. (1999) | abstract | confirmed |
| C-003 | Mauri et al. (1987) | abstract | corrected |
| C-004 | Kiphart et al. (2025) | abstract | confirmed |
| C-005 | Alebrand et al. (2012) | full_text | corrected |
| C-006 | Frisk et al. (2016) | abstract | confirmed |
| C-007 | Cain and Kryder (1990) | abstract | confirmed |
| C-008 | Procter et al. (2015) | full_text | confirmed |
| C-009 | Magnus et al. (2013) | abstract | confirmed |
| C-010 | Magnus et al. (2014) | abstract | confirmed |
| C-011 | Sibley et al. (1968) | abstract | confirmed |
| C-012 | Vansteenkiste et al. (2014) | full_text | confirmed |
| C-013 | S. George (2020) | none | unverified |

## Appendix C: Limits of this review

- Supplementary material (XRR/GIXRD, Kerr images, grazing and oblique XMCD and simulations) not supplied and not found on arXiv.
- Refs. 4, 5, 12, 20, 37, 39–42 read as abstracts only; publisher and repository hosts refused or were unreachable. Ref. 13 read as arXiv v1. Ref. 43 not reached. Refs. 45, 46 not opened and not relied on.
- Values read from figures carry the stated reading uncertainties; no raw data are available.
- Checklist benchmarks for MOKE, luminescence background and parameter checks are unverified judgement, as is the magnetostatic argument in C-06.
