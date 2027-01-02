# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: exfoliated-flake magnetotransport (MR, Hall), Hall background decomposition into ordinary, anomalous and "topological" parts, bulk magnetometry. Ad hoc items are written for the Hall decomposition only.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2, 3 and S6 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (smoothing windows, α values, fit ranges)? | C-AVAILABILITY | SI B, C |
| P-3 | Do ρ, n, Hs, J, Ku and the residual amplitude carry uncertainties? | C-UNCERTAINTY | p.2–5 |
| P-4 | Are geometry (thickness, contact size) uncertainties carried into ρ and n? | C-UNCERTAINTY | p.2, 4 |
| P-5 | Is there a control in which the residual should vanish, and does it (above TN, above Hs, above-TN background choice)? | C-CONTROLS | Figs. 3d, S6d |
| P-6 | Is each ordinary alternative to chiral textures tested by a measurement? | C-CONTROLS | p.5–6 |
| P-7 | Does the residual survive changes of background temperature, α, smoothing? | C-PROCESSING | Figs. 3c, 3d, S1 |
| P-8 | Are both sweep directions and unsymmetrized Hall data shown? | C-PROCESSING | Fig. 3 |
| P-9 | Is the evidence for a tier-3 claim strong enough, and from more than one kind of measurement? | C-EVIDENCE | abstract, p.5–6 |
| P-10 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, IV |
| P-11 | Do sample lists and values agree throughout, and can numbers be recomputed? | C-CONSISTENCY | p.2–4, SI |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-13 | How many devices support each result, and are all shown? | C-STATISTICS | SI D |
| P-14 | Are exclusion choices (outliers, fit windows) disclosed and justified? | C-STATISTICS | SI B, C |
| P-15 | Is a non-monotonic Hall residual distinguished from inhomogeneous or multi-channel anomalous Hall and multicarrier effects before chiral textures are inferred? | ad hoc; benchmark Kimbell et al. [C-002] | p.5 |
| P-16 | Is a momentum-space (canting-driven Berry curvature) anomalous Hall term that is non-linear in M excluded? | ad hoc; benchmark Bac et al. [C-014] and Lee et al. [C-003] | p.5 |
| P-17 | Is there independent evidence (neutron, imaging, resonant probes) of a texture with non-zero scalar spin chirality? | ad hoc; benchmark Kimbell et al. [C-002] | p.5–6 |

Dropped core-card items: randomization/blinding (not meaningful for single-device transport); image duplication (no repeated images apply beyond P-12).

## Part B: Reference triage

Record checks by DOI/arXiv lookup (`verify_citations.py`) and Crossref search. All listed references with identifiers match their records; one record (ref. [28]) carries a correction notice (publisher record for doi:10.1103/PhysRevB.107.035142); the content of the correction was not opened, and only a background claim leans on [28].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] | ARPES: TN-independence of bands, electron pocket, DFT | p.1, 4 | matches | high |
| [5] | domain walls as THE source | p.1, 6 | matches | high |
| [7] | method basis for reading residual as chiral scattering | p.5 | matches | high |
| [16] | MnBi2Te4 chiral textures | p.1, 6 | matches | high |
| [19] | bulk linear Hall, second plateau, zero-field peak | p.2–4 | matches | high |
| [12] | EuIn2As2 THE | p.1, 6 | matches | medium |
| [14] | ARPES / time-resolved ARPES | p.1 | matches (DOI found by Crossref) | medium |
| [15] | J, Ku; growth | p.1, 3 | matches | medium |
| [17] | bulk Hall, MR magnitude | p.2–4 | matches | medium |
| [18], [22] | AFM domains at 0.12 T | p.3 | matches | medium |
| [23] | domains by RA-SHG | p.3 | matches (found by search) | medium |
| [24] | nanoflake carrier density, MR | p.4 | matches (found by Crossref) | medium |
| [28] | EuZn2As2 THE | p.6 | matches, correction notice | medium |
| [29] | EuAg4Sb2 skyrmion/moiré | p.6 | matches | low |
| [11], [27] | EuIn2As2 helix | p.6 | matches | low |
| [21] | theory of dome-shaped MR | p.2 | matches | low |

Background, low priority: [2], [3], [4], [6], [8], [9], [10], [13], [20], [25], [26] (records match).

Incomplete citations: "data for 140 nm was published before" (SI D) has no reference.

Relevant work not cited: Bac et al., "Topological response of the anomalous Hall effect in MnBi2Te4 due to magnetic canting" (arXiv:2103.15801), which attributes a Hall term non-linear in M to canting without planar chiral textures [C-014].
