# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/magnetic-imaging.md` (T-MAGNETIC-IMAGING): scanning-SQUID images of vortices, Meissner currents and microwave fields.
- `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): tapping-mode AFM topography recorded with the SQUID signal.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): SQUID IV curves, dV/dI, Ic, Rn.
- `references/checklists/physics/quantum-information/circuit-qed.md` (T-CIRCUIT-QED): loaded Q and frequency shifts of a planar superconducting resonator.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in dV/dI, PID readout, detection threshold near the noise floor.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): RSJ comparison used to convert ΔIc to Iµw; simulation-vs-data comparisons.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): probe 2.9 K vs sample 870 mK; sensitivity said to be limited by probe temperature.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one probe, one resonator.

Considered and not selected: `superconductivity.md` (no claim that a material superconducts), `quantum-transport.md` (no conductance quantisation or interference claim beyond standard SQUID oscillations), `quantum-sensing.md` (no beyond-SQL claim), `methods/image-analysis.md` (no numbers extracted from images by segmentation or counting beyond reading ΔIc values).

Techniques with no card: Shapiro-step microwave detection with a SQUID (Josephson-junction microwave detectors), and electromagnetic (method-of-moments) simulation of planar circuits. Ad hoc items below cover the first.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main figures available, with an identifier? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis (RSJ code, Sonnet/Biot–Savart flux model, PID scheme) available or described well enough to reimplement? | C-AVAILABILITY 2 | SI 7.4, 7.5 |
| P-3 | Does each quantity have the same value wherever it appears (tip height, Ic, threshold power, agreement of RSJ with data)? | C-CONSISTENCY 1 | Sec. 2, SI 7.4–7.6 |
| P-4 | Can derived numbers (A, Vc, fc, Table 1, current-enhancement factor) be recomputed? | C-CONSISTENCY 2 | Sec. 2, 3, SI 7.6 |
| P-5 | Does each figure show what the text says (Fig. 3b "recovers to zero", Fig. 3f vortices, Fig. 4 axes)? | C-CONSISTENCY 3 | Figs. 3, 4, 11 |
| P-6 | Is there a control where the microwave effect should be absent (probe away from resonator, off-resonance, microwaves off) and is it shown absent? | C-CONTROLS 1 | Figs. 1b, 2d,e, 8 |
| P-7 | Are ordinary alternatives tested by measurement: heating of the SQUID, electric-field coupling, flux coupling with an asymmetric SQUID, perturbation of the resonator by the tip? | C-CONTROLS 3 | Sec. 2, 3, 5 |
| P-8 | Is more than one independent kind of measurement behind each headline claim? | C-EVIDENCE 2 | H-1 to H-8 |
| P-9 | Does each conclusion (broadband, sensitivity limited by temperature, experimentally validated simulations, nanoscale) correspond to a specific result, not stated more strongly? | C-EVIDENCE 3 | Abstract, Sec. 6 |
| P-10 | Is each processing step (normalisation of line scans, background removal, integration of dV/dI to IV, Ic determination) described? | C-PROCESSING 1 | Figs. 1c, 3d,e, 4a |
| P-11 | How many probes, resonators and repeated scans were measured; are the shown data representative? | C-STATISTICS 1; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | whole paper |
| P-12 | Do the reported quantities (Bµw, Iµw, detection threshold, cable loss, Ql, fr) carry uncertainties? | C-UNCERTAINTY 1, 2 | Sec. 2, 3, 4, Table 1 |
| P-13 | Is the power calibration at the sample described (reference, how cable loss was obtained)? | C-UNCERTAINTY 3; T-CIRCUIT-QED 3 | SI 7.6 |
| P-14 | Is the sensor-to-sample distance stated and determined, and is it consistent between experiment and simulation? | T-MAGNETIC-IMAGING 1 | Sec. 2 (300 nm), SI 7.5 (100 nm) |
| P-15 | Which field component (or current) does the sensor respond to, and how is the response calibrated? | T-MAGNETIC-IMAGING 2 | Sec. 2, 4, 5 |
| P-16 | Does the probe change the state it measures (vortices, resonator frequency/Q)? | T-MAGNETIC-IMAGING 7; T-SCANNING-PROBE 5 | Sec. 3, 4 |
| P-17 | Are interpreted features in the SQUID channel distinct from topography in the same scan? | T-SCANNING-PROBE 3 | Fig. 3a–c, 4a |
| P-18 | Are the SQUID IV curves measured with stated excitation, and is heating by the bias or microwave excluded? | T-TRANSPORT 6 | Fig. 1c, 6 |
| P-19 | Is the resonator Q stated as loaded/internal/coupling, and how was it obtained (fit model, background)? | T-CIRCUIT-QED 1, 2 | Sec. 3, Fig. 2c, Fig. 7 |
| P-20 | Is the bifurcation attributed to a mechanism with support (power dependence, cited model)? | T-CIRCUIT-QED 5 | Sec. 3, ref. 56 |
| P-21 | Are lock-in settings, PID parameters, time constants and noise floor stated? | T-LOW-NOISE-ELECTRONICS 4, 6 | SI 7.2, Sec. 2 |
| P-22 | Is the RSJ model's fixed parameters and its omission of thermal noise justified, and how is the comparison mapped (scale factor between √P and iµw)? | T-MODEL-FITTING 1, 6 | Fig. 1d, Sec. 4 |
| P-23 | Is the agreement between simulated flux and measured ΔIc judged by more than visual similarity (residuals)? | T-MODEL-FITTING 4 | Figs. 3d,e, 4, 11 |
| P-24 | Where are the probe and sample thermometers, and is the claim that sensitivity is limited by probe temperature tested by a temperature dependence? | T-CRYOGENICS-THERMOMETRY 1, 2 | Sec. 2, 6 |
| P-25 | Are RF lines filtered and is microwave heating of the probe excluded? | T-CRYOGENICS-THERMOMETRY 5 | SI 7.2 |
| P-26 | Are Shapiro-step voltages compared with nΦ0 f with an independent voltage calibration, over several frequencies? | ad hoc; benchmark Shapiro 1963 (ref. 44, doi:10.1103/PhysRevLett.11.80) | Fig. 1c |
| P-27 | Is the frequency-dependent coupling of probe (self-resonances) calibrated before claiming broadband quantitative response? | ad hoc; benchmark Davis et al. 2020 (ref. 61, doi:10.3390/s20010204) | SI 7.3, Fig. 8 |
| P-28 | Does the flux-drive model predicting only even steps hold for the device's actual symmetry (junction asymmetry, loop inductance, nonzero ΦDC)? | ad hoc; benchmark Kondo et al. 2001 (ref. 65, doi:10.1109/77.919490) | SI 7.4 |

Dropped card items: C-CONTROLS 2 (blinding not customary in instrument demonstrations; noted only); C-EVIDENCE 1 and 4 (no tier-3 claims; no value beyond established limits); C-CONSISTENCY 4 (no duplicated-panel concern identified on inspection, checked implicitly); C-STATISTICS 2–4 (no statistical tests); C-PROCESSING 2–3 (folded into P-10); T-MAGNETIC-IMAGING 3–6 (no reconstruction, Lorentz, Kerr or XMCD); T-SCANNING-PROBE 1, 2, 4, 6–8 (no AFM feature sizes, MFM, KPFM, PFM or C-AFM); T-TRANSPORT 1–5 (two-terminal SQUID bias only; no resistivity or Hall); T-CIRCUIT-QED 4, 6–8 (no loss tangent, qubit or strong coupling); T-LOW-NOISE-ELECTRONICS 1–3, 5, 7, 8 (beyond the paper's claims); T-MODEL-FITTING 2, 3, 5, 7, 8 (no fitted parameters with uncertainties); T-CRYOGENICS 3, 4, 6, 7; T-REPRODUCIBILITY 3–7.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on all 56 references carrying a DOI or arXiv id (53 matches, 3 mismatches).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Rog et al., Nano Lett. 26, 1608 (2026) | basis of method (SOT design, setup) | Sec. 2 p. 3; SI 7.2 | matches | none | high |
| [64] Mizugaki et al., Supercond. Sci. Technol. 12, 992 (1999) | theoretical basis: flux drive gives only even steps | SI 7.4 | matches | none | high |
| [65] Kondo et al., IEEE TAS 11, 900 (2001) | theoretical basis: flux drive gives only even steps | SI 7.4 | matches | none | high |
| [56] Swenson et al., J. Appl. Phys. 113, 104501 (2013) | sole support for bifurcation interpretation | Sec. 3 p. 6 | matches | none | high |
| [57] Ullmann et al., arXiv:2607.17414 | comparison: PSF set by SQUID geometry for DC fields | Sec. 4 p. 8 | matches | none | high |
| [61] Davis, Kirtley, Moler, Sensors 20, 204 | sole support for probe self-resonance attribution | SI 7.3 | mismatch (year: record 2019, cited 2020; volume 20 issue 1 is dated January 2020, so this is a print-vs-online date difference) | none | medium |
| [62] Panghotra et al., Commun. Phys. 3, 53 (2020) | basis of method (RSJ describes SNS junctions) | SI 7.4 | matches | correction (doi:10.1038/s42005-020-00437-8) | high (notice + method leans on it) |
| [63] Raes et al., PRB 102, 054507 (2020) | basis of method (RSJ for SNS) | SI 7.4 | matches | none | medium |
| [47] Likharev, Dynamics of Josephson Junctions and Circuits (1986) | theoretical basis: steps suppressed for f > fc | Sec. 2 p. 4 | not checked (book, no identifier) | – | medium |
| [44] Shapiro, PRL 11, 80 (1963); [43] Josephson (1962) | theoretical basis of V_n = nΦ0 f | Sec. 2 p. 4 | matches | none | low (textbook physics) |
| [49]–[51] Massarotti 2015; Baumans 2017; Dausy 2021 | one of several supports: thermal fluctuations set Ic below threshold | Sec. 2 p. 5 | matches | none | medium |
| [48] Persky et al., Annu. Rev. CMP 13, 385 (2022) | background analogy (AC susceptibility) | Sec. 2 p. 5 | matches | none | low |
| [54] Pozar, Microwave Engineering (2011) | source of a number (current enhancement ~1.6√Ql) and CPW field confinement | Sec. 3, 4 | not checked (book) | – | medium |
| [55] Sonnet Software | basis of method (simulation tool) | Sec. 3, SI 7.5 | not checked (web page) | – | low |
| [66] Yazdanian et al., J. Comput. Phys. 411, 109408 (2020) | basis of method (FFT Biot–Savart) | SI 7.5 | matches | none | low |
| [36]–[38] Black et al. 1995 (×2); Talanov et al. 2014 | comparison: prior SQUID microwave microscopy limits | Sec. 1 p. 3 | matches | none | medium |
| [11] Vervoort et al., Commun. Phys. 8, 292 (2025) | background (cited among device-performance refs), but its record title is "DC-operated Josephson junction arrays as a cryogenic on-chip microwave measurement platform", i.e. prior DC-readout microwave detection | Sec. 1 p. 2 | matches | none | medium |
| [13] Vlahacos et al., APL 69, 3272 (1996) | background (near-field microwave microscopy) | Sec. 1 p. 2 | mismatch: the DOI 10.1063/1.117699 resolves to Schilling et al., "Biomagnetic measurements with an integrated YBa2Cu3O7 magnetometer in a hand-held cryostat"; the DOI given does not belong to the cited work | none | low |
| [12] Barber et al., Nat. Rev. Phys. 4, 61 (2022) | background | Sec. 1 | mismatch (year: record 2021 online, cited 2022 issue year); the printed DOI "s42254021-00386-3" lacks a hyphen in the text extraction | none | low |

Background, low priority, record checked and matching unless named above: [1]–[5], [7]–[10], [14]–[31], [33]–[35], [41], [45], [46], [52], [53], [58]–[60]. Not checked (no identifier): [6] (PhD thesis), [39] (company web page), [40] (SQUID Handbook), [42] (conference proceedings).

### Incomplete or placeholder citations

None found. Every in-text number has an entry. The reference to "SI 7.7" in Sec. 5 resolves. SI 7.6 is cited for "all reported powers represent the power arriving at the waveguide".

### Relevant work not cited

None named with confidence beyond what the paper already lists. The group's own DC-readout Josephson-array microwave platform [11] is cited, but only as background on device degradation; a reader would expect it to be discussed in the novelty paragraph (Sec. 1, p. 3) that states "Previous approaches ... often require additional microwave signals or complex detection electronics".
