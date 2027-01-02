# Phase 0: Extraction

## 1. Bibliographic header

- Title: Sub-MHz SWAP spectroscopy of two-level systems in superconducting qubits
- Authors (as printed): Joaquin Minguzzi, John Clai Owens, Oskar Painter, Matthew H. Matheny, Loren J. Swenson
- Server: arXiv:2610.11125v1 [quant-ph], submitted 8 October 2026. Publicly available. 12 pages, including the Supplemental Material.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2610.11125v1) shows no withdrawal, correction or other notice, and lists no ancillary files.

## 2. Abstract (verbatim)

"An outstanding challenge in superconducting quantum circuits is mitigating loss from two-level system (TLS) defects. SWAP spectroscopy with flux-tunable qubits can detect individual TLSs, but the Rabi chevrons that signal coherent exchange have been observed only for the most strongly coupled defects. Here, we introduce a sequence with fast flux pulses only at state preparation and readout, switched off during the energy-relaxation delay for finer frequency resolution and longer interaction times. We detect Rabi chevrons at swap rates as low as 0.1 MHz, an order of magnitude lower than previously reported. In the dressed-state picture, we fit the coherent swap oscillations to extract the TLS energy-relaxation time. These Rabi chevrons reveal coherent TLSs with a median energy-relaxation time of 10 µs, at coupling strengths previously associated with incoherent TLSs. The swap coherence times exceed the qubit T2* limited by flux noise, indicating that the dressed gap protects them from low-frequency 1/f noise."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 1): level diagram; bar chart of prior ("literature", about 5 MHz upward) and present swap-rate ranges; raw SWAP map P1(frequency, delay) over 3.60–3.65 GHz; fitted qubit T1 spectrum with dips to a few µs on a baseline of several hundred µs.
- Fig. 2 (p. 2): FFA pulse sequence; chevron at detuning ±1.0 MHz in 0.1 MHz steps; on-resonance trace and Lomb–Scargle periodogram.
- Fig. 3 (p. 3): two-component fit to the on-resonance trace (51 delays, χ²/ν = 1.00, ν = 44); dressed-state diagram. Text: ωosc/2π = 0.32 ± 0.01 MHz, Tosc = 9 ± 3 µs, Trelax = 30 ± 3 µs (p. 3); T1Q ≈ 380 µs, T1TLS = 16 ± 3 µs (pp. 3–4).
- Fig. 4 (p. 3): (a) T1TLS against 2g/2π for 118 chevrons, with shaded ranges of refs. [18], [14]; (b) measured Γv against predicted 1/T2* for 88. Text: medians 0.2 and 0.8 µs⁻¹; Γv < 1/T2* for 77 of 88; median T1TLS ≈ 10 µs (p. 4).
- Fig. S1 (p. 7): two chevrons on one qubit (2g/2π = 0.32, 0.15 MHz): ωosc, Γrelax, Γosc against detuning, with dispersion and model curves.
- Fig. S2 (p. 8): two chevrons with Trelax ≪ T1Q (T1TLS = 1.0 ± 0.3 µs, T1Q = 356 ± 18 µs) and Trelax ∼ T1Q (24 ± 11 µs; T1Q = 29 ± 1 µs; Trelax = 26 ± 6 µs).
- Table S1 (p. 8): device 1 (planar ALE/ALD) 3 qubits, 35 TLS, 25 with resolved Γv; device 2 (flip-chip) 7, 26, 18; device 3 (planar) 3, 15, 14; device 4 (planar) 3, 42, 31.
- Fig. S3 (p. 11): per-chevron T1Q, ∂ω01/∂Φ, Γv, 2g/2π and 4Γv·2g/2π against (∂ω01/∂Φ)²; median implied √AΦ = 33 µΦ0.
- Fig. S4 (p. 12): CDFs of predicted T2*, (1/T2*)/Γv, and two quadratic-coupling estimates over Γv for anchors T2* = 2, 1, 0.5 µs.
- Eqs. S1 (fit model), S2 (dispersion ωosc = √((2g)² + δω²)), S3 (rates Γa,b), S4 (envelope), S5 (second-order expansion), S6 (quadratic-coupling rate).

## 4. Methods as stated

- Samples: "16 flux-tunable transmon qubits with an I-mon design on 5 aluminum-on-silicon chips" (p. 1); "118 coherent TLSs" (p. 1, p. 4, Table S1); "118 Rabi chevrons of Fig. 4 were detected on 16 qubits across 5 chips, grouped in table S1 into four device groups" (p. 7). The abstract gives no sample count. The conclusion gives no list of samples. Figs. 1–3 and S1 show one qubit (device 1); Fig. S2 two qubits.
- Sequence: DC flux sets the spectroscopy frequency; net-zero fast-flux pulses with IIR and FIR predistortion move the qubit to the sweet spot for excitation and readout (p. 2). DC and FF lines combined through a cryogenic bias tee [21].
- Sampling: 51 logarithmically spaced delays, 0.1–1000 µs; fits bounded to 0.1–1000 or 0.1–100 µs depending on the qubit; frequency step 0.1 MHz.
- Fitting: weighted least squares of eq. S1; seeds from Lomb–Scargle, or by hand when the peak is at very low frequency; accepted if all standard errors are finite, below the fitted value for ωosc, Tosc, Trelax, aosc, arelax, no parameter at a bound, P1 within [0, 1] (S1).
- Γv/σ < 1 (30 of 118): refit with one decay time (S1).
- Resonance slice chosen from the minimum of ωosc, else the maximum of Γrelax or minimum of Γosc; no interpolation (S1).
- T1Q: single-exponential fits to flanking slices (S1). T1TLS = (2/Trelax − 1/T1Q)⁻¹.
- T2*: predicted from 1/f noise anchored to "T2* ≈ 1 µs measured in independent Ramsey experiments" at 5 GHz/Φ0; infrared cut-off 0.1 Hz (S3).

Left unstated: how candidate chevrons were found and how many were rejected; number of shots per point and repetition period; readout error correction and error-bar definition; dates and duration of each sweep and TLS frequency stability over it; fridge temperature of each device (20 mK is used in S2); FF pulse durations; which qubits and frequencies the Ramsey measurements used and their values; how ∂ω01/∂Φ was determined.

## 5. Supplementary material

Supplied within the PDF (S1–S3, Table S1, Figs. S1–S4). No external item is referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Coherent exchange previously seen only for the most strongly coupled defects | Abstract | 2 |
| H2 | New FFA sequence gives finer frequency resolution and longer interaction times | Abstract | 2 |
| H3 | Chevrons at swap rates down to 0.1 MHz | Abstract, Conclusion | 2 |
| H4 | An order of magnitude lower than previously reported | Abstract, Conclusion | 2 |
| H5 | 118 coherent TLSs described by the dressed-state picture | p. 1 | 2 |
| H6 | TLS T1 extracted by fitting swap oscillations | Abstract | 2 |
| H7 | Median TLS T1 of 10 µs at couplings previously associated with incoherence | Abstract, Conclusion | 2 |
| H8 | Swap coherence times exceed the flux-noise-limited qubit T2* | Abstract | 2 |
| H9 | The dressed gap protects from low-frequency 1/f noise | Abstract, Conclusion | 2 |

## 8. Open questions

- Q-1: Do earlier experiments, including those the paper cites, report coherent swaps at sub-MHz rates? (abstract, p. 1)
- Q-2: Do ωosc(δω) data follow eq. S2 within their error bars? (Fig. S1)
- Q-3: Is Γosc at its minimum on the selected slice in Fig. S1(a)? (p. 7)
- Q-4: How many of the 118 fits would an exponential-only model explain as well? (S1)
- Q-5: What measured T2* values support the anchor, and on which qubits? (p. 4, S3)
- Q-6: Is Tosc itself, not Γv, longer than T2*? (abstract, Fig. 4b)
- Q-7: Does ± 3 µs on T1TLS = 16 µs follow from the quoted inputs? (p. 4)
- Q-8: Do the long-delay points in Fig. 3(a) scatter as their error bars imply? (p. 3)
- Q-9: Is the flux-line calibration statement attributed to ref. [22] what [22] reports? (p. 2)
