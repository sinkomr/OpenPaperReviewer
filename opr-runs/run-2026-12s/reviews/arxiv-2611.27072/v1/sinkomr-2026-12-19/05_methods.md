# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and the unit of comparison

**What the paper does.** Three growth recipes (Sec. II, pp. 2-3): Sb self-flux (Cr:Sb 45:55, 1175 °C to 800 °C in 100 h, centrifuged), Bi flux (Cr:Sb:Bi 1:1:5, "a temperature profile similar" to the first), and iodine CVT (850 °C to 750 °C, 7 days). Typical crystal sizes are given for the flux crystals; those of the CVT crystals are not. One crystal per route appears in Figs. 3-6 and in the SC-XRD tables; a second Sb-flux crystal appears in Fig. 7. The number of crystals grown and measured per route is not stated.

**What standard practice requires.** A comparison of routes needs several crystals per route measured in the same way, so that the spread within a route can be set against the difference between routes [C-001 compares crystals across laboratories and shows the RRR-MR spread; C-002, C-004, C-005 show the CVT spread].

**Assessment.** Gap. The data are a comparison of single crystals, and the paper's own Fig. 7 shows that single Sb-flux crystals differ by amounts of the same order as routes do. The recipes differ in more than the route (precursor purity of Cr, flux fraction, temperature profile), which the text calls "equivalent conditions".

**Claims affected.** A-02, D-05, E-05, F-05, F-10, G-01, G-02, G-03, G-04.

**What would close it.** Several crystals per route measured in one geometry, with the spread given.

## Topic 2: Structural and compositional characterization

**What the paper does.** SC-XRD (Bruker Quest, Mo Kα) on one crystal per route, with full-matrix refinement (Tables I-XI); HAADF-STEM and SAED on FIB lamellae (Fig. 2); EDX stated in Sec. I and Sec. II. Table I gives R(F) 0.011-0.020 and goodness of fit 1.37-1.68 at µ ≈ 23 mm⁻¹. Site occupancies are listed as 1 and are not stated as refined; no EDX result is shown; the CVT temperature is inconsistent (B-06).

**What standard practice requires.** Comparison of lattice parameters at the 0.1% level needs one temperature and refined occupancies; lattice parameters of CrSb depend on temperature through the moment [C-006, abstract only]; refinement practice follows SHELXL [C-008, record only].

**Assessment.** Sound for the structure type and for the statement that the three crystals share it (B-01), and the internal consistency of the tables is good: bond lengths and Cr-Cr distances recompute from the lattice parameters. Gap for the claim that c is sensitive to growth (B-03): the temperature entry, the occupancies and the missing composition.

**Claims affected.** B-01 (sound), B-03, B-06, B-04, B-05.

**What would close it.** The CVT data temperature; refined occupancies; the EDX results; indexing of the extra features in Fig. 2.

## Topic 3: Magnetometry

**What the paper does.** MPMS3, 1.8-400 K, 0.1 T FC and ZFC, M(B) to ±7 T at four temperatures, crystals on a quartz holder with GE varnish, orientation checked (Sec. II, p. 3). Results per formula unit.

**What standard practice requires.** Sample mass and the background of holder and varnish given, a Curie-type fit for an upturn (unverified judgement, P-27).

**Assessment.** Sound for the qualitative statements (C-02, C-04, C-06): the data are mutually consistent (χ from M(B) agrees with χ(T) to 10%). Gap for quantitative comparison among crystals (masses, backgrounds not given) and for the origin of the Bi-flux upturn (C-05).

**Claims affected.** C-01, C-05.

**What would close it.** Masses and background corrections, and a Brillouin and Curie fit.

## Topic 4: Transport geometry and resistivity

**What the paper does.** Four-probe measurement on hand-trimmed and polished bars of "approximate" 1.00 × 0.40 × 0.15 mm³, 25 µm Pt wires with silver epoxy, 2 mA; the Bi-flux in-plane device is made by FIB with Pt deposition (Fig. 8). ρ = R A/l; Hall resistivity ρ = R t (Sec. II, p. 3). No geometry per sample, no uncertainty, no description of how an I ∥ c bar was prepared from a CVT plate with c normal to the plate, and no thickness for the FIB device.

**What standard practice requires.** Geometry stated with uncertainty for each sample; anisotropy checked independently of contact placement (anisotropic van der Pauw, Montgomery's method [C-007, record only]) or on several samples.

**Assessment.** Gap. RRR, MR and the Hall sign are geometry-independent, so the results built on them (E-02, E-03, F-03) stand; absolute ρ, the ratio ρzz/ρxx and nH depend on A, l and t. ρ(300 K) of the Bi-flux device is twice that of the other crystals and the CVT ρzz is twice the Sb-flux one, and absolute resistivity differs by a factor of two among reports of CrSb [C-001 at 135 µΩ cm against C-005 at 57.5 µΩ cm].

**Claims affected.** D-03, D-04, D-05, F-04.

**What would close it.** Geometry and its uncertainty for each sample; the anisotropy measured on one crystal by a contact-independent method.

## Topic 5: Data processing of MR and Hall data

**What the paper does.** Symmetrization of ρii and antisymmetrization of ρij about B = 0 (Eq. 1), applied separately to the four segments of a four-loop field sweep; MR defined as [ρxx(B) − ρxx(0)]/ρxx(0). Images in Fig. 2 are drift-corrected, frame-integrated and averaged.

**What standard practice requires.** Removal of the longitudinal-Hall mixing by field symmetry, stated procedure, and the raw data available on request [C-003, C-004 follow the same practice].

**Assessment.** Sound: the protocol is fully described, and the symmetrized data look like independent measurements for each panel (the noise differs between panels; no repeated trace was found). Gap: the raw, unsymmetrized data are not shown (P-10), and for ρxz the Hall-like and symmetric parts are not given for the 1.8 K data that show a non-monotonic shape (Fig. 7c).

**Claims affected.** E-01, F-01, F-03.

**What would close it.** Raw data in a repository.

## Topic 6: Hall analysis and interpretation

**What the paper does.** Hall slopes at 300 K converted to effective single-band densities (Table III); nonlinearity described qualitatively and attributed to multicarrier transport, with the polarity pattern tied to [31]. No multicarrier fit; no definition of the field range for a slope; no discussion of an anomalous Hall term for a collinear antiferromagnet with the Néel vector along c.

**What standard practice requires.** The field range and criterion for the sign, a two-band or multi-band fit for a nonlinear ρyx, and an argument excluding an anomalous term [C-002 uses the low-field slope; C-003 and C-005 exclude the anomalous term; C-003 and C-004 give multicarrier fits].

**Assessment.** Sound for the 300 K sign and the pattern (F-03, F-08), which match the literature. Gap for any statement about the low-temperature polarity, where the in-plane sign changes with field (F-03), and for the origin of the nonlinearity (F-01).

**Claims affected.** F-01, F-03, F-04, F-05, F-09.

**What would close it.** A two- or three-band fit to ρxx and ρyx at several temperatures for each crystal, and the stated slope range.

## Topic 7: Statistics and uncertainty

**What the paper does.** Standard uncertainties are quoted for the lattice parameters and bond lengths only. RRR, MR, ρ and nH are given without uncertainty, and the number of crystals behind each is not stated. "Approximately" is used for most values read from the plots.

**What standard practice requires.** Uncertainty on each headline quantity from its components (geometry, temperature, field) and the number of independent units behind each result (no outside source opened).

**Assessment.** Gap. Reading the data, I could estimate the effects: RRR to 10-15% from reading errors; MR to ± 0.3-0.5 points; nH dominated by t (10-20%, an estimate, not stated by the paper). On these, the Bi-flux differences in RRR and MR exceed measurement uncertainty and are not larger than the crystal-to-crystal variation the paper shows (E-05).

**Claims affected.** E-04, E-05, F-04, G-02.

**What would close it.** Uncertainties and sample counts.

## Topic 8: Consistency between techniques and within the paper

**What the paper does.** SC-XRD, SAED and STEM are all reported for the same three crystals; χ(T) and M(B) are measured on all three; ρ, MR and Hall in the same configurations.

**What standard practice requires.** Quantities obtained in different ways agree in scale and units.

**Assessment.** Largely sound: SAED agrees with SC-XRD within 2.3σ; χ from M(B) agrees with χ(T); nH recomputed from Fig. 6 agrees with Table III within 5%; bond lengths recompute. Departures: SC-XRD temperature (Table I against Sec. II); the Bi-flux MR at 1.8 K (text against Fig. 5b); Sb Ueq in Table II (0.001(1)) against Table IV (about 0.003 Å² from (2U11 + U33)/3 = (2 × 3.1 + 2.4)/3 × 10⁻³); Sb z = 0.75 (Table II) against 0.25 (Tables VI and IX) with the Wyckoff label 2c in all three (an equivalent origin choice; cosmetic); the CVT RRR label (6.3) against the text (6.4); "b is used for [001]" on p. 7.

**Claims affected.** B-06, E-04, D-02.

**What would close it.** Correct the entries listed.

## Topic 9: Availability of data and code

**What the paper does.** No data or code availability statement; no CIF deposition number; no supplementary material. Software is named (APEX-4, SHELXT).

**What standard practice requires.** A data statement and a repository or a reason (checklist card C-AVAILABILITY; no outside source opened).

**Assessment.** Gap, with little effect on any verdict: the main results can be re-read from the figures, which carry the quantities the claims need.

**Claims affected.** none directly.

**What would close it.** A repository with the raw transport and magnetometry data and the CIFs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 9 |
| P-2 | Analysis repeatable from the description | departs | Topics 2, 4; A-03, B-03 |
| P-3 | Uncertainty on headline quantities | departs | Topic 7; F-04, E-05 |
| P-4 | Uncertainty carried into derived quantities | departs | Topic 4, 7; F-04 |
| P-5 | Calibration described | not enough detail to tell | Topics 3, 4 |
| P-6 | Control comparison (repeat crystals) | departs | Topic 1; E-05, G-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested by measurement | departs | B-03, C-05, E-05, F-10 |
| P-9 | Processing steps described | complies | Topic 5 |
| P-10 | Unprocessed data shown or available | departs | Topic 5 |
| P-11 | Robustness to processing choices | not enough detail to tell | Topic 6; F-03 |
| P-12 | Evidence proportionate to exceptional claims | not applicable | none (no tier-3 claim) |
| P-13 | Independent lines of evidence | departs | G-03; scattering rests on ρ and MR only; structure complies |
| P-14 | Conclusions match results | departs | G-01, G-02, G-03, G-04 |
| P-15 | Values beyond limits | complies | E-08; Topic 4 |
| P-16 | Same values everywhere | departs | B-06, E-04, D-02; Topic 8 |
| P-17 | Numbers recompute | departs | E-04; the rest recompute (B-02, F-04) |
| P-18 | Figures show what the text says | departs | E-04, F-02, F-03 |
| P-19 | Separate panels show different data | complies | C-06, E-01 (no duplicated trace found) |
| P-20 | Number of independent crystals stated | departs | Topic 1; E-05, F-06 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7; F-05 |
| P-22 | Selection of crystals shown disclosed | departs | F-06 ("a subset"); E-05 |
| P-23 | Scatter fits the measurement | complies | Topic 5; E-01 |
| P-24 | Within-route spread reported | departs | E-05, G-02; ad hoc |
| P-25 | Composition and phases measured | departs | B-03, C-05; EDX not shown |
| P-26 | SC-XRD like for like | departs | B-03, B-06 |
| P-27 | Magnetometry mass and background | departs | C-01, C-05 |
| P-28 | Geometry with uncertainty; anisotropy cross-check | departs | D-03, D-04, D-05; Topic 4 |
| P-29 | Hall polarity criterion; multicarrier fit | departs | F-03, F-09; Topic 6 |
| P-30 | Kohler scaling for MR comparison | departs | E-05, E-06 |
| P-31 | Anomalous Hall excluded | departs | F-01; Topic 6 (excluded in the sources cited, not examined here) |

## Effect on verdicts

No verdict changed.
