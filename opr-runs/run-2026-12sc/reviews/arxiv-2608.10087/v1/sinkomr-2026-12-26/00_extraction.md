# Extraction

## 1. Bibliographic header
- Title: Long-lived memory effects in the defect bath of superconducting qubits
- Authors as printed: Abhishek Agarwal, Masum Uddin, Shroya Vaidya, Lachlan P. Lindoy, Ehsaneh Daghigh Ahmadi, Tobias Lindström, Sebastian E. de Graaf, Ivan Rungger
- arXiv:2608.10087v1 [quant-ph], 10 Aug 2026. Publicly available. 7 pages.
- Listing https://arxiv.org/abs/2608.10087v1 : no withdrawal, comment or journal reference seen; no ancillary files.

## 2. Abstract (verbatim)
"We reveal long-lived memory effects in the defect bath of a superconducting transmon qubit through electric-field tuning of two-level system (TLS) defects coupled to the qubit. Using a fast TLS mapping method we observe several hysteretic effects in the TLS environment with memory timescales of the order of seconds, far beyond the lifetimes of individual TLS defects. The observations can be explained by TLS coupling to electric field-polarised charge fluctuators in the defect bath. Our method enables detailed mapping of the dynamics of the bath's coupled microscopic degrees of freedom and the associated memory effects which can introduce temporally correlated noise. This information may be used to improve qubit-stabilisation and quantum error correction protocols."

## 3. Figures, tables, equations
- Fig. 1 (p. 2): protocol, Pe(t, Te) map, average Pe up and down. Ramps about 1.6 s over about ±8 V (read from the waveform, ±0.2 s); sweep period about 4.8 s. Dataset not named.
- Fig. 2 (p. 3): Pe up, down and difference; 50 V/s (Te 0-60 h) and 10 V/s (80-133 h). Fig. 2d shift about 0.75 ± 0.1 V.
- Fig. 3 (p. 4): TLS-1 reappearance, 24-39 h; thresholds marked near +0.6 and -1.5 V.
- Fig. 4 (p. 5): six interleaved rates, 171-177 h. Panel d marker values (from vector coordinates) at 1/v = 0.1, 0.2, 0.5, 1, 1.5, 2 s/V: left .02 .02 .02 .10 .18 .24; right .98 .96 .94 .80 .78 .56; both .00 .04 .08 .14 .14 .36. Dashed at 2 s/V: left 0.169, right 0.612, both 0.219. Dip positions from the embedded rasters: up -5.33 V, down -4.83 V (±0.05 V), drifting by about ±0.3 V.
- Eq. (1) (p. 4): P_R(Vg) = 1 for Vg > Vsym, exp[-(Vsym - Vg)/(v tau)] otherwise. Text values: Vsym about -4.6 V, tau = 5.4 ± 0.3 s; Fig. 4 caption "≃ 5 s". Text positions -5.4 V and -4.7 V (p. 4).

## 4. Methods
- One Al-on-Si transmon, about 4.4 GHz, T1 about 30 µs; gate electrode about 1 mm above the chip (p. 1).
- Pulse sequence: pi/2, readout, post-select 0, X, 10 µs delay, readout (Fig. 1). 64 × 4096 repetitions per sweep (p. 2).
- Gate voltage offset set from the periodicity of Pe (p. 2).
- Two records at 50 and 10 V/s with hold times adjusted to keep the period; interleaved run at 10, 5, 2, 1, 0.67, 0.50 V/s for about 6 h (pp. 2-4).
- Samples: the text speaks of one transmon throughout.
- Unstated: temperature; number of cooldowns; which dataset Fig. 1 shows; rule for classifying left/right/both; sweeps per rate; branch voltages used in the fit; fit method and weighting; readout fidelity.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
B-01, B-04, C-01, C-03, D-02, E-06 (ids from the registry), tier 2.

## 8. Open questions
- Q-1: Do the Fig. 4d values form exclusive probabilities? (p. 5)
- Q-2: Which branch voltages entered Eq. (1)? (p. 4)
- Q-3: Is relaxation ever measured at fixed voltage? (p. 4)
- Q-4: Which dataset is Fig. 1b,c? (p. 2)
- Q-5: Do the cited works give 10-100 ms TLS lifetimes? (p. 1)
- Q-6: Is [25] the only precedent for long relaxation? (p. 4)
- Q-7: Are all strong TLS hysteretic? (pp. 1, 2)
- Q-8: What is the temperature? (throughout)
