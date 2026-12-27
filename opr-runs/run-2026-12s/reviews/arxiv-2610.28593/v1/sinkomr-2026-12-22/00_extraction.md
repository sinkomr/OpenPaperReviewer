# Phase 0: Extraction map

Scope check: the paper reports new measurements (ToF-SIMS depth profile and ten-stage AFM of one memristor device), so it is reviewed.

## 1. Bibliographic header

- Title: Correcting topographic artifacts in three-dimensional ToF-SIMS: A practical guide from data-only reconstruction to correlative AFM
- Authors as printed: Jacob M. Shusterman and Anton V. Ievlev
- Server: arXiv:2610.28593v1 (submitted 20 Oct 2026). Listing comment: "37 pages, 7 figures, 3 tables; supplementary material included (7 pages). Submitted to J. Vac. Sci. Technol. B (Tutorial)."
- Public: yes. Listing page (https://arxiv.org/abs/2610.28593v1) shows no withdrawal, correction or retraction notice; no journal reference.

## 2. Abstract (verbatim, from the PDF; the listing abstract matches apart from "TaOx" typography)

"Three-dimensional time-of-flight secondary ion mass spectrometry (3D ToF-SIMS) builds chemical volumes by stacking images acquired between sputter cycles. Standard reconstruction assumes a flat starting surface and a single sputter rate, so samples with topography, or with layers that sputter at different rates, yield distorted interface positions and depth scales. This article is a practical guide to correcting these artifacts. We group the available corrections by the information they need: the SIMS data alone, atomic force microscopy (AFM) topography before and after the profile, or AFM topography also at intermediate stages. All three are applied to a model Pt/TaOx/Ta/Pt/Ti crossbar memristor device measured with in situ SIMS/AFM at ten stages, together with the data preparation they share. Each correction method is evaluated using the known device geometry and the measured surface evolution. The data-only correction requires no additional instrumentation and restores relative topography, but its depth scale depends on nominal layer thicknesses and remains unconstrained below the last calibrated interface. AFM before and after the profile fixes the start and end surfaces but assumes uniform sputtering in between, which fails next to the device, where the surroundings change material during the profile. Multi-stage AFM correction follows these changes and reproduces the structure of the device, at the cost of instrument time and repeated imaging of a partially sputtered surface. A decision flowchart and a checklist help readers choose, validate and report a correction."

## 3. Figures, tables, equations

- Fig. 1, p.4: schematic of topographic distortion.
- Table 1, p.6-7: tiers 0, 1a, 1a+, 1b, 2, 3; inputs, assumptions, limitations, references. 1a+ cites "This work, 27, 29".
- Fig. 2, p.9: decision flowchart.
- Fig. 3, p.11: device; nominal stack 60 nm Pt / 30 nm TaOx-Ta / 40 nm Pt / 10 nm Ti on SiO2/Si. Region stacks: device all four (140 nm), TE line Pt/TaOx (90), BE line TaOx/Pt/Ti (80), field TaOx (30).
- Fig. 4, p.16: registration; accumulated shift 2.0 um (x), -0.8 to +1.3 um (y).
- Eqs. 1-3, p.19-21: steepest-rise criterion, shift map, leveling. Eqs. 4-5, p.22: per-layer rate and depth; "Below the last interface the rate of the last layer is used."
- Fig. 5, p.20: 30Si+ profiles, interface maps, device depth profile. Device interfaces ≈ scans 85, 153, 199, 216 (±2, read).
- Eq. 6-7, p.24-26: Tier 2; Hsp = 145.7 nm, initial device top 107.6 nm. Eq. 8, p.26: Tier 3.
- Fig. 6, p.28: (a-c) AFM images, (d) line profiles, (e) region heights vs cycles with material-rate model, (f) rates 0.90±0.06 (SiO2), 0.66±0.06 (Pt), 0.36±0.08 (TaOx/Ta), 0.55±0.25 (Ti) nm/cycle.
  - Read from Fig. 6e (600 dpi crop, ±2 nm), heights in nm at cycles 0, 35, 70, 90, 110, 135, 157, 195, 210, 239:
    - device: 108, 86, 62.5, 47, 36, 28, 21, -1, -10.5, -38
    - TE line (squares): 57, 36, 12, -2, -9.5, -12.5, -28, -75, -93, -131
    - BE line (triangles): 52, 35, 22, 10, -3, -6.5, -28, -74, -91, -129
    - field: 5, -10, -35, -57, -72.5, -82, -102.5, -133.5, -147.5, -182
- Fig. 7, p.31: model, uncorrected, Tier 1, 2, 3 volumes and sections. In (m) the TaOx/Ta on the TE line outside the device appears much thinner than inside it.
- Table 2, p.33. Model test (TE step / BE-stack jump / substrate spread, nm): model 50/0/0; uncorrected -1/59/105; 1a 64/3/—; 1a+ 50/0/—; Tier 2 69/25/28; Tier 3 50/9/9. Intermediate AFM RMS (device/TE/BE/field): uncorrected 11/56/51/119; 1a 11/16/16/46; 1a+ 9.2/17/16/58; Tier 2 6.5/21/27/11; Tier 3 2.1/3.0/3.3/14.
- Table 3, p.34: recommendations.
- Fig. S1, p.S1: mass spectrum. Table S1, p.S1-S2: unmixing patterns and checks.
- Fig. S2, p.S2: TE-line trench vs distance from device edge; minimum read ≈ -13.7 nm (±0.3), ≈ -6 to -7 nm at 6 um. Caption: "A trench of up to ≈20 nm".
- Fig. S3, p.S3: (a) Ks maps vs binning/smoothing; (b) region depth profiles with calibration interfaces, read (±3 scans): device 85, 153, 199, 216; TE line 85, 115; BE line 70, 109, 128; field 49. 48Ti+ peaks in TE-line profile at ≈207 and field at ≈118.
- Fig. S4: region masks. Fig. S5: predicted minus measured at cycles 70, 110, 135, 195. Fig. S6: local rate maps. Fig. S7: AFM before/after.

## 4. Methods (pages 11-19, 24-30)

- Samples. Abstract: "a model Pt/TaOx/Ta/Pt/Ti crossbar memristor device". IV-A (p.10): "one measurement of one memristor device", "pristine Pt/TaOx/Ta/Pt crossbar memristor". Conclusions: "on one dataset". One device, one profile; data shown for it.
- ToF-SIMS: TOF.SIMS 5-NSC, positive ions; Bi3+ 30 keV, 20x20 um, 256x256, 4 frames/scan, unbunched 100 ns, m/Δm ≈ 80-250; O2+ 1 keV 120 nA over 300x300 um, non-interlaced, 4 s + 0.5 s; flood gun 21 eV; 240 scans.
- AFM: in the same vacuum chamber; contact mode, Multi75E-G, 3 N/m nominal, 200 nm setpoint; 10x10 um image and 925 um stitched line profile at cycles 0, 35, 70, 90, 110, 135, 157, 195, 210, 239.
- Processing: no dead-time correction; registration by integer shifts; linear unmixing (8 channels, 3 patterns); AFM absolute heights from unsputtered surface; trench model; half-rise interface (binning 4x4x2, σ = 2); region medians excluding 0.6 um at boundaries.
- Unstated: how AFM z scale was calibrated; which interface criterion and which regions give the Tier 3 layer thicknesses (57/29/26/12 nm); layer thicknesses for regions other than the device; uncertainties on Table 2 values; how film thicknesses of the device were established (nominal only).

## 5. Supplementary material

Supplied in the same PDF (Table S1, Figs. S1-S7). All items referred to are present.

## 6. Data and code availability

"openly available in Zenodo at https://doi.org/10.5281/zenodo.23348079". The DOI is registered (doi.org handle resolves); the record itself could not be opened in this run (host not reachable).

## 7. Headline claims

1. Data-only correction restores relative topography (abstract, VI, XI). Tier 2.
2. Data-only depth scale depends on nominal thicknesses and is unconstrained below the last calibrated interface (abstract, XI). Tier 1.
3. Single-stage AFM correction fails next to the device (abstract, VII-D, XI). Tier 2.
4. Multi-stage AFM correction follows these changes and reproduces the device structure (abstract, VIII, IX). Tier 2.
5. Multi-stage leave-one-out RMS errors 2.1-3.3 nm in device and line interiors (VIII-B, XI). Tier 2.
6. All methods are evaluated against device geometry and measured surfaces; data preparation is shared (abstract, XI). Tier 1.

## 8. Open questions

- Q-1 (p.29-30): Which layer thicknesses does Tier 3 give on the TE line, BE line and field, which the paper does not report?
- Q-2 (p.29): Why is bottom Pt 26 nm when the AFM device-TE step matches the 50 nm nominal Pt+Ti?
- Q-3 (p.18, S2): Is the trench ≈20 nm (text) or ≤14 nm (Fig. S2)?
- Q-4 (p.28): Does the device share the 110-135 slowdown (Fig. 6e)?
- Q-5 (p.23): Does the 136 nm field error follow from Eqs. 4-5 and the stated last-layer rule?
- Q-6 (p.22-23): Are the Tier 1a+ initial steps (50, 60, 110 nm) outputs or inputs?
- Q-7 (p.21, 30): How sensitive is the substrate-level test to the half-rise criterion?
- Q-8 (p.5, 19): Do refs. 26 and 27 contain the statements they are cited for?
- Q-9 (S3b): Why do TE-line and field profiles show 48Ti+ peaks at the Ti depths of neighbouring regions?
- Q-10 (p.37): Ref. 14 is marked unpublished; is there a published record?

No text addressed to a reviewer or an AI system was found.
