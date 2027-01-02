# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-009 (9 sources). `citations.json` was written in this phase. The record lookup matched six records. The three "mismatch" results (C-003, C-006, C-007) are year differences between the arXiv preprint and the journal article cited (2025/2026, 2019/2020, 2009/2010); author and title belong to the same work (C-006's arXiv record has the earlier title).

Passages re-read in this phase: C-001 (Fig. 3c,d and the Fermi-level and calculation passages), C-002, C-003, C-004, C-005, C-006, C-007 (Eq. (1.2)), C-008, C-009. All were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2: calculated loop radius (Fig. 2b) | about 0.33 Å⁻¹ | 0.33 | 500 dpi render; √(0.16² + 0.29²) = 0.331; loops on kx axis 0.29–0.355 | yes |
| D-02, I-2: overlay radius (Fig. 5d) | 0.16–0.17 Å⁻¹, centre ky ≈ +0.035 | 0.164–0.168, +0.035 | 600 dpi render; 1110 px/Å⁻¹ in kx, 1195 in ky; triangle centroids | yes |
| D-02: mean map value inside triangles | −0.03 to +0.04 | −0.02 to +0.02 | embedded image of panel d, (red − blue)/255, polygons read from the render | yes, within method |
| D-02: pixel noise; random-patch scatter | 0.05; 0.08 | 0.03–0.05; 0.06–0.09 | residual from 9–25 px local means; 600 patches, two ky ranges | wording changed to ranges |
| D-01: kx antisymmetry | correlation −0.998 to −0.999 | −0.998 to −0.999 | map against its mirror image | yes |
| D-01: background and inner reversal at −2.0 eV | ±0.4 to ±0.6; about 0.1 | 0.40–0.53; 0.08–0.14 | same images | yes |
| C-03, I-1: σxy at −0.1 eV (Fig. 4b; Fig. 3) | −1680; −1470 | −1690; −1467 | render; pixel colour trace of Fig. 3 | yes |
| C-09, C-07, I-4: σ^AM, σ^FM (Fig. 4b) | −1440 to 0 between 0.001° and 0.01°; FM −650 | same | render | yes |
| C-03: ratio to measurement | more than 10⁴ | 1.47–1.68 × 10⁴ | 1470/0.10, 1680/0.10 | yes |
| C-03 (added): ratio at −0.02 eV | — | about 10³ | Fig. 3, θ = 0, reads −148; 148/0.10 = 1.5 × 10³ | added |
| C-03: depth of loops below −0.1 eV | 1.4–1.6 eV | 1.40–1.62 | 1.50 − 0.1; 1.72 − 0.1 | yes |
| D-06: offset | 0.5–0.75 eV | 0.53–0.75 | 2.25 − 1.72; 2.25 − 1.50 | yes |
| Methods: e²/(hc) | about 580 Ω⁻¹cm⁻¹ | 578 | 3.874 × 10⁻⁵ S / 6.7 × 10⁻⁸ cm | yes |
| B-01: canting from moments | 1 × 10⁻⁴ to 1 × 10⁻²°; 4 × 10⁻⁴° | 1.2 × 10⁻⁴ to 1.2 × 10⁻²°; 3.7 × 10⁻⁴° | m/4.6 rad | yes |

Figures looked at by eye: Figs. 2, 3, 4, 5 and the review's overlay figure. The loop positions, the overlay mismatch and the absence of structure at the overlay are visible without the pixel measurements.

Occupied-band argument: Eq. (1.2) of C-007 weights each pair of bands by f(εn) − f(εn′), so the mutual term of two filled bands is zero and the sum of their curvatures has no singularity at the loop. It does not exclude a response from the same two bands where one is partly empty near A; the review states this limit.

Symmetry argument: in P63/mmc with the origin at the Mn inversion centre, the only mirror perpendicular to c is {m001|0,0,1/2}, which leaves kz = 0 and π/c invariant. This agrees with C-005.

## 3. Quotations

All 28 claim texts were matched by program: 24 exact, 2 as words only (A-01, B-02), 2 not found (A-06, D-06). The four were checked by hand against the text and are verbatim; the misses come from symbols, a hyphenated line break and a page break.

## 4. Consistency

`claims.json` was built from the registry and blocks. After the changes below, verdict, severity and confidence agree in blocks, synthesis table and `claims.json`. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | NL2's absence without canting is stated on p. 2 | yes | none; the conclusions still say two symmetry-enforced sets | — |
| A-02 | the operation named, {Mz\|0,0,c/2}, is the right mirror; only the label "glide" and the second element are wrong | partly | severity lowered, Major to Minor | p. 3, "protected by mirror symmetry Mz and glide symmetry Gz = {Mz \| 0, 0, c/2}": that operation acts on both planes, so protection of both sets survives the correction |
| B-05 | the abstract says nodal lines and AHC, and the AHC does change | yes | none | — |
| C-01 | method is in the supplement | yes | none | — |
| C-02 | Fig. 3 does not reach −1.6 eV, so nothing contradicts the sentence | no | verdict lowered, Contradicted to Unsupported; severity kept | Fig. 3 (p. 3), axis ends at −0.54 eV: the paper shows no data at −1.6 or −0.9 eV that could conflict with the claim |
| C-03 | the comparison should use the measured Fermi level; the same bands give curvature near the top | partly | answered with evidence (−0.02 eV value); the loop contribution still cancels | — |
| C-04 | "huge" may mean the calculated value | yes | none | — |
| C-05 | p. 4 says the kz = π/c contribution dominates and collapses | yes (no decomposition shown; Fig. 4b collapse precedes the gap) | none | — |
| C-09 | p. 4 ties the collapse to NL1 gapping out | yes | none | — |
| C-07 | p. 4 states the range 10⁻⁴–10⁻³° | no | answered with evidence; Major kept, since the abstract and conclusions drop the range and p. 2 expects up to 0.03 | — |
| D-01 | structure changes with energy | yes | none | — |
| D-02 | p. 4 says resolution limits the assignment | yes: the caveat does not cover the position of the overlay | none | — |
| D-03 | the paper claims only a signature | yes | none | — |
| D-06 | p. 4 explains the shift by a surface state | yes; no number is given | none | — |
| E-01 | samples are p-type, and the sentence follows from that | yes | none | — |
| E-02 | the model does show canting sensitivity | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Major although its block says no conclusion needs the label or number of elements | severity Minor; I-3 retitled; note added under Minor points | group_A, 06, claims.json | A-02 | no (severity) |
| 2 | C-02 rated Contradicted on a figure that does not cover the energy in question | verdict Unsupported; strongest reading rewritten | group_C, 06, claims.json | C-02 | yes |
| 3 | measured-AHC comparison made only at −0.1 eV | −0.02 eV value added; limit added | group_C, 06 | C-03 | no |
| 4 | "Blocked by C-01" on claims that fail on their own | removed | group_B, group_C, claims.json | B-05, C-03, C-07 | no |
| 5 | noise and scatter given as single values | given as ranges | group_D, 06 | D-02 | no |
| 6 | C-07 block did not address the range stated on p. 4 | defence note added; I-4 mentions it | group_C, 06 | C-07 | no |
| 7 | D-06 block described refs. [31], [92] without their having been opened | reworded as what the paper cites them for | group_D | D-06 | no |
| 8 | citation verification recorded as partial; every source relied on was opened and confirmed | set to all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that a verdict rests on. Refs. [31], [73], [90], [91], [92] of the paper were not opened, and the review makes no statement about their content. Published versions of the preprints read were not opened.
