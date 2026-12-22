# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351, v1 (published version: Advanced Science 2026, e77431, doi:10.1002/advs.77431) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Fe substitution in Rh17S15 suppresses superconductivity, brings a spin glass, raises the Sommerfeld coefficient γ to 312 mJ/mol K², second among d-electron metals to LiV2O4, and that superconductivity returns under pressure. It suggests pairing by spin fluctuations. The spin glass and the high-pressure superconductivity stand. The value of 312 does not: it is an intercept fitted between 8 and 15 K, above the spin-glass transition at 7 K, and the measured C/T of the same crystal falls to about 143 mJ/mol K² at 2 K (SI Fig. S14g). The ranking, the 45 m0 mass and much of the heavy-fermion argument go with it. The statement that the room-temperature ferromagnetism fades with Fe, which is the paper's evidence that it is intrinsic, holds only for normalised curves; in emu/g every doped crystal has a larger signal than the parent. No measurement here bears on the pairing mechanism.

**In plain language.** The researchers added iron to a natural superconducting mineral. The iron freezes into a disordered magnetic state and removes the superconductivity, which comes back at very high pressure; that part is well shown. The claim that the electrons become almost the heaviest known in this class of metal comes from extending a curve across a temperature range where the measurements themselves go the other way. The claim that a faint room-temperature magnetism belongs to the mineral itself, and not to a few parts per million of stray iron, is not settled.

## 2. What the paper establishes

- Fe-doped Rh17S15 freezes into a spin glass at 2.7 to 7.0 K, with a frequency-dependent ac peak at x = 0.67 (C-07). An earlier independent study agrees [C-002].
- Superconductivity is lost by x = 0.67 at ambient pressure down to 0.4 K (D-01).
- Under pressure, x = 0.27 loses superconductivity and regains it at 80.55 GPa; x = 0.67 becomes superconducting from 85.57 GPa, with zero resistance and an onset of 4.5 K at 130.90 GPa (D-02, D-03). This extends the second dome of the parent, known from ref. 19, to doped crystals, and is the main new result.
- Pristine Rh17S15 has γ = 113 mJ/mol K², in line with earlier work and about three times the band value (B-01, A-04). The bands near the Fermi level include flat parts and van Hove peaks (A-03).
- A hysteresis loop is measured at 300 K in the parent (C-01), and DFT+U gives a moment only for U of 5 eV or more (A-07).
- The SI shows the unnormalised magnetisation, the heat capacity below the fit window and the fit ranges. These made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The Sommerfeld coefficient of 312 and what is built on it (B-02, B-03, B-05)

The fit for x = 0.67 uses 8 to 15 K and is extrapolated to zero through the spin-glass transition at 7.0 K (SI Fig. S14g). Below 8 K the measured heat capacity lies under the fitted curve. C/T is 273 at 6 K, 215 at 4 K and 143 mJ/mol K² at 2 K (read from the figure, ±7), and still falling. All contributions are positive, so the electronic term at 2 K is at most about 143. Between 8 and 15 K the spins of Fe contribute an unseparated amount; the excess entropy over the parent from 2 to 10 K is about 1 J/mol K, against 3.9 to 9.0 available from 0.67 Fe with S = 1/2 to 2. The fitted value also moves between about 240 and 315 with the window. The earlier Fe-doped study saw the same loss and assigned it to spin-glass order [C-002].

With 143, Ca1.5Sr0.5RuO4 (255 per Ru) [C-004] ranks higher, and so does In-doped YMn2Zn20 (C/T up to 280, though part of that peak belongs to its own spin glass) [C-003]; both compounds are in the paper's own reference list. The ranking per formula unit also flatters a compound with 17 metal ions: even 312 is 18 mJ/K² per mole of metal ions, against 210 for LiV2O4. The mass of 45 m0 takes γ = 312 and a one-band Hall density in a multiband metal.

*Resolution:* heat capacity to 0.1 K at 0 and 9 T with a nonmagnetic reference. If the authors hold that a heavy state exists above Tf and is destroyed by freezing, that has to be argued and tested, and it is a different claim.

#### I-2: Pairing by spin fluctuations is not tested (E-01)

The abstract says the superconductivity is "likely mediated by the intrinsic spin fluctuations". Nothing in the paper measures spin fluctuations or the gap. The indirect arguments do not carry it: the Uemura plot uses a one-band estimate (B-11), the upper critical field passes the Pauli limit only in one extrapolation (D-05), and the origin of the weak ferromagnetism is open (C-02, C-06). Fe moments suppress Tc, as pair breaking would. Elsewhere the evidence is split: ref. 17 reports nodes [C-011], ref. 45 reports "multigap nodeless superconductivity" [C-010]. The paper cites both and mentions neither gap result.

*Resolution:* NMR relaxation against x and pressure compared with Tc, and a gap probe on the same crystals; or wording that leaves the mechanism open.

### 3.2 Major

#### I-3: Electrons and spins are not separated in the doped crystals (B-04, E-02)

C/T at 2 K does rise with Fe, to 195, 211 and 190 mJ/mol K² at x = 0.27, 0.34 and 0.48, then falls to 143 at 0.67. All these crystals are in or near a spin-glass state at 2 K, which has its own T-linear heat capacity [C-007]. The increase is real and its electronic share is unknown. "Possible heavy-fermion features" is fair as a question for the parent. For the doped crystals the data are explained by a moderately correlated metal with a spin glass in it.

*Resolution:* as for I-1, with a Wilson ratio and a T² resistivity coefficient.

#### I-4: The Kondo and coherence readings (B-07, B-09)

The upturn at x = 0.27 is 1.7% over half a decade. The SI excludes a −√T law by pointing to Fig. S7c, which is a plot against ln T. Digitised data follow −√T at least as well (rms 0.058 against 0.099 μΩ cm from 10 to 25 K). The 2011 study found such minima in crystals doped with nonmagnetic elements [C-002]. A field of 5 T lowers the resistivity at x = 0.27 by 0.4%, which suggests a part from Fe moments but does not single out Kondo scattering. The maximum at 7 K, called a coherence temperature, lies above Tf = 2.7 K, where dilute spin-glass alloys show a maximum from competing Kondo and RKKY effects [C-006].

*Resolution:* a nonmagnetic control dopant, residuals for both laws, and resistivity below 7 K in high field tested for T².

#### I-5: The weak ferromagnetism does not fade with Fe, and its origin is open (C-02, C-04, C-05, C-06)

Fig. 3f divides each curve by its value at 2000 Oe. The SI gives emu/g. The ferromagnetic step at 300 K, read from the SI, is:

| x | Step (10⁻⁴ emu/g) | Relative to x = 0 | Equivalent metallic Fe (ppm by mass) |
|---|---|---|---|
| 0 | 3.1 | 1 | 1.4 |
| 0.10 | 150 | 48 | 69 |
| 0.27 | 78 | 25 | 36 |
| 0.34 | 9 | 3 | 4 |
| 0.48 | 25 | 8 | 12 |
| 0.67 | 5 | 1.6 | 2 |

The 300 K loops at 0.34 and 0.48 are visibly open (Figs. S11c, S13c). The signal does not weaken gradually and does not vanish at 0.67, so the argument that this "confirms" an intrinsic origin fails. The parent's signal is 1.2 × 10⁻⁴ μB per formula unit. Trace iron at this level is common [C-008], is allowed by 99.99% elements and is invisible to XRD and EDX. The abstract's "here we report" also repeats a result of ref. 19 [C-001].

*Resolution:* XMCD at the Rh edge or muon spin rotation, and absolute moments for several crystals of each composition.

#### I-6: The topological indices, and the flat topological band as the cause of γ (A-05, A-06)

Weak indices (011) single out one cubic axis. In Pm-3m the three axes are equivalent, so only (000) or (111) can occur. A Z2 index also needs a gap [C-005], while the same paragraph calls the compound an enforced semimetal. The threefold enhancement of γ over DFT holds, but DFT already includes the flat bands, so they do not explain the excess.

*Resolution:* parity eigenvalues for a stated band manifold; band-resolved masses.

#### I-7: Local moments from correlations (A-08)

DFT+U needs U near 6 eV for a moment of 0.1 μB. A computed value for SrRhO3 is 2.86 eV [C-009], where the paper's curve gives zero; that is a guide from an oxide, not a value for this sulfide. The result does not support correlation-driven moments unless such a large U is justified.

*Resolution:* a computed U for Rh17S15.

#### I-8: Bulk superconductivity under pressure (D-04)

Upper critical field and I-V curves are transport measurements. One continuous path would give both. The superconducting transition itself is not in doubt.

*Resolution:* ac susceptibility in the cell, or the words "zero-resistance superconductivity".

#### I-9: Earlier work on Fe-doped Rh17S15 (C-10)

The introduction says that the effect of magnetic doping on the superconductivity and ferromagnetism is not evident from previous studies. A 2011 study of substituted Rh17S15 reported for an Fe-doped crystal no superconductivity to 1.5 K, spin-glass freezing and a fitted γ of 223 mJ/mol K² [C-002]. It is not cited. What is new here is the composition series, the 300 K magnetisation and the high-pressure data.

*Resolution:* cite and compare.

## 4. Minor and cosmetic points

- Composition: EPMA results and the uncertainty on x are not given (A-01). XRD limits foreign phases to its own detection level (A-02).
- The logarithm at x = 0.27 is not "clear-cut" (B-06). Negative MR is strongest where there is no upturn (B-08).
- λ is computed from Tc, so it follows Tc by construction (B-10).
- x = 0.67 has no Tc and cannot sit on the Uemura plot (B-11).
- MOKE is uncalibrated and sees the surface (C-03). Competing exchange is assumed (C-08). Cubic symmetry does not exclude frustration (C-09). The Curie-Weiss rise has other possible origins (C-11).
- The 9.9 T at 121.92 GPa is one extrapolation; a standard alternative gives about 7.6 T, with a factor whose source was not read (D-05; C-017, unverified). No diffraction was done on doped crystals under pressure (D-06). "Insulating" describes a rise of at most about 15% (D-07).
- The outlook on a new paradigm rests on results that are not shown (E-03).
- Labels: Fig. 3 caption calls panel d "f"; Fig. 3f has x = 0.09 for 0.10; the DFT+U moment is Fig. S18, not S17 (p. 12); 85.57 and 85.75 GPa, 121.92 and 121.91 GPa both occur; x = 0.48 is missing from the list of crystals with negative MR (p. 7); the text gives a rotation angle where Fig. 3g plots intensity.

## 6. References

The records of 59 of the 61 references with a DOI agree. References 43 and 56 print the first author's name wrongly; four lack page numbers. No notices were found. Of the references read, 17, 19, 22 and 45 say what the sentences citing them say, and ref. 8 supports its use in part. Refs. 9 and 46 could not be opened, and their numbers were confirmed through later papers. The main gap is one of omission: the 2011 doping study, and the gap results of refs. 17 and 45.

## 7. Methods

Sound: crystal growth and structure, the raw transport and heat-capacity data, the holder correction in magnetometry, the spin-glass identification, and zero-resistance measurements at over 100 GPa. Gaps: separation of magnetic from electronic heat capacity; normalised magnetisation used to judge a trend; no test for ppm-level iron; one-band formulas in a multiband metal; unexplained error bars; one crystal per composition; topological indices that conflict with the crystal symmetry.

## 8. What would settle the open questions

1. **Smallest set for the Critical findings:** (a) heat capacity of x = 0.67 to 0.1 K at 0 and 9 T with a lattice reference (I-1); (b) NMR relaxation against x and pressure with a gap probe (I-2). Rewording can settle (b) without new data.
2. Rh-edge XMCD or muon spin rotation on the parent and x = 0.67 (I-5).
3. The 300 K data in emu/g for several crystals per composition (I-5).
4. A crystal with a nonmagnetic dopant at x = 0.27 (I-4).
5. Diffraction and ac susceptibility on x = 0.67 between 60 and 120 GPa (I-8, D-06).
6. Parity eigenvalues and a computed U (I-6, I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: γ enhanced by a flat topological band and many-body correlations | established in part |
| B-02: γ reaches 312 mJ/mol K² | contradicted |
| B-03: second only to LiV2O4 | contradicted |
| B-04: Fe further enhances γ and the masses | established in part |
| C-02: novel ferromagnetism in Rh17S15 | established in part |
| C-05: ferromagnetism tuned by Fe | established in part |
| C-07: spin-glass ground state | established |
| D-02: suppressed, then reentrant superconductivity | established |
| E-01: superconductivity likely mediated by spin fluctuations | not established |
| E-02: unusual magnetic states and possible heavy-fermion features | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | composition checked by EDX and EPMA | 1 | Partially Supported | Minor | High |
| A-02 | no impurity phases | 2 | Partially Supported | Minor | High |
| A-03 | flat bands and van Hove singularities | 1 | Supported | none | High |
| A-04 | measured γ is three times the band value | 2 | Supported | none | High |
| A-05 | strong topological phase with indices (1; 011) | 3 | Contradicted | Major | High |
| A-06 | origin of the enhanced γ (headline) | 2 | Partially Supported | Major | High |
| A-07 | moment appears for U of 5 eV or more | 1 | Supported | none | High |
| A-08 | DFT+U said to prove correlation-driven moments | 2 | Unsupported | Major | Medium |
| B-01 | γ of pristine Rh17S15 | 1 | Supported | none | High |
| B-02 | γ reaches 312 at x = 0.67 (headline) | 3 | Contradicted | Critical | High |
| B-03 | second only to LiV2O4 (headline) | 3 | Contradicted | Critical | High |
| B-04 | Fe doping enhances γ and the masses (headline) | 2 | Partially Supported | Major | High |
| B-05 | effective mass of 45 m0 | 2 | Unsupported | Major | High |
| B-06 | logarithmic upturn at x = 0.27 | 2 | Partially Supported | Minor | High |
| B-07 | disorder mechanisms excluded | 2 | Unsupported | Major | High |
| B-08 | magnetoresistance supports Kondo scattering | 2 | Unsupported | Minor | High |
| B-09 | coherence temperature of 7 K | 3 | Unsupported | Major | High |
| B-10 | λ follows Tc | 1 | Partially Supported | Minor | High |
| B-11 | position on the Uemura plot | 2 | Contradicted | Minor | High |
| C-01 | hysteresis at 300 K in pristine Rh17S15 | 1 | Supported | none | High |
| C-02 | novel ferromagnetism in Rh17S15 (headline) | 3 | Partially Supported | Major | High |
| C-03 | Kerr effect corroborates the ferromagnetism | 2 | Partially Supported | Minor | Medium |
| C-04 | room-temperature ferromagnetism fades with x | 2 | Contradicted | Major | High |
| C-05 | ferromagnetism tuned by Fe (headline) | 2 | Partially Supported | Major | High |
| C-06 | doping dependence proves intrinsic ferromagnetism | 3 | Unsupported | Major | High |
| C-07 | spin-glass ground state (headline) | 2 | Supported | none | High |
| C-08 | competing exchange as the cause | 2 | Partially Supported | Minor | High |
| C-09 | cubic structure excludes frustration | 2 | Unsupported | Minor | High |
| C-10 | effect of magnetic doping said to be unknown | 2 | Partially Supported | Major | High |
| C-11 | Curie-Weiss rise as proof of local moments | 2 | Partially Supported | Minor | Medium |
| D-01 | no superconductivity at x = 0.67 | 1 | Supported | none | High |
| D-02 | suppressed, then reentrant superconductivity (headline) | 2 | Supported | none | High |
| D-03 | zero resistance and rising Tc | 2 | Supported | none | High |
| D-04 | bulk superconductivity under pressure | 2 | Unsupported | Major | High |
| D-05 | upper critical field above the Pauli limit | 2 | Unsupported | Minor | Medium |
| D-06 | structural transition ruled out | 2 | Partially Supported | Minor | High |
| D-07 | insulating behaviour between P1 and P2 | 2 | Partially Supported | Minor | High |
| E-01 | superconductivity mediated by spin fluctuations (headline) | 3 | Unsupported | Critical | Medium |
| E-02 | possible heavy-fermion features (headline) | 3 | Partially Supported | Major | High |
| E-03 | a new paradigm | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Xu et al., Pressure-driven reentrant superconductivity in the heavy d-electron superconductor Rh17S15 with weak ferromagnetism in the normal state, Phys. Rev. B 111, L161113 (2025) | full_text | confirmed |
| C-002 | H. R. Naren, A. Thamizhavel, S. Ramakrishnan, The effect of chemical substitution in Rh17S15, J. Phys.: Condens. Matter 23, 055601 (2011) | full_text | confirmed |
| C-003 | Y. Okamoto et al., Itinerant-Electron Magnet of the Pyrochlore Lattice: Indium-Doped YMn2Zn20, J. Phys. Soc. Jpn. 79, 093712 (2010) | full_text | confirmed |
| C-004 | O. Friedt et al., Strongly Enhanced Magnetic Fluctuations in a Heavy-mass Layered Ruthenate, arXiv:cond-mat/0311652 (2003) | full_text | confirmed |
| C-005 | L. Fu and C. L. Kane, Topological insulators with inversion symmetry, Phys. Rev. B 76, 045302 (2007) | full_text | confirmed |
| C-006 | B. Gorshunov et al., Charge Localization due to RKKY Interaction in the Spin Glass AuFe, arXiv:cond-mat/0609547 (2006) | full_text | confirmed |
| C-007 | D. Sherrington, Spin Glasses: a Perspective, arXiv:cond-mat/0512425 (2005) | full_text | confirmed |
| C-008 | M. A. Garcia et al., Sources of experimental errors in the observation of nanoscale magnetism, J. Appl. Phys. 105, 013925 (2009) | full_text | confirmed |
| C-009 | L. Si, P. Liu, C. Franchini, Evolution of the Coulomb interactions in correlated transition-metal perovskite oxides from the constrained random phase approximation, arXiv:2408.10440 (2024) | full_text | confirmed |
| C-010 | J. Y. Nie et al., Superconducting gap structure of the miassite Rh17S15: Nodal or nodeless, Phys. Rev. B 111, 174505 (2025) | full_text | confirmed |
| C-011 | H. Kim et al., Nodal superconductivity in miassite Rh17S15, Commun. Mater. 5, 17 (2024) | full_text | confirmed |
| C-012 | H. R. Naren et al., Normal state and superconducting properties of Rh17S15 and Pd17Se15, Supercond. Sci. Technol. 24, 105015 (2011) | abstract | confirmed |
| C-013 | M. Miyazaki, I. Yamauchi, R. Kadono, Quest for the Origin of Heavy Fermion Behavior in d-Electron Systems, arXiv:1604.04049 (2016) | full_text | confirmed |
| C-014 | S. Kondo et al., LiV2O4: A Heavy Fermion Transition Metal Oxide, Phys. Rev. Lett. 78, 3729 (1997) | metadata | unverified |
| C-016 | S. Nakatsuji et al., Heavy-Mass Fermi Liquid near a Ferromagnetic Instability in Layered Ruthenates, Phys. Rev. Lett. 90, 137202 (2003) | metadata | unverified |
| C-017 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and Purity Dependence of the Superconducting Critical Field, Hc2. III, Phys. Rev. 147, 295 (1966) | metadata | unverified |

## Appendix C: Limits of this review

- The supporting information comes from the published open-access version. arXiv carries none. The main text of the two versions agrees in the statements reviewed.
- Heat-capacity, resistivity and magnetisation values were read or digitised from the figures, since the data are not deposited. Reading errors are given with the values.
- Refs. 9 and 46 and the source of the 0.69 factor (C-017) were confirmed as records only. C-012 was read as an abstract.
- The band-structure, Wannier and DFT+U calculations were not repeated.
- C-009 concerns an oxide, C-006 a gold alloy; both are used as comparisons, not as measurements of Rh17S15.
- Most of the 64 references were checked for their record and notices only.
