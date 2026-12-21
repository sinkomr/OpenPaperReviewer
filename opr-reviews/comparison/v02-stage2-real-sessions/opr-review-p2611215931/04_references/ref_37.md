# Reference [37]: Escribano et al., Phys. Rev. B 104, L041404 (2021)

**Why it is on the reading list.** Added in Phase 2 because a Major verdict may rest on it | the stated method precedent (with [30]) for the self-consistent Schrödinger–Poisson simulation behind claim E-01, and a support for the p. 1 statement on magnetic proximity and shell geometry

## 1. Record

Record check: matches. Crossref (doi:10.1103/PhysRevB.104.L041404) gives the authors Escribano, Prada, Oreg, Levy Yeyati, the title "Tunable proximity effects and topological superconductivity in ferromagnetic hybrid nanowires", Phys. Rev. B 104 (4), article L041404, published 19 July 2021. The arXiv record (arXiv:2011.06566) agrees on authors and title; its journal-reference field prints "104, 041404" without the L, a trivial difference in the arXiv field and not in the paper's citation.
Notices on the source: none found (the Crossref record carries no update or correction relation).

## 2. Access

Level reached: full text (arXiv:2011.06566v2, 21 July 2021, main text and Supplemental Material; read with pdftotext). The publisher's version was not opened. Read at: https://arxiv.org/pdf/2011.06566v2 . The cited companion method paper [30] was also opened, at https://arxiv.org/pdf/1904.10289v2 (abstract and the passages on the method; see Sources opened).

## 3. What the source reports

- System, material or population: theory. A hexagonal InAs nanowire (120 nm wide) partly covered by epitaxial Al and EuS, in two geometries (Al and EuS overlapping on one facet, or on adjacent facets), surrounded by dielectrics, a back gate and two side gates. Modelled on the devices of its Ref. 8 (zero-bias-peak experiments in InAs/EuS/Al nanowires). No Josephson junction.
- Method: continuum Hamiltonian in the wire cross section with translational invariance along the wire, in which InAs, Al and EuS are treated on the same footing (Al pairing, EuS conduction-band exchange splitting of about ±100 meV, InAs with an effective mass). The electrostatic potential is obtained self-consistently from the Schrödinger–Poisson equations in the Thomas–Fermi approximation. Rashba spin-orbit coupling in the InAs is not an input: "The SOC α(r) varies locally with the electric field and is accurately calculated using the procedure described in Ref. 30" (their Ref. 30 is S. D. Escribano, A. Levy Yeyati, E. Prada, Phys. Rev. Research 2, 033264, the paper's [33]). The SM gives the formula (their Eq. 20), the same as the paper's SM Eq. (S3): α_R = (eP_fit²/3)[1/Δg² − 1/(Δg + Δso)²]∇φ, with SOC set to zero in Al and EuS, a Dresselhaus term for wurtzite, and parameters for zinc-blende and wurtzite InAs (their Table II). Surface disorder is added through a Gaussian noise in the conduction-band bottom. A second, simplified model integrates out Al and EuS into position-dependent effective pairing and exchange regions in the InAs to scan parameters; its induced gap and exchange are checked against the full model (their Fig. 7).
- Conditions or regime: bulk (translation-invariant) properties of the wire; gate voltages Vbg of about 0 to -6 V and side-gate voltages of 0 to a few volts in the simulation; EuS conduction-band exchange fixed at 100 meV in the full model and varied between 0 and 100 meV in the simplified model; Al gap 0.23 meV.
- Main results: the induced superconducting gap and the induced exchange (Zeeman-like) field in the InAs depend on where the wavefunction sits in the cross section, which the back and side gates move, so "both the magnetic and the superconducting proximity effects on the nanowire can be tuned by nearby gates". Geometry matters: with Al and EuS overlapping on a facet, a topological phase (Z2 invariant) occupies significant portions of the phase diagram in Vbg and in the EuS exchange; with adjacent shells it is almost absent. There is a direct induced exchange field from EuS into InAs over a thin region near the EuS and an indirect one through the Al (about 0.06 meV in the Al, described as ungateable). The calculated quantities are the spin-resolved density of states, the band structure, the induced gap and exchange field, the topological minigap and invariant, and the wavefunction profile. Rashba coupling is shown as a spatial map at fixed gate settings (Fig. 6, their SM), with the maximum at the Al/InAs interface. No effective g factor and no table of α against gate voltage is given.
- Limitations its authors state: a "proof-of-principle" study; magnetic domains are not considered; departures from the idealised model (band mismatch between InAs and EuS) might reduce the induced exchange, so the EuS exchange is treated as a free parameter in the phase diagram; the Thomas–Fermi approximation is used for the mobile charge and is checked against earlier work.

Supporting quotation (within the rubric's limit): "Our calculations show that both the magnetic and the superconducting proximity effects on the nanowire can be tuned by nearby gates thanks to their ability to move the wavefunction across the wire section." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3, "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing, following the methods described in Refs. [30, 37]." | [37] (with [30]) provides the method: self-consistent Schrödinger–Poisson simulation of InAs, EuS and Al on equal footing | E-01 (and E-02, E-03, E-04, which depend on the same simulation) |
| p. 1, "Introducing epitaxial EuS provides ferromagnetic exchange [35], with magnetic proximity strongly dependent on the shell geometry and electronic-state distribution [36–38]." | [37] shows that magnetic proximity depends on shell geometry and on where the electronic states sit | intro, background (no registry claim of its own) |
| SM, Eq. (S1)–(S3) and the paragraph on the simulation (via the p. 3 pointer) | the Rashba coupling is set by the local electric field in the InAs and is zero in Al and EuS | E-01 |

## 5. Alignment

- Same system, material or population? Yes for the material system and the modelling approach: InAs wire with epitaxial Al and EuS shells, solved on equal footing with the gates and dielectrics. Different in the purpose: [37] is aimed at zero-field topological superconductivity (Majorana) in a wire, and has no Josephson junction, no phase difference and no mention of an anomalous Josephson phase, a φ0 or a diode effect (no such term appears in the text read).
- Same regime (temperature, scale, geometry, dose, population)? The paper simulates the cross section of the proximitized leads of its own devices with a scaled-down geometry, and states that its gate-voltage scales are not meant to match experiment quantitatively. [37] uses the 120 nm devices of its Ref. 8 and a different set of gates. As method precedent this is a difference of application, not a failure of the precedent.
- Same quantity? Partly. [37] calculates the gate dependence of the induced gap and induced exchange field (and the topological invariant and minigap), which correspond to the Δ and h_ex that the paper reports in its SM Fig. S5. It does not tabulate or plot an effective Rashba α against gate voltage; α is an output used inside the Hamiltonian and shown as a spatial map at fixed gates. The paper's central quantity, an LDOS-weighted effective α against V_BG and V_PG (Fig. 4a), is the paper's own extension and is not a quantity [37] calculates or validates. The exchange term also differs in convention: [37] writes h_ex σz τz with z along the wire, the paper's SM Eq. (S1) writes h_ex σx τ0 with x along the wire (different axis labels and Nambu convention; both put the exchange along the wire).
- Experiment or theory, and does the paper treat it as the right one? Theory. The paper cites it as a method, which is what it is. Its own text does not present [37] as an experimental validation of the Rashba trend. Within [37] the comparison with experiment is qualitative: the results are described as consistent with the pattern of zero-bias peaks seen in overlapping but not in adjacent-shell devices of its Ref. 8, and the Al gap, the EuS-induced splitting in the Al and the band offsets are taken from or compared with literature values. No quantity from [37] is compared with the Josephson-phase data of this paper.
- Does the source report the opposite, or a null result? No. It reports that the proximity effects are gate tunable and geometry dependent, which is what the paper takes from it. The one point to hold in mind: [37] treats Rashba coupling as fixed by the local field and uses it to reach the topological phase; it does not examine how α varies with gate voltage, so it does not by itself support a claim that α follows the gate in a particular direction.

## 6. Citation verdict

Supports.

## 7. Consequence

E-01: [37] supports the use made of it, as the precedent for the method (self-consistent Schrödinger–Poisson with InAs, EuS and Al on equal footing, Thomas–Fermi charge, and Rashba coupling from the local electric field with the same formula as SM Eq. (S3)). It does not validate the trend of the effective α against gate voltage, which is the paper's own result and an output, so E-01 is judged on the simulation shown in Fig. 4a and Fig. S5, not on the citation. No change of verdict to any claim in the registry follows from this reference. For the Phase 3 note on E-01 and P-31 (simulation not checked against a measurable quantity): the method precedent exists but neither [37] nor [30] compares an α trend with a Josephson-phase measurement; [37] compares only qualitatively with zero-bias-peak experiments. Claims whose verdict changes: none.

Citation id in the citations table: C-009

## Sources opened

### C-009
- Citation id: C-009
- Full reference: S. D. Escribano, E. Prada, Y. Oreg, A. Levy Yeyati, Tunable proximity effects and topological superconductivity in ferromagnetic hybrid nanowires, Phys. Rev. B 104, L041404 (2021)
- Identifier: doi:10.1103/PhysRevB.104.L041404; arXiv:2011.06566
- URL actually read: https://arxiv.org/pdf/2011.06566v2 (arXiv v2, 21 July 2021); Crossref record https://api.crossref.org/works/10.1103/PhysRevB.104.L041404 ; arXiv record https://export.arxiv.org/api/query?search_query=ti:%22Tunable+proximity+effects+and+topological+superconductivity%22
- Access level: full_text
- Status: confirmed
- Supporting quotation: "Our calculations show that both the magnetic and the superconducting proximity effects on the nanowire can be tuned by nearby gates thanks to their ability to move the wavefunction across the wire section."

### C-131
- Citation id: C-131
- Full reference: S. D. Escribano, A. Levy Yeyati, Y. Oreg, E. Prada, Effects of the electrostatic environment on superlattice Majorana nanowires, Phys. Rev. B 100, 045301 (2019) (the paper's [30], opened as the companion method source)
- Identifier: doi:10.1103/PhysRevB.100.045301; arXiv:1904.10289
- URL actually read: https://arxiv.org/pdf/1904.10289v2 (arXiv v2, 9 July 2019); arXiv record https://export.arxiv.org/api/query?search_query=au:Escribano+AND+ti:%22electrostatic+environment%22
- Access level: full_text for the abstract and the method passages searched (introduction, Sec. II and the Schrödinger–Poisson statements); the rest of the paper was not read
- Status: confirmed (as a precedent for the Schrödinger–Poisson, Thomas–Fermi method in a hybrid nanowire; it contains no EuS)
- Supporting quotation: "For these calculations we solve the Schrödinger-Poisson equation in the Thomas-Fermi approximation."
