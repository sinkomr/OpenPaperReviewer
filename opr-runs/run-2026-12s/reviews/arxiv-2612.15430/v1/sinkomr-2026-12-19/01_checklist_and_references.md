# Phase 1: Checklist and reference triage

Standard review: no user concerns, so no items tagged `user`.

## Part A: Checklist

### Core cards (all seven apply; no item dropped)

| Item | Question in short | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; data statement (p. 6) |
| P-2 | Is analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | angular fit, Hc extraction, exponential fit (pp. 3–5) |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | M0, A2, A4, Tord, TRMCD, HC, ΔT |
| P-4 | Are uncertainties carried into derived quantities (ratio 1.5, T0, ΔT)? | C-UNCERTAINTY 2 | pp. 3–5 |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | SQUID, RMCD, SNVM (field, temperature, microwave frequency) |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | RMCD (non-magnetic region, paramagnetic phase), SNVM (non-magnetic reference), SQUID (background) |
| P-7 | Were ordering or selection protected from expectation (which flake, sweep order)? | C-CONTROLS 2 | flake selection (p. 3), measurement order |
| P-8 | Is each headline interpretation tested against its ordinary alternatives by measurement? | C-CONTROLS 3 | ferrimagnetism; "higher ordering temperature"; edge coercivity |
| P-9 | Is each step from raw data to plotted result described? | C-PROCESSING 1 | Fig. 2 background, Fig. 3 loops and HC, Fig. 4 iso-B images |
| P-10 | Are unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 3c,d, Fig. 4d |
| P-11 | Do features survive reasonable changes in processing (fit window, harmonics)? | C-PROCESSING 3 | 2θ vs 2θ+4θ fit; 14–70 K fit window; Tord from dM/dT |
| P-12 | Is the strength of evidence matched to the tier of each claim? | C-EVIDENCE 1 | ferrimagnetism; higher ordering temperature |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | ferrimagnetism, ordering temperature, edge coercivity |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, Conclusion |
| P-15 | Does any value lie beyond an established limit or far beyond others' values? | C-EVIDENCE 4 | TRMCD ≈ 70 K against Tc ≈ 25 K and 87 K for the reduced form |
| P-16 | Are the same samples and values named identically everywhere? | C-CONSISTENCY 1 | sample list; coercive fields; temperatures |
| P-17 | Can quoted numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | ratio 1.5, T0 ln 2 = 16.5 K, M(θ) from fit values |
| P-18 | Does each figure show what the text says, with axes, units and scale bars? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-19 | Are panels presented as separate measurements actually different data? | C-CONSISTENCY 4 | Fig. 2a vs 2b (same data, different fit), Fig. 3c loops, Fig. 4d |
| P-20 | Number of independent samples per result, and what counts as one? | C-STATISTICS 1 | one assembly, one RMCD flake, one SNVM flake |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | fourfold term; HC trend |
| P-22 | Analysis choices (which data, which flakes, exclusions) disclosed? | C-STATISTICS 3 | "anomalous points", fit range excluding 2–10 K, choice of images |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 2a,b scatter, Fig. 3c noise, Fig. 4 pixel noise |

### Ad hoc items

Techniques the paper uses: SQUID magnetometry of an oriented ensemble (with angle scan, M(T), hysteresis); RMCD microscopy with temperature series; scanning NV microscopy in iso-B mode; an empirical Hc(T) analysis; PXRD, Raman and AFM (supporting only); the magnetic-structure assignment (ferrimagnet) itself. Items written for: SQUID, RMCD, SNVM, the Hc(T) analysis and the ferrimagnetic assignment. Not written for PXRD, Raman or AFM (their data are in the missing Supporting Information and support no headline claim directly).

| Item | Question | Source / benchmark | Where it applies |
|---|---|---|---|
| P-24 | SQUID, small sample on a substrate: is the diamagnetic and holder background quantified and subtracted, and is moment normalised to sample mass or moles? | ad hoc; benchmark [C-009] (Buchner et al. 2018, abstract read) | Fig. 2, p. 3 |
| P-25 | SQUID, oriented ensemble: is the alignment (mosaic spread) quantified, and is sample position and centring stated, since rotation of an off-centre sample distorts M(θ)? | ad hoc; benchmark [C-009] | Fig. 2a–c |
| P-26 | SQUID: is the ZFC and FC protocol stated, and is the ordering temperature defined so that it can be compared with others (ZFC peak, FC onset, χT maximum, M² extrapolation)? | ad hoc; unverified judgement (standard practice in molecule-based magnetism; no single source) | Fig. 2d–f |
| P-27 | RMCD: is laser power and heating stated, and is the magnetic signal separated from field-independent optical background (birefringence, interference through the stack) by field reversal, with the background shown? | ad hoc; benchmark [C-010] (Huang et al. 2017; abstract of the arXiv version read in Phase 7: MOKE microscopy of CrI3 flakes, not RMCD as such) | Fig. 3 |
| P-28 | RMCD: is the probe depth (absorption) given, and is the thickness of the probed region compared with the flake thickness before bulk behaviour is attributed to it? | ad hoc; unverified judgement | pp. 4–5 |
| P-29 | RMCD: is the coercive field defined and extracted by a stated procedure, and is a loop with a non-saturating slope handled (slope subtraction)? | ad hoc; unverified judgement | Fig. 3a,c,d |
| P-30 | SNVM iso-B: is the microwave frequency, NV axis, tip–sample distance and field range stated, and is it shown how the iso-B condition is kept as the applied field changes? | ad hoc; benchmark [C-011] (Rondin et al. 2014, abstract read, does not settle the point: unverified judgement) | Fig. 4d |
| P-31 | SNVM: is contrast from stray field of a uniformly magnetized flake (concentrated at edges) separated from true local reversal, for example by comparison with a forward-modelled stray field? | ad hoc; benchmark [C-012] (Thiel et al. 2019, ref. 52, abstract read) | p. 6 |
| P-32 | SNVM: are images registered (drift) and is the noise per pixel quantified, so edge versus interior differences can be judged? | ad hoc; unverified judgement | Fig. 4d |
| P-33 | Hc(T) analysis: is the functional form chosen against alternatives, over a range that justifies it, and is the source cited for it applicable to the material (garnet films) and regime used? | ad hoc; benchmark [C-004] (Vértesy et al. 1992, abstract read) | Fig. 3d, p. 5 |
| P-34 | Assignment of ferrimagnetic order: does a measurement distinguish antiparallel Fe and ligand sublattices from ferromagnetic or canted-antiferromagnetic order (saturation moment per formula unit, element-specific probe, high-field slope)? | ad hoc; benchmarks [C-006] and [C-007] (refs. 38, 39, abstracts read) | title, abstract, Fig. 1a |

## Part B: Reference triage

Record checks were done in this run with `scripts/verify_citations.py` on the 13 references below that have a findable DOI. The DOIs were found by title search in the OpenAlex record (the paper's reference list prints none). Result: 12 `matches`; 1 `mismatch` on first author (ref. 32, see below). Notices on records: none seen in the records returned (the lookup returns notices when present).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 36 Wang et al., Chem. Mater. 2021 | Sole support for structure, easy axis perpendicular to layers and the uniaxial anisotropy; basis of synthesis; source of "glassy spin dynamics" | pp. 2–3 | matches | none found | high |
| 37 Sun et al., ACS Mater. Lett. 2026 (authors' own) | Source of Tc ≈ 25 K for powder samples, of exfoliation and dry-transfer method, and of the electrical-transport outlook | pp. 2, 3, 4, 6 | matches | none found | high |
| 38 DeGayner et al., JACS 2017 | Support for "similar enhancement of magnetic ordering temperature upon ligand-centred reduction"; basis for the surface-reduction explanation of the higher TRMCD | p. 2, p. 4 | matches | none found | high |
| 39 Jeon et al., JACS 2015 | Same as 38 | p. 2, p. 4 | matches | none found | high |
| 47 Vértesy et al., JAP 1992 | Basis of the exponential Hc(T) form | p. 5 | matches | none found | medium |
| 48 Vértesy et al., J. Phys. D 2002 | Same | p. 5 | matches | none found | medium |
| 50 Wu et al., Science 2019 | Method citation for SNVM iso-B mode | p. 5 | matches | none found | medium |
| 51 Gao et al., Nat. Commun. 2024 | Method citation for iso-B contrast ("fluorescence contrast traces contours of the local magnetic field") | p. 5 | matches | none found | medium |
| 52 Thiel et al., Science 2019 | Basis for SNVM of 2D magnets, domains | p. 5 | matches | none found | medium |
| 19, 32 Lobo-Checa 2024; Isufi Neziri 2025 | Support for "ferrimagnetic order has been unveiled by XMCD in monolayer Fe2(9,10-dicyanoanthracene)3 and Ni(tetracyanoethylene) on Au(111)" | p. 2 | 19 matches; 32 `mismatch` on first author only: the paper prints "Neziri, E. I." and the record lists "Egzona Isufi Neziri", a surname form difference; title, year, venue agree | none found | medium (tier-1 background claim, but the abstracts describe ferromagnets) |
| 21, 25 López-Cabrelles 2018, 2021 | Background: antiferromagnetic order in thin MOF flakes | p. 2 | 21 matches; 25 found by title (JACS 2021, jacs.1c07802) | none found | low |
| 5 Huang et al., Nature 2017 | Background and RMCD practice | pp. 1, 4 | matches | none found | low |

Background references checked by record only and listed on one line (low priority, none with a mismatch, not found or notice): refs. 1–4, 6–18, 20, 22–24, 26–31, 33–35, 40–46, 49, 53, 54. The record of these was not looked up individually (their identifiers are not printed in the paper's list), so for them the record check is `not checked`, except refs. 5, 19, 21, 25, 32 (done above). Priority depends only on how much the argument leans on a reference.

### Incomplete or placeholder citations in the text

- None of the form "[ref]". Reference 12 is printed as "Adv. Mater. 2026, e72994" and ref. 14 as "Small 2025, 21 (39), e06671" (article-number style with no page range, which is normal for these journals). Ref. 53 is printed as "Nat. Nanotechnol. 2026, 21, 359-365". No entry is missing for any in-text number.
- The text of the equation for the Hc(T) fit is garbled in the PDF text layer; a reader of the PDF figure sees it correctly.

### Relevant work not cited

- No specific uncited source could be named with confidence. A single web search for imaging of magnetic domains in exfoliated MOF flakes by magneto-optical, NV or MFM methods found no prior example, which neither supports nor contradicts the novelty claim (A single search is not a literature review; see claim E-05.)

## Citation ids reserved for this phase

C-004 Vértesy 1992 (ref. 47); C-006 DeGayner 2017 (ref. 38); C-007 Jeon 2015 (ref. 39); C-009 Buchner 2018; C-010 Huang 2017 (ref. 5); C-011 Rondin 2014; C-012 Thiel 2019 (ref. 52). The full citations table is built in Phases 3, 4 and 7.
