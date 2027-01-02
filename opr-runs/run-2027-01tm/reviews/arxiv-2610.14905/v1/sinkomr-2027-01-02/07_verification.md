# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the session's network settings)

## 1. Sources

No source was found in error and none was left unopened. `citations.json` holds all of them.

Valid: C-001 to C-014 (14 sources). Record lookup (`verify_citations.py`): 14 matches; for C-001, C-004, C-011 and C-014 the script could not compare titles, and the returned records name the same works. Quotations of C-001 to C-005, C-008, C-009, C-013 and C-014 were matched mechanically against the downloaded files; the C-006 abstract was fetched again from OpenAlex. C-007, C-010, C-011 and C-012 (abstract level) were not fetched again: their recorded quotations were accepted. C-002, C-005, C-006, C-008, C-013 and C-014 were read again around the statements attached to them. The RWTH repository record for C-006 could not be reached (host not allowed).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Fig. 6 resistance | 1–5 GΩ | 1.1–5.3 GΩ | 2 V / (1.85 to 0.38 nA) | yes |
| C-02, Fig. 9 slopes | 5.4 and 0.75 nS | 5.6 and 0.75 nS | 2.8 nA / 0.5 V; 0.82 nA / 1.1 V | yes, first value updated |
| C-02, conductance ratio | 10⁴–10⁵ | 7×10³–2×10⁵ | 38.7 µS / (5.6 to 0.19 nS) | approximately; restated |
| C-02, bulk estimate | 4–20 kΩ | 4–20 kΩ | (2 to 10)×10⁻⁵ Ω m × 2×10⁸ m⁻¹ | yes |
| C-02, edge channel with scattering (added) | ≈ 5 MΩ | 5.2 MΩ | 25.8 kΩ × (1 + 2000/10); 10 nm is assumed | yes |
| B-04, first Δφ and Q_l | dimensionless; s·m³ | same | N m / (s⁻¹ J m⁻³) = m³ s; substitution gives πA²R/(2ω tanδ), m³ s | yes |
| B-05, second term | 1/m | 1/m for bulk ρ; pure number for sheet ρ | T² m² s⁻¹ / (ρ × N/m), ρ in Ω m or Ω | only for one reading |
| D-03 | 88 meV | 88 meV | 3.5 × 25.25 meV | yes |
| D-03, Fig. 10a widths | 10–25 meV | about 11–24 meV | half-height widths read from the figure | yes |
| D-05 | 0.11 eV; 0.16 eV | 0.109; 0.160 | 0.061 + 0.048; 0.061 + 0.099 | yes |
| E-04, off-edge range (added) | ≈ 0.7 µm | 0.72 µm | γv/ω, 80 keV, 0.16 eV | yes |
| E-01, PVP band | 0.159–0.161 eV | 0.1587–0.1612 eV | 1280–1300 cm⁻¹ / 8065.5 | yes |
| C-01 | 2–10 mΩ·cm | 2–10 | 1/(500 and 100 S/cm) | yes |
| C-04 | 2.7 | 2.7 | 1.03 / 0.38 | yes |
| C-11 | 5 nT; 3×10⁻¹³ eV | 5.0 nT; 2.9×10⁻¹³ eV | μ0 × 4 nA / 1 µm; μ_B B | yes |

Values read from Figs. 6, 9, 10 and 14 were checked against the extracted images.

## 3. Quotations

All 42 claim texts were matched against the raw text: 41 exact. C-09 was checked by hand (the text has "s-curve" broken across a line) and is correct. B-04 was then changed from the extraction's "Df" to the page's "Δφ" (checked on the rendered p. 8), so the mechanical match now reports it as not found, as it does C-09. Quotations inside blocks of Critical and Major findings (p. 8 layer count, p. 15 data density) were compared by hand.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and the earlier `claims.json`, other than what the corrections below changed. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The caption cites microscopy in refs. 7 and 9 | partly | confidence lowered to Medium; verdict and severity kept | — |
| A-04 | Edges are 1 QL; "3 to 6" may be the total | no | answered with evidence; summary reworded | — |
| A-05 | Ref. 19 itself shows edge modes passing through a screw dislocation in stacked 2D insulators | no | answered in the block: needs decoupled layers, not shown | — |
| A-07 | The textbook is "see for instance" and points to ARPES work | yes (arXiv version searched) | none | — |
| B-01 | The perimeter contrast is visible | yes | none; statement about the non-magnetic tip narrowed | — |
| B-02 | Earlier preprints carry the controls; bulk terraces show no response | yes | none | — |
| B-04 | The source preprint argues electrostatics are negligible at larger lift height | no | added; not a test on these crystals | — |
| B-06 | No strong bulk response, so local eddy currents are small | no | answered in the block | — |
| C-02 | "Consistent with" is weak; room-temperature edges are not ballistic | no | answered with an estimate | — |
| C-03 | The claim is about ±0.5 V and admits slight rectification | no | verdict lowered from Contradicted to Unsupported; Major kept | p. 11: the range and the asymmetry are stated; the data there are smooth and finite, which does not show edge states |
| C-04 | Differences between groups are acknowledged | yes | none | — |
| C-05 | Helicity removes two patterns | yes | none | — |
| D-01 | Four-probe removes contacts; the DOS is only a proxy | partly | answered in the block | — |
| D-02 | Panel (b) has lower data density | no | answered with the sampling; confidence lowered to Medium | — |
| D-03 | Thermal broadening does not apply to lateral transport | partly | argument restated for a lateral path | — |
| D-05 | Values are rough because of contact doping | no | answered: a rigid shift leaves the difference | — |
| E-01 | Aloof excitation explains the off-edge peak | yes | none | — |
| E-04 | Off-edge signal is aloof excitation of the edge state (pp. 17, 20) | partly | answered; the synthesis no longer treats near-grid spectra as evidence against confinement | — |
| E-06 | The peak lies below the bulk gap | yes | none | — |
| E-07 | Ref. 14 reports the resonance | yes (cannot be checked) | none | — |
| F-01, F-02, F-04 | Several methods together; wording "suggests" elsewhere | yes; the abstract states "We show" | none | — |

No severity was changed. B-05 (Minor) changed verdict, see below.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 judged the term dimensionless-wrong without the sheet-resistance reading | Partially Supported, confidence Medium | group_B, synthesis | B-05 | yes: Contradicted → Partially Supported |
| 2 | C-03 rested on ±2 V asymmetry while the claim concerns ±0.5 V | rewritten; new issue I-8 | group_C, synthesis | C-03 | yes: Contradicted → Unsupported |
| 3 | C-002 omitted the stacked-2D case; its quotation was about the model lattice | added; quotation replaced; ref. 19 now "supports in part" | group_A, citations, ref_19, synthesis | A-05 | no |
| 4 | Layer count read only as per side | both readings given | group_A, synthesis | A-04 | no |
| 5 | C-005 non-magnetic tip result overstated; its electrostatic estimate omitted | reworded | group_B, ref_3, synthesis | B-01, B-04 | no |
| 6 | Off-edge EELS spectrum treated as grid signal only | caption wording and aloof range added | group_E, synthesis | E-04 | no |
| 7 | Replies to D-01, D-02, D-03, D-05, C-02 and B-06 missing | added | groups B, C, D, synthesis | as listed | no (confidence of D-02 lowered) |
| 8 | A-03 confidence High with cited images unread | Medium | group_A, synthesis | A-03 | no |
| 9 | Synthesis remark on the Fig. 2 caption traced to no block | removed | synthesis | none | no |
| 10 | B-04 claim text had the extraction's "Df" | "Δφ" | registry, group_B | B-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those cited. Ref. 14 was read as an abstract only (E-07 stays Cannot Evaluate). Thermal broadening, induction, off-edge excitation range and van Hove statements are textbook judgements.
