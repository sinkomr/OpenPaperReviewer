# Review of "Large transformation strain of Ni50Fe23Ga27 microwires produced by the Taylor-Ulitovsky method"

| | |
|---|---|
| Paper | arXiv:2611.25911, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a Ni50Fe23Ga27 glass-drawn microwire transforms between [001]-oriented cubic austenite and tetragonal martensite with a tensile strain of 13.2-14.0 % under 20-100 MPa, close to the value predicted from its lattice parameters. The central results hold: EBSD and XRD agree on the orientation and structures, and the thermal-cycling curves show a large strain that is recovered on heating. No Critical or Major finding was made. The main limits are that only the lattice parameters carry uncertainties and that the thermomechanical data appear to come from a single wire with no stated repeats; several labels and values disagree with the figures (Fig. 7 heating and cooling, the Ms column of Table 1, the diameters); and the comparison of the stress-temperature slope with single crystals could not be checked because the cited source was not accessible. Side statements about bulk alloys, size effect, γ phase and actuator use go further than the data.

**In plain language.** A hair-thin metal wire can stretch by about 14 % when cooled under a small load and return when warmed. The measurements showing this, and the crystal structures behind it, are convincing for the wire studied. Some figure labels and table entries need correcting, and claims that the wire is special or ready for use in actuators are not yet tested.

## 2. What the paper establishes

- The unstrained segment is cubic austenite and the stretched segment tetragonal martensite, both near [001] along the wire, seen by EBSD and by XRD (B-03, B-04, B-05, C-07).
- The martensite and austenite lattice parameters are plausible, and c/a about 1.23 implies a strain of the measured size (C-04, C-05, C-06).
- The lattice-derived strain of about 15.4 % is arithmetically right; it carries about ±1.3 percentage points that the paper does not state (C-08).
- Under 20, 50 and 100 MPa the wire shows 13.2-14.0 % transformation strain, recovered on heating, with both transformation branches moving up with stress at about 1.5 MPa/°C (D-01, D-02, D-03, D-05, D-07). The curves and the tangent construction are shown.
- The measured and calculated strains agree, and the strain is that of a nearly complete transformation within the stated data (E-01, E-02).
- Comparing strained and unstrained segments of one wire on one stub is a sound design (A-08), and the preload limit of the XRD measurement is stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Fig. 7 and graphical abstract (D-08):** "heating" and "cooling" are exchanged relative to Fig. 6 and to what a hysteretic martensitic transformation does. The tangents are drawn on the correct branch.
- **Table 1 (D-04):** the column labelled Ms (-90, -73, -37 °C) holds the finish temperatures of Fig. 7; the starts are -88, -72, -36 °C, which Fig. 7d and the slope use.
- **Diameter (B-02):** 10.5 → 10.2 µm (3 %) does not match Fig. 2, where the widths differ by about 5 %, or the lattice data (about 6 %).
- **Uncertainties (C-01, C-08, D-05):** no 2θ data or fit for the lattice parameters; 15.4 % is about ±1.3; the slope rests on three points (standard error about ±0.1, one degree of freedom).
- **Strain against stress (D-06):** 14.0, 13.3, 13.2 % are single values; no trend is established.
- **Low-strain martensite (C-02, C-03):** "small fraction" is not quantified, and the cause of intensity changes is not tested.
- **Slope comparison (A-04, E-03):** ref [17] could not be opened, so the 1.42 and 4.05 MPa/°C values are unchecked.
- **"Highly ordered bulk" (E-04):** one slope cannot show comparable order.
- **γ phase (E-05):** none was detected, but it was not among the indexing phases and no diffraction profile is shown.
- **Bulk comparison and size (E-06, E-07):** no bulk value is given; bulk [001] crystals have a comparable lattice strain; no size series supports the diameter explanation.
- **Actuators (E-08):** under 20-100 MPa martensite starts to form on cooling only at about -36 to -88 °C (stress-induced transformation at 22 °C would need roughly 190 MPa by extrapolation), and no cycling is reported.
- **References (A-03, A-05):** the 2 % strain value for Ni50Fe25Ga25 has no citation; the 13,000-cycle value could not be checked; the page field of [19] should be article 252504.
- **Availability:** no data or code statement.

## 6. References

Refs [3] and [19] support their use. Ref [22] supports the structure type (abstract only). Ref [4] made its crystals as Taylor-drawn wires and supports the microstructure statement in part (no direct comparison with casting). Refs [8], [12], [17] and [21] could not be read well enough to judge. All 22 listed references match bibliographic records; no correction or retraction was reported for them.

## 7. Methods

- **Thermal cycling:** raw loops and construction shown; cycle count, load order, strain zero and temperature calibration are missing.
- **XRD:** clear pole figures with simulated positions; no profiles, fit or calibration.
- **EBSD/SEM:** good same-wire comparison; surface only, two indexing phases, no statistics.
- **Cross-technique:** orientation and strain size agree; microscopy and XRD probe stress-induced martensite at room temperature, while the strain numbers come from thermally induced transformation well below it.
- **Replication:** effectively one wire.

## 8. What would settle the open questions

1. Repeat constant-load cycles on two or more wire pieces, with a table of Ms, Mf, As, Af, actuation and residual strain and their spread.
2. Give 2θ profiles, fits and a calibration for the lattice parameters and propagate them into the strain.
3. A room-temperature tensile stress-strain curve to about 15 % with XRD at several strains.
4. Re-measure diameters at several points on the same segment before and after straining.
5. A 2θ scan and EBSD on a cross-section with the fcc γ phase included.
6. Check the slope against the full text of ref [17] and state both uncertainties.
7. Correct the Fig. 7 legends, the Table 1 column and the citations.

There is no Critical finding to resolve.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: austenite near [001] (EBSD) | established |
| B-04: strained segment tetragonal martensite near [001] | established |
| C-05: martensite lattice parameters | established |
| C-07: XRD shows [001] in both phases | established |
| C-08: lattice-derived strain about 15.4 % | established |
| D-01: strain 13.2-14.0 % at 20-100 MPa | established |
| D-02: stress raises transformation temperatures | established |
| D-05: slope about 1.52 MPa/°C | established |
| D-07: large recoverable strain, highly oriented | established |
| E-02: nearly complete transformation | established |
| E-03: slope comparable to [001] single crystals | not established (source not accessible) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Taylor-Ulitovsky wire diameters | 1 | Supported | none | Medium |
| A-02 | Microstructure differs from bulk casting | 1 | Supported | none | Medium |
| A-03 | 13,000-cycle benchmark from ref [12] | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Slopes attributed to Pataky et al. | 1 | Cannot Evaluate | Minor | Low |
| A-05 | 2 % strain in Ni50Fe25Ga25 microwire | 1 | Unsupported | Minor | High |
| A-06 | Anisotropy in Ni50Fe23Ga27 ribbons | 1 | Supported | none | Medium |
| A-07 | Limited prior information on tensile behaviour | 1 | Supported | none | Medium |
| A-08 | 15 % strain fully induces martensite | 1 | Supported | none | Medium |
| B-01 | EDX composition | 1 | Supported | none | High |
| B-02 | Diameter reduction of about 3 % | 1 | Partially Supported | Minor | Medium |
| B-03 | Austenite near [001] | 1 | Supported | none | High |
| B-04 | Martensite tetragonal, near [001] | 1 | Supported | none | High |
| B-05 | Favourable crystallographic correspondence | 1 | Supported | none | High |
| C-01 | Reliability of the lattice parameters | 2 | Partially Supported | Minor | Medium |
| C-02 | Small martensite fraction at low strain | 1 | Partially Supported | Minor | Medium |
| C-03 | Cause of pole-figure intensity variation | 1 | Unsupported | Minor | Medium |
| C-04 | Austenite lattice parameter | 1 | Supported | none | Medium |
| C-05 | Martensite lattice parameters | 1 | Supported | none | Medium |
| C-06 | Tetragonality consistent with large strain | 1 | Supported | none | High |
| C-07 | XRD confirms [001] in both phases | 1 | Supported | none | High |
| C-08 | Lattice-derived strain 15.4 % | 2 | Supported | none | Medium |
| D-01 | Experimental strain 13.2-14.0 % | 2 | Supported | none | Medium |
| D-02 | Stress raises transformation temperatures | 1 | Supported | none | High |
| D-03 | Martensite length less stress-dependent | 1 | Supported | none | Medium |
| D-04 | Table 1 martensite start temperatures | 1 | Contradicted | Minor | High |
| D-05 | Stress-temperature slope 1.52 MPa/°C | 2 | Supported | none | Medium |
| D-06 | Strain falls as stress rises | 1 | Partially Supported | Minor | Medium |
| D-07 | Large recoverable transformation strain | 2 | Supported | none | High |
| D-08 | Heating and cooling labels in Fig. 7 | 1 | Partially Supported | Cosmetic | High |
| E-01 | Calculated and measured strain agree | 2 | Supported | none | Medium |
| E-02 | Up to 14.0 % from nearly complete transformation | 2 | Supported | none | Medium |
| E-03 | Slope comparable to [001] single crystals | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Behaves like highly ordered bulk material | 2 | Partially Supported | Minor | Medium |
| E-05 | No gamma phase | 2 | Partially Supported | Minor | Medium |
| E-06 | Unlike typical bulk alloys | 2 | Partially Supported | Minor | Medium |
| E-07 | Strain attributed to small diameter | 2 | Unsupported | Minor | High |
| E-08 | Advantageous for actuators | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Baranov et al. 2017, ref [3] | abstract | confirmed |
| C-002 | Salaheldeen et al. 2024, ref [6] | abstract | confirmed |
| C-003 | Chen et al. 2020, ref [4] | full text (accepted manuscript) | corrected |
| C-004 | Chen et al. 2022, ref [5] | abstract | confirmed |
| C-005 | Efstathiou et al. 2007, ref [12] | metadata | unverified |
| C-006 | Pataky et al. 2015, ref [17] | metadata | unverified |
| C-007 | Frolova et al. 2021, ref [8] | metadata | unverified |
| C-008 | Qian et al. 2011, ref [19] | abstract | confirmed |
| C-009 | Sahariah et al. 2013, ref [21] | abstract | confirmed |
| C-010 | Brown et al. 2007, ref [22] | abstract | confirmed |
| C-011 | ASTM E3097 | metadata | unverified |
| C-012 | arXiv:2611.24503 (Ni-Fe-Ga microwire transition temperatures) | full text | confirmed |

## Appendix C: Limits of this review

- Refs [8], [12] and [17] were reached only as records; several hosts holding open copies were not allowed by the session's network settings or refused the request.
- ASTM E3097 was not opened; checklist item P-14 is unverified judgement. P-16 and P-17 are also judgement without a benchmark source.
- Refs [3], [5], [6], [19], [21], [22] were read as abstracts only.
- No raw data or code is available. Wire widths were measured from the PDF images, assuming both SEM panels share a magnification.
- The related preprint C-012, which shares several authors with this paper, gives Ms of about 97 K (magnetometry, 10 kOe) for a Ni50Fe23Ga27 wire, far below the roughly 170 K that extrapolating this paper's data to zero stress would give. Wire, field and method may differ; no verdict here rests on it, but a zero-stress Ms for the present wire would be useful.
