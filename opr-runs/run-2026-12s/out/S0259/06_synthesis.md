# Review of "Graphene double quantum dot as a solid-state two-level system in the THz range"

| | |
|---|---|
| Paper | arXiv:2610.13196v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports DC transport through an etched, hBN-encapsulated graphene double quantum dot and argues that it forms a two-level system whose splitting, 2t = 0.6 meV (0.145 THz), is a record. The data show a double dot with tunnel hybridization. The value of t is much less secure than quoted: it depends on where the bias window sits in the fit. The paper's curve implies a window centred on the cut, which is not stated or argued, and nearby placements fit the data as well or better with t from about 0.09 to 0.31 meV. The record claim is contradicted by earlier double-dot work, including a reference the paper itself cites.

**In plain language.** The authors built two tiny graphene islands through which electrons hop, and showed that the two islands share electrons. They estimate the energy of that sharing by fitting a model to one current curve. Several different answers fit that curve about equally well. Larger values than theirs had already been published.

## 2. What the paper establishes

The device behaves as a double quantum dot (A-02, A-03) with curved, avoided current ridges and a secondary Coulomb diamond showing tunnel coupling (B-01, B-02, B-06). Model lines follow the ridges (B-03). The detuning resonance is clearly not the simple Lorentzian (C-01), and a finite-bias Landauer model describes it well (C-05); an independent implementation reproduces the authors' fit, and their plotted curve, with a centred 0.66 mV window.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The tunnel coupling and lead couplings are not determined as quoted (C-06, C-07, C-08, D-01, D-04)

The fit uses one line cut. The text does not state the lead potentials relative to the dots' mean energy; the plotted curve shows a window centred on the cut, and with it my fit returns t = 0.29 meV. Shifting that centre by 0.05-0.1 meV gives equal or better fits with t = 0.086, 0.18-0.20 or 0.31 meV (methods Topic 3). The centred choice is not forced: the cut lies midway between the two current maxima of Fig. 3C (±0.3 meV), where a single-level model has no natural window. Γ_L and Γ_R can be exchanged without changing the curve. The model omits the interdot charging energy, which equals 2t here. The sharp tails that favour this model over Eq. 1 come mainly from the finite bias window. So ± 0.025 meV does not describe the uncertainty, the 0.145 THz figure and the lead rates are one solution among several, and the method is not yet validated as a way to read off rates. The paper's other estimate, 0.15 ± 0.05 meV in another gate region, does not settle it. Resolve with a global fit over several V_DS with stated potentials, or photon-assisted tunneling.

#### I-2: The record claim is contradicted (D-02)

A carbon nanotube double dot with t = 310-360 µeV (150-174 GHz) was reported in 2006 (C-002), and the paper's ref 37 reports t ≈ 727 µeV (about 0.35 THz; read in the preprint) in an etched graphene double dot (C-001). "Three times higher than the values reported to date" does not hold.

#### I-3: The ultra-strong coupling outlook is not estimated (D-06)

No coupling strength or linewidth budget is given. With the fitted broadenings the level half width is about 0.13 of the transition energy, so losses would need attention before that regime could be explored.

## 4. Minor and cosmetic points

- C-02: the Stoof-Nazarov regime needs large bias, not Γ < kT (C-003).
- C-03: Eq. 1 with Γ and t as energy widths needs prefactor e/ħ, not e/h; the t = 0.22 meV estimate is in a different convention from the later fit.
- C-04: Eqs. 3-4 carry a spin factor of 2; as printed they give about 12 nA where Fig. 3B shows 5.8 nA.
- C-09: the fit cannot bound inelastic current.
- C-10: 1.2 meV in Fig. 3C is the full width, not the half width.
- A-01: the SEM scale bar gives dots of about 105 nm and necks of about 30 nm, against 130 and 40 nm.
- D-05: d ≈ 230 nm was measured on a single graphene dot (C-004, abstract). For this double dot the transition dipole at zero detuning is about half the dot separation, near 90 nm × e from Fig. 1B; the charge-transfer distance, about 180 nm, is closer. The dipole stays large.
- A-04, B-04, D-07: rest on Supplementary Material that is not available.
- B-05: the white-line agreement is self-consistency, not independent lever-arm calibration.
- B-07: the Vt effect on E_m and t is not separated.
- D-03: the cited ref 37 already reports a THz-range coupling.

## 6. References

Ref 37 supports early work but reports a THz-range coupling the paper does not mention. Ref 43 supports the phenomenology and the form of Eq. 1. Ref 23 supports the single-dot dipole, not its use for this device. Ref 36 supports the 50 GHz value (htm ≈ 0.106 meV, so 2t/h ≈ 51 GHz).

## 7. Methods

Device and DC transport are sound for showing a double dot. Lever arms are only in the missing Supplement. Line-shape modelling fits well but leaves the bias-window placement, units, spin factor and uniqueness unaddressed. Uncertainties lack a stated origin. No data or code are available.

## 8. What would settle the open questions

Smallest set for the Major findings: (1) state the lead potentials, offsets and fit procedure, and fit detuning cuts at several V_DS with common t and Γ; (2) revise the comparison with earlier couplings.

Also: photon-assisted tunneling at sub-THz frequency; a model with interdot Coulomb interaction; the Supplementary Material and data; a dipole and g/ω estimate for this geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: artificial molecule with bonding and antibonding states | established |
| C-07: t = 0.30 ± 0.025 meV, 0.145 THz | established in part |
| D-01: two-level system with THz transition | established in part |
| D-04: direct access to tunneling rates | established in part |
| D-06: could enable ultra-strong coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device geometry | 1 | Partially Supported | Minor | Medium |
| A-02 | Coulomb blockade | 1 | Supported | none | High |
| A-03 | Honeycomb regime | 1 | Supported | none | High |
| A-04 | Electrostatic energies | 1 | Cannot Evaluate | Minor | High |
| B-01 | Curved co-tunneling lines | 2 | Supported | none | Medium |
| B-02 | Artificial molecule | 2 | Supported | none | Medium |
| B-03 | White lines | 1 | Supported | none | Medium |
| B-04 | Rough t from anticrossings | 2 | Cannot Evaluate | Minor | High |
| B-05 | Lever-arm validation | 1 | Partially Supported | Minor | Medium |
| B-06 | Secondary diamond | 1 | Supported | none | Medium |
| B-07 | Vt tuning | 2 | Partially Supported | Minor | Medium |
| C-01 | Non-Lorentzian shape | 1 | Supported | none | High |
| C-02 | Condition quoted for Eq. 1 | 1 | Contradicted | Minor | Medium |
| C-03 | Stoof-Nazarov estimate | 1 | Unsupported | Minor | Medium |
| C-04 | Current formula | 1 | Contradicted | Minor | High |
| C-05 | Fit quality | 1 | Supported | none | High |
| C-06 | Beyond sequential tunneling | 2 | Partially Supported | Major | Medium |
| C-07 | Tunnel coupling and frequency | 3 | Partially Supported | Major | Medium |
| C-08 | Dot-lead couplings | 2 | Unsupported | Major | Medium |
| C-09 | Inelastic tunneling | 2 | Partially Supported | Minor | Medium |
| C-10 | Width of the average-energy cut | 1 | Contradicted | Minor | High |
| D-01 | THz two-level system | 3 | Partially Supported | Major | Medium |
| D-02 | Three times higher than before | 3 | Contradicted | Major | High |
| D-03 | Unexplored range | 2 | Partially Supported | Minor | Medium |
| D-04 | Access to tunneling rates | 2 | Partially Supported | Major | Medium |
| D-05 | Dipole moment | 2 | Partially Supported | Minor | Medium |
| D-06 | Ultra-strong coupling outlook | 3 | Partially Supported | Major | Medium |
| D-07 | Data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., APL 100, 022106 (2012); preprint arXiv:1011.5347 | full_text | confirmed |
| C-002 | Gräber et al., PRB 74, 075427 (2006); arXiv:cond-mat/0603367 | full_text | confirmed |
| C-003 | van der Wiel et al., RMP 75, 1 (2002); arXiv:cond-mat/0205350 | full_text | confirmed |
| C-004 | Messelot et al., PR Research 4, L012018 (2022) | abstract | confirmed |
| C-005 | Zhang et al., Mater. Quantum Technol. 3, 036201 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Material was not available.
- Refits use points digitized from Fig. 3B and assumptions about the lead potentials; the raw data and the authors' fit code were not available.
- Refs 61-64 and most background references were not read; records were checked by identifier.
- Publisher versions of C-001 and C-002 were not opened; values come from the preprints.
- No human has checked this review.
