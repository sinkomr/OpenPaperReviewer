# Review of "Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2611.02804v1 (submitted 2 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22) |
| Review | standard; 2026-12-22 to 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the sources behind every Critical and Contradicted verdict were opened (full text or abstract), but several references of the paper could be checked only at the level of their bibliographic record (Appendix B).

## 1. Summary

The paper reports that in IrMn₃/Py and IrMn₃/Pt bilayers the magnetic and non-magnetic spin Hall effects drive "oscillations" that appear at 300 K and 0.1 mA but not at 10 K, and presents this as a new method of observing oscillations through magnetoresistance. What holds: the films are (100)-textured IrMn₃ with the expected lattice parameter; IrMn₃/Py shows exchange bias that reverses with the cooling field and vanishes between about 350 and 390 K; the Py sample's AMR is ordinary; and in one IrMn₃/Py sample at 300 K and 0.1 mA the DC resistance versus field carries a regular ripple of period ≈ 4.5 kOe and amplitude ≈ 0.2 Ω (E-01). What does not hold: no measurement shows that the ripple is magnetization dynamics, or that it is driven by spin accumulation, spin torque, the MSHE or the NMSHE (F-01, F-05, F-07). The single most important reason is that no time- or frequency-domain measurement, current-polarity reversal, current series or sample without IrMn₃ is reported, while the paper's own numbers (current density of at most ~10⁵–10⁶ A/cm² for any micrometre-scale width, an unpatterned film, a ripple constant from 4 to 70 kOe and the same for field along and across the current) argue against spin-torque oscillation. Magnetoresistive detection of spin-torque oscillations is also long established, so the claim of a new method is contradicted (F-04). The analysis of interfacial antiferromagnetic ordering at 100 K (Fig. 2) uses fixed and unphysical parameters (B-01 to B-07).

**In plain language.** The authors measured how the electrical resistance of very thin metal films changes as a strong magnetic field is swept, and at room temperature they saw a small, regular wiggle. They interpret this wiggle as the magnetization of the film oscillating, driven by spin currents. The measurements show that the wiggle exists in one sample, but not what causes it: the experiments that would distinguish a spin-driven oscillation from an instrumental effect were not done, and several numbers in the paper are hard to reconcile with that interpretation. Electrical detection of such oscillations is also not new.

## 2. What the paper establishes

- **Sample structure.** The IrMn₃ films are (100)-textured on MgO, with a = 0.377 nm matching published IrMn₃ values (A-01, A-02). The XRR thickness calibration is a sound practice.
- **Exchange bias.** The IrMn₃(10 nm)/Py(6 nm) bilayer has an exchange bias of 62.6 Oe at 10 K that changes sign with the cooling field (A-05), decreases monotonically with temperature and vanishes between about 350 and 390 K (A-06, in narrower form); a few-Oe bias at 300 K is indicated by Fig. 2(c) (A-04, in narrower form). The arithmetic of E_k = M_S d_FM H_EB = 2.9 × 10⁻² erg/cm² is correct (B-05).
- **Transport baseline.** Contacts are ohmic to 0.16 mA (C-01). At 10 K and 0.1 mA, R(H) and R(angle) of IrMn₃/Py are smooth (C-03), with a 1.8% cos² AMR of the Py layer (C-06). The Pt sample's angular MR is about 1700 times smaller (C-05, after correcting swapped labels).
- **The ripple.** In one IrMn₃/Py sample at 300 K and 0.1 mA, R(H) from 0 to 70 kOe carries a regular ripple of period 4.5 ± 0.5 kOe and peak-to-peak 0.15–0.2 Ω, visible in the measured points and the same for field along [001], [011] and [010] (E-01, E-03). This is a genuine, reproducible-within-the-sweep feature of the data shown, and it deserves explanation.
- **Cited literature used correctly.** The spin Hall angle of up to ~0.35 in (001) IrMn₃ (G-01), the anisotropy of about 10 meV per formula unit of L1₂ IrMn₃ (G-02, from the preprint of Ref. [2], opened in Phase 7) and the existence of the MSHE in Mn₃Sn (G-03, in part) are correctly taken from their sources.
- **Stated limits.** The paper itself states that its current sweep and device geometry do not allow a critical current density or the scaling of oscillation frequency and amplitude with current to be determined (p. 14).

## 3. Main problems

### 3.1 Critical

#### I-1: The ripple is not shown to be spin-torque-driven magnetization dynamics, nor to come from the MSHE or NMSHE (F-01, F-03, F-05, F-07, F-08, F-09)

The paper's central claims are that the NMSHE and MSHE "exhibit oscillations" (Abstract), that the MSHE drives the Py signal and the NMSHE the Pt signal (Conclusion), and that spin accumulation and spin torque cause "sustained oscillations of the interfacial magnetization" (Conclusion). The evidence is the DC resistance versus field of one sample per material at 300 K and 0.1 mA (Fig. 6) and a schematic (Fig. 5).

- No dynamics are measured: no microwave spectrum, time trace, frequency or linewidth (Topic 4). Established spin-torque and spin Hall oscillators are identified by such measurements [C-001, C-002, C-004].
- The device is a film with two contacts and no stated dimensions (Fig. 3a). For any width of 1 µm or more, 0.1 mA gives J ≤ 6 × 10⁵ A/cm², against reported requirements of below 10⁷ A/cm² (nanopillars) to 10⁸–10⁹ A/cm² (nanocontacts), and uniform spin-Hall torque on micrometre-sized films did not produce auto-oscillation [C-001] (Topic 3).
- A 0.2 Ω time-averaged AMR change out of a 4.6 Ω AMR would need a ~17° precession cone over the whole film, sustained from 4 to 70 kOe, while the threshold of the linear mode rises with field [C-001] (F-07). The same source gives a roughly constant threshold for the spin-wave bullet mode, so this point supports the others but does not decide the question alone.
- The ripple is the same for field along and across the current, which conflicts with the angular selection rule of spin-Hall torque, at least for a conventional spin polarization (E-04).
- No current-polarity reversal, no current series on one device, no sample without IrMn₃, and no reversal of the IrMn₃ order (the signature by which the MSHE was identified in Mn₃Sn [C-008]) are reported (Topic 5; F-05). The assignment of MSHE to Py and NMSHE to Pt is by material alone.
- The surface-spin origin (F-08) rests on the unsupported interface analysis (I-5), and the claim of control by spin Hall effects (F-09) on no parameter being varied on one device.
- Ordinary alternatives are not excluded: a time-periodic instrumental or thermal effect mapped onto field by a constant sweep rate (a 4.5 kOe period corresponds to 45–450 s at 10–100 Oe/s; speculation, since the sweep rate is not given), or a sample- or run-specific artefact.

The abstract's "pioneering nature of this phenomenon" (F-03) falls with F-01.

*What would resolve it:* a spectrum-analyser measurement of the device voltage under DC current, showing a peak that follows the field, appears above a current threshold for one current polarity, and is absent in a film without IrMn₃; R(H) at several sweep rates; and the ripple after opposite field cooling of the IrMn₃.

#### I-2: Magnetoresistive observation of oscillations is not a new method (F-04)

The Conclusion states "we demonstrate a new method for observing oscillations based on magnetoresistance measurements". Electrical detection of current-driven magnetization oscillations through GMR, TMR and AMR has been the standard technique since 2003 [C-002], including spin-Hall-driven oscillations read out through an MTJ [C-004] and spin Hall nano-oscillators that "must however rely on the smaller anisotropic magnetoresistance (AMR) effect" [C-001]. The paper cites none of this work. The narrower reading, that a DC resistance-versus-field sweep is a new way to observe oscillations, would be new only if it were shown to detect oscillations, which it is not (I-1).

*What would resolve it:* a discussion of prior art and a side-by-side comparison of the DC-sweep signal with microwave detection on the same device.

### 3.2 Major

#### I-3: The Pt-sample "oscillations" and the Py/Pt comparison (E-02, F-02)

The Pt sample shows irregular excursions of 0.005–0.01 Ω (2 × 10⁻⁵ of R) on a small positive MR (Fig. 6d–f). No noise floor, repeat sweep or zero-current measurement at 300 K is given; the only noise estimate is at 10 K (Fig. 3f). Excursions of this size correspond to temperature drift of order 0.02 K for a metallic film (estimate). They also exceed the sample's whole 10 K AMR (≈ 0.004 Ω), so an AMR read-out of magnetization motion would need a larger AMR at 300 K than at 10 K (E-05). The abstract's statement that the oscillations are "strongly influenced by the magnetic properties at the interface" rests on comparing two samples that differ in far more than the interface, notably in containing a ferromagnet with ~1700 times larger AMR. Only the narrower statement holds, that the R(H) features depend on the adjacent layer.

*What would resolve it:* repeated 300 K sweeps of the Pt sample with a zero-current noise floor; an interface series (IrMn₃/Cu(t)/Py) and an MgO/Py/Ti reference.

#### I-4: Current dependence (F-06)

"The intensity of the oscillations is found to scale with the applied DC current" (Conclusion) rests on two currents: 0.05 mA (Fig. 4e, no ripple visible) and 0.1 mA (Fig. 6, ripple). Fig. 4(e) is plotted on an axis about five times coarser than Fig. 6, on which a 0.2 Ω ripple would span about 3 pixels, less than a marker, so even its absence at 0.05 mA is not shown. The 300 K resistances of the Py samples in the two figures differ (≈ 570 versus ≈ 510 Ω), so current is confounded with sample. The supporting observations at 0.05 mA are ordinary: the "non-linear behavior" at the orange arrow is a low-field magnetization-rotation point (D-02), and the "distinct shifts" of Fig. 4(f) equal the field-linear magnon-type MR of Fig. 4(e) within 0.5 Ω [C-011] (D-03). The paper's own p. 14 says that "a systematic current-dependent study would be required to establish ... the scaling of oscillation frequency and amplitude with IDC", contradicting its Conclusion. The narrower statement that stands: the 0.1 mA data show a ripple; none is visible in the coarser 0.05 mA plot, apparently of another sample.

*What would resolve it:* ripple amplitude versus current, both polarities, on one device.

#### I-5: Interfacial antiferromagnetic ordering at 100 K is not shown (B-01, B-02, B-03, B-07)

The claim that interfacial Mn moments order antiferromagnetically below 100 K rests on a value T_N = 100 K taken from Ref. [31], whose preprint (read in full) contains no such value [C-009], and on fits in Fig. 2(d). The listed "reported values of β" for Heisenberg classes (9/2, 2, 3, 3/2, 5/2) are not critical exponents; the 3D Heisenberg β is 0.3689 [C-005]. With β = 2 and T_N = 100 K fixed, the model gives 1 − m = 1.0 at 100 K against data of 0.81 (and the caption's sign gives 3.0); the plotted line leaves the frame at 64 K, so the stated "good fit ... close to 100 K" is contradicted by the figure. The reduced magnetization plotted is not defined, and its 86% drop by 300 K is about twenty times the drop of Py's saturation magnetization given by the paper's own Ref. [36] [C-006]. No probe of the interfacial Mn moments is reported.

*What would resolve it:* the definition of M(T); fits with free T_N and β and their uncertainties; an element-resolved or scattering measurement of interfacial Mn between 10 and 150 K.

#### I-6: The non-collinear (L1₂) order of the films is not shown (A-03)

The title and abstract rely on "non-collinear IrMn3" with triangular order. Only chemically ordered L1₂ IrMn₃ has the triangular structure; disordered fcc IrMn₃ has a different one, and the two have nearly the same lattice parameter [C-007]. The XRD scan (Fig. 1b) starts at 2θ = 30°, above the (100) superlattice reflection (≈ 23.6°), and no magnetic-structure probe is reported.

*What would resolve it:* an XRD scan over the superlattice reflections, with an order parameter.

## 4. Minor and cosmetic points

- ΔR values for Pt (6.59 Ω) and Py (0.0039 Ω) are assigned to the wrong samples on p. 9; the ratio is right (C-05, Cosmetic).
- H_C at 10 K is given as −125 Oe; Fig. 2(a) and the paper's definition give |H_C| ≈ 168 Oe (A-07).
- The stability energy is printed as 28.7 × 10⁻⁷ erg/K; Fig. 2(d) and E_in are consistent only with E ≈ 2.9 × 10⁻¹⁵ erg (E/k_B ≈ 21 K). The area 2.25 × 10⁻¹³ cm² is unexplained, making E_in and its comparison with E_k uninformative; a 21 K barrier is also far below what stability up to 380 K requires (B-04, B-05).
- The Bloch-law fit with n = 0.06 matches the plateau but not the 50 K point and is not a Bloch law (B-06).
- Room-temperature exchange bias (a few Oe) is below the resolution of Fig. 1(e); T_B = 380 K has no uncertainty and is not a measured point; the ±70 kOe field-cooled shifts differ in magnitude (+62 versus −29 Oe), which may point to an uncorrected magnet offset (A-04, A-05, A-06).
- The transport exchange-bias line in Fig. 3(b) (−68 Oe) does not mark the centre of the R(H) features (−31 ± 15 Oe) (C-02).
- The attribution of the strong exchange coupling at 10 K as the reason for no oscillation (C-04), of the Pt-sample MR to IrMn₃ surface spins or proximity-polarized Pt (C-07), and of an NMSHE contribution to it (C-08), is asserted; spin Hall MR is not considered.
- Figs. 4(a), 4(b) are described as temperature dependences but are single-temperature loops (D-01); the Fig. 4 caption gives "0–8.5 kOe" for 0–85 kOe axes; p. 8 cites "the inset of Fig. 2(b)" for the V–I data in Fig. 3(b).
- The direction independence of the ripple (E-04) and the reason the Pt ripple is irregular (E-05) are interpreted without test.
- G-04 is too vague to test and cites a neutron-reflectometry paper.
- The reference list has five duplicated entries and several mismatched records (wrong titles for [3], [15], [29], [30], [45]; wrong authors for [13]; [38] not found as cited; wrong volume, page or article numbers for [2], [4], [14]/[23], [31], [33], [34]). Several references are cited for statements outside their subject by title ([17], [18], [19], [35], [38], [39], [40], [41], [43], [45], [46], [47]); these were checked only at record level.

## 6. References

- **[2] Szunyogh et al. (PRB 2009)**, preprint full text (opened in Phase 7): supports; K_eff = 10.42 meV per L1₂ unit cell, one formula unit.
- **[8] Kimata et al. (Nature 2019)**, abstract: supports in part. A publisher correction (Nature 566, E4 (2019)) is on record and was not opened. It establishes the MSHE in Mn₃Sn, identified by a sign change when the magnetic order is reversed; it does not concern IrMn₃, and the paper does not apply its test.
- **[31] Holanda (Appl. Phys. A 2025)**, preprint full text: does not support. It contains no ordering temperature; the published version was not reached.
- **[32] Tsunoda et al. (APL 2004)**, abstract: could not access the point; the abstract concerns annealing-enhanced exchange anisotropy, not a critical exponent.
- **[20]/[35] Mendes et al. (PRB 2021)**, record only: could not access; the title concerns Rashba–Edelstein MR in two-dimensional materials.
- **[4] Kohn et al. (Sci. Rep. 2013)**, full text: supports its citation, and shows that the lattice parameter cannot distinguish ordered from disordered IrMn₃.
- **[36] Argyle and Charap (JAP 1964)**, abstract: supports in part; it gives a T^{3/2} law for Py with a small coefficient, not n = 0.06 or validity to 85% of T_C.
- Sources brought in by the review: Chen et al. (Proc. IEEE 2016) full text [C-001]; Campostrini et al. (2002) full text [C-005]; Kiselev et al. (2003), Demidov et al. (2012), Liu et al. (2012), Nguyen et al. (2011), abstracts [C-002 to C-004, C-011]. Each supports the statement for which it is used.

## 7. Methods

- **Growth and structure (Topic 1):** texture and lattice parameter sound; chemical order not shown.
- **Magnetometry (Topic 2):** both cooling signs and a full temperature series are good practice; extraction, uncertainties, field-offset correction and the definition of M(T) are missing, and the fits use fixed or unphysical parameters.
- **Geometry and current density (Topic 3):** not stated; J ≤ 6 × 10⁵ A/cm² for widths of 1 µm or more at 0.1 mA (sweep table in `05_methods.md`); Joule heating ≈ 5 µW, negligible.
- **Detection (Topic 4):** three field directions and angular scans are sound and identify the AMR and magnon-type MR; DC R(H) cannot by itself detect GHz dynamics, and sweep rate and sampling are not given.
- **Controls (Topic 5):** no IrMn₃-free film, no current reversal or series, no zero-current noise floor, no reversal of the IrMn₃ order.
- **Processing (Topic 6):** the Fig. 6 line traces are undescribed, but the ripple is visible in the raw points.
- **Consistency (Topic 7):** several mislabelled values and figure references; Figs. 4 and 6 appear to be different Py samples. No duplicated panels were found.
- **Availability (Topic 8):** data on request only.

## 8. What would settle the open questions

Most decisive first. The first three together are the smallest set that would resolve the Critical findings of I-1; I-2 needs only a discussion of prior art.

1. **(Critical set)** A microwave (spectrum-analyser) measurement of the voltage across the Fig. 6 device under DC current, at several fields and currents, for both current polarities.
2. **(Critical set)** R(H) of the same device at two or three field-sweep rates and as a function of time at fixed field, to test for a time-periodic artefact; and the raw data with time stamps and temperature logs.
3. **(Critical set)** The same measurements on MgO/Py/Ti and MgO/Pt/Ti films, and on the IrMn₃/Py device after opposite (−70 kOe) field cooling, to test the role of IrMn₃ and the MSHE sign.
4. Ripple amplitude versus current (0.01–0.2 mA) on one device, and the device's lateral dimensions, giving J.
5. A 300 K noise floor and repeated sweeps of the Pt sample.
6. An XRD scan over the IrMn₃ superlattice reflections.
7. The definition of M(T) in Fig. 2(d), free-parameter fits, and a probe of interfacial Mn order.
8. Corrected values (ΔR labels, H_C, E and its units, area) and reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: periodic ripple in R(H) of IrMn₃/Py at 300 K | established |
| E-02: non-periodic oscillations in IrMn₃/Pt | established in part |
| F-01: NMSHE and MSHE exhibit oscillations as the triangular moments evolve with temperature | not established |
| F-02: oscillations strongly influenced by interface magnetism | established in part |
| F-03: pioneering nature of the phenomenon | not established |
| F-04: new method for observing oscillations based on magnetoresistance | contradicted |
| F-05: MSHE drives Py oscillations; NMSHE dominates in Pt | not established |
| F-06: oscillation intensity scales with DC current | established in part |
| F-07: spin accumulation and spin torque drive sustained oscillations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (100) orientation of the IrMn₃ film | 1 | Supported | none | High |
| A-02 | Lattice parameter 0.377 nm | 1 | Supported | none | High |
| A-03 | Triangular (L1₂) magnetic structure of these films | 2 | Unsupported | Major | Medium |
| A-04 | Exchange bias at room temperature | 1 | Partially Supported | Minor | Medium |
| A-05 | Exchange bias reverses with the cooling field | 1 | Supported | none | High |
| A-06 | Blocking temperature 380 K | 1 | Partially Supported | Minor | Medium |
| A-07 | Coercivity at 10 K | 1 | Contradicted | Minor | High |
| B-01 | Interfacial Mn moments order antiferromagnetically below 100 K | 2 | Unsupported | Major | Medium |
| B-02 | Values of β for Heisenberg universality classes | 1 | Contradicted | Major | High |
| B-03 | The β = 2, T_N = 100 K power law fits near 100 K | 1 | Contradicted | Major | High |
| B-04 | Stability energy and interfacial energy density | 1 | Contradicted | Minor | High |
| B-05 | E_in comparable to E_k = M_S d_FM H_EB | 1 | Partially Supported | Minor | High |
| B-06 | Modified Bloch-law fit with n = 0.06 | 1 | Partially Supported | Minor | High |
| B-07 | Fig. 2(d) reveals antiferromagnetic interfacial behaviour | 2 | Unsupported | Major | Medium |
| C-01 | Ohmic contacts | 1 | Supported | none | High |
| C-02 | Transport exchange-bias shift at 10 K | 1 | Partially Supported | Minor | Medium |
| C-03 | No MSHE-related resistance changes and smooth AMR at 10 K | 1 | Supported | none | High |
| C-04 | Strong exchange coupling suppresses self-oscillation at 10 K | 2 | Unsupported | Minor | Medium |
| C-05 | AMR amplitudes of the two samples | 1 | Contradicted | Cosmetic | High |
| C-06 | The large ΔR comes from permalloy AMR | 1 | Supported | none | High |
| C-07 | AMR of the Pt sample from IrMn₃ surface spins and nearly ferromagnetic Pt | 2 | Unsupported | Minor | Medium |
| C-08 | The NMSHE contributes to the AMR signal | 2 | Unsupported | Minor | Medium |
| D-01 | Figs. 4(a), 4(b) show the temperature dependence of coercivity and H_EB | 1 | Unsupported | Minor | High |
| D-02 | The orange-arrow nonlinearity signals the MSHE approaching threshold | 2 | Unsupported | Minor | Medium |
| D-03 | Field-dependent shifts of the angular curves at 300 K | 2 | Unsupported | Minor | High |
| E-01 | A regular periodic ripple in R(H) of IrMn₃/Py at 300 K | 2 | Supported | none | Medium |
| E-02 | Non-periodic oscillations in IrMn₃/Pt at 300 K | 2 | Partially Supported | Major | Medium |
| E-03 | Ripple independent of field direction | 1 | Supported | none | Medium |
| E-04 | Direction independence shows the mechanism follows the field polarization | 2 | Unsupported | Minor | Medium |
| E-05 | The Pt ripple is irregular because its AMR amplitude is small | 2 | Unsupported | Minor | Medium |
| F-01 | NMSHE and MSHE exhibit oscillations as the triangular moments evolve with temperature | 3 | Unsupported | Critical | Medium |
| F-02 | The oscillations are strongly influenced by the interface magnetism | 2 | Partially Supported | Major | Medium |
| F-03 | The pioneering nature of the phenomenon | 3 | Unsupported | Critical | Medium |
| F-04 | A new method for observing oscillations based on magnetoresistance | 3 | Contradicted | Critical | Medium |
| F-05 | MSHE drives the Py oscillations; NMSHE dominates in Pt | 3 | Unsupported | Critical | Medium |
| F-06 | Oscillation intensity scales with DC current | 2 | Partially Supported | Major | High |
| F-07 | Spin accumulation and spin torques drive sustained oscillations of the interfacial magnetization | 3 | Unsupported | Critical | Medium |
| F-08 | The oscillations originate from uncompensated Mn surface spins | 2 | Unsupported | Major | Medium |
| F-09 | Spin Hall effects provide effective control of the oscillations | 3 | Unsupported | Major | Medium |
| G-01 | Spin Hall angle up to ~0.35 along [001] | 1 | Supported | none | High |
| G-02 | MAE of approximately 10 meV per formula unit | 1 | Supported | none | Medium |
| G-03 | The MSHE as the reactive counterpart of the dissipative spin response | 1 | Partially Supported | Minor | Medium |
| G-04 | Critical currents in antiferromagnets can be lower | 1 | Unsupported | Minor | Low |

Counts: 10 Supported, 9 Partially Supported, 18 Unsupported, 6 Contradicted, 0 Cannot Evaluate (43 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Spin-Torque and Spin-Hall Nano-Oscillators, Proc. IEEE 104, 1919 (2016) | full_text | confirmed |
| C-002 | Kiselev et al., Nature 425, 380 (2003) | abstract | confirmed |
| C-003 | Demidov et al., Nat. Mater. 11, 1028 (2012) | abstract | confirmed |
| C-004 | Liu, Pai, Ralph, Buhrman, PRL 109, 186602 (2012) | abstract | confirmed |
| C-005 | Campostrini et al., PRB 65, 144520 (2002) | full_text | confirmed |
| C-006 | Argyle and Charap, JAP 35, 802 (1964) | abstract | confirmed |
| C-007 | Kohn et al., Sci. Rep. 3, 2412 (2013) | full_text | confirmed |
| C-008 | Kimata et al., Nature 565, 627 (2019) | abstract | confirmed |
| C-009 | Holanda, Appl. Phys. A 131, 440 (2025); arXiv:2411.16708v1 | full_text (preprint) | confirmed |
| C-010 | Tsunoda et al., APL 84, 5222 (2004) | abstract | confirmed |
| C-011 | Nguyen et al., PRL 107, 136605 (2011) | abstract | confirmed |
| C-012 | Zhang et al., Sci. Adv. 2, e1600759 (2016) | abstract | confirmed |
| C-013 | Szunyogh et al., PRB 79, 020403(R) (2009); arXiv:0808.3900v1 | full_text (preprint) | confirmed |
| C-015 | Mendes, Rezende, Holanda, PRB 104, 014408 (2021) | metadata | unverified |
| C-016 | Y. Zhang et al., New J. Phys. 20, 073028 (2018) | metadata | unverified |
| C-017 | Migliorini et al., Nat. Mater. 17, 28 (2018) | metadata | unverified |
| C-018 | Köbler, Hoser, Hupfeld, Physica B 328, 276 (2003) | metadata | unverified |
| C-019 | Xiao and Wang, J. Phys. Chem. A 108, 8605 (2004) | metadata | unverified |
| C-020 | Song, Ge, Wang, J. Phys. Chem. B 109, 22341 (2005) | metadata | unverified |
| C-021 | MacDonald and Tsoi, Phil. Trans. R. Soc. A 369, 3098 (2011) | metadata | unverified |
| C-022 | Oh et al., Nat. Nanotechnol. 11, 878 (2016) | metadata | unverified |
| C-023 | van Driel et al., JAP 88, 975 (2000) | metadata | unverified |
| C-024 | Železný et al., Nat. Phys. 14, 220 (2018) | metadata | unverified |
| C-025 | Zhou, Liu, Chien, PRB 58, R14717 (1998) | metadata | unverified |
| C-026 | Hoffmann et al., PRB 65, 024428 (2001) | metadata | unverified |
| C-027 | Shull and Wilkinson, Rev. Mod. Phys. 25, 100 (1953) | metadata | unverified |
| C-028 | Silva, Degiorgi, Holanda, Adv. Mater. Interfaces 10, 2202143 (2023) (refs [14], [23]) | metadata | unverified |
| C-029 | Hildever et al., J. Mater. Sci. Technol. Res. 11, 68 (2024) (refs [17], [39]) | metadata | unverified |
| C-030 | Hildever et al., Next Materials 4, 100209 (2024) (ref [18]) | metadata | unverified |
| C-031 | Silva et al., J. Supercond. Nov. Magn. 36, 951 (2023) (ref [19]) | metadata | unverified |
| C-032 | Arana et al., PRB 102, 104405 (2020) (ref [22]) | metadata | unverified |
| C-033 | Hatherly et al., JAP 35, 802 (1964) (ref [34]) | metadata | unverified |
| C-034 | Gomonay and Loktev, Low Temp. Phys. 40, 17 (2014) (ref [42]) | metadata | unverified |
| C-035 | Nogués and Schuller, JMMM 192, 203 (1999) (ref [46]) | metadata | unverified |
| C-036 | Berkowitz and Takano, JMMM 200, 552 (1999) (ref [47]) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- Not reached: the full texts of [8], [32], [36] and of the sources C-002 to C-004, C-011 (abstracts only); the published versions of [2] and [31] (preprints read instead); [20]/[35] and most background references (record only). The publisher sites link.springer.com, journals.aps.org and pubs.aip.org refused the requests from this run's network.
- Raw data were not available, so the ripple period and amplitude, and all other plotted values, were read from the embedded figure images (native resolution 167–228 ppi), with the reading uncertainties stated.
- The device geometry is not given, so the current density is bounded by a sweep over plausible widths, not computed.
- The remark on the superconducting magnet's remanent field (P-31) is an unverified judgement; no source was opened for it, and no verdict rests on it.
- Phase 7 (verification) was done by a separate agent with a fresh context and is complete; its log is `07_verification.md`. Sources C-015 to C-036 were checked only at the level of their bibliographic record and remain unverified; no Contradicted verdict or Critical severity rests on them.
