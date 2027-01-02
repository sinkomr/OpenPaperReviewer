# Review of "Giant universal conductance fluctuations in the antiferromagnetic topological insulator MnBi2Te4"

| | |
|---|---|
| Paper | arXiv:2512.21479, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magnetic-field-dependent conductance fluctuations in two exfoliated MnBi2Te4 Hall bars. The data show reproducible fluctuations at high field, their growth as the segment gets shorter, non-local signals up to about 2 µm, and a clear difference between in-plane and out-of-plane field. The quantitative headlines are weaker than stated. "≈ 20 e²/h" is approached only in one 0.3 µm segment at one field polarity; its other polarity gives about 10 and the other device about 1.5. These are apparently converted δR/R² values for segments shorter than the coherence length, which can exceed e²/h without the segment itself transmitting more. The scaling laws rest on two lengths per device. The coherence length of 500 nm is not derived from a stated formula. The assignment to two-dimensional topological surface states is not isolated from thin-flake geometry.

**In plain language.** Electrons in these small magnetic crystals keep their wave-like "memory" over hundreds of nanometres, which shows up as a repeatable wiggle in the electrical signal as a magnetic field changes. That part is well seen. The paper's very large numbers and its explanation of them are less secure, mainly because of how the numbers are converted and because only two devices and a few lengths were measured.

## 2. What the paper establishes

- Two devices with three segments each, with their dimensions (A-01).
- Fluctuations that repeat between up and down field sweeps above saturation, in all six segments (B-02), and that grow strongly as the segment shortens (B-01). In the antiferromagnetic state they also retrace in most segments (B-03, with the caveat in section 4).
- Sweep-direction dependence in the canted state, consistent with an independent thin-film study (B-04).
- Correlation fields that are small and flat in temperature in the antiferromagnetic (AFM) state, flat above 1 K in the canted state (D-01, D-03), and consistent with its analogy to earlier (Ga,Mn)As work as cited (D-07).
- A strong reduction of the fluctuation amplitude and a longer quasi-period for in-plane field (E-01, E-03).
- Reproducible non-local fluctuations about 200 nm and 2 µm from the current path in device A (F-01).
- Interference structure that persists to 4 K (G-03).

Methods done well: up and down sweeps are overlaid throughout, which tests repeatability at high field; a current-heating series is shown; six segments and two field orientations are given in the supplement; the autocorrelation definition is stated.

## 3. Main problems

### 3.1 Critical

None. Every headline claim that falls short survives in a narrower form.

### 3.2 Major

#### I-1: The giant amplitude holds for one segment at one field polarity, and is a converted quantity (C-01, C-02)

Fig. 2d (inset, 1 K) gives δGrms ≈ 10 e²/h for the 0.3 µm segment of device B and ≈ 1.5 e²/h for the 0.2 µm segment of device A (log-scale reading, about ±30%). Digitized positive-field traces (Fig. S1a,d) agree: about 9 and 1.4 e²/h. At negative field the raw conductance of the device-B segment (Fig. 3c, −15 to −10 T) fluctuates with an rms of about 14–19 e²/h, depending on the background removed. So "≈ 20" is an upper value, reached in one segment and one polarity; the paper does not say which data it comes from or discuss the difference between polarities.

*Derivation (this review).* The paper states neither the probe configuration nor the conversion from resistance; separate voltage probes are inferred from the Hall-bar layout. In such a segment with L < Lφ, the fluctuating voltage is generated over a region of size about Lφ. With δR ≈ (e²/h) Rφ², where Rφ is the resistance of a length Lφ, the converted value is δR/R² = (Lφ/L)² e²/h. For Lφ = 500 nm and L = 200–300 nm this is about 3–6 e²/h, with no extra conduction through the segment. It assumes a single coherent volume and unit prefactor, and it does not reproduce the difference between the devices (it predicts the larger value for the shorter segment). It therefore shows that such a value can exceed e²/h, not that it accounts for the measured numbers. The mechanism is that of the classic non-local papers the paper cites, which this review could not open. The paper's "direct consequence of non-local contributions" is the same physics, but the number is then not a conductance of the segment, and device B, which carries it, has no non-local data.

Also unexplained: the non-local resistance near 200 nm swings by about ±100 Ω, while 1.5 e²/h on a segment of about 92 Ω corresponds to about 0.5 Ω. Current levels are not given, so this is a question rather than a finding.

*Would resolve it:* δR, R, current and field window for every segment, and δR against length showing saturation below Lφ.

#### I-2: Scaling laws rest on two lengths per device and three temperatures (C-03, C-04, C-05)

Only two segments per device are longer than the claimed Lφ, so α is the slope through two points and the collapse of those two segments in Fig. 2d is automatic. α ≈ 3 is twice the quasi-1D value of 3/2; the bulk-plus-surface explanation is not fitted or tested. β comes from three temperatures, carries no uncertainty, and ignores possible thermal averaging at the top temperature.

*Would resolve it:* four or more lengths above Lφ, six or more temperatures, and fit errors.

#### I-3: The 500 nm coherence length and "longest ever" (C-07, G-01)

No formula turns the data into 500 nm and no uncertainty is given. The crossover drawn in Fig. 2d sits where δG is 1.5 (A) and 10 e²/h (B), not a common e²/h. *Order-of-magnitude calculation at 1 K, unit prefactors:* from δGrms, 0.14–0.23 µm (A, quasi-1D) and 0.08–0.8 µm (B, quasi-2D); from the correlation field with Φ0 = h/2e, about 0.26 µm (A) and 0.13 µm (B). Prefactors and the choice of h/e move these by a factor of two or more, so "a few hundred nm" is a fair reading and 500 nm is not excluded. The priority claim compares only with (Ga,Mn)As. A permalloy study quotes an earlier ring measurement of 500 nm at 30 mK (C-008; the original was not opened), a temperature far below 1 K. A limited search found no such value at 1 K.

*Would resolve it:* Lφ per segment from both estimators, with formulae and errors, and a comparison table for magnets.

#### I-4: The low-field mechanism is not identified (D-02, D-06)

The AFM-state correlation field is short and flat in temperature, and the paper assigns it to exchange-field precession, for instance at AFM domain walls. No measurement images or controls those walls. The cited (Ga,Mn)As work attributes its fast fluctuations to a Berry phase under magnetization rotation, a different mechanism. Noise is unlikely to explain the plotted autocorrelations, whose segments retrace (Fig. S1b,e), but it is not excluded for every segment entering the averages. The high-field orbital part of D-06 stands.

*Would resolve it:* field-training runs that change the domain state, and a noise floor for every segment.

#### I-5: Two-dimensional interference and surface states are not isolated (D-05, E-02)

No self-averaging statistic is compared with a 2D prediction, and α ≈ 3 matches neither 1D nor 2D. The in-plane suppression (E-01) is real, but a thin flake gives different flux areas for any carrier with a long Lφ. *Calculation:* with W = 500 nm, t = 55 nm and Lφ = 500 nm, the out-of-plane and in-plane loop areas (Lφ·min(Lφ,W) and t·Lφ) differ about ninefold. The in-plane run also followed a room-temperature cycle, and the field direction relative to the current is not stated.

*Would resolve it:* one cool-down on a rotator, plus a gate or thickness series that separates surface from bulk.

#### I-6: The interferometer outlook goes beyond the data (G-04)

No magnetic texture is controlled, imaged or used as a phase shifter. The data motivate a test, not a demonstrated potential at liquid-helium temperature.

*Would resolve it:* a device in which a positioned domain wall shifts an interference phase reproducibly.

## 4. Minor and cosmetic points

- The text says δGrms ≈ e²/h "is already achieved at T = 1 K for micron-long conductors"; the paper's own data give 0.5 e²/h at 1.1 µm, 0.05 at 1.7 µm and 0.008–0.009 at 3.5 µm (Fig. 2d inset). Its crossover (p. 7) is near 0.5 µm, so the sentence should say sub-micron (B-05).
- AFM-state retraces agree in most segments but not in device A's 0.2 µm segment, and only partly in device B's longest (Fig. S1a,f) (B-03).
- Heating is tested on one segment only; the 60 nA used lowers its amplitude by 7% against 6 nA, and eV/kB (about 0.3 K per coherent section) exceeds the 50 mK base, against the paper's eV ≤ kBT criterion. The effect on β would be about 0.02 (A-02).
- The "six times smaller" in-plane amplitude (p. 8) reads as about 3.5–4.5 in Figs 3c, S1d and S2d.
- "Transport properties related to the phase of charge carriers remains unexplored" conflicts with the paper's own ref. 26 (G-06).
- The (Ga,Mn)As "Lφ ≈ 30 nm at 1 K, for all lengths" is an extrapolation (B-06), and the "order of magnitude" comparison depends on it (C-08).
- The W/L^α "universal law" compares quantities with different units for A and B; in nm instead of µm they separate by a further factor of about 126 (C-06).
- The Ltr ≈ 100 nm estimate imports a ratio from another material (C-09), and with LT ≈ Lφ thermal averaging is not negligible (C-10).
- The width dependence of Bc does not follow Φ0/(W·Lφ) and is not discussed (D-04).
- Device A's smaller anisotropy is ascribed to confinement without a test (E-04); the surface-state attribution of the non-local signal and the comparison with diluted magnetic insulators are unquantified (F-02, F-03).
- The 4.2 K "first observation" is too broad: permalloy fluctuation noise was measured from 2 K upward in 2004, and no datum here is labelled 4.2 K (G-02).
- "Magnetization control at the nanoscale" was not performed (G-05).
- Fig. 2 caption swaps panels b and c. Fig. 2b labels Bc in T where the values are mT. Fig. S3a and S3b assign different symbols to the magnetic states. "vF ≈ 5.5 ms−1" lacks ×10⁵. p. 8 cites Fig. 3b for a comparison shown in Fig. 3c. 4 K and 5 K are both used for the top temperature. "Micron scale" in the conclusions exceeds the quoted 500 nm.
- No data or code availability statement; non-zero means of the non-local resistances are not explained.

## 6. References

Used as cited or nearly so: 6, 11, 16 (for the observation), 26. Used with an extrapolation or a transfer between materials: 10, 11 (30 nm at 1 K), 33, 36 (le is a lower estimate). Ref. 16 does not support the AFM mechanism the paper proposes. Refs 27, 29 and 30 could not be read. Ref. 31 carries a published correction (doi:10.1038/s41567-021-01205-3, C-013); no claim here rests on it. No retraction was found among the records checked; refs 4, 5 and 24 were not resolved to a record.

## 7. Methods

- **Conversion to δG:** probe configuration, conversion from resistance and background subtraction are not described; this bears on the headline numbers.
- **Scaling:** too few lengths and temperatures to test the laws.
- **Current and noise:** sound at high field, where retraces agree; at low field shown for most segments only; heating at 50 mK is small where tested.
- **Correlation field:** clearly defined; windows, errors and the link to Lφ are missing.
- **Orientation:** large contrast, but across two cool-downs.
- **Samples:** width and thickness change together between the two devices.

## 8. What would settle the open questions

1. Publish δR, R, current, window and background method for all segments (smallest set, with item 2, for I-1 to I-3).
2. One device with four or more lengths above and below Lφ, with current checks at each temperature.
3. Domain-state control, noise floor and repeated low-field sweeps.
4. In-situ rotation and a gate or thickness series.
5. Controlled domain-wall experiment for the outlook.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: δGrms ≈ 20 e²/h | established in part |
| C-02: giant amplitude from non-local contributions | established in part |
| C-05: weak decoherence, β ≈ 0.25 | established in part |
| C-07: Lφ ≈ 500 nm at 1 K | established in part |
| D-05: 2D interference confirmed by statistics | established in part |
| D-06: magnetic and orbital dephasing identified | established in part |
| E-02: dominant topological surface states | established in part (planar loops only) |
| F-01: non-local fluctuations up to microns | established |
| G-01: longest Lφ in a mesoscopic magnet | established in part |
| G-03: interference persists at liquid-helium temperature | established |
| G-04: potential for spin interferometers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two devices, three segments | 1 | Supported | none | High |
| A-02 | no electronic heating | 2 | Partially Supported | Minor | Medium |
| B-01 | fluctuations grow as length shrinks | 1 | Supported | none | High |
| B-02 | reproducible fluctuations at high field | 1 | Supported | none | High |
| B-03 | reproducible at low field in AFM | 2 | Partially Supported | Minor | High |
| B-04 | hysteresis in canted AFM | 1 | Supported | none | High |
| B-05 | e2/h already reached in micron-long wires | 2 | Contradicted | Minor | High |
| B-06 | GaMnAs comparison | 1 | Partially Supported | Minor | High |
| C-01 | giant amplitude of 20 e2/h | 3 | Partially Supported | Major | Medium |
| C-02 | non-local origin of the giant amplitude | 2 | Partially Supported | Major | Medium |
| C-03 | power law in length | 2 | Unsupported | Major | High |
| C-04 | alpha near 3 from bulk plus surface | 3 | Unsupported | Major | Medium |
| C-05 | slow decoherence, beta about 0.25 | 2 | Partially Supported | Major | Medium |
| C-06 | W/L scaling gives universal law | 2 | Unsupported | Minor | High |
| C-07 | coherence length 500 nm at 1 K | 2 | Partially Supported | Major | Medium |
| C-08 | order of magnitude above GaMnAs | 2 | Partially Supported | Minor | Medium |
| C-09 | transport length about 100 nm | 2 | Partially Supported | Minor | Medium |
| C-10 | thermal dephasing negligible | 2 | Partially Supported | Minor | Medium |
| D-01 | AFM correlation field independent of T | 2 | Supported | none | Medium |
| D-02 | low-field Bc set by magnetism | 3 | Unsupported | Major | Medium |
| D-03 | canted-state Bc flat above 1 K | 1 | Supported | none | Medium |
| D-04 | high-field Bc tracks coherence length | 1 | Partially Supported | Minor | Medium |
| D-05 | statistics confirm 2D interference | 2 | Partially Supported | Major | Medium |
| D-06 | two dephasing mechanisms identified | 2 | Partially Supported | Major | Medium |
| D-07 | citation: magnetism-controlled fast UCF in GaMnAs | 1 | Supported | none | High |
| E-01 | in-plane field suppresses fluctuations | 2 | Supported | none | Medium |
| E-02 | evidence for topological surface states | 3 | Partially Supported | Major | Medium |
| E-03 | correlation field larger in plane | 1 | Supported | none | Medium |
| E-04 | smaller change in narrow device from confinement | 2 | Unsupported | Minor | Medium |
| F-01 | non-local fluctuations at micron distance | 2 | Supported | none | Medium |
| F-02 | non-local response due to long coherence of surface states | 2 | Partially Supported | Minor | Medium |
| F-03 | longer inelastic length than diluted magnetic TIs | 2 | Unsupported | Minor | Low |
| G-01 | longest coherence length in any mesoscopic magnet | 3 | Partially Supported | Major | Medium |
| G-02 | first fluctuations at 4.2 K | 2 | Partially Supported | Minor | Medium |
| G-03 | interference persists at liquid helium | 2 | Supported | none | Medium |
| G-04 | route to quantum spin interferometers | 2 | Partially Supported | Major | Medium |
| G-05 | magnetization control tunes interference | 2 | Partially Supported | Minor | Medium |
| G-06 | coherent transport unexplored | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | L. Vila et al., Universal conductance fluctuations in epitaxial GaMnAs ferromagnets: Dephasing by structural and spin disorder, Phys. Rev. Lett. 98, 027204 (2007) | full_text | confirmed |
| C-003 | M. P. Andersen et al., Universal conductance fluctuations in a MnBi2Te4 thin film, Nano Lett. 23, 10802 (2023) | full_text | confirmed |
| C-004 | K. Wagner et al., Dephasing in (Ga,Mn)As nanowires and rings, Phys. Rev. Lett. 97, 056803 (2006) | full_text | confirmed |
| C-005 | A. Benoit et al., Length-independent voltage fluctuations in small devices, Phys. Rev. Lett. 58, 2343 (1987) | metadata | unverified |
| C-006 | W. J. Skocpol et al., Nonlocal potential measurements of quantum conductors, Phys. Rev. Lett. 58, 2347 (1987) | metadata | unverified |
| C-007 | P. A. Lee et al., Universal conductance fluctuations in metals: Effects of finite temperature, interactions, and magnetic field, Phys. Rev. B 35, 1039 (1987) | metadata | unverified |
| C-008 | D. Neumaier et al., Quantum transport in ferromagnetic Permalloy nanostructures, arXiv:0809.0192 (2008) | full_text | confirmed |
| C-009 | M. Wissmann et al., Transport evidence of surface states in magnetic topological insulator MnBi2Te4, arXiv:2512.04063 (2025) | full_text | confirmed |
| C-010 | J. Dufouleur et al., Enhanced mobility of spin-helical Dirac fermions in disordered 3D topological insulators, Nano Lett. 16, 6733 (2016) | full_text | confirmed |
| C-011 | M. Granada et al., Direct probing of band-structure Berry phase in diluted magnetic semiconductors, Phys. Rev. B 91, 235203 (2015) | full_text | confirmed |
| C-012 | S. Lee et al., Quantum coherence in a ferromagnetic metal: Time-dependent conductance fluctuations, Phys. Rev. B 70, 212407 (2004) | full_text | confirmed |
| C-013 | N. Hedrich et al., Publisher Correction: Nanoscale mechanics of antiferromagnetic domain walls, Nature Physics (2021) | metadata | unverified |

## Appendix C: Limits of this review

- Refs 27, 29 and 30 (scaling theory and non-local voltage fluctuations) were not read. The conversion argument in I-1 is derived here, with order-of-magnitude prefactors.
- The other sources were read as arXiv versions; published versions were not opened. The correction to ref. 31 was checked as a record only (C-013).
- The abstract on the listing page was seen only through a summarising fetch.
- Values were read from figures; raw data are not available.
- The prior-work search on coherence lengths was limited; "none found" is not proof of absence.
- Refs other than those in Appendix B were checked as records only.
