# Phase 0: Extraction

## 1. Bibliographic header

- Title: Gate-tunable superconductor-semiconductor coupling and its impact on zero-energy modes in PbTe-Pb nanowires
- Authors: Ruidong Li, Shuai Yang, Wenyu Song, Zeyu Yan, Yuhao Wang, Zehao Yu, Li Chen, Zixun Xia, Zonglin Li, Shan Zhang, Jiaye Xu, Lining Yang, Weizhao Wang, Xiao Feng, Tiantian Wang, Yunyi Zang, Lin Li, Runan Shang, Dong E. Liu, Qi-Kun Xue, Ke He, Hao Zhang
- Version reviewed: arXiv:2611.02411v1 (2 Nov 2026), 15 pages including Supplemental Material (SM). Public.
- Listing journal reference: Phys. Rev. B 114, L231407 (2026), doi:10.1103/93jd-gbsb. Published text not opened (journals.aps.org refused the request, HTTP 403).
- Notices: none on the arXiv abstract page. The publisher's page was not reached, so a notice there has not been excluded.

## 2. Abstract (verbatim)

"Superconductor-semiconductor coupling in hybrid nanowires plays a pivotal role in Majorana devices. Here, we demonstrate this tunable coupling in PbTe-Pb nanowires and its impact on the induced gap and zero-bias peaks (ZBPs). In the strong coupling regime, the device reveals a clean superconducting gap, where robust and non-robust ZBPs are observed in distinct magnetic field ranges. Conversely, increasing the gate voltage drives the system toward the weak coupling regime, where the gap becomes narrow and soft. Consequently, robust ZBPs disappear while non-robust ones persist. Our results establish a direct link between tunable coupling and robust ZBPs, providing guidelines on engineering Majorana zero modes and topological qubits."

The arXiv listing abstract is the same.

## 3. Figures and equations

- Unnumbered inequality, p.1: EZ > sqrt(Δ² + µ²), EZ = gµB B/2.
- Fig. 1 (p.2): SEM and cross-section; (b) G(V, VTG) at VSG = 0.935, 2, 4, 5 V; (c) one line cut each: Δ = 0.34, 0.30, 0.27, 0.15 meV; (d) Δ vs VSG: 0.34 (0.935 V), 0.30 (2 V), 0.30 (3 V), 0.27 (4 V), 0.15 (5 V). No uncertainties.
- Fig. 2 (p.2): (a) field rotation in xy plane, |B| = 0.17 T, VSG 2 V, VTG 3.8 V; (b,c) B scan, robust ZBP 0.14-0.30 T; (d) VSG 4 V, VTG 1.51 V; (e) VSG 5 V, VTG -0.855 V. At B = 0 the coherence peaks in (b) sit at about ±0.34 meV, in (d) about ±0.23 meV, in (e) about ±0.17 meV (read at 300 dpi and from the deposited data, ±0.01 meV).
- Fig. 3 (p.3): (a,b) normal-state and zero-bias G maps, VSG 1.89-2.05 V, 0.16 T; (c) sweep along the "µ" line; (d) along the "barrier" line; (e-j) six B scans at VSG 1.92-2.04 V.
- Fig. 4 (p.4): schematic of ZBP regions versus VSG/µ and B.
- Fig. S1 (SM p.2): VSG 3 V gap 0.30 meV; B along x, y, z; rotations in three planes.
- Fig. S2: waterfalls of 2a (red 78.5°-136°), 2d, 2e.
- Fig. S3: waterfalls of Fig. 3; red (robust) ranges 0.14-0.29, 0.15-0.30, 0.14-0.28, 0.14-0.30, 0.14-0.25, 0.17-0.25 T.
- Fig. S4: strong-coupling data at VSG 1.5-1.55 V.
- Fig. S5: weak-coupling B scans at VSG 3.45, 4, 5 V (VTG 1.805, 0.935, -1.44, -1.515, -1.44 V).
- Fig. S6: zero-bias maps VSG 1.8-3.6 V at 0.16 T, gate sweeps (d-i), B scans at VSG 2.48 and 3.5 V.
- Fig. S7: second device; Δ(VSG) from -6 to 6 V: about 0.57, 0.57, 0.59, 0.63, 0.37, 0.37, 0.22, 0 meV (±0.02, read from S7d). "We do not observe robust ZBPs in this device."

## 4. Methods

- MBE: CdTe(001), 20 nm Pb0.99Eu0.01Te buffer, 30 nm PbTe wire, 4 nm Pb0.97Eu0.03Te spacer, 7 nm Pb at ~100 K, 11 nm CdTe cap (SM p.1). Ar milling of Pb; 35 nm Al2O3; Ti/Au top gates TG and SG.
- Two-terminal dI/dV, T < 50 mK; filter resistance subtracted (value not stated). Lock-in excitation not stated (deposit: 8 µV, 10 µV for Fig. 1b at 0.935 V).
- Samples: abstract speaks of "PbTe-Pb nanowires" and "the device"; text: "The results so far are from one device" with a second device in Fig. S7; conclusion: "PbTe-Pb hybrid nanowires". Figures show data for device 1 (Figs. 1-3, S1-S6) and device 2 (S7, zero field only).
- Not stated: zero-bias offset correction and its value; series resistance value; excitation amplitude; criterion for "robust"; how Δ is read and its uncertainty; which states and fit give g; electron temperature; number of devices measured in total; SG/TG hysteresis protocol.

## 5. Supplementary material

Included in the PDF (SM text and Figs. S1-S7). Nothing referred to is missing.

## 6. Data and code

"Raw data and processing codes within this paper are available at [71]" (Zenodo 10.5281/zenodo.19387120). Opened in this run: one RAR archive (139 MB, MD5 matches), 7z extraction, raw QtPlot .dat files, settings files and Plotting.ipynb. The notebook imports a package (py_analysis_toolkit) that is not in the archive.

The reviewer re-processed the .dat files with its own script, following the notebook's parameters (zero-bias offset -0.175 mV, per-panel -0.15 to -0.18 mV in Fig. 1; series resistance 3700 Ω; G = dI/(V_exc - R·dI)). Values from this re-processing are marked "deposit" below. The notebook itself was not run.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Tunable coupling demonstrated | Abstract | 2 |
| Clean gap with robust and non-robust ZBPs in distinct B ranges | Abstract | 2 |
| Larger VSG gives narrow, soft gap | Abstract | 2 |
| Consequently robust ZBPs disappear, non-robust persist | Abstract | 2 |
| Direct link between tunable coupling and robust ZBPs | Abstract, conclusion | 3 |
| Gap systematically smaller and softer as coupling tuned | Conclusion | 2 |

## 8. Open questions

- Q-1: How large is the scatter of Δ at fixed VSG when VTG changes, compared with the change with VSG? (pp.2-3)
- Q-2: Which quantity separates "coupling" from µ and barrier changes, all moved by VSG and VTG? (p.3-4)
- Q-3: What defines "robust"? (p.3)
- Q-4: How is zero bias fixed, and to what precision? (not stated)
- Q-5: Do the cited III-V works support "g typically <10" and "~1 T onset"? (p.3)
- Q-6: Does reference [42] show anything about ZBPs or the interlayer? (p.4)
- Q-7: Is the weak-coupling absence of ZBPs informative at 5 V, where the data are noisy? (Figs. 2e, S5c-e)
- Q-8: How does the top super-gate, on the Pb side of the wire, pull the wave function away from Pb? (Fig. 1a, S1c)
- Q-9: No text addressed to a reviewer or AI system was found.
