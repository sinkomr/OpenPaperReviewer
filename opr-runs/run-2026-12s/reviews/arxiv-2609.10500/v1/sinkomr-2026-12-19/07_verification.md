# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes

Tools used in this phase: Crossref API (rate-limited, with a descriptive User-Agent), direct fetches of nature.com and arXiv, `verify_citations.py`, `build_claims.py`, and my own re-reading and re-digitising of the cropped figure images (`f1bc.png`, `f4a.png`, `f4c.png`, `hi7-07.png`, `hi8-08.png`) and of Fig. 3 of [5].

## 1. Sources

`verify_citations.py` was run on `citations.json` (24 entries): 21 records resolved and agree on first author and year; 3 entries have no identifier (C-007, C-009, C-024). For C-008, C-010 and C-011 the resolved record's title differs from the title the paper cites (expected; see below).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | [12] Hong et al. | full_text | error in the review's wording (not in the citation) | other | The review wrote that [12] has no I–V characterisation; it has one I–V curve (Fig. S8, sputter/transfer-Au sample, "asymmetric ... due to the built-in junction ... and different Schottky junctions"). Patched in A-03, ref_12, synthesis I-5. Verdict "Does not support" and A-03 Unsupported unchanged. Status corrected. |
| C-007 | [14] Block et al. as cited | none | could not open: not found | – | Kept as unverified. Crossref (title; Nature Nanotechnology 2020–2022 by ISSN) gives no such record; the nearest Block item (doi:10.1038/s41565-021-00957-6, Nat. Nanotechnol. 16, 1195, Dirac-fluid thermal diffusivity) is a different subject. The review's wording ("could not be located", "did not resolve") is fair; no statement in the review says the work does not exist. |
| C-008 | [21] Sung et al. as cited | metadata | could not open: record differs | – | Kept as unverified. Same first author, volume, pages and year as doi:10.1038/s41567-019-0730-2 (Nat. Phys. 16, 171, perovskite films); no Crossref record with the cited title. The review's wording ("record differs from the cited title and journal") is fair. |
| C-009 | [28] Wang et al. as cited | none | could not open: not found | – | Kept as unverified. Crossref title, journal-by-ISSN-and-year and keyword searches found nothing. Wording fair. |
| C-010 | [25] Nie et al. | metadata | record differs in title | – | Journal, volume, pages and year match doi:10.1021/nn504760x, whose title says "Few-Layer MoS2" against the paper's "monolayer MoS2". The review's cosmetic note is fair. Unverified. |
| C-011 | [24] Ridley | metadata | record differs in title | – | Pages, journal and year match doi:10.1088/0268-1242/4/12/016, "Hot phonons in high-field transport". Fair. Unverified. |
| C-012 | [22] Tielrooij et al. | metadata | record differs in title | – | doi:10.1038/nnano.2015.54: "... on a femtosecond timescale through efficient carrier heating" against the paper's "sub-picosecond ... thermalization". Fair. Unverified. |
| C-013–C-024 | [23], [18], [16], [26], [17], [27], [8], [11], [9], [20], Munafò 2017, JCGM 100:2008 | metadata or none | could not open | – | Records match (Crossref) except C-024 (no identifier). None of these carries a Critical or Major finding or a Contradicted verdict. Unverified. |

Valid (opened in Phase 7 and confirmed): C-001, C-002, C-003, C-005, C-006 (5 sources), and C-004 as corrected.

Checks of the sources behind Critical, Major and Contradicts findings:

- **C-001 [5]** (arXiv:1201.5284): I viewed Fig. 3 (phonon dispersion of single-layer MoS2) myself. Acoustic branches top out at ≈28.7 meV (K and M); the lowest optical branches start at ≈34.8 meV at Γ; the caption gives E2g and A1g at 48 and 50 meV. The quotation "The gap in the phonon dispersion completely separates the acoustic and optical branches" is in the PDF (line break "sepa-rates"). Mobility ≈410 cm²/Vs (abstract). Review's readings hold within ±1 meV. Note not stated in the review: the highest optical branch at Γ is ≈57.6 meV, essentially at 2 × 28.7 meV, so the energetic window for the Klemens channel is open for the 48–50 meV modes but near its upper edge (see defence row E-06).
- **C-003 [7]**: abstract quotation "intrinsic response times as short as 3 ps" found verbatim. The data shown are at 5 K, 0 V gate, fluence 8 µJ/cm²; the text says "the fast carrier recombination times determine the speed". Supports the review's use (Contradicts the µs–ms use).
- **C-005 [10]**: no occurrence of "transient", "time-resolved", "nanosecond" or "response time" in the page text; abstract quotation on PVE (accumulation) versus hot-carrier PTE (depletion) found. Confirmed.
- **C-004 [12]**: no occurrence of "Ohmic", "picosecond", "time-resolved", "terahertz" or "bandwidth"; abstract quotation on ≈150 µs found; one I–V curve in the supplement (corrected above).
- **C-006 [15]** (arXiv:1507.06251): "f = 0.55/τ = 100 GHz" for 5.5 ps, "RC-limited to τ > 0.4 ns for the thinnest devices", "instrument-limited higher bound of ~1.6 ns" all present. The 5.5 ps value comes from a two-pulse photocurrent autocorrelation, which is not set by the circuit RC (added to ref_15). The review's use (benchmark for stating IRF and RC) is fair.
- **C-002 [6]**: quotation about ≈130 cm²/Vs found in the saved full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-4: 1/(2πτ) | 3.28 and 11.2 GHz | 3.28 and 11.21 GHz | 1/(2π × 48.5 ps) = 3.28 GHz; 1/(2π × 14.2 ps) = 11.21 GHz | yes |
| B-03: √3/(2πτ) (0.5 amplitude) | 5.7 and 19.4 GHz | 5.68 and 19.41 GHz | √3 × 3.28 = 5.68; √3 × 11.21 = 19.41 | yes |
| B-03: 0.55/τ ([15]) | not stated as a number | 11.3 and 38.7 GHz | 0.55/48.5 ps; 0.55/14.2 ps | consistent (both measured values are below it) |
| B-03, I-4: f·τ | 0.21 and 0.11 | 0.213 and 0.107 | 4.4 GHz × 48.5 ps; 7.5 GHz × 14.2 ps | yes |
| B-03: bandwidth ratio vs lifetime ratio | 1.7 vs 3.4 | 1.70 vs 3.42 | 7.5/4.4; 48.5/14.2 | yes |
| B-03, I-4: MoSe2 factor below the 0.5-level allowance | ≈2.6 | 2.59 | 19.41/7.5 | yes |
| B-03: 0.707 crossings in Fig. 1c | ≈3.3 and ≈5 GHz (±0.5) | 3.4 and 5.8 GHz by raw digitisation; 3.3 and 5.2 after rescaling so that the 0.5 crossings equal the labelled 4.4 and 7.5 GHz | log-log digitisation of the curves in `f1bc.png` (calibration ±4–10 %) | yes within ±0.5 (teal at the edge) |
| B-04, C-03: cold-carrier transit | 1–15 ns for 0.5–2 µm at 100 cm²/Vs | 0.97 ns (0.5 µm), 3.9 ns (1 µm), 15.5 ns (2 µm) | D = μkT/e = 100 × 0.02585 = 2.59 cm²/s; t = L²/D; μ = 10 gives ten times longer | yes. (The paper's own "hundreds of picoseconds across micron-scale distances" would correspond to L ≈ 0.3 µm; either way ≫ 50 ps. A 45 ps transit at μ = 100 needs L ≈ 0.11 µm.) |
| D-03, Topic 5: pulse energy | 12.5 pJ | 12.5 pJ | 1 mW / 80 MHz | yes |
| D-01, D-03: focused spot | ≈0.7 µm FWHM | 0.69 µm | 0.51 λ/NA = 0.51 × 680 nm/0.5 | yes (diffraction-limited; true spot not stated) |
| D-03, E-07: peak fluence | ≈2 mJ/cm² | 2.3 mJ/cm² | 4 ln2 E/(π d²) = 2.773 × 12.5 pJ/(π × (0.694 µm)²) | yes |
| D-03, Topic 5: absorbed photon density | ≈10¹⁴–10¹⁵ cm⁻² | incident peak 7.9×10¹⁵ cm⁻²; absorbed 8×10¹⁴ to 5×10¹⁵ for 10–60 % absorption | F/hν with hν = 1.82 eV | range corrected to ≈10¹⁵ (about 4×10¹⁴ monolayer to a few 10¹⁵ for tens of nm); absorption fractions are my assumption |
| E-05, E-06: phonon energies | 28.7 meV ≈ 6.9 THz; 34.8 meV ≈ 8.4 THz; 48/50 meV ≈ 11.6–12.1 THz | 6.94, 8.41, 11.61, 12.09 THz | 1 meV = 0.2418 THz | yes |
| E-05: gap | ≈6 meV ≈ 1.5 THz | 6.1 meV = 1.47 THz | 34.8 − 28.7 | yes |
| E-06: twice the acoustic maximum | ≈57 meV | 57.4 meV = 13.9 THz | 2 × 28.7; exceeds 50 meV (and 48 meV) by 7.4 meV | yes |
| A-01: R·C illustration | 50 ps for 10 kΩ and 5 fF | 50 ps | 10⁴ Ω × 5×10⁻¹⁵ F | yes (illustration only; R and C are not given by the paper) |
| C-02 and D-01: Fig. 2d FWHM | ≈6.5 µm (±1), ≈9× the spot | ≈5 µm (±1), ≈7× | half of 235 pA = 117 pA; left crossing between −3 µm (68 pA) and −2 µm (180 pA) at ≈ −2.6 µm; right crossing between 2 µm (165 pA) and 3 µm (35 pA) at ≈ +2.4 µm | **no**: corrected to ≈5 µm and ≈7× (all files) |
| E-01, E-02: Fig. 4c differences | "within ≈3 ps" | 3, 0, 5 ps (τPTE ≈ 29, 45, 70; τph-ph ≈ 32, 45, 65) | read from `f4c.png` | **no**: corrected to "within ≈5 ps" |
| E-01: 1/e times of Fig. 4a | ≈100, ≈55, ≈15 ps (±10 %) | 96, 49, 15 ps | digitised curves, first point at or below 0.37 | yes (13 nm at the limit of ±10 %) |
| E-01: values at 150 ps | ≈0.29, 0.14, 0.03 | ≈0.29, 0.14, 0.03 | read from `f4a.png` | yes |
| E-01: components of Fig. 4a (new in Phase 7) | – | slow ≈167, 89, 53 ps; fast ≈22, 9, 13 ps at 5, 13, 30 nm | two-exponential least squares on digitised traces for t > 3 ps (rms 0.006–0.010 of the peak); times ±15 % | none rises 32 → 45 → 65 ps; review's conclusion holds in a more precise form (edited) |

### Values read off figures (Critical and Major findings)

- Fig. 4a and 4c (E-01, E-02): see the three rows above; the readings hold.
- Fig. 2c inset and 2d (D-01, C-01, C-02): lifetimes ≈44.6 ps flat (13 points, ≈40–48 ps); peak current 235 pA at 0, 225 at +1, 165 at +2, 35 at +3, 13 at +4 and +5; Au side ≈180 pA at −2 µm, ≈98 pA at −4 µm (≈42 % of the peak). The ≈100 pA at −4 µm in the Au holds; only the width was corrected (above).
- Fig. 3a, 3c, 3e (C-05): Ifast peak ≈160 pA (3a, +0.3 V) and ≈127 pA (3c, −0.3 V); Fig. 3e points at ≈150–158 pA near −0.3 V and 150–168 pA over ±1 V. Slow-component amplitude ≈−510 and ≈+450 pA at ∓1 V (3f). The ≈20 % panel disagreement holds.
- Fig. 1b, 1c (B-02, B-03, A-01): the red trace's 10 % level lies left of the plotted range (0.14–0.18 at −15 ps); its 10–90 % rise is therefore at least ≈11 ps; the teal trace's is ≈9–10 ps by eye. The review's "≈10 ps (±3 ps)" holds, at its upper side for MoS2/Au. The decay readings for 48.5 ps (≈35–60 ps from segments of the red trace, with a ≈0.12 pedestal) and for 14.2 ps agree within the stated reading uncertainty. The crossings at the 0.5 guide line are 4.4 and 7.5 GHz as labelled.

## 3. Quotations

`build_claims.py` matched 30 of the 31 claim texts exactly. The one not found, E-09 ("... zero-bias, ultrafast, self-powered devices."), differs only by the line-break hyphen in "self-\npowered" (paper.txt lines 34–35); checked by hand, verbatim, location Abstract (p. 1) confirmed.

All other claim texts used by Critical and Major findings (D-01, E-01, E-04, E-09, A-01, B-03, B-04, C-06, A-03, A-05, E-02, E-03, E-06, E-07, E-08) are among the 30 exact matches. In addition I matched the 83 distinct double-quoted strings in the synthesis, scrutiny blocks, methods file and registry against the paper text. The ones not found are the review's own section titles and abbreviations (for example the registry's coverage-table sentence starts, with ellipses; "Hot-carrier super-diffusion"; "Phonon engineering" capitalised), plus two shortened quotations that I made exact ("eliminate external parasitic delays" in A-01's summary and "governed by non-equilibrium hot-carrier transport" in B-04's). One real misreading was found and corrected: the Methods sentence "680 nm probe beam resonant with the A-exciton transition" (p. 12) belongs to the pump–probe paragraph, but the review had used it as a description of the electrical excitation (D-01, D-03, registry D-03, methods Topic 5, synthesis I-1, extraction Q-12). The quotation is verbatim; the application was loose and is now worded as an inference for MoS2 devices only.

## 4. Consistency

After my edits I re-ran `build_claims.py --write`: verdict, severity and confidence in the 31 scrutiny blocks, the registry, the synthesis Appendix A table and `claims.json` agree (the script reports 0 problems). No claim's verdict, severity or confidence differed between the blocks and the synthesis table before or after the edits. Counts: 15 Partially Supported, 12 Unsupported, 4 Supported; 4 Critical, 13 Major, 10 Minor.

## 5. Defence pass

Severity is re-rated on the rubric's tests alone. "Standing" below means the rating after the pass.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical, Unsupported) | "We never claimed to measure T_e: we label the fast component PTE (Figs 3e, 4), and bias-immune, position-independent, Ohmic-contact decay is what hot-carrier extraction looks like; the signal with the pump on the Au is hot electrons from Au crossing the interface, or heat, and the flake extends under the contact." | Yes, in part: the review notes the PTE label, that PTE needs no super-diffusion, that no control separates electrode heating, R·C or PV, and that the Au-side signal is unexplained. It had overstated that a source in the electrode "must" contribute (the real spot size is not given); softened to "either ... or the spot is several µm wide". | answered with evidence; wording corrected; severity kept Critical | Fig. 2c caption defines negative positions as "illumination on the Au electrode", and the Au is 200 nm thick (Methods p. 11), so no TMDC is under the spot; a wider spot would equally remove the position resolution on which C-01 and C-03 rest. Fig. 3e axis and Fig. 4 title name the fast component PTE, which is a thermoelectric current, not a measured super-diffusion; the paper has no measurement of a length scale or D (p. 6). No narrower form of "operative mechanism" is established, because even hot-carrier PTE is not discriminated from PV (Vgate = 0 V in every dataset) or circuit origins: Critical stands. It does not rest on C-007 or C-008 (basis list cleaned to the paper and C-005). |
| B-04 (Major) | "The paper says cold-carrier diffusion needs hundreds of ps over micron distances, we see 50 ps: only hot carriers can do that." | Yes (B-04 block): speed rules out cold-carrier transit across micrometres (recomputed: 1–15 ns), but a PTE current, a recombination-limited response ([7], C-003) or R·C are equally fast. | none | p. 4 of the paper gives the argument from speed alone; the narrower statement (not limited by cold-carrier drift) stands, so Major is right. |
| D-02 (Major, Low) | "Imported from [14, 21], standard for a Results sentence." | Yes: [14] and [21] not located as cited; no verdict rests on a negative reading of them. | none | p. 6: no data in the paper; the claim is a citation whose sources could not be checked. Major (a substantial conclusion needs a verifiable source). Not Critical, so no rule on unverified sources is violated. |
| D-03 (Major) | "680 nm is resonant with the A exciton, so the carriers are created in an energetic, non-thermalised distribution at this high pulse energy; Auger heating supplies the energy." | Yes in part; the review treated resonance as lowering excess energy and noted Auger heating. Correction: the "resonant" sentence is about the pump–probe probe on MoS2 (p. 12), and for MoSe2/Ag the paper gives nothing. | wording corrected; Unsupported and Major kept | p. 6 states the distribution without a measurement; p. 12 gives no energy-resolved data. |
| E-01 (Critical, Unsupported) | "τph-ph is the slow or fast time of the bi-exponential fits in Fig. 4a (Methods p. 12), not the 1/e time; the fits are drawn as dashed lines; 30 nm has a much larger fast amplitude, which shortens the visual decay while the fitted time can lengthen." | Not fully; the review said "no definition" could rise. I tested this: a two-exponential fit of the digitised traces gives slow ≈167, 89, 53 ps and fast ≈22, 9, 13 ps, and neither is the plotted 32, 45, 65 ps. Wording corrected to this more precise statement. | answered with evidence; wording corrected; verdict Unsupported and severity Critical kept | Fig. 4a (decays fall faster with thickness) against Fig. 4c (τph-ph rises) and p. 12 (fits only described as bi-exponential). A narrower form (the two plotted series agree within ≈5 ps at three thicknesses) is what E-02 records as Partially Supported; the headline claim itself, that the response is synchronised with a *phonon* lifetime, has no supported narrower form since the plotted τph-ph is not derivable from the data shown and ΔR/R at an exciton resonance is not shown to measure a phonon lifetime (E-03). Unsupported rather than Partially Supported because the claim's second term is the unsupported one. |
| E-02 (Major, Partially Supported) | "The agreement is within the error bars." | Yes: error bars exist only on τPTE (Fig. 4 caption), the 30 nm pair differs by 5 ps within ±6 ps. | none (differences restated as 3, 0, 5 ps) | Fig. 4 caption: "Error bars for the PTE response times are extracted from exponential fits"; none for τph-ph. |
| E-03 (Major) | "Pump–probe ΔR/R at 400 nm/680 nm is the standard probe of cooling [26]." | Yes: the signal tracks carrier and exciton populations; no phonon-specific probe. [26] is record-only (C-016, unverified), so the verdict rests on the paper's own methods text and general knowledge; confidence Medium. | none | p. 12 (differential reflectance; probe resonant with the A exciton). |
| E-04 (Critical, Unsupported) | "Rate-limiting step is the natural reading of equal times; the thickness series is the intervention." | Yes: thickness changes many things at once; no intervention at fixed thickness. | none; Critical kept | p. 9 draws the causal step from Fig. 4c alone. Even granting E-02, correlation of three points is not "demonstrates ... rate-limiting"; no narrower form of "demonstrates the rate-limiting step" survives. It rests on the paper's figure, not on any unverified source. |
| E-06 (Major) | "The Klemens channel is kinematically closed or weak for a 50 meV mode near the 57 meV limit, and the gap remains: the statement is about a small phase space, not a forbidden channel." | Yes in part: the review says the channel is open and that the rate depends on coupling and phase space, which the paper does not compute. Not stated before: the top optical branch at Γ is ≈57.6 meV, at the 2×acoustic edge. | none (note added here); Unsupported and Major kept | p. 9 asserts "severely impedes" with no calculation; [5] Fig. 3 (viewed) shows 2 × 28.7 = 57.4 meV above the 48–50 meV E2g and A1g modes. The claim is unsupported, not contradicted. |
| E-07 (Major) | "High pulse energy implies a large hot-phonon population." | Yes: no phonon or carrier-density measurement, and the density is not stated by the paper. | none | p. 9 no measurement. |
| E-08 (Major, Partially Supported) | "Two materials, same method, different decay: consistent with a weaker bottleneck." | Yes: different metals, unstated thickness and geometry; [5, 6] MoS2 only; [28] not found. | none | Fig. 1b,c and p. 11 (Ni/Au versus Ag); the observation of the faster decay stands (Partially Supported). |
| E-09 (Critical, Unsupported, High) | "Two knobs, thickness and material, change the speed; that is phonon engineering." | Yes: no device whose phonon spectrum was deliberately changed; the correlations are confounded by thickness and contact. | none; Critical kept | pp. 9–11. A narrower form ("response time varies with thickness and with material/contact pair") stands as an observation (see E-02, E-08) but is not a phonon-engineering paradigm; the claim is blocked by E-04 and E-08 and also fails on its own. Confidence High: no intervention exists anywhere in the paper. Not resting on any unverified source ([24] is cited, not relied upon). |
| A-01 (Major, Partially Supported) | "On-chip LT-GaAs sampling is established; the Fig. 1b rise is the system response; R·C is eliminated because the circuit is on-chip." | Yes: no IRF, no R·C test, rise ≈10 ps (re-read: ≥11 ps for MoS2/Au), [15] as benchmark for stating RC and IRF. | none | p. 4 and Methods p. 12: no IRF; Fig. 1b. Narrower form (waveforms of the sampled chain) stands, so Major. |
| B-03 (Major, Partially Supported) | "The 0.5 level is the half-photocurrent convention for a photodetector's 3-dB optical bandwidth; the FFT is of the current." | Not fully: the review had called 0.5 "−6 dB in amplitude". | wording corrected; unchanged | Fig. 1c guide line at 0.5; under either convention the MoSe2/Ag point lies below what the 14.2 ps decay allows (19.4 GHz at 0.5, 11.2 GHz at 0.707 against 7.5 and ≈5 GHz), so the spectrum is not shown to be intrinsic. |
| A-03 (Major, Unsupported) | "Methods p. 11: low base pressure, rates 0.05–0.03 nm/s tuned 'to tune the pinning barrier', yielding low-resistance Ohmic contacts; [12, 16] support it." | Yes: no I–V, no contact resistance; [12] does not report Ohmic behaviour (and its I–V curve for a sputter/transfer sample is asymmetric). | none | p. 4 and Methods p. 11: assertion only. |
| A-05 (Major, Unsupported) | "Fig. 2b shows the Schottky device does behave differently." | Yes: different semiconductor, contact stack and doping; no I–V; no gate sweep ([10], C-005). | none | Fig. 2b; p. 5. |
| C-06 (Major, Partially Supported) | "Fast component sign and amplitude are bias-independent (Fig. 3e) and lifetime position-independent (Fig. 2c), so bias-driven drift is excluded." | Yes: that part is accepted; PV at zero bias, R·C and thermal origins are not excluded. | none | Fig. 3e, Fig. 2c inset; the narrower statement stands, so Major. |

Verdict choice "Partially Supported" versus "Unsupported" for the headline claims: A-01, B-03, B-04, C-06 and E-08 are Partially Supported because a narrower, stated form is established (waveform decays; speed beyond cold-carrier transit; bias-driven drift excluded; one faster device). D-01, E-01, E-04 and E-09 are Unsupported because the part of the claim that carries the headline (the mechanism, the phonon identification, the rate-limiting step, the paradigm) has no supporting measurement; none of the four is called Contradicted. Re-rated severities: no change. No Critical rating rests on an unverified source.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2d profile FWHM given as ≈6.5 µm (≈9× the spot); re-read as ≈5 µm (≈7×) | Corrected, with the half-maximum crossings stated | 06_synthesis.md, 03_scrutiny/group_C.md, group_D.md, 05_methods.md | C-02, D-01 | no |
| 2 | D-01 said a source in the electrode or circuit "must" contribute, although the actual spot size is not given | Reworded: electrode/circuit contribution or a wide spot; neither is explained | 03_scrutiny/group_D.md, 06_synthesis.md | D-01 | no (Critical kept) |
| 3 | The Methods' "resonant with the A-exciton transition" (p. 12, probe of the pump–probe experiment on MoS2) was applied to the electrical excitation | Reworded as an inference for MoS2 devices only; MoSe2 undetermined | 03_scrutiny/group_D.md (D-01, D-03 and summary), 02_claims_registry.md (D-03), 05_methods.md, 06_synthesis.md, 00_extraction.md | D-01, D-03 | no |
| 4 | Absorbed photon density "10¹⁴–10¹⁵ cm⁻²" | Widened to ≈10¹⁵ (4×10¹⁴ to a few 10¹⁵) with the assumption stated | 03_scrutiny/group_D.md, 05_methods.md | D-03, E-07 | no |
| 5 | Fig. 4c agreement "within ≈3 ps" (the 30 nm pair differs by 5 ps) | "within ≈5 ps (3, 0, 5)" | 00, 01, 06, group_E | E-01, E-02 | no |
| 6 | E-01: "No definition of τph-ph ... can rise with thickness" was too absolute | Restated with the Phase 7 bi-exponential refit and the sentence "the paper does not say which quantity it is" | group_E, 06_synthesis.md | E-01 | no |
| 7 | B-03: 0.5 level called "−6 dB in amplitude" without noting the half-photocurrent convention | Convention stated as undefined by the paper; both conventions give the same conclusion | group_B, 06_synthesis.md | B-03 | no |
| 8 | [12] said to contain no I–V characterisation | One asymmetric I–V curve (Fig. S8) noted; C-004 status corrected | group_A (A-03), 04_references/ref_12.md, 06_synthesis.md, citations.json | A-03, A-05, A-01 | no |
| 9 | [15]: 5.5 ps comes from a two-pulse autocorrelation not set by RC (not stated) | Added | 04_references/ref_15.md | A-01, B-03, F-03 | no |
| 10 | D-01 listed unverified C-007 and C-008 as basis for a Critical finding | Removed from the basis list (the finding rests on the paper and C-005) | group_D | D-01 | no |
| 11 | Two inexact quotations in summaries | Made exact | group_A, group_B | A-01, B-04 | no |
| 12 | Appendix B statuses read "to be confirmed in Phase 7"; 8 sources named in phases 1–6 had no entry | Statuses set (C-001–C-006 confirmed/corrected; C-007–C-024 unverified); C-017–C-024 added; citations.json created | 06_synthesis.md, citations.json | – | no |

No verdict, severity or confidence changed.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: no phase file now states that [12] has "no I–V" (the three occurrences were rewritten), and none leans on [14], [21] or [28] for a negative reading. Remaining mentions of [14], [21], [28] say only that they could not be located or that the record differs.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- [14] (C-007) and [28] (C-009), not found as cited: D-01, D-02, B-04 (mechanism background) and E-08 (faster MoSe2 cooling). None of the Critical findings rests on them.
- [21] (C-008), record differs: D-02 and the background of D-01.
- Record-only sources [16], [18], [22]–[27], [8], [9], [11], [17], [20] (C-010–C-022), Munafò 2017 and JCGM 100:2008 (C-023, C-024): used for context, standard-practice benchmarks (P-24, P-28–P-30) and minor record points (E-05 cosmetic, [22], [24], [25]); no Critical, Major or Contradicts finding rests on them, apart from E-03, E-06 and E-07, whose Major ratings rest on the paper's own methods text, [5] (confirmed) and general knowledge rather than on [26], [23], [24], [25] or [27].
- Not read: the supplement of [12] (Fig. S8), the supplementary section on RC in [15].
