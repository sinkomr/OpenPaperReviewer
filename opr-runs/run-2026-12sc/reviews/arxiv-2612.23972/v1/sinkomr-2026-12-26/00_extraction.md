# Extraction

## 1. Bibliographic header

- Title: Photon Number Resolved Hong–Ou–Mandel Interference of Two Independent Weak Coherent Sources using Pixelated Superconducting Single Photon Detector
- Authors as printed: Gokul Agasthilingam, Varun Raghunathan
- Server: arXiv (quant-ph), identifier arXiv:2612.23972, version v1 (15 Dec 2026)
- Publicly available: yes (https://arxiv.org/abs/2612.23972v1)
- Notices: the arXiv landing page, opened in this run, shows one version, no comment, no journal reference and no withdrawal or correction notice.

## 2. Abstract (verbatim, from the PDF)

"We experimentally investigate photon-number-resolution (PNR) applied to the post-selection of the Hong-Ou-Mandel (HOM) interference output between two independent weak coherent pulses (WCPs). The detection events at the two output ports of the HOM setup are recorded by setting two distinct threshold classes to resolve single- and multi-photon events from the read-out of a multi-pixel superconducting nanowire single-photon detector (SNSPD). The measured HOM interference dip shows a clear increase in temporal width and visibility for the case of PNR-selected single-photon coincidence detection when compared to photon number agnostic threshold coincidence detection. Both temporal width and visibility are found to increase with the WCP mean photon number. The estimated upper-bound for the single-photon coincidence yield obtained by incorporating decoy-states for the inputs also shows a significant improvement in the estimated visibility from 77.7% for simple threshold to 90.9% for PNR selected detections. These observations are attributed to the improved capability to resolve single-photon coincidence events at the expense of multi-photon ones, especially for small time delays between the input WCPs. The experimental findings are validated using detailed theoretical models. The impact of the improvement in HOM interference performance with PNR selection on measurement device-independent quantum key distribution (MDI-QKD) is also studied. An overall increase in secret key rate and transmission distance are observed along with an improved tolerance to timing misalignment between incoming WCPs are observed using a three-decoy state MDI-QKD model."

The listing abstract has the same text.

## 3. Figures, tables, equations

- Eq. 1 (p. 3): outcome probability from a response matrix and a Poisson input.
- Fig. 1 (p. 4): (a) read-out schematic; (b,c) click probability against threshold for D1, D2, LOW/HIGH = 50/80 mV and 50/100 mV; (d,e) response matrices. D1 rows k=2 and k≥3 both read (0.000, 0.114, 0.886); D2 k=2 (0.000, 0.122, 0.878), k≥3 (0.000, 0.012, 0.988).
- Eqs. 2, 3 (p. 5): threshold and PNR coincidence probabilities.
- Fig. 2 (p. 6): (a) set-up (no 50 km fibre drawn); (b) far-normalized coincidences, u=0.56, 24 delays. From the vector coordinates of the plot: threshold minimum 0.551, PNR 0.487; at Δτ=−550/+550 ps threshold 0.972/0.993, PNR 0.909/0.935 (±0.003). (c) three runs: widths 356, 356, 361 vs 438, 472, 473 ps; visibilities 47.4, 44.9, 46.5 vs 53.3, 51.3, 52.6 %; (d) f_HIGH: about 0.23 at zero delay, 0.18–0.19 at ±550 ps, 0.131 at ±3000 ps (±0.003).
- Eqs. 4, 5 (pp. 7–8): decoy gain expansion and visibility bound.
- Fig. 3 (p. 7): against μ = 0.11, 0.22, 0.33, 0.55, 0.74 (vector coordinates, ±1 ps, ±0.2 %): threshold width 366, 367, 362, 395, 386 ps; PNR 380, 390, 405, 455, 510 ps; threshold visibility 49.0, 47.0, 46.5, 50.2, 48.0 %; PNR 50.2, 49.1, 50.0, 54.9, 55.9 %; (c) f_HIGH at dip about 0.05, 0.08, 0.13, 0.20, 0.31; far 0.027, 0.043, 0.071, 0.112, 0.186.
- Fig. 4 (p. 9): (a) Y11 upper bound against delay; (b) table: Y11,far^L / Y11,dip^U / V^L: threshold 0.44841/0.10020/77.7; PNR 0.44943/0.04081/90.9; threshold model 0.44977/0.10601/76.4; PNR model 0.45063/0.05098/88.7.
- Eq. 6 (p. 10): finite-key length.
- Fig. 5 (p. 12): panel (a) rate vs delay (peaks 3.14e-5, 3.48e-5; zero crossings about ±108 and ±116 ps); panel (b) key length vs N, end values 17.5 and 20.9 Mbit (vector coordinates); panel (c) rate vs distance for 0, 40, 80, 120 ps. The text and caption call the distance plot (b) and the key-length plot (c).

## 4. Methods

- Source: one DFB laser (Eblana, 1550 nm, 100 kHz), intensity modulator, AWG, electronic attenuators; 400 ps pulses at 10 MHz (p. 3).
- Detector: ID281, four channels, 8 sub-pixels each; channel output split by a 3 dB RF splitter into two time-tagger inputs (p. 3). Threshold sweeps 10 s.
- HOM: WCP A and B "generated using the laser source, intensity modulator, and variable optical attenuator as described in Section 2"; 50 km fibre each; 2×2 fibre combiner; motorized delay line; μ set at the input of each fibre; u, v, w interleaved randomly; 24 delays; three acquisition runs (pp. 3–5).
- Samples as listed: abstract, two WCPs and one multi-pixel SNSPD; methods, D1 and D2; results, u=0.56 (Fig. 2) and five μ (Fig. 3); conclusion, μ=0.56 and "increasing mean photon number".
- MDI model (pp. 9–11): (u,v,w)=(0.55,0.05,0), p=(0.50,0.35,0.15), pZ=0.6, 0.2 dB/km, efficiency 0.80, dark count 1e-7, 25 km per side, N up to 1e12; delay drift bounded to ±150 ps.
- Unstated in the main text: decoy v and w used in the experiment; acquisition time and counts per point; coincidence window and how it treats the 3000 ps points; phase randomization; polarization control; mode matching; how widths are interpolated; error bars of Fig. 3; which μ Figs. 4 used; error-correction efficiency and security parameters.

## 5. Supplementary material

Supplement 1 (sections S1 response-matrix reconstruction, S2 detailed HOM plots, repeatability and "HIGH response control experiment", S3 gains, photon-number statistics and bounds, S4 theoretical model, S5 MDI-QKD model) was not supplied. The arXiv source package of v1, opened in this run, holds Main.tex, the five figures, style and bibliography files and no supplement; the ancillary-files address returns 404. No published version was found.

## 6. Data and code availability

"Data underlying the results presented in this paper are not publicly available at this time but may be obtained from the authors upon reasonable request." No code statement.

## 7. Headline claims

1. PNR selection increases dip visibility (abstract, p. 5) — tier 2.
2. PNR selection increases dip temporal width (abstract) — tier 2.
3. Width and visibility increase with μ (abstract) — tier 2.
4. The inputs are two independent WCPs (title, abstract) — tier 2.
5. Decoy-bounded visibility 77.7 % → 90.9 % (abstract, conclusion) — tier 2.
6. The observations come from resolving single-photon coincidences at the expense of multi-photon ones (abstract) — tier 2.
7. PNR rejection improves the HOM interference profile (conclusion) — tier 3 (visibility above the established 50 % limit for coherent states).
8. Theoretical models validate the findings (abstract) — tier 2.
9. MDI-QKD model shows higher key rate, distance and timing tolerance (abstract, conclusion) — tier 2.

## 8. Open questions

- Q-1 (p. 5): Would distinguishable inputs (crossed polarization) also give a PNR "dip" against the 3000 ps baseline?
- Q-2 (p. 6): Why is f_HIGH at ±550 ps (0.18–0.19) above its ±3000 ps value when the threshold curve has returned to baseline?
- Q-3 (p. 5): Do PNR visibilities above 50 % fit the limit for coherent states?
- Q-4 (p. 3–4): Is there a second laser, or is one laser's output used for both inputs? Is the phase randomized?
- Q-5 (pp. 4, 9): Are the measured f_HIGH and Y11 ≈ 0.45 compatible with μ defined before 50 km of fibre?
- Q-6 (p. 7 vs p. 5): Why do Fig. 3 values at μ=0.55 differ from Fig. 2 values at u=0.56?
- Q-7 (p. 11 vs Fig. 5): Is the final key length 23 Mbit (text) or about 21 Mbit (figure)?
- Q-8 (p. 4): Why are the D1 response rows for k=2 and k≥3 identical?
- Q-9 (p. 9): What are v, w and the "effective photon-number statistics"?
- Q-10 (references): entries 21, 25, 27, 32, 33, 35, 36 are not cited in the text.

No text addressed to a reviewer or an AI system was found.
