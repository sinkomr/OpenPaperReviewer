# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe$_2$O$_4$"

| | |
|---|---|
| Paper | arXiv:2612.07065, version v1 (4 December 2026) |
| Notices on the paper | none found (arXiv abstract page, opened in this run: https://arxiv.org/abs/2612.07065v1) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial |
| Human check | none |
| Verification | Phase 7 done by a separate agent (fresh context) on 2026-12-17; log in 07_verification.md |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines femtosecond X-ray free-electron-laser and nanosecond synchrotron diffraction with time-resolved second-harmonic generation (SHG) on one epitaxial YbFe2O4 film excited at 1.55 eV, and concludes that the initial polarization response of an electronic ferroelectric is electronically driven, with the lattice following on slower timescales. What holds: the in-plane SHG intensity and the charge-order superlattice intensity drop within about 0.1 to 0.3 ps, at least ten times before the mean c-axis lattice constant begins to shift (not before about 3 ps); the superlattice intensity carries a damped modulation near 1.4 THz; and it keeps falling to a plateau of about -0.6 by 0.4 to 1 ns. What does not: the paper's central comparison, a lattice that peaks and relaxes at about 15 ps against a charge order that melts on its own about 1 ns, is not what its own synchrotron trace shows, where the c-axis shift stays at 88 per cent of its extremum through 1 ns; the slow decay is not separated from heating of the film, though the static temperature scan and the 1-ns lattice shift match a rise of 40 to 50 K; the 1.4-THz mode is assigned to an in-plane ionic shear of the Fe sheets by a frequency analogy and a null whose sensitivity is not calculated, and the claim that the charge order itself does not oscillate rests on a sparse SHG trace; and "polarization", "circumvents the speed limit" and "electronic ferroelectrics" outrun an in-plane SHG intensity on one film. The single most important reason is that the discrimination between electronic, ionic and thermal origins is argued, not measured.

**In plain language.** Shining a short laser pulse on a crystal in which electric polarization comes from an ordered pattern of iron charges changes how that pattern scatters X-rays and light within a fraction of a picosecond. The crystal's overall expansion, which sound waves and heat produce, is much slower. That ordering of events is well shown. The paper goes further and says the fast part is purely electronic, that a vibration follows rather than leads, and that the slower fading of the pattern over a nanosecond comes from charges hopping; the data do not separate these from other explanations such as heating.

## 2. What the paper establishes

- The film is a charge-ordered, polar W-layer film with the expected in-plane axes and symmetry (A-01 to A-03; SI Figs. 1-3).
- The (0 0 9) shift is absent to about 3 ps, peaks near 15 ps in the XFEL trace (-1.1e-3 Å-1; Δc/c = 0.05 per cent, recomputed) and is linear in fluence at that delay (B-01 to B-03, B-06; SI Fig. 6a).
- The in-plane SHG intensity drops by about 25 to 35 per cent within about 0.1 to 0.25 ps and then sits on a plateau near -0.24 to 50 ps (C-01, C-04); the superlattice intensity steps down by 7 to 10 per cent in the same early window and then decays further, to about -0.16 at 50 ps and about -0.6 by 0.4 ns, before recovering over tens of nanoseconds (C-05, C-06).
- A damped modulation of the superlattice intensity of about 0.7-ps period is present in the raw trace and recurs at three fluences (D-01); acoustic modes of the film cannot give 1.4 THz (D-04); (0 0 9) shows no oscillation at the 2 to 3 per cent level (D-06); the Landau shift of the coordinate follows from the stated coupling (D-08); the manganite comparison is accurately described (D-12).
- Done well: alternating pump-on and pump-off referencing, a displayed fit next to the raw trace, a full set of fit channels for (0 0 9), disclosure of minor secondary phases and a twin fraction, a fluence series at single delays, and open statements of what a superlattice intensity cannot distinguish (E-04) and what measurements remain.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The lattice-versus-charge-order hierarchy at 0.1 to 1 ns is not what the figures show, and heating is not excluded (B-07, B-08, E-01, F-02)

Fig. 2d shows the (0 0 9) shift reaching -1.3e-3 Å-1 by about 0.2 ns and still at -1.15e-3 at 1 ns, larger than the XFEL maximum of -1.1e-3 at 15 ps and than the XFEL value of -0.75e-3 at 50 ps (Figs. 2a, 2d). The text says the lattice has "already entered the relaxation regime" (p. 14) and that it peaks "more than an order of magnitude before" the charge order (p. 23); in the synchrotron data the two extremes are within a factor of 2 to 5 of each other and the lattice does not relax before the superlattice plateau. If the two experiments share one excitation, the shift grows again after 50 ps; if they do not (pump at 1° and 15°, spots, repetition rate; Methods pp. 25-26), they cannot be joined into one hierarchy without an absorbed-fluence calibration. Independently, the static scan of SI Fig. 2b puts the room-temperature intensity at about 38 per cent of its low-temperature value falling about 1.3 per cent per kelvin; a change of -0.6 to -0.65 needs 41 to 46 K, and the 1-ns shift of 0.05 per cent then implies an expansion coefficient of 1.2e-5 per kelvin, an ordinary value; a rough energy estimate gives 45 to 150 K (my estimate, assumptions stated in 05_methods.md). The early (15 ps) shift is not thermal in this comparison. The paper makes no such comparison, so "independently" and "the lattice cannot rate-limit" hold for the sub-picosecond step and are not shown for the 0.1 to 1 ns decay. Resolution: absorbed fluence per geometry, an overlapping delay scan, the temperature rise, and ΔI/I and Δq plotted against the static temperature curves.

#### I-2: The mechanism of the slow decay and the polarization picture are inferred without a selective measurement (E-02, E-05)

Interlayer charge hopping is inferred from the superlattice decay continuing while in-plane SHG is on a plateau. But the SHG was measured only to 50 ps, whereas most of the decay is at 0.1 to 1 ns; the cited ref. [25] reports SHG falling as correlation along c is lost (C-001), which predicts the opposite of insensitivity; and heating and homogeneous valence averaging are not excluded. The polarization "rotating toward c with unchanged magnitude" (E-05) comes from the in-plane SHG alone; no out-of-plane component was measured in the film (the bulk LuFe2O4 work, C-002, found the c-axis SHG to increase). Resolution: SHG over 0.1 to 1 ns, out-of-plane SHG, resonant Fe K-edge diffraction or diffuse scattering, as the paper itself lists.

#### I-3: The 1.4-THz mode is not shown to be an in-plane ionic shear that follows the electronic step (C-09, D-05, D-07, D-09, D-13)

The assignment rests on a frequency coincidence with interlayer shear modes of graphite and MoS2 and a THz report on LuFe2O4 whose abstract (C-006) describes an electronic charge-density collective mode at 0.85 to 1.15 THz, below the 1.4 THz seen here; no spectrum or lattice-dynamics value for YbFe2O4 is given (D-05). The exclusion of breathing motion by the (0 0 9) null (D-07) has no structure-factor calculation; my estimate in the D-07 block shows (0 0 9) is second order in antiphase sheet breathing, so a motion that modulates the superlattice by a few per cent could be invisible there. That η does not oscillate rests on SHG being "comparatively insensitive" to the shear (C-09, asserted), yet the SHG trace shows a dip (-0.35 at 0.22 ps) and partial recovery (about -0.25) in the same window as the superlattice's first minimum and recovery, was taken at the onset of saturation and is sampled at 0.2 ps after 0.5 ps. The oscillation starts together with the step (first lobe of +0.04 against a step of -0.067), so "follows" is not testable at 30-fs resolution. The cosine phase does not discriminate the coordinate (D-10). What stands is a damped 1.4-THz oscillation launched with the step. Resolution: resonant diffraction at the Fe K edge at 100-fs resolution; the equilibrium spectrum of the mode; the structure-factor calculation; unsaturated, finely sampled SHG with error bars.

#### I-4: The early step is narrower than "collapse of the polarization within about 100 fs" (C-02, C-03)

The superlattice timescale comes from a step-plus-cosine decomposition whose background time constant, amplitude and robustness are not reported (C-02), and the step is 7 to 10 per cent of the intensity, a tenth of the 1-ns suppression. SHG intensity is the square of the second-order susceptibility, not the polarization; the body text itself says its drop "reflects the partial melting of the same in-plane charge order ... rather than a loss of the polarization as a whole", which the abstract's "directly probes the in-plane polarization" contradicts in strength; no linear-optics control exists for the film (the bulk LuFe2O4 control found below 3 per cent, C-002). Resolution: the fit table with alternative backgrounds, linear reflectivity at the probe wavelengths on this film, and further SHG components.

#### I-5: The overall conclusion and its significance outrun the data (F-01, F-03)

What is shown is that the earliest in-plane response of this film precedes the mean c-axis strain by more than ten times. The abstract's "establish ... driven by electronic processes, with lattice dynamics following on distinct, hierarchical timescales" needs I-1 to I-4. The "circumvents the speed limit" claim is not tested by any switching or comparison, and the paper's own introduction notes that photoexcited carriers already reduce polarization faster than ions move in conventional ferroelectrics (ref. [8]). Resolution: a polarization-reversal or comparative measurement; narrowing the abstract to the in-plane response of this film.

## 4. Minor and cosmetic points

- A-04: the film thickness (about 100 nm), which enters the transit estimate, has no stated method or uncertainty.
- A-05: "deep within the charge-ordered phase" at room temperature; the scan shows about 38 per cent of the low-temperature intensity and extinction near 390 K.
- A-06: no absorption spectrum of the film; the sources place the Fe2+ to Fe3+ charge-transfer peak of LuFe2O4 at about 1.1 eV (C-004) and a peak near 1.5 eV (C-002).
- B-04, B-05: the strain-wave identification rests on an unstated absorption depth and a thickness without uncertainty; the sound velocity of ref. [42] could not be checked (C-005).
- C-07, C-08: "not correlated" is not tested; the superlattice reflects ionic displacement too, as the paper says.
- D-02, D-03, D-10: fit errors are statistical for one model; the Fourier peak is broad and not isolated; the phase does not identify the coordinate.
- E-03, E-04, E-06: the equilibrium high-temperature analogue is thermal and predicts an SHG fall; the preference for a disordered state is labelled as a judgement; the local-dipole picture is inferred.
- F-04: generalization from one film to a family.
- G-02, G-03, G-04, G-06: the probe duration and a cross-correlation for the SHG are not given; linearity was tested at the XFEL at single delays; time zero and the alignment of three experiments are not described. Small inconsistency: the superlattice minimum is about -0.10 in Figs. 2b and 3a and about -0.08 in SI Fig. 7a at the same nominal fluence.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Ref. [25] (full text) supports the Cm assignment, the point-charge values and the decorrelation picture of the equilibrium high-temperature phase, but it reports SHG falling with loss of correlation along c, so it does not support its use for SHG insensitivity (supports in part, C-001). Ref. [22] (full text of the preprint) supports the in-plane SHG suppression and plateau in bulk LuFe2O4, with a reflectance control the film lacks and decay times of 0.12 and 0.29 ps (supports in part, C-002). Ref. [48] (full text of the preprint) supports the statement about the manganite, whose separation was measured by resonant diffraction (supports, C-003). Ref. [53] (full text of the preprint) supports Fe2+ to Fe3+ charge transfer as the lowest excitation, at 1.1 eV (supports in part, C-004). Refs. [46] and [47] were read at abstract level in Phase 7 (the abstracts support the statements the paper cites them for, C-006 and C-007); ref. [42] (abstract only) could not be read in full, so the 5.88 nm/ps value and B-05 stay unverified. All 55 reference records match the reference text on author, year and title once ref. [8] is resolved to its Nature Communications record (the first lookup returned a preprint record with a different first author); two carry Crossref notices (a publisher correction on refs. [31] and [51], reasons not read) and neither supports a claim that is judged here.

## 7. Methods

Time-resolved diffraction: alternating pump-on and pump-off references are sound; the superlattice at the XFEL is a fixed-angle ROI intensity, and the two instruments differ in geometry, spot, repetition rate and analysis (Topic 1). Sample: structure, orientation and charge order are shown with secondary phases disclosed; thickness is asserted (Topic 2). Excitation: no absorbed fluence, penetration depth or temperature-rise estimate; the static temperature dependence is not used (Topic 3). SHG: no linear-optics control on the film, no error bars, coarse sampling, onset of saturation (Topic 4). Oscillation analysis: a displayed fit with raw data, but missing parameters and alternative models (Topic 5). Consistency: numbers recompute (q values, f = 1/T, Δc/c) but Δq at 0.2 ns exceeds the XFEL maximum (Topic 6). One film; no error bars on key traces; data on request (Topics 7-8).

## 8. What would settle the open questions

The smallest set that would resolve the issues, most decisive first:

1. Absorbed fluence per geometry, the temperature rise after thermalisation, and ΔI/I and Δq against the static temperature curves, with a fluence series at 0.1 to 1 ns (I-1, I-2).
2. A delay scan overlapping 20 ps to 500 ps in a single experiment or at one calibrated excitation (I-1).
3. SHG over 0.1 to 1 ns, in the d11 geometry and in an out-of-plane geometry, at an unsaturated fluence with error bars and fine steps, with a linear-reflectivity control on the film (I-2, I-3, I-4).
4. Resonant Fe K-edge diffraction at 100-fs resolution to separate the charge amplitude from the ionic displacement, with calculated structure factors of (0 0 9) and (1/3 1/3 14.5) (I-3).
5. The fit table (τbg, amplitudes, sign, window) with alternative backgrounds, and the equilibrium spectrum of the 1.4-THz mode by Raman, THz or lattice dynamics (I-3, I-4).
6. The text of refs. [42], [46] and [47] and a thickness measurement with uncertainty.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: lattice distortion, an acoustic strain wave, develops over about 15 ps | established |
| B-08: lattice maximum and relaxation by 15 ps, more than an order of magnitude before charge order peaks at 1 ns | established in part |
| C-01: SHG collapses within about 100 fs | established |
| C-02: superlattice reflection collapses within about 100 fs | established in part |
| C-03: SHG directly probes the in-plane polarization | established in part |
| D-13: 1.4-THz oscillation consistent with a phonon that follows, not drives, melting | established in part |
| E-01: superlattice intensity independently decays over about 1 ns | established in part |
| E-02: suggesting charge hopping between the sheets | established in part |
| F-01: initial polarization response electronically driven; lattice follows | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cm symmetry of the film from SHG polarimetry | 1 | Supported | none | Medium |
| A-02 | In-plane axes locked to the substrate | 1 | Supported | none | High |
| A-03 | Polar W-layer structure preserved in the film | 1 | Supported | none | Medium |
| A-04 | Film thickness of about 100 nm | 1 | Unsupported | Minor | Medium |
| A-05 | "Deep within the charge-ordered phase" at room temperature | 1 | Partially Supported | Minor | High |
| A-06 | 1.55-eV pump at the Fe2+ → Fe3+ charge-transfer energy | 2 | Partially Supported | Minor | Medium |
| B-01 | No (0 0 9) shift in the first few picoseconds | 1 | Supported | none | High |
| B-02 | Maximum shift at about 15 ps, then partial recovery (XFEL) | 1 | Supported | none | High |
| B-03 | Δc/c ≈ +0.05% (Δc ≈ +0.012 Å) | 1 | Supported | none | High |
| B-04 | The delayed rise is a strain wave crossing the film | 1 | Partially Supported | Minor | Medium |
| B-05 | 6.7 versus 5.88 nm/ps agreement with LuFe2O4 | 1 | Cannot Evaluate | Minor | Low |
| B-06 | Lattice distortion, an acoustic strain wave, develops over about 15 ps | 2 | Supported | none | Medium |
| B-07 | The (0 0 9) response "has already entered the relaxation regime" at the synchrotron timescales | 1 | Partially Supported | Major | Medium |
| B-08 | The lattice maximum and relaxation precede the charge-order maximum by more than an order of magnitude | 2 | Partially Supported | Major | Medium |
| C-01 | SHG intensity collapses within about 100 fs | 2 | Supported | none | Medium |
| C-02 | The superlattice reflection collapses within about 100 fs | 2 | Partially Supported | Major | Medium |
| C-03 | SHG "directly probes the in-plane polarization" | 2 | Partially Supported | Major | Medium |
| C-04 | SHG settles into a constant plateau | 1 | Supported | none | Medium |
| C-05 | The superlattice reflection keeps decaying over tens of picoseconds | 1 | Supported | none | High |
| C-06 | Maximum suppression at about 1 ns, then slow recovery | 1 | Supported | none | Medium |
| C-07 | Charge-order and lattice responses are "not correlated with one another" | 2 | Partially Supported | Minor | Medium |
| C-08 | The superlattice intensity as a probe of the degree of charge order η | 2 | Partially Supported | Minor | Medium |
| C-09 | SHG is "comparatively insensitive" to the sheet shear u_IS | 2 | Unsupported | Major | Medium |
| D-01 | A damped coherent oscillation in the superlattice residual | 2 | Supported | none | Medium |
| D-02 | Fit values T = 715.9 ± 13.2 fs, τ = 411.8 ± 29.3 fs, φ = 26.6 ± 4.6° | 1 | Partially Supported | Minor | Medium |
| D-03 | A "single, well-defined" ~1.4-THz line in the Fourier transform | 1 | Partially Supported | Minor | Medium |
| D-04 | Acoustic-branch deformations cannot account for 1.4 THz | 1 | Supported | none | High |
| D-05 | Assignment as an in-plane anti-phase shear of the Fe sheets | 2 | Unsupported | Major | Medium |
| D-06 | No oscillation, intensity change or width change in (0 0 9) | 1 | Supported | none | Medium |
| D-07 | The (0 0 9) null "excludes breathing-type motion" and identifies in-plane shear | 2 | Unsupported | Major | Medium |
| D-08 | Shift of the equilibrium of u_IS after η collapses | 1 | Supported | none | High |
| D-09 | The oscillation reflects u_IS alone, with no oscillation of η | 2 | Unsupported | Major | Medium |
| D-10 | A cosine phase is "independent support for the displacive assignment" | 2 | Partially Supported | Minor | Medium |
| D-11 | A collective charge-density excitation at 0.85 to 1.15 THz in LuFe2O4 (ref. [46]) | 1 | Supported | none | Medium |
| D-12 | A comparable separation in a manganite (ref. [48]) | 1 | Supported | none | High |
| D-13 | A ~1.4 THz oscillation consistent with a phonon that follows, not drives, charge-order melting | 2 | Partially Supported | Major | Medium |
| E-01 | The superlattice intensity "continues to independently decay" over about 1 ns | 2 | Partially Supported | Major | Medium |
| E-02 | "Suggesting charge hopping" between the two sheets of each bilayer | 2 | Partially Supported | Major | Medium |
| E-03 | The equilibrium high-temperature phase as an analogue (ref. [25]) | 1 | Partially Supported | Minor | Medium |
| E-04 | Disordered arrangement preferred over homogeneous Fe2.5+ | 2 | Partially Supported | Minor | Medium |
| E-05 | The polarization rotates toward c with magnitude largely unchanged | 2 | Unsupported | Major | Medium |
| E-06 | Orientational cancellation rather than disappearance of local dipoles | 2 | Unsupported | Minor | Medium |
| F-01 | The initial polarization response is driven by electronic processes, lattice dynamics follow | 3 | Partially Supported | Major | Medium |
| F-02 | The lattice cannot rate-limit charge-order melting | 2 | Partially Supported | Major | Medium |
| F-03 | An electronic ferroelectric can circumvent the speed limit of displacive ferroelectrics | 3 | Unsupported | Major | Medium |
| F-04 | A template across the family of electronic ferroelectrics | 3 | Unsupported | Minor | High |
| G-01 | XFEL response limited by the 30-fs pump | 1 | Supported | none | Medium |
| G-02 | SHG response limited by the 100-fs pump pulse | 1 | Partially Supported | Minor | Medium |
| G-03 | Linear amplitude and unchanged dynamics with fluence | 1 | Partially Supported | Minor | High |
| G-04 | The linear-response conclusion "applies equally" to the synchrotron data | 1 | Partially Supported | Minor | Medium |
| G-05 | The ab-plane SHG saturates above about 3 mJ cm-2 | 1 | Supported | none | Medium |
| G-06 | One "self-consistent time frame" for the charge order, lattice and polarization | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Statuses were set in Phase 7. Full records and quotations are in citations.json.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fujiwara et al., Sci. Rep. 11, 4277 (2021), doi:10.1038/s41598-021-83655-6 (the paper's ref. 25) | full_text | confirmed |
| C-002 | Yu et al., Phys. Rev. Mater. 8, 064402 (2024), doi:10.1103/PhysRevMaterials.8.064402; read as arXiv:2405.06243 (ref. 22) | full_text | confirmed |
| C-003 | Rettig et al., Phys. Rev. B 99, 134302 (2019), doi:10.1103/PhysRevB.99.134302; read as arXiv:1808.00697 (ref. 48) | full_text | confirmed |
| C-004 | Xu et al., Phys. Rev. Lett. 101, 227602 (2008), doi:10.1103/PhysRevLett.101.227602; read as arXiv:0809.4483 (ref. 53) | full_text | confirmed |
| C-005 | Lee et al., Appl. Phys. Lett. 107, 042906 (2015), doi:10.1063/1.4927739 (ref. 42) | abstract | unverified |
| C-006 | Liu et al., Phys. Status Solidi RRL 11, 1700177 (2017), doi:10.1002/pssr.201700177 (ref. 46) | abstract | confirmed |
| C-007 | Zeiger et al., Phys. Rev. B 45, 768 (1992), doi:10.1103/PhysRevB.45.768 (ref. 47) | abstract | confirmed |
| C-008 | Stevens, Kuhl, Merlin, Phys. Rev. B 65, 144304 (2002), doi:10.1103/PhysRevB.65.144304 | abstract | confirmed |
| C-009 | Schick et al., Struct. Dyn. 1, 064501 (2014), doi:10.1063/1.4901228 | abstract | confirmed |
| C-010 | Thomsen et al., Phys. Rev. B 34, 4129 (1986), doi:10.1103/PhysRevB.34.4129 | abstract | confirmed |
| C-011 | Shen, Nature 337, 519 (1989), doi:10.1038/337519a0 | metadata | unverified |
| C-012 | Merlin, Solid State Commun. 102, 207 (1997), doi:10.1016/S0038-1098(96)00721-1 | metadata | unverified |
| C-013 | Buzzi et al., Nat. Rev. Mater. 3, 299 (2018), doi:10.1038/s41578-018-0024-9 | full_text | removed |
| C-014 | Wilkinson et al., The FAIR Guiding Principles, Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 (replaces the lumped "core-card benchmarks" entry) | abstract | corrected |
| C-015 | Hoang et al., Nat. Commun. 16, 7966 (2025), doi:10.1038/s41467-025-63045-6 (the paper's ref. 8) | abstract | confirmed |
| C-016 | Pizzi et al., ACS Nano 15, 12509 (2021), doi:10.1021/acsnano.0c10672 (ref. 43) | abstract | unverified |
| C-017 | Tan et al., Nat. Mater. 11, 294 (2012), doi:10.1038/nmat3245 (ref. 44) | metadata | unverified |
| C-018 | Zhao et al., Nano Lett. 13, 1007 (2013), doi:10.1021/nl304169w (ref. 45) | abstract | unverified |

## Appendix C: Limits of this review

- Ref. [42] (abstract only) could not be read in full, and refs. [46] and [47] only at abstract level; the hosts of the publishers and repository copies were not reachable from this session. B-05 is therefore Cannot Evaluate, and D-10 and D-05 rest on the paper's own data and logic. The frequencies quoted from refs. [43]-[45] (C-016 to C-018) and the sources C-011 and C-012 were not checked.
- Refs. [22], [48], [53] were read as arXiv preprints, not the published versions.
- The benchmark sources C-008 to C-010 and C-014 were read at abstract level only; they are pointers to standard practice and no verdict rests on them.
- No raw data are available; all numbers read from figures were read from the PDF renderings at 300 dpi or more, with the reading uncertainty stated in 00_extraction.md.
- The thermal estimate in I-1 and Topic 3 is an order-of-magnitude calculation of mine: the absorbed fraction, heat capacity, density (Z = 3) and expansion coefficient are assumptions, none from the paper. It shows consistency, not mechanism.
- The estimate of the sensitivity of (0 0 9) in D-07 assumes symmetric antiphase sheet breathing and ignores Yb and O contributions.
- Everything judged here is in the PDF of v1, which includes the supplementary information; nothing the main text cites was missing.
- Phase 7 (verification) was done by a separate agent in a fresh context; its log is 07_verification.md.
