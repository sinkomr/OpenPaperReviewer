# Phase 5: Methods deep-dive

## Topic 1: Structure and composition

**What the paper does.** SCXRD refinement in C2/m with partial occupancies; STEM, SAED, STM (Sec. II, V.D).

**What standard practice requires.** Refinement statistics, deposited CIF, composition analysis; a check for superlattice reflections that lift inversion symmetry [C-001].

**Assessment.** Sound: several real- and reciprocal-space probes agree on the lattice. Gap: no statistics, no CIF, no acentric test, no independent composition, STM 3.7% from b/2. The text places the reported cell's basal plane in (100)/b–c terms; with these lattice constants, a is normal to the plane spanned by b and a + 2c (|a + 2c| = 13.52 Å = √3 b, a·(a + 2c) ≈ 0), so "(100)" must be read as the direction [100], not the Miller plane, which lies 41.5° from the basal plane.

**Claims affected.** A-01, A-03, A-05, E-07.

**What would close it.** CIF, R factors, superstructure search, EDX/EPMA.

## Topic 2: ARPES processing

**What the paper does.** Shows one cut (Fig. 1(f)).

**What standard practice requires.** Symmetrization stated, raw data and momentum distribution curves available.

**Assessment.** Gap. The panel is one half-spectrum and its mirror image (two embedded images with 0.9999 pixel correlation, one flipped), undisclosed.

**Claims affected.** A-07, A-08, A-09.

**What would close it.** Unsymmetrized data and MDC fits.

## Topic 3: Magnetometry and anisotropy

**What the paper does.** M(H), M(T), AC χ; Ku from ½µ0MsHk.

**What standard practice requires.** Stated sample mass and corrections; anisotropy from data reaching saturation or a stated fit; demagnetization considered.

**Assessment.** Sound: consistent T_C across probes; clear easy axis. Gap: Hk has no stated extraction and curves stop near 4 T; the 200 K shape conflicts with a single axis above 7 T; Ku is about 21 times the dipolar term, not comparable; ZFC description does not match Fig. 2(c).

**Claims affected.** B-06 to B-14.

**What would close it.** Torque or area-method Ku(T); coercivity(T).

## Topic 4: Bulk probes versus LTEM conditions

**What the paper does.** Compares zero-field AC χ and ρ (bulk) and 500 Oe M(T) with 300 Oe LTEM of a lamella.

**What standard practice requires.** Matched field history, or a stated reason why differences do not matter.

**Assessment.** Gap. Fields, histories and geometries differ, and no control at the matched condition exists; several identifications rest on temperature coincidence.

**Claims affected.** B-08, B-09, C-06, C-07, D-05.

**What would close it.** AC χ and ρ at 300 Oe; M(T) and LTEM with the same protocol.

## Topic 5: LTEM identification and sizing

**What the paper does.** Fresnel imaging, tilt test on stripes, diameters in Fig. 4(e,f).

**What standard practice requires.** Tilt angles stated; tilt series on the bubbles; chirality from a method sensitive to it [C-002]; sizing procedure, N and error definition.

**Assessment.** Sound: the zero-tilt null on stripes is a good Néel test; field and temperature series are informative. Gap: the rest of the list; no statement says whether the images were filtered.

**Claims affected.** D-02 to D-07, D-12.

**What would close it.** Disclosure of sizing and processing; raw images; repeated cycles.

## Topic 6: Micromagnetic interpretation

**What the paper does.** Verbal energy balance (p. 13) with no fit.

**What standard practice requires.** An energy functional with thickness and correct signs, evaluated with measured parameters; stray-field and DMI textures distinguished [C-009].

**Assessment.** Gap. The stated balance has a maximum, not a minimum, and the Zeeman sign is reversed.

**Claims affected.** E-01 to E-04.

**What would close it.** Micromagnetic calculation of d(T,H,t).

## Topic 7: Replication and availability

**What the paper does.** No counts of crystals, lamellae or cycles; no data statement; supplement absent; transport method not described.

**What standard practice requires.** Stated replication and accessible data.

**Assessment.** Gap.

**Claims affected.** A-06, A-09, B-03, C-02, D-07, D-12.

**What would close it.** Data deposition and the missing methods.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | D-03; Topic 5 |
| P-3 | Consistent samples and values | departs | B-09, C-02, F-02 |
| P-4 | Derived numbers recompute | departs | B-12, B-13 |
| P-5 | Figures match text | departs | B-06, B-08 |
| P-6 | Panels show different data | departs | A-07 (mirrored half in Fig. 1(f)); other panels differ |
| P-7 | Control comparison | departs | Topic 4 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-9 | Alternatives tested | departs | E-07, C-05 |
| P-10 | Evidence proportionate | departs | E-07 |
| P-11 | Independent evidence | departs | C-07, E-01 |
| P-12 | Conclusions match results | departs | E-07, F-04 |
| P-13 | Values beyond limits | complies | B-02; moment below ionic value |
| P-14 | Processing described | departs | Topics 2, 5 |
| P-15 | Raw data shown | departs | Topics 2, 5 |
| P-16 | Robust to processing | not enough detail to tell | C-02 |
| P-17 | Sample numbers | departs | Topic 7 |
| P-18 | Effect sizes with uncertainty | departs | D-04, D-12 |
| P-19 | Selection disclosed | departs | D-07 |
| P-20 | Scatter fits uncertainty | not enough detail to tell | Fig. 4(e,f) bars far exceed point-to-point scatter; meaning undefined (D-12) |
| P-21 | Uncertainties stated | departs | D-03, B-05 |
| P-22 | Propagation | departs | A-03, B-11 |
| P-23 | Calibration | departs | A-05, D-10 |
| P-24 | Tilt stated, chirality justified | departs | D-02 |
| P-25 | Tilt series on bubbles | departs | D-02 (done for stripes, D-01) |
| P-26 | Acentric structure tested | departs | A-01, E-07 |
| P-27 | Stray-field versus DMI separated | departs | E-01, E-02 |
| P-28 | Ku extraction | departs | B-10, B-11 |
| P-29 | AC frequency and field dependence | departs | C-05, C-06 |

## Effect on verdicts

No verdict changed.
