# Phase 5: Methods deep-dive

Review date: 2026-12-13.

## Topic 1: Film growth and strain characterization

**What the paper does.** 10 nm CrSb grown by MBE on Al2O3; atomic-resolution image (Fig. 2(a)), RHEED (Fig. 2(b)), symmetric θ–2θ XRD of a pristine and a strained film (Fig. 2(c)), Hall loops (Fig. 2(d)). No growth parameters; no statement of what makes one film "strained" and the other "pristine".

**What standard practice requires.** Growth conditions that allow the strained/pristine difference to be reproduced; in-plane and out-of-plane lattice parameters (RSM) for strain claims; comparison with the bulk lattice constant (c = 5.47 Å, [C-006]); composition of the film (T-THIN-FILM-GROWTH 1, 4, 5; T-XRD 4, 8).

**Assessment.** Gap. RHEED and the substrate-aligned XRD scans are sound evidence of epitaxial, flat films and of a real 2.4% difference in (0002) spacing. But the "pristine" film is itself ≈ 1.8% expanded relative to bulk, the cause of the difference is not given, in-plane strain is inferred from the AHE rather than measured, and the quoted lattice constants are d(0002) values.

**Claims affected.** A-04, A-05, A-07, F-01.

**What would close it.** Growth recipes of both films; RSMs; composition (e.g. RBS or EDX on the film); bulk reference.

## Topic 2: Device fabrication and geometry

**What the paper does.** Lateral Nb (50 nm) electrodes on 10 nm CrSb with 150 nm edge-to-edge separation (Fig. 3(a)). Lithography, Nb deposition, interface cleaning and any adhesion or capping layer are not described; channel width is not stated (≈ 1.1 µm from the scale bar); the SEM image is heavily annotated.

**What standard practice requires.** A fabrication description sufficient to know every material in the current path (CL-SUPERCONDUCTIVITY 6), and the dimensions needed to convert R to resistivity (T-TRANSPORT 2).

**Assessment.** Gap. The normal resistance of the strained junction implies ρ ≈ 2 µΩ cm with the visible geometry, equal to the best bulk single crystals [C-003], and the pristine control shows a step at the same temperature as the strained transition. Both point to the need to know what else is in or alongside the path.

**Claims affected.** B-03, B-05, C-04.

**What would close it.** Full fabrication flow; an unannotated SEM/AFM; film sheet resistance from a Hall bar on the same film.

## Topic 3: Transport measurement and thermometry

**What the paper does.** Four-terminal lock-in measurement (SR830), "DC and AC biasing", 250–750 mK, out-of-plane fields to ±20 mT (p.3; Fig. 3 caption). Excitation amplitude, frequency, filtering, thermometry, sweep direction and Ic criterion are not stated.

**What standard practice requires.** Stated excitation and evidence that the result does not depend on it (T-TRANSPORT 6); field sweep in both directions for Ic(B) in a magnetic system; thermometer location and calibration.

**Assessment.** Gap, but of reporting rather than of design: the four-terminal configuration across one junction (Fig. 3(a)) is appropriate. The missing excitation level matters for the R(T) zero (B-02) only marginally.

**Claims affected.** B-02, B-06, C-02.

**What would close it.** The measurement parameters, and Ic(B) for both sweep directions.

## Topic 4: Consistency between measurements

**What the paper does.** Fig. 3(b,c) and Fig. 4 are all presented as the strained junction; Fig. 4 is "at 250 mK".

**What standard practice requires.** The same quantity has the same value across figures (C-CONSISTENCY 1, 4).

**Assessment.** Gap. Ic at 250 mK is ≈ 42 µA in Fig. 3(c) but ≈ 7 µA in Fig. 4; R_N is ≈ 0.27–0.4 Ω in Fig. 3 but ≈ 12–25 Ω in Fig. 4; zero resistance in Fig. 3(b) but a few ohms inside the Fig. 4 lobes. The interference period quoted (8 mT) conflicts with the node positions (±4 mT) under Eq. (2). Separately, some intermediate-temperature I–V curves may retain a zero-voltage branch above the R(T) transition (not decidable without curve labels).

**Claims affected.** C-02, C-03, C-05, B-03.

**What would close it.** Identification of the device and configuration of each figure; Ic(B), R(T) and I–V from one junction in one cooldown.

## Topic 5: Controls and replication

**What the paper does.** One strained junction, one pristine junction, one length. No count of devices.

**What standard practice requires.** A control matched in everything but the variable tested, a length series to extract a decay length, and a non-magnetic or collinear spacer for triplet claims, as in [10] [C-001] (C-CONTROLS 1, 3; T-REPRODUCIBILITY 1, 2).

**Assessment.** Gap, and the most consequential one. The pristine control differs in normal resistance by ≈ 30×; with one length there is no decay length; with no comparison spacer there is no discrimination between singlet and triplet transport.

**Claims affected.** B-05, D-04, E-01, F-01, F-06.

**What would close it.** Junction series at several lengths on strained and pristine films of matched resistance, and a non-magnetic spacer reference.

## Topic 6: Model inputs for the coherence-length argument

**What the paper does.** Eq. (1) with D ≈ 0.01 m²/s from [36] and T_s = T_N ≈ 700 K from [21]; thermal length from the same Eq. (1) at 250 mK.

**What standard practice requires.** D from the films' own resistivity and carrier density; a singlet decay length from a theory for the spacer type (C-002 for diffusive altermagnets); uncertainties carried through (C-UNCERTAINTY 2).

**Assessment.** Gap. D does not appear in [36] [C-003]; the T_N depairing premise is taken from a non-collinear AFM study [C-001] and conflicts with published diffusive-altermagnet theory [C-002]; the thermal length uses 4π where [10] uses 2π. The arithmetic itself is correct.

**Claims affected.** D-01, D-02, D-03, D-04, E-01.

**What would close it.** Measured D; a theory estimate for g-wave CrSb; or a measured decay length (Topic 5).

## Topic 7: Data, processing and availability

**What the paper does.** No data or code statement; Ic(B) shown as smooth dashed guides over an interpolated colour map; no raw I–V at B ≠ 0; Hall data with no description of background removal.

**What standard practice requires.** Data availability and a description of Ic extraction (C-AVAILABILITY 1, 2; C-PROCESSING 1, 2).

**Assessment.** Gap.

**Claims affected.** C-01, C-02, C-04, A-06.

**What would close it.** Deposit of the data; extracted Ic(B) points with criterion.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Processing reproducible | departs | Topic 7; C-01 |
| P-3 | Same values across figures | departs | Topic 4; C-05 |
| P-4 | Derived numbers recomputable | complies | D-01, D-03, A-04 (arithmetic reproduces; C-03 conflicts with Eq. (2)) |
| P-5 | Figures show what text says | departs | C-01, C-02 |
| P-6 | Fig. 3 and Fig. 4 same device | departs | C-05 |
| P-7 | Matched control | departs | B-05; Topic 5 |
| P-8 | Selection of representative data | not enough detail to tell | Topic 5 |
| P-9 | Alternatives tested by measurement | departs | B-03, B-05, E-01 |
| P-10 | Tier-3 evidence strength | departs | E-01 |
| P-11 | Independent lines per headline | departs | E-01, F-01 |
| P-12 | Conclusions match results | departs | F-02, F-03, F-06, E-03 |
| P-13 | Values beyond limits | departs | B-03 (ρ ≈ 2 µΩ cm); A-04 |
| P-14 | Processing steps described | departs | Topic 7 |
| P-15 | Unprocessed data shown | departs | B-01; Topic 7 |
| P-16 | Robustness to processing | not enough detail to tell | C-01 |
| P-17 | Number of devices stated | departs | Topic 5 |
| P-18 | Effect sizes with uncertainty | departs | Topic 5 |
| P-19 | Uncertainties in ξ, ΔB | departs | D-01, C-03 |
| P-20 | Calibration described | departs | Topic 3 |
| P-21 | Zero resistance with resolution | departs (zero within scatter shown, residual not quoted) | B-02 |
| P-22 | Tc criterion and probe agreement | not enough detail to tell | B-02, B-06 |
| P-23 | Which element superconducts | departs | B-03; Topic 2 |
| P-24 | Terminals, excitation | departs (terminals given; excitation not) | B-01; Topic 3 |
| P-25 | Geometry and resistivity | departs | B-03; Topic 2 |
| P-26 | Hall offsets and background | not enough detail to tell | A-06 |
| P-27 | In-plane and out-of-plane strain | departs | A-04, A-05, A-07 |
| P-28 | Growth conditions per film | departs | A-05; Topic 1 |
| P-29 | XRD angle calibration | complies (substrate peak aligned in both scans) | A-03 |
| P-30 | Device count, typicality | departs | Topic 5 |
| P-31 | Length dependence | departs | D-04, E-01 |
| P-32 | IcRn vs Thouless energy, measured D | departs | D-01, D-04 |
| P-33 | Effective area and node positions | departs | C-03 |
| P-34 | Comparison spacer | departs | B-05, E-01 |
| P-35 | Singlet length from appropriate theory | departs | D-02 |

## Effect on verdicts

No verdict changed.
