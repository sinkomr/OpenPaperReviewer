# Review of "Encapsulation epitaxy of air-stable monolayer superconducting films for quantum circuits and qubits"

| | |
|---|---|
| Paper | arXiv:2609.19321, v1 (pre-submission version; a journal version exists, doi:10.1038/s41586-026-10865-1, not reviewed here) |
| Notices on the paper | none found on arXiv or the journal landing page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports CVD growth of monolayer NbSe2 in the gap between a graphene or hBN cover and SiO2, inch-scale pieces under graphene, air stability, a CDW and superconductivity near 1 K, and integration into an Al microwave circuit. The interface growth, the monolayer thickness and the superconductivity are well shown. No finding is rated Critical. Several statements need narrowing: the novelty claim (similar NbSe2 growth was publicly reported in late 2025), wafer scale and record stability, "device fabrication in air", "oxidation-free", the statement of material quality, the kinetic-inductance value (inputs not given) and the growth mechanism. The precision of TCDW and the qubit framing also need narrowing. Among the smaller points, one physics statement is reversed in sign: the blue shift of graphene Raman modes indicates compression or doping, not tensile strain.

**In plain language.** The authors grew a one-molecule-thick superconductor under a protective atom-thin sheet, and the evidence that it forms there and superconducts is good. It is not shown to be as clean, as new or as easy to process as the text suggests. A few numbers and one interpretation need correcting.

## 2. What the paper establishes

- NbSe2 monolayers form at the 2D/SiO2 interface (A-01), with thick islands on bare oxide (A-05); graphene sets their orientation (A-02); patterned graphene patterns the growth (A-10); Si3N4 also works (A-09).
- A continuous film on an inch-scale piece (B-01), one layer thick by STEM, AFM and Raman (B-02, B-03), stable in Raman for two weeks in air (B-07).
- A CDW amplitude mode on cooling (C-01).
- Superconductivity after transfer (D-01) at about 1 K (D-02), little hysteresis (D-05), and zero series resistance through Al edge contacts at the lowest temperatures (D-06).
- A working NbSe2-terminated resonator (E-03) with a power-dependent shift plausibly from the film (E-04) and a large kinetic inductance (E-06).
- No counterexample to the wafer-scale gap stated in the introduction was found (F-02).

Done well: a lift-off test that separates the cover from the film, three independent thickness methods, many diffraction patterns, and filtered 10 mK transport with two contact geometries.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The novelty and scale claims are stated too broadly (F-01, F-03)

"Completely new growth phenomenon" does not stand: a preprint of 17 December 2025 [C-006], later in Nature Materials [C-007], reports CVD growth of NbSe2 monolayers under graphene and hBN on SiO2, continuous films and CVD-graphene covers included, with 60 days of Raman stability. This is concurrent work (the journal received the reviewed paper on 1 January 2026) and v1 does not cite it. What remains distinct is inch-scale growth and the device integration. The journal version's abstract, seen on its landing page, says "a distinct growth phenomenon"; the rest of that version was not reviewed. "Wafer-scale" is shown to about 1.15 in (Fig. 1d), hBN only as flakes, and "unprecedented air stability" rests on 14 days of Raman.

#### I-2: The quantum-circuit and qubit framing runs ahead of the device (F-04)

One hybrid resonator with a transferred flake is measured. There is no qubit and nothing monolithic (Fig. 4, p. 13). The abstract's wording is a prospect ("holding the promise"), which the finding narrows rather than removes.

#### I-3: Fabrication in air and oxidation-free transfer are overstated or unshown (B-08, D-08)

The transfer needs an N2 box because the bottom face is exposed (p. 19), and metal deposition needed an added MoS2 layer (p. 21). The abstract states neither. No post-transfer oxidation measurement or wafer-scale transfer is in the material supplied.

#### I-4: Material quality and TCDW precision (C-02, C-06)

The Hall bar has RRR about 1.3 (Fig. 3d), below the 2.0 of earlier CVD monolayer film [C-004]. Tc about 1 K matches that film but is below the 2.8 K reported for confinement-grown monolayers [C-006]. The transport was measured after transfer, so the loss may not come from growth. In Fig. 2e the intensity is consistent with zero from 150 K, so 177.0 K is the intercept of a guide curve with an uncertainty of tens of kelvin. The CDW itself is clear.

#### I-5: The kinetic inductance cannot be checked (E-01)

Neither the Al reference frequency nor length, impedance or number of squares is given, and no uncertainty. A Mattis-Bardeen estimate [C-009] from the transport device (Rs about 94-230 Ω, Tc about 1 K) gives 0.13-0.32 nH/sq against 0.71; it is a different sample and the squares are read from a small photo, so this is a question, not a disproof. Exfoliated monolayer gave 1.2 nH/sq [C-005].

#### I-6: The growth mechanism is not established by the calculations (A-08)

With the paper's own numbers, D x tau is the same on open SiO2 and open graphene (diffusion length 0.20 µm on both). The hybrid argument pairs one surface's D with the other's residence time, and the confined gap was not calculated.

## 4. Minor and cosmetic points

- A-03: epitaxy is shown on graphene, not hBN.
- A-04: the no-growth-on-top result is one Raman spot on one hBN flake.
- A-06: one passivated SiO2 model; DFT settings unstated.
- A-07: the diffusivity ratio is 763, not over three orders.
- A-11: other TMDs identified by Raman only.
- A-12: wrong reference for D0.
- B-04: both SAED lattice constants are about 3% low (2.39 Å for graphene [C-014]); ratio correct.
- B-05: Se 3d caption values (53.2, 54.2 eV) differ from the plot (about 53.9, 54.7 eV).
- B-06: the measured grain or flake size is about 1 µm; larger grains are assumed, yet Fig. 4i plots >1000 nm.
- C-03: hBN fit is non-monotonic; ED Fig. 10c caption names graphene.
- C-04: graphene strain has the wrong sign. G and 2D move up by about 17 and 26 cm^-1 at 300 K (Fig. 2f); tensile strain lowers both [C-001, C-002]. The ref. 27 slopes give compression (s = +9 cm^-1) plus hole doping (d = +8 cm^-1), and ref. 28 attributes such blue shifts to charge transfer [C-011]. The claim of more than 0.6% tensile strain should be withdrawn.
- C-05: bubble-free interfaces asserted.
- C-07: "surpassing exfoliated" not shown.
- D-03: inverse-proximity explanation rests on one device each and an unrelated reference.
- D-04: Jc geometry not stated (cannot be evaluated).
- D-07: role of graphene in the contacts untested.
- E-02: lower-bound argument has no control.
- E-05: sign of the Δfr definition.
- References: ref. 20 title incomplete; ref. 23 page range. Methods cites "Extended Data Fig. 8c" for the CDW fits, which are in ED Fig. 10c.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Refs. 3 and 16 and ref. 34 support their use. Ref. 27 says the opposite of the strain statement. Ref. 30 (abstract) does not support the inverse-proximity explanation, and ref. 28 (full text, arXiv version) does not support the D0 value or the strain level. Refs. 14, 6 and 21 support in part. The confinement study [C-006, C-007] is not cited. Ref. 26's record was not confirmed; refs. 29 and 32 were not opened.

## 7. Methods

Growth identification is sound for hBN, thinner for graphene. The confined geometry is not modelled. Raman spectra are good; the CDW analysis lacks stated reference temperature and uncertainty. Calibration slips affect SAED, XPS and two captions. Transport is careful but has few devices and no sheet resistance. The microwave fit is good but the extraction inputs are missing. No data repository.

## 8. What would settle the open questions

1. Print the reference-resonator frequency, geometry, squares and uncertainty, with Rs and Tc of the same film (I-5).
2. Cite and compare with the concurrent confinement-growth report (I-1).
3. Ageing and fabrication entirely without extra protection; XPS before and after transfer (I-3).
4. RRR and sheet resistance on several devices; IA(T) with stated T0 and fitted uncertainty (I-4).
5. Confined-geometry calculations (I-6); a qubit or a monolithically grown circuit (I-2); dark-field TEM of a continuous film (B-06); strain-doping mapping (C-04).

No finding is Critical, so no set is marked as needed to rescue a headline claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Growth happens at the interface | established |
| B-01: Inch-scale uniform monolayer | established |
| B-07: Enhanced ambient stability | established |
| B-08: Device fabrication in air | established in part |
| C-02: TCDW of 177 K | established in part |
| C-06: High material quality | established in part |
| D-02: Tc of about 1 K | established |
| D-06: Zero-resistance edge contacts | established |
| D-08: Oxidation-free wafer-scale transfer | not established |
| E-01: Kinetic inductance value | not established |
| E-06: Suitable for high-inductance circuits | established |
| F-01: Completely new growth phenomenon | established in part |
| F-03: Wafer scale on two substrates with unprecedented stability | established in part |
| F-04: Route to monolithic quantum circuits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth happens at the interface | 3 | Supported | none | High |
| A-02 | Alignment with graphene | 2 | Supported | none | High |
| A-03 | Graphene or hBN as epitaxial template | 2 | Partially Supported | Minor | High |
| A-04 | No growth on exposed 2D surface | 2 | Partially Supported | Minor | Medium |
| A-05 | Thick flakes on bare 3D surface | 1 | Supported | none | High |
| A-06 | DFT barriers and energies | 2 | Partially Supported | Minor | Medium |
| A-07 | Three orders in diffusivity | 1 | Contradicted | Cosmetic | High |
| A-08 | Mechanism of monolayer growth | 2 | Unsupported | Major | High |
| A-09 | Works on Si3N4, not HfO2 or Al2O3 | 2 | Supported | none | Medium |
| A-10 | Selective-area growth | 1 | Supported | none | High |
| A-11 | Extension to other TMDs | 2 | Partially Supported | Minor | High |
| A-12 | Typical-value citation for D0 | 1 | Contradicted | Cosmetic | High |
| B-01 | Inch-scale uniform monolayer | 2 | Supported | none | Medium |
| B-02 | Monolayer thickness | 1 | Supported | none | High |
| B-03 | 1H lattice | 1 | Supported | none | High |
| B-04 | SAED lattice constants | 1 | Contradicted | Minor | High |
| B-05 | Se 3d binding energies | 1 | Contradicted | Minor | High |
| B-06 | Grain size above 1 µm | 2 | Unsupported | Minor | High |
| B-07 | Enhanced ambient stability | 2 | Supported | none | Medium |
| B-08 | Device fabrication in air | 2 | Partially Supported | Major | High |
| C-01 | CDW amplitude mode | 1 | Supported | none | High |
| C-02 | TCDW of 177 K | 2 | Partially Supported | Major | Medium |
| C-03 | TCDW of hBN/NbSe2 | 2 | Partially Supported | Minor | Medium |
| C-04 | Graphene tensile strain from blue shift | 2 | Contradicted | Minor | High |
| C-05 | Clean, bubble-free interfaces | 2 | Unsupported | Minor | High |
| C-06 | High material quality | 2 | Partially Supported | Major | Medium |
| C-07 | Quality surpassing exfoliated | 3 | Partially Supported | Minor | Medium |
| D-01 | Superconducting after processing | 2 | Supported | none | High |
| D-02 | Tc of about 1 K | 1 | Supported | none | High |
| D-03 | Softening by graphene inverse proximity | 2 | Unsupported | Minor | Medium |
| D-04 | Critical current density | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | Little Joule heating | 1 | Supported | none | Medium |
| D-06 | Zero-resistance edge contacts | 2 | Supported | none | Medium |
| D-07 | Graphene removes need for ion milling | 2 | Partially Supported | Minor | Medium |
| D-08 | Oxidation-free wafer-scale transfer | 2 | Cannot Evaluate | Major | Medium |
| E-01 | Kinetic inductance value | 2 | Cannot Evaluate | Major | Medium |
| E-02 | Lower bound for isolated NbSe2 | 2 | Partially Supported | Minor | Medium |
| E-03 | Resonance and internal Q | 1 | Supported | none | Medium |
| E-04 | Kerr nonlinearity | 2 | Supported | none | Medium |
| E-05 | Definition of the frequency shift | 1 | Contradicted | Cosmetic | High |
| E-06 | Suitable for high-inductance circuits | 2 | Supported | none | Medium |
| F-01 | Completely new growth phenomenon | 3 | Partially Supported | Major | High |
| F-02 | No prior wafer-scale route | 2 | Supported | none | Medium |
| F-03 | Wafer scale on two substrates with unprecedented stability | 3 | Partially Supported | Major | High |
| F-04 | Route to monolithic quantum circuits | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al. 2012 | full text | confirmed |
| C-002 | Mohiuddin et al. 2009 | full text | confirmed |
| C-003 | Xi et al. 2015 | full text | confirmed |
| C-004 | Wang et al. 2017 | full text | confirmed |
| C-005 | Zaman et al. | full text | confirmed |
| C-006 | Bian et al., arXiv | full text | confirmed |
| C-007 | Bian et al., Nat. Mater. | abstract | confirmed |
| C-008 | Bagwell 1992 | abstract | confirmed |
| C-009 | Annunziata et al. 2010 | full text | confirmed |
| C-010 | Ugeda et al. 2016 | full text | confirmed |
| C-011 | Wang et al. 2020 | full text | confirmed |
| C-012 | Wang et al. 2022 | abstract | confirmed |
| C-013 | Cho et al. 2018 | abstract | confirmed |
| C-014 | Castro Neto et al. 2009 | full text | confirmed |

## Appendix C: Limits of this review

- The preprint v1 was reviewed, not the journal version.
- Supplementary Figs. 1-10 were not obtained: the preprint has none and the publisher's file host was blocked by this session's network policy. Claims relying on them: B-06, B-08, D-08, E-01.
- A journal Peer Review File exists and was deliberately not opened.
- The paper's refs. 26, 29 and 32 were not opened, and several background records were not confirmed; no finding rests on them. "all" refers to the sources in Appendix B; the notes on refs. 20 and 23 rest on the bibliographic record only.
- No raw data are available. Plot readings carry the stated reading uncertainties.
