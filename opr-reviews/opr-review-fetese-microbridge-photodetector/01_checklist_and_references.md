# Phase 1: Checklist and reference triage

Run in the main agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "applies when" line matches:

| Card | Path | Why it applies |
|---|---|---|
| T-PHOTODETECTORS | `references/checklists/physics/optics-photonics/photodetectors.md` | Paper reports response time and bases a claim of fast detection on it |
| T-DETECTOR-EFFICIENCY | `references/checklists/physics/methods/detector-efficiency.md` | Paper counts photon-triggered events, reports arrival times, count rates, dark counts |
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | I–V, R(T), sheet resistance, contact resistance |
| T-MODEL-FITTING | `references/checklists/physics/methods/model-fitting.md` | Eq. 3 fit to jitter, Ic(T) fit, logistic R(T) fit, saturating-exponential amplitude fit |
| T-LOW-NOISE-ELECTRONICS | `references/checklists/physics/methods/low-noise-electronics.md` | Signals near the amplifier noise floor (Fig. 2, Fig. 4c), digitized RF records |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | Claims rest on one device (Device 1), with a second device in the SI |
| T-VAN-DER-WAALS | `references/checklists/physics/condensed-matter/van-der-waals-materials.md` | Exfoliated, hBN-encapsulated flake device |
| T-CRYOGENICS-THERMOMETRY | `references/checklists/physics/methods/cryogenics-thermometry.md` | Measurements at 3.7 K and temperature dependences under laser illumination |
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | Reports Tc and critical currents (routine for a known superconductor) |

Techniques used in the paper with no card: superconducting switching (SNSPD-type) photodetector characterization — reset/recovery time, latching, timing jitter of superconducting detectors, single- vs multi-photon regime. Ad hoc items P-53 to P-56 cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis code available, or the analysis described well enough to rewrite it? | C-AVAILABILITY 2 | τ30 extraction, FWHM interpolation, eq 3 fit |
| P-3 | Does each quantity have the same value everywhere (abstract, text, captions, figures)? | C-CONSISTENCY 1 | τ30, jitter, Ic, Tc values |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | R□, ρ, Lk, τ30 estimates, photon numbers, diversion fractions |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs 1–4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2a/2b traces; Fig. 3a vs 3b |
| P-7 | Is there a comparison in which the effect should be absent, shown to be absent (laser blocked, zero bias, above Tc)? | C-CONTROLS 1 | Photoresponse, reset time, switching rate |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | Readout-limited τ30; electrical-noise jitter; threshold vs low-efficiency single-photon response |
| P-9 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-10 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract and summary |
| P-11 | Does any value lie beyond an established limit, and is it accounted for? | C-EVIDENCE 4 | τ30 vs the paper's own L/R estimate (1–9 ps) |
| P-12 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | τ30 averaging; FWHM; switching-rate threshold |
| P-13 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Single-shot traces (Fig. 2a,b; Fig. 4a,b) |
| P-14 | Do features survive reasonable changes of processing parameters (threshold levels)? | C-PROCESSING 3 | 30% level vs ringing; trigger level in Fig. 4d |
| P-15 | Is the number of independent samples/devices and of pulses/events stated? | C-STATISTICS 1 | τ30 averages; jitter histograms; devices |
| P-16 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 2c, Fig. 3c |
| P-17 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Jitter, Rc, photon numbers, J0, r |
| P-18 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | R□, Lk, absorbed photons, threshold |
| P-19 | Is calibration of instruments described (power meter, amplifier gains, time tagger)? | C-UNCERTAINTY 3 | Optical power; amplitudes |
| P-20 | Are choices of representative traces and reported comparisons disclosed? | C-STATISTICS 3 | Fig. 2b "representative single-shot traces" |
| P-21 | How was optical power at the active area found; spot size vs active area? | T-PHOTODETECTORS 1 | Photon numbers per pulse; ≈10^4 absorbed photons |
| P-22 | Is the photoresponse mechanism (resistive switching vs bolometric/kinetic-inductive) shown? | T-PHOTODETECTORS 3 | Claimed switching mechanism |
| P-23 | Is the response shown against power over the range used? | T-PHOTODETECTORS 4 | Fig. 4c |
| P-24 | Is the noise floor measured at the operating point? | T-PHOTODETECTORS 5 | Fig. 4c noise floor ≈ 14.5 mV; Fig. 2 baseline |
| P-25 | How were rise/fall times measured, and is readout bandwidth considered? | T-PHOTODETECTORS 7 | τ30 |
| P-26 | Are figures of merit reported at one operating point? | T-PHOTODETECTORS 8 | τ30 at 150 nW single-stage vs jitter with two-stage chain vs switching at 50 nW |
| P-27 | Is the dark count rate measured under the same conditions, with integration time? | T-DETECTOR-EFFICIENCY 5 | "No recorded dark counts" (SI S4) |
| P-28 | Are timing resolution and instrument artefacts stated and separated from claimed features? | T-DETECTOR-EFFICIENCY 7 | Jitter (54 ps instrument), histogram tails |
| P-29 | Is the counting chain linear and unsaturated over the rates used? | T-DETECTOR-EFFICIENCY 4 | Fig. 4d plateau at 1.2 Mcps |
| P-30 | How was the number of photons reaching the detector determined independently? | T-DETECTOR-EFFICIENCY 2 | 1.6 × 10^5 incident, 1.1 × 10^4 absorbed |
| P-31 | Are correlated false counts (ringing double triggers, afterpulsing) excluded? | T-DETECTOR-EFFICIENCY 6 | Switching rate; ringing at 2.2 GHz |
| P-32 | Which contacts carried current and sensed voltage; are contacts ohmic? | T-TRANSPORT 1 | Two-probe I–V; Rc ≈ 0.4 kΩ |
| P-33 | How was resistance converted to sheet resistance/resistivity; how were dimensions measured? | T-TRANSPORT 2 | R□ ≈ 417 Ω, ρ ≈ 1500 µΩ cm |
| P-34 | What excitation was used, and is the result independent of it (self-heating)? | T-TRANSPORT 6 | R(T), Ic |
| P-35 | Is the model's form justified physically and free parameters matched to the data? | T-MODEL-FITTING 1 | Eq. 3 (empirical bias factor) |
| P-36 | Are residuals/goodness of fit shown? | T-MODEL-FITTING 4 | Fig. 3c, Fig. 1f, Fig. 4c |
| P-37 | Which parameters were fixed, on what basis, and how do results change? | T-MODEL-FITTING 6 | Tc fixed at 13.1 K in eq 3 |
| P-38 | Where fitted widths are not much larger than the instrument response, was it convolved? | T-MODEL-FITTING 8 | Jitter (≈115 ps vs ≈54 ps instrument, ≈1 GHz bandwidth); τ30 |
| P-39 | Are bandwidth, coupling and input impedance of each amplifier stated? | T-LOW-NOISE-ELECTRONICS 3 | Fig. 2 chain; Fig. 3/4 chain |
| P-40 | Is the noise floor of the chain stated and compared with the signal? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 2a baseline; Fig. 4c |
| P-41 | Was the gain chain calibrated where absolute levels are quoted? | T-LOW-NOISE-ELECTRONICS 8 | Pulse amplitudes (mV) |
| P-42 | Are sampling rate and filters of digitized records stated? | T-LOW-NOISE-ELECTRONICS 6 | Oscilloscope traces (Fig. 2b smooth traces) |
| P-43 | How many devices were made/measured; is Device 1 best or typical? | T-REPRODUCIBILITY 1 | Device 1 vs Device 2 |
| P-44 | Are replicates independently prepared? | T-REPRODUCIBILITY 2 | Device 2 "independently fabricated" |
| P-45 | Is device history/ageing and processing history stated? | T-REPRODUCIBILITY 5; T-VAN-DER-WAALS 7 | hBN encapsulation; time between fabrication and measurement |
| P-46 | How was the flake thickness determined? | T-VAN-DER-WAALS 1 | 36 nm (AFM, SI S2) |
| P-47 | Do images show the channel is free of bubbles/wrinkles and the width is defined? | T-VAN-DER-WAALS 4 | Fig. 1b; w ≈ 0.9–1.0 µm |
| P-48 | Are contact metal and geometry given, and contact separated from channel? | T-VAN-DER-WAALS 6 | Au bottom contacts, Rc subtraction |
| P-49 | Is the sample at the thermometer temperature under illumination and bias? | T-CRYOGENICS 1, 2 | Temperature dependences, 10.1 K operation |
| P-50 | Is zero resistance shown with four terminals? | CL-SUPERCONDUCTIVITY 1 | Separate flake (SI S3) |
| P-51 | Which criterion defines Tc, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Tc 13.1 (logistic R(T)) vs 13.3 (Ic fit) |
| P-52 | Is the Ic criterion stated? | CL-SUPERCONDUCTIVITY 5 | Ic from I–V switching |
| P-53 | Is the single- vs multi-photon regime established by detection probability vs mean photon number (log–log slope) at low flux? | ad hoc; benchmark Gol'tsman et al. 2001 (paper ref 5) [C-007], Natarajan et al. 2012 (paper ref 39) [C-008] | Energy-threshold claim |
| P-54 | Is reset/recovery established as recovery of the bias current and detection probability (e.g. double-pulse or count-rate dependence), not only output-pulse decay, and is the readout's own impulse response compared? | ad hoc; benchmark Kerman et al. 2006 (paper ref 45) [C-003] | τ30 headline |
| P-55 | Is the electrical-noise contribution to jitter (noise/slope) quantified at each bias and temperature? | ad hoc; benchmark You et al. 2013 (paper ref 51) [C-009] | Jitter and model interpretation |
| P-56 | Is latching characterized against bias and load, with the criterion for "latched" stated? | ad hoc; benchmark Kerman et al. 2009 (paper ref 43) [C-010]; Annunziata et al. 2010 (paper ref 60) [C-011] | Latch-free claim |

Card items dropped as plainly not applicable: C-CONTROLS 2 (blinding; device characterization with no allocation), C-EVIDENCE 1 (no tier-3 claim), C-STATISTICS 2 (no significance testing); T-PHOTODETECTORS 2 (no EQE/gain), 6 (no NEP/D*); T-DETECTOR-EFFICIENCY 1 (no efficiency quoted), 3 (no dead-time correction), 8 (single channel); T-TRANSPORT 3, 4, 5 (no Hall/magnetoresistance); T-MODEL-FITTING 2, 3, 5, 7 (folded into P-35–P-37; no model comparison claimed); T-LOW-NOISE-ELECTRONICS 1, 2, 5, 7 (no lock-in); T-REPRODUCIBILITY 3, 4, 6, 7; T-VAN-DER-WAALS 2, 3, 5, 8 (no twist, no strain/doping claim); T-CRYOGENICS 3–7 (no mK, no field); CL-SUPERCONDUCTIVITY 2, 3, 6 (Fe(Te,Se) is a known bulk superconductor; superconductivity itself is not a claim of the paper).

## Part B: Reference triage

Records: every one of the 67 references was looked up on Crossref by bibliographic query (the paper prints no DOIs), and the resulting identifiers were run through `scripts/verify_citations.py`: **67 matches**. Field-level remarks are below.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [47] | Wang et al., APL 127, 212601 (2025) | Basis of method: τ30 = ln(10/3) Leff/(Rc + Rload) with contacts in loop; contact resistance favours latching | p. 5, p. 8 | matches (doi:10.1063/5.0297362) | **Erratum**: APL 129, 199901 (2026), doi:10.1063/5.0364088; content not retrieved (publisher page refused access) | high |
| [40] | Annunziata et al., Nanotechnology 21, 445202 (2010) | Source of a key number: Lk□ = ħR□/(π∆) → Lk ≈ 0.37 nH | p. 4, p. 5 | matches | none found | high |
| [58] | Skocpol, Beasley, Tinkham, JAP 45, 4054 (1974) | Theoretical basis of electrothermal model and retrapping | p. 6, p. 9 | matches | none found | high |
| [14] | Charaev et al., Nat. Nanotechnol. 18, 343 (2023) | Definition of τ30; comparison (cuprate efficiencies, fast recovery) | p. 2, p. 5, p. 8 | matches | none found | high |
| [45] | Kerman et al., APL 88, 111116 (2006) | Basis of method: reset time set by series inductance and load | p. 5, p. 7 | matches | none found | medium |
| [43] | Kerman et al., PRB 79, 100509 (2009) | Hysteresis/latching, retrapping | p. 4, p. 9 | matches | none found | medium |
| [53] | Vodolazov, PRApplied 11, 014016 (2019) | Alternative jitter model; latency contribution | p. 6, p. 7 | matches | Crossref lists a publisher "correction" relation pointing to the article's own DOI (APS in-place correction flag); no separate notice found | medium |
| [51] | You et al., AIP Adv. 3, 072135 (2013) | Electrical-noise jitter contribution | p. 6 | matches | none | medium |
| [30] | Tsurkan et al., EPJB 79, 289 (2011) | Source of number: 2∆0/kBTc = 3.6–3.9 | p. 4 | matches | none | medium |
| [25] | Homes et al., PRB 81, 180508(R) (2010) | Source of number: gaps 2.5 and 5.1 meV | p. 4 | matches | Publisher's Note, PRB 81, 189901 (2010) | medium |
| [20] | Charaev et al., Nat. Commun. 15, 3973 (2024) | Comparison: Lk□ ≈ 2 pH MgB2, 10^2–10^3 pH SNSPD films | p. 2, p. 8 | matches | none | medium |
| [19] | Cherednichenko et al., SUST 34, 044001 (2021) | Comparison: MgB2 130 ps relaxation | p. 2, p. 8 | matches | none | medium |
| [35] | Pagano et al., Nanomaterials 10, 862 (2020) | Novelty context: only transport/noise reported | p. 2 | matches | none | medium |
| [36] | Zhang et al., APMC 2015 | Novelty context | p. 2 | matches (pages printed 848–850; Crossref gives "1-3", a common IEEE-conference pagination difference) | none | medium |
| [37] | Rehm et al., IEEE TAS 23, 7501105 (2013) | Novelty context: ns bolometric photoresponse in Ba-122 | p. 2 | matches | none | medium |
| [38] | Jing et al., PRX 15, 031027 (2025) | Novelty context: slow bolometric photocurrent in Fe(Te,Se) | p. 3 | matches | none | medium |
| [59] | Chiles et al., APL 116, 242602 (2020) | Single-photon detection in µm-wide WSi; amplitude independent of power | p. 7, p. 9 | matches | none | medium |
| [63] | Korneeva et al., PRApplied 9, 064037 (2018) | Single-photon detection in µm-wide NbN | p. 9 | matches | none | medium |
| [61] | Orchin et al., APL 114, 251103 (2019) | NbSe2 latching even with shunt | p. 9 | matches | none | medium |
| [2] | Korzh et al., Nat. Photon. 14, 250 (2020) | Comparison: sub-3 ps jitter | p. 2, p. 8 | matches | none | medium |
| [4] | Esmaeil Zadeh et al., APL 118, 190502 (2021) | Comparison: ns reset, R□ of NbN, few-K operation | p. 2, p. 4 | matches | none | medium |
| [41] | Pattanayak et al., APL Quantum 2, 016111 (2025) | Exfoliation procedure (own prior work); likely basis of absorption estimate (not stated) | p. 3 | matches (doi:10.1063/5.0230391) | Publisher's Note, APL Quantum 2, 019901 (2025) | medium |
| [33] | Tang et al., JPCM 31, 265702 (2019) | Superconductivity down to 5 nm | p. 3, p. 9 | matches | none | low |
| [65] | Renema et al., APL 110, 233103 (2017) | Hotspot size for threshold scaling | p. 9 | matches | none | low |

Background references, low priority, records checked: [1], [3], [5]–[13], [15]–[18], [21]–[24], [26]–[29], [31], [32], [34], [39], [42], [44], [46], [48]–[50], [52], [54]–[57], [60], [62], [64], [66], [67]. All match. Exceptions to note: [3] carries Crossref "correction" relations pointing to its own DOI (APS in-place corrections, 2022); [32] is dated 2016 in the paper and 2015 (online) in Crossref, which is the same article.

### Incomplete or placeholder citations

None found. Every numbered citation has a list entry. SI sections S1–S8 and Tables S1–S2 are cited but not supplied (see 00_extraction.md §6).

### Relevant work not cited

None identified with enough confidence to name a specific source.

### Reading list for Phase 4 (fixed in Phase 2)

[47], [40], [58], [14], [45].
