# Review of "Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7"

| | |
|---|---|
| Paper | arXiv:2609.05129v1 (4 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses heat capacity, resistance, polarized temperature-dependent Raman spectroscopy and DFT to argue that strong, directional electron–phonon (e–ph) coupling along the chain (b) axis drives the charge-density wave (CDW) in Ta2NiSe7, and that anharmonicity along c stabilizes its incommensurability. The transition near 61 K, the polarization anisotropy of the Raman intensities and the appearance of new features on cooling stand. The mechanism and the two headline ratios do not. The single most important reason: the ratios (coupling more than five times larger along b, anharmonicity three times larger along c) compare fit constants of features both labelled N3 in two polarization geometries, whose low-temperature frequencies differ by 10 cm⁻¹. A single non-degenerate phonon cannot have two frequencies, and light polarization does not select a direction of coupling. The paper's own tables give 4.2, not "exceeding five", for N3, and the anharmonicity ratio reverses for N6. No e–ph calculation is reported, and the calculated phonons show no instability at the CDW wavevector.

**In plain language.** Ta2NiSe7 is a crystal built of chains in which, below about −212 °C, the atoms and electrons settle into a slightly wavy pattern. The paper says it has found why: the electrons and atomic vibrations interact very strongly along the chains. The measurements do show that vibrations change when the pattern forms. They do not show how strong the interaction is in each direction, or that it is the cause.

## 2. What the paper establishes

- A phase transition at 61 ± 1 K seen independently in heat capacity and resistance (B-03), in material whose average structure and homogeneity are consistent with the known compound (B-01, B-02).
- A semimetallic band structure with bands crossing the Fermi level (B-04).
- Raman intensities that are strongly anisotropic between E ∥ b and E ∥ c, with angle-resolved series (D-04).
- New Raman features below the transition, consistent with the known superlattice (E-01), more of them listed for E ∥ b than for E ∥ c (the narrower form of E-02).
- Softening of N14, N16 and N19 from 3.5 to 300 K by about 2.4, 2.6 and 5.9 cm⁻¹ (E-05), intensity maxima of these modes between 40 and 70 K (E-08), and a low-frequency E ∥ b band whose width peaks near 60 K (F-09).
- Temperature anomalies in several zone-centre phonons at and below the transition, so the lattice vibrations do respond to the CDW (the narrower forms of E-06 and E-10).
- A calculation whose monoclinic cell has an imaginary Bg mode near −70 cm⁻¹ at Γ (C-01).

Done well: spectra are shown with their fitted curves at many temperatures, and the full table of fit parameters reproduces the plotted frequency curves, which made the checks in this review possible. A full table of calculated modes is supplied.

## 3. Main problems

### 3.1 Critical

#### I-1: The directional coupling and anharmonicity ratios are not measurements of directional quantities (F-04, F-05, F-02)

*Established from the paper's numbers (calculation).* From Tables S2 and S3: λ(HO)/λ(VO) = 10.44/2.48 = 4.2 ± 0.6 for N3 and 2.9 ± 0.7 for N6. δ(VO)/δ(HO) = 3.0 ± 1.4 for N3, 0.64 ± 0.10 for N6, and 1.32, 1.21 and 1.31 for N14, N16 and N19, each within 1.6 standard errors of 1. So "exceeding five times" (the main text says "nearly five-fold") matches no tabulated value, and "threefold" rests on the one mode with the largest uncertainty. The N3 fit gives 48 cm⁻¹ (HO) and 58 cm⁻¹ (VO) at 3.5 K.

*Physics (established).* In space group C2/m every mode is non-degenerate. Polarization changes the Raman intensity through the tensor [C-019]; it does not change the mode's frequency or decay rate (textbook physics, stated by the reviewer).

*Would resolve it:* a joint fit of both geometries with shared frequencies and widths; for any direction-resolved coupling, computed or measured linewidths at q along b* and c*.

#### I-2: The calculation does not show an instability at the CDW wavevector (C-02)

In Fig. 3a the imaginary branches are at Γ and at the path ends Y2 and M2; the middle of Γ–Y2 is positive. In the standard path for this lattice [C-016], Y2 is a point equivalent to (0, 1, 0) (reviewer's symmetry calculation). A segment along b* to that point has q_CDW = 0.483 b* mid-path, where nothing is unstable; the segment as the standard path defines it runs along a* and never reaches q_CDW. The reading "q_b ≈ 0.5" would need Y2 = (0, ½, 0), which is not a standard label for a C-centred cell and which the paper does not state. *Assumption and sensitivity:* the conclusion that no instability is shown at q_CDW holds under the first two readings and fails only under the third. *Falsifier:* ω along Γ→(0, 0.483, 0) with an imaginary mode there.

#### I-3: No result identifies e–ph coupling channels or establishes e–ph coupling as the primary mechanism (G-01, G-02, G-04)

No electron–phonon matrix element, linewidth or coupling strength is computed; orbital-projected bands and atom-projected phonon density of states are placed side by side (G-01). "Exceptionally strong and directional" coupling rests on I-1 and on a comparison of unlike quantities (I-7), and the Raman anomalies are what phonons do once a CDW exists, whatever drives it (G-02). The interplay claimed in G-04 inherits both problems. The literature is divided on nesting [C-001, C-002]. *Would resolve it:* momentum-resolved phonon softening near q and 2q above the transition, with a computed susceptibility and e–ph coupling to compare.

#### I-4: Anharmonicity as the stabilizer of incommensurability is not shown (G-03)

The argument is that strong coupling would favour a commensurate state, so something else must be at work, and anharmonicity is proposed, in places as a suggestion but in the abstract and Conclusion as a finding. No free-energy or wavevector-dependent calculation or measurement connects zone-centre decay constants to the value of q, and the directional enhancement it invokes is not established (I-1). *Would resolve it:* an anharmonic free energy against q, showing that q moves or locks without anharmonicity.

### 3.2 Major

#### I-5: Line shape of the low-frequency band and its interpretation (F-12, F-14)

The Fano asymmetry is fitted over a window that changes with temperature, and a single peak is assumed (F-12). Its 1/|q| maximum is at about 100 K, not at the transition (F-14). The same assumption sits under the N3 frequency and width series (F-01, F-10, section 4). *Hypothesis (speculation):* the broad 48 cm⁻¹ HO feature is a separate CDW-induced excitation that loses weight to N3 on warming. *Assumption:* VO sees N3 alone. *Falsified if* a two-peak global fit needs only one peak at all temperatures, or the 48 cm⁻¹ intensity does not follow an order-parameter-like curve.

#### I-6: Low-temperature anomalies offered as evidence that coupling drives the CDW (E-06, E-10)

Departures from the anharmonic baseline are not separated from order-parameter (lattice distortion) shifts, as used for ErTe3 [C-012] (E-06). The new modes, the anomalies and the intensity changes together show a superlattice that couples to phonons, not what drives it (E-10).

#### I-7: Claims of strong coupling and of nesting being insufficient (A-06, A-07, F-03)

Reference 27, cited for "FSN is insufficient", argues that nesting has the dominant role [C-002] (abstract). ARPES does find no nesting at q [C-001], so insufficiency is disputed rather than shown (A-06). The gap-to-temperature ratios use one STM gap, measured on 52.5 K material, not stated to be Δ or 2Δ, in a quasi-1D system where fluctuations lower the transition temperature [C-003, C-017]. Even read as 2Δ the ratios (about 7.8 and 1.1) exceed weak-coupling values, so they are suggestive, not decisive (A-07). The fitted λ is a frequency in cm⁻¹ and is compared with a dimensionless coupling [C-011] (F-03).

#### I-8: Structural and calculational inferences (B-07, C-04, G-05)

Orbital character is offered as a plausible origin of enhanced coupling along b without any coupling calculation, and the Conclusion then states the channels and the direction without that hedge (B-07). The projected density of states in the imaginary region is too small to rank sublattices (C-04). The larger number of folded modes for E ∥ b is attributed to anisotropic coupling, although intensity selection rules alone could produce it (G-05).

## 4. Minor and cosmetic points

- A-01: the lowest cited transition temperature is 52.5 K, not 52.9 K.
- A-03: the 2q Ta modulation is better credited to Lüdecke et al. (2000) [C-022], as refs 20 and 22 do (that paper itself was not opened).
- B-05: a published calculation, compared there with ARPES, finds Ni character dominant on one low-energy band [C-001].
- B-06: one Fermi-surface pocket is three-dimensional.
- C-03: the large Γ instability is not tested for convergence; say that no link to the CDW follows from it.
- D-01: the primitive cell has 20 atoms, not 30, and there are 18 optical Bu modes, not 20.
- D-02: text, Fig. 4 and Table S1 disagree on which modes appear in which geometry.
- D-03: three symmetry mismatches (N7, N9, N17), and Bg modes visible where selection rules give zero.
- E-02: at least one of the five E ∥ c "new" modes (Z′2) is a normal mode present at 300 K, and no detection criterion is given.
- E-03: for E ∥ c the 250 cm⁻¹ intensity recovers above the transition.
- E-04: persisting features are not shown to come from fluctuations.
- E-07: sign error in the γ(T) equation; two different occupation factors used in the fits.
- E-09: the intensity fall is attributed to gap opening without a gap measurement.
- F-01: the E ∥ b N3 frequency does not soften above the transition; it stays near 56.5 cm⁻¹ to 300 K.
- F-06: the direction of q_CDW cannot be inferred from the coupling fits.
- F-07: "interchain ρb" should read intrachain.
- F-08: the PdX2 analogy could not be checked.
- F-10: a width maximum in a single-peak fit does not show that N3 becomes unstable.
- F-11: the N6 width keeps rising above T_CDW to about 100 K.
- F-13: q → 0 gives a symmetric antiresonance, not the Fano asymmetry.
- G-06: ordinary anharmonic broadening does not show what destroys the CDW.
- Figure markers labelled 61 K in Fig. 7 sit at about 53 to 122 K. The unit-cell volume differs by 0.3% from the product of the quoted lengths. Ref. 36 is dated 2002 but is from 1986 (C-024, record only); refs 28 and 62 are duplicates.

## 6. References

Supports its use: refs 20 and 23. Supports in part: refs 13, 48 (different anharmonic factor), 46, 2 and 11. Does not support: ref. 27 for the nesting statement (it argues for dominant nesting; its gate observations are reported correctly) and ref. 49 as a numerical benchmark for λ. Could not be judged from an abstract: refs 19 (the 200 K statement, which ref. 21 also cites it for), 24, 39 and 50.

## 7. Methods

- *Sound:* transition located by two probes; fit curves reproducible from tabulated parameters; angle-resolved polarization series.
- *Gaps:* no consistency requirement between geometries; single-peak assumption and changing fit windows; inconsistent anharmonic model; no e–ph calculation, path coordinates or convergence tests; laser power not stated and transition markers misplaced; no data or code statement.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. Joint refit of HO and VO spectra with shared frequencies and widths, including a two-peak model for the 35–65 cm⁻¹ region (I-1, I-5). Needs only existing data.
2. Path coordinates and phonons along Γ→(0, 0.483, 0), with convergence tests (I-2).
3. DFPT e–ph linewidths λ(q, ν) near q and 2q, with the electronic susceptibility (I-3, I-4).
4. Momentum-resolved softening above T_CDW by inelastic X-ray or neutron scattering.
5. Anharmonic free energy against q.
6. Laser-power series and a gap measurement on the same crystals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: CDW transition at 61 K | established |
| C-02: Finite-q instability near the CDW vector | contradicted |
| D-04: In-plane Raman anisotropy | established |
| F-04: Coupling along b more than five times that along c | contradicted |
| F-05: Anharmonicity threefold higher along c | contradicted |
| G-01: Ta(2)–Se vibrations and Ta–Se states mediate the coupling | not established |
| G-02: e–ph coupling as the primary mechanism | not established |
| G-03: Anharmonicity stabilizes the incommensurate phase | not established |
| G-04: Cooperative interplay governs CDW formation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CDW transition range and disorder sensitivity | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | STM gap and modulation period | 1 | Supported |  | Medium |
| A-03 | Two distortions, at q and 2q | 1 | Partially Supported | Cosmetic | Medium |
| A-04 | ARPES: no nesting at q, possible nesting at 2q | 1 | Supported |  | High |
| A-05 | Gate-effect observations | 1 | Supported |  | Medium |
| A-06 | Nesting is insufficient, cited to reference 27 | 2 | Partially Supported | Major | Medium |
| A-07 | Strong-coupling ratios | 2 | Partially Supported | Major | Medium |
| B-01 | Average structure from powder XRD | 1 | Supported |  | High |
| B-02 | Elemental homogeneity | 1 | Supported |  | Medium |
| B-03 | CDW transition at 61 K | 1 | Supported |  | High |
| B-04 | Metallic band structure | 1 | Supported |  | High |
| B-05 | Orbital character near the Fermi level | 2 | Partially Supported | Minor | Medium |
| B-06 | Fermi-surface shape and dimensionality | 2 | Partially Supported | Minor | Medium |
| B-07 | Chain network enhances e–ph coupling along b | 2 | Unsupported | Major | Medium |
| C-01 | Imaginary mode at Γ | 2 | Supported |  | Medium |
| C-02 | Finite-q instability near the CDW vector | 2 | Contradicted | Critical | Medium |
| C-03 | Dynamical instability of the monoclinic phase | 2 | Partially Supported | Minor | Medium |
| C-04 | Ta(2)–Se character of the unstable region | 2 | Unsupported | Major | Medium |
| D-01 | Cell size and mode count | 1 | Contradicted | Minor | High |
| D-02 | Number of modes seen in each geometry | 1 | Partially Supported | Minor | Medium |
| D-03 | Agreement of modes and symmetries with calculation | 2 | Partially Supported | Minor | Medium |
| D-04 | In-plane Raman anisotropy | 1 | Supported |  | High |
| E-01 | New features appear on cooling | 1 | Supported |  | Medium |
| E-02 | Counts of zone-folded modes | 2 | Partially Supported | Minor | Medium |
| E-03 | Behaviour of the 250 cm⁻¹ feature | 2 | Partially Supported | Minor | High |
| E-04 | Fluctuations above the transition | 2 | Partially Supported | Minor | Medium |
| E-05 | Softening of N14, N16 and N19 | 1 | Supported |  | High |
| E-06 | Departure from the anharmonic baseline shows e–ph coupling | 2 | Partially Supported | Major | Medium |
| E-07 | Anharmonic model as written | 1 | Contradicted | Minor | High |
| E-08 | Intensity maximum near the transition | 1 | Supported |  | High |
| E-09 | Intensity fall explained by gap opening | 2 | Unsupported | Minor | Medium |
| E-10 | Three signatures show e–ph coupling drives the CDW | 3 | Partially Supported | Major | Medium |
| F-01 | Hardening then softening of N3 and N6 | 2 | Contradicted | Minor | High |
| F-02 | Fitted coupling and anharmonic constants of N3 | 2 | Partially Supported | Major | High |
| F-03 | Comparison with strongly coupled systems | 2 | Unsupported | Major | Medium |
| F-04 | Coupling along b more than five times that along c | 3 | Contradicted | Critical | High |
| F-05 | Anharmonicity threefold higher along c | 3 | Contradicted | Critical | High |
| F-06 | Coupling anisotropy locates the CDW vector and reflects quasi-1D | 2 | Unsupported | Minor | High |
| F-07 | Agreement with anisotropic transport | 1 | Partially Supported | Cosmetic | Medium |
| F-08 | Analogy with PdS2 and PdTe2 | 1 | Cannot Evaluate | Minor | Low |
| F-09 | N3 linewidth peaks near the transition | 1 | Supported |  | High |
| F-10 | N3 becomes unstable at the transition | 2 | Unsupported | Minor | Medium |
| F-11 | N6 width constant above the transition | 1 | Contradicted | Minor | High |
| F-12 | Fano asymmetry indicates strong coupling | 2 | Partially Supported | Major | Medium |
| F-13 | Meaning of the asymmetry parameter | 1 | Contradicted | Cosmetic | High |
| F-14 | 1/|q| peaks at the transition | 2 | Contradicted | Major | High |
| G-01 | Ta(2)–Se vibrations and Ta–Se states mediate the coupling | 2 | Unsupported | Critical | High |
| G-02 | e–ph coupling as the primary mechanism | 3 | Unsupported | Critical | Medium |
| G-03 | Anharmonicity stabilizes the incommensurate phase | 3 | Unsupported | Critical | Medium |
| G-04 | Cooperative interplay governs CDW formation | 3 | Unsupported | Critical | Medium |
| G-05 | Anisotropic coupling explains more folded modes along b | 2 | Unsupported | Major | Medium |
| G-06 | Anharmonic scattering destroys the CDW | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Watson et al., Nat. Commun. 14 (2023) | full text | corrected |
| C-002 | Yao et al., Phys. Rev. B 110, 165136 (2024) | abstract | corrected |
| C-003 | Dai et al., Phys. Rev. Lett. 69, 1769 (1992) | abstract | confirmed |
| C-004 | Fleming et al., Phys. Rev. B 42, 4954 (1990) | abstract | corrected |
| C-005 | Spijkerman et al., Phys. Rev. B 52, 3892 (1995) | abstract | corrected |
| C-006 | He et al., Appl. Phys. Lett. 111, 052405 (2017) | full text | confirmed |
| C-007 | He et al., Appl. Phys. Lett. 113, 192401 (2018) | full text | confirmed |
| C-008 | Liu et al., J. Phys. Chem. Lett. (2023) | abstract | confirmed |
| C-009 | Zhao et al., J. Phys. Chem. C (2022) | abstract | confirmed |
| C-010 | Kuiri et al., Nanoscale 12, 8371 (2020) | full text | confirmed |
| C-011 | Tediosi et al., Phys. Rev. B 80, 035107 (2009) | full text | confirmed |
| C-012 | Lazarević et al., Phys. Rev. B 83, 024302 (2011) | full text | confirmed |
| C-013 | Pandey and Soni, Phys. Rev. Research 2, 033118 (2020) | full text | confirmed |
| C-014 | Tu et al. (2025), on 1T-TaS2 and TaSe2 | abstract | confirmed |
| C-015 | Song et al. (2026), on monolayer PdX2 | abstract | corrected |
| C-016 | Hinuma et al., Comput. Mater. Sci. 128, 140 (2017) | full text | corrected |
| C-017 | Lee, Rice and Anderson, Phys. Rev. Lett. 31, 462 (1973) | abstract | confirmed |
| C-018 | Rawat et al., Phys. Rev. B 110, 075155 (2024) | abstract | confirmed |
| C-019 | Loudon, Adv. Phys. 13, 423 (1964) | abstract | corrected |
| C-020 | Klemens, Phys. Rev. 148, 845 (1966) | abstract | confirmed |
| C-021 | Fano, Phys. Rev. 124, 1866 (1961) | abstract | confirmed |
| C-022 | Lüdecke, Schneider and van Smaalen, J. Solid State Chem. 153, 152 (2000) | metadata | unverified |
| C-023 | Inglesfield, Physica B+C 99, 238 (1980) | metadata | unverified |
| C-024 | Sunshine and Ibers, Inorg. Chem. 25, 4355 (1986) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages refused automated access, so refs 13, 19, 23, 24, 27, 39 and 50 were read as abstracts only, as were refs 11 and 28. The A-06 finding rests on the abstracts of ref. 27 and on ref. 20.
- Lüdecke et al. (2000), Inglesfield (1980) and Sunshine and Ibers (1986) were confirmed as records only.
- Raw spectra and DFT inputs are not available; no calculation was rerun. The path analysis in I-2 uses the cell parameters with a standard path tool.
- Plot values were read from the PDF, typically to ± 0.3 cm⁻¹ in frequency and ± 1 cm⁻¹ in width.
- Ref. 53 was not checked. Only references the argument leans on were read.
