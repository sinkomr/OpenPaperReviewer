# Phase 0: extraction

## 1. Bibliographic header

- Title: "Electrical Degradation of Vertical β-Ga2O3 Schottky Barrier Diodes Under Au-Ion Irradiation to 1.3×10^7 cm^-2" (PDF); the arXiv listing title reads "… to a Fluence of 1.3×10^7 cm^-2".
- Authors as printed: Botong Li, Imteaz Rahaman, Bingcheng Da, Houqiang Fu, Michael A. Scarpulla, Kai Fu.
- Server: arXiv:2611.31512, v1 (submitted 23 Nov 2026). 15 pages, 5 figures. Publicly available.
- Landing page (https://arxiv.org/abs/2611.31512v1), read 2026-12-26: no withdrawal or comment notice beyond "15 pages, 5 figures"; no ancillary files.
- No text addressed to a reviewer or AI system was found.

## 2. Abstract (PDF, p. 1, verbatim)

"The electrical degradation and time-dependent current of vertical β-Ga2O3 Schottky barrier diodes (SBDs) subjected to energetic Au-ion irradiation were systematically investigated. Two irradiation exposures were performed under a constant reverse bias of −100 V to evaluate the effects of heavy-ion irradiation on device performance and current behavior. Following irradiation, the devices exhibited degraded forward conduction, increased specific on-resistance, enhanced reverse leakage current, and a reduction in apparent carrier concentration. During irradiation, pronounced current increases and transient current spikes were observed. After each beam termination, the leakage current exhibited an initial rapid decrease followed by a slower process. Single-exponential fitting revealed distinct fast and slow components, while a double-exponential model provided a more comprehensive description of the full decay behavior. Following the second irradiation exposure, the fast and slow characteristic time constants increased from 33.50 to 40.64 s and from 190.35 to 282.29 s, respectively, indicating prolonged recovery dynamics under repeated irradiation. A charge-trapping model is proposed to explain the irradiation-induced current enhancement and subsequent fast and slow relaxation through modulation and gradual recovery of the effective Schottky tunneling barrier. These findings provide insight into the relationship between heavy-ion-induced electrical degradation and time-dependent current in β-Ga2O3 SBDs."

The arXiv listing abstract is a slightly reworded version of the same text (e.g. "transient current response", "charge-trapping-based model"); numbers are identical.

## 3. Figures and tables

- Fig. 1 (p. 4): (a) structure: 10 µm epilayer labelled "N = 1 × 10^16 cm^-3", mesa 320 µm × 3.2 µm, anode 300 µm Ni/Au/Ni/Au, Ti/Au cathode; (b)–(d) photos of the test setup, the cleaved bar with several bonded diodes, one bonded anode.
- Fig. 2 (p. 6; read from the embedded 8192-px image):
  - (a) LET vs depth: 35.75 at 0 µm rising to 38.4 at 10 µm and 39.0 at 12 µm, MeV/(mg/cm^2) (±0.05); depletion edge at −100 V drawn at 7.5 µm.
  - (b) forward J–V: at 5 V, ≈108 before and ≈100 A/cm^2 after (±1); Von 0.9 → 1.0 V.
  - (c) semilog J–V: n 1.04 → 1.08, ΦB 1.15 → 1.14 eV; "ON/OFF ≈ 10^10".
  - (d) Ron,sp minimum 29.8 → 32.7 mΩ·cm^2, at ≈1.8–2 V.
  - (e) sweep hysteresis: peak ≈3.7 before, ≈4.5 A/cm^2 after.
  - (f) reverse J–V: before stays at ≤2×10^-8 A/cm^2 to −200 V; after (24 h) rises above that floor below about −50 V, ≈2×10^-5 at −100 V, ≈1.3×10^-4 at −145 V (factor 1.5 reading), where the data stop. TAT, PF, VRH curves; no equations, parameters or fit range.
  - (g) C–V, about +0.6 to −8 V, dual sweeps. Digitized (±0.05 pF): C before/after = 3.18/3.29 pF at −7.9 V, 3.55/3.63 at −4 V, 4.24/4.17 at −2 V, 7.46/6.57 at 0 V, 13.5/10.6 at +0.5 V. Inset: apparent N vs depth, 400–1600 nm; dashed lines ≈1.17×10^15 (before) and ≈9.3×10^14 cm^-3 (after).
  - (h) bar chart of Ron,sp, n, ΦB.
- Fig. 3 (p. 7): I–t at −100 V. Pre-irradiation ≈0.012 nA; beam on ≈210–912 s with plateau ≈1.2 nA to ≈785 s, then steps to ≈8 and ≈20 nA, spikes up to 50 nA; beam off 1: ≈23 nA falling to ≈0.015 nA by 2100 s; beam on 2 from ≈2118 s, reaches the 100 nA limit at ≈2210 s; beam off 2 (current leaves the limit at ≈2400 s) falls to ≈8 nA at 3340 s. Panel labels "Beam: Au193" in both beam-on 1 and beam-off 2.
- Fig. 4 (p. 8): single- and double-exponential fits; τ = 33.5 / 190.35 s (decay 1), 40.64 / 282.29 s (decay 2); (c) bar chart, y axis labelled "(a.b. unit)".
- Fig. 5 (p. 10): schematic of the proposed hole-trapping mechanism (T1 shallow, T2 deep).
- Eq. (1), (2) (p. 8): I0 + A e^(-t/τ); I0 + A1 e^(-t/τ1) + A2 e^(-t/τ2), with τ1, τ2 fixed from the separate single-exponential fits.
- No tables.

## 4. Methods (as stated)

- Wafer: (001) β-Ga2O3, Sn-doped n+ substrate, 10 µm n-type epilayer (Novel Crystal Technology) (p. 3).
- Fabrication: AZ10XT mask, BCl3/Ar ICP etch (40/200 W), 3.2 µm mesa; anode lift-off; back cathode; sample cleaved, Al wire bonded (p. 3).
- Irradiation: Au, 15.0 MeV/u, K500 cyclotron (Texas A&M), in air, normal incidence. Exposure 1: 1.0×10^7 cm^-2 over 698.9 s live time, average flux ≈1.4×10^4 cm^-2 s^-1. Exposure 2: 2.8×10^6 cm^-2, "similar flux". Cumulative ≈1.3×10^7 cm^-2 (pp. 3–4).
- Bias −100 V, current recorded before, during and after; compliance 100 nA; sampling step 0.1 s (pp. 4, 6).
- J–V and C–V before and 24 h after irradiation (p. 5).
- Samples: abstract "vertical β-Ga2O3 Schottky barrier diodes (SBDs)" / "the devices"; methods "on the same device" (p. 3) and "the diode" (p. 4); results "the β-Ga2O3 SBD" (p. 6); conclusion "SBDs" / "the devices". All data shown are consistent with a single device.
- Not stated: number of devices measured; instruments; C–V frequency; ε_r; how n, ΦB, Ron,sp, Richardson constant were extracted; LET/range calculation tool; fit windows, algorithm, goodness of fit and uncertainties for the decays; TAT/PF/VRH equations, parameters, fit range and whether R^2 is on linear or log current; any control (unbonded or unbiased channel, unirradiated diode, repeat measurement).

## 5. Supplementary material

None mentioned in the text and none supplied; no arXiv ancillary files.

## 6. Data and code availability

"available from the corresponding authors upon reasonable request"; no code statement.

## 7. Headline claims

1. After irradiation the diode shows degraded forward conduction and higher Ron,sp (abstract; p. 5; summary). Tier 2.
2. After irradiation the reverse leakage current is enhanced (abstract; p. 5). Tier 2.
3. After irradiation the apparent carrier concentration is reduced (abstract; p. 5; summary). Tier 2.
4. During irradiation there are pronounced current increases and transient spikes (abstract; p. 6). Tier 1.
5. After each beam termination the current falls fast then slowly, described by two exponential components (abstract; p. 8). Tier 2.
6. Both time constants increase after the second exposure (abstract; p. 8; summary). Tier 2.
7. A charge-trapping, barrier-thinning model explains the enhancement and relaxation (abstract; p. 9; summary). Tier 3 as an explanation of the transient, since no defect or charge is measured.

## 8. Open questions

- Q-1 (p. 4, Fig. 2a): text gives LET ≈66.6 MeV/(mg/cm^2); the figure shows 36–38 over the depletion region. Which is right?
- Q-2 (p. 5, Fig. 2g): do the plotted C–V curves give 3.27×10^11 and 2.76×10^11 cm^-2 over 0 to −8 V?
- Q-3 (Fig. 2g inset): does the lower apparent N after irradiation come from reverse bias or from forward bias?
- Q-4 (Fig. 1a, 2g): epilayer N = 1×10^16 cm^-3 (schematic) against ≈1.2×10^15 cm^-3 (C–V); depletion width 7.5 µm at −100 V matches neither.
- Q-5 (Fig. 3): can ≈10 ions/s on the anode supply ≈1 nA? What else in a beam in air could?
- Q-6 (p. 4, 6): how many devices; is there a control?
- Q-7 (p. 8, Fig. 4): how sensitive are τ1, τ2 to fit window and model?
- Q-8 (p. 5, Fig. 2f): what were the TAT/PF/VRH expressions and fit range?
- Q-9 (Fig. 3): "Au193" (the stable gold isotope is 197); "Beam: Au193" printed over beam-off 2.
- Q-10 (p. 5): are n, ΦB, Ron changes larger than repeat-measurement variation?
