# Checklist and reference triage

## Part A: Checklist

Techniques: laser floating-zone growth, SCXRD, powder XRD, Laue, micro-CT, HRXRD rocking curves, SEM/EDS, EBSD, XPS, work function. Ad hoc items are written for HRXRD, EBSD, XPS and work function. No core card was dropped.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, CIF and raw scans available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (FWHM, XPS, composition) described well enough to repeat? | C-AVAILABILITY / C-PROCESSING | Figs. 5, 8 |
| P-3 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | lattice constants, FWHM, work function |
| P-4 | Are compared samples prepared and measured alike (controls)? | C-CONTROLS | SBS vs SBB |
| P-5 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS / C-EVIDENCE | tails, XPS, crust |
| P-6 | Does each conclusion correspond to a result at the same strength? | C-EVIDENCE | abstract, summary |
| P-7 | Are samples, values and units consistent everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5-8 |
| P-9 | Is the number of growths, crystals and regions stated? | C-STATISTICS | growth, quality |
| P-10 | Are representative examples and exclusions explained? | C-STATISTICS / C-PROCESSING | Figs. 2, 5-7 |
| P-11 | Is rocking-curve width versus reflection order used to separate tilt from lateral coherence before interpreting? | ad hoc (benchmark: Barick et al., arXiv:1706.07920, which applies this Williamson-Hall relation to GaN-family material) | Fig. 5 |
| P-12 | Do the orientation maps constrain rotation about the surface normal (second IPF direction or pole figure)? | ad hoc (geometry; unverified judgement) | Fig. 7 |
| P-13 | Are XPS comparisons made on equivalently prepared surfaces? | ad hoc (unverified judgement) | Fig. 8 |
| P-14 | Is a work-function value accompanied by method, spectrum and reference? | ad hoc (unverified judgement) | p.18 |

## Part B: Reference triage

Record checks were run with verify_citations.py on every reference with a DOI or arXiv identifier. All resolved records match; no notice was reported. Ref. 24 lookup returned HTTP 429 there; its record was confirmed through OSTI. Refs. 18 and 28/29 identifiers were mangled by text extraction and were confirmed separately through OpenAlex (18, 28, 29 titles match). Refs. 11 and 16 titles differ only by MathML markup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 24 Levchenko | prior growth; lattice constants | pp.3, 8 | matches | high |
| 27 companion preprint | transport values; substrate case | pp.3, 18, 19 | matches | high |
| 18 Hori (ZrB2) | rocking-curve benchmark | pp.11, 18 | matches | high |
| 32 Dahlqvist | defect energetics | p.11 | matches | medium |
| 22 Peshev | ScB2 lattice and space group | pp.2, 8 | matches | medium |
| 25 Kubota, 26 Kawamichi | Sc-N bond, Al polarity | p.3 | matches | medium |
| 14 Wang, 15 Zhai | diborides as substrates | p.2 | matches | medium |
| 19 Crites | Ta-Hf carbide substrate | p.2 | matches | low |
| 30 Mayrhofer | B segregation analogy | p.7 | matches | medium |
| 39 Phelan | boride reproducibility | p.19 | matches | low |

All other references (1-13, 16, 17, 20, 21, 23, 28, 29, 31, 33-38, 40, 41) are background, low priority.

- **Incomplete citations:** a bare bracketed "[31]" appears twice on p.11 beside superscript numbering; ref. 31 concerns the LaB6-ScB2 eutectic and does not look like the intended source.
- **Uncited work:** none named.
