# Phase 0: Extraction

## 1. Bibliographic header

- Title: Robust parametric generation of nonlinear magnonics for unconventional information processing
- Authors as printed: Moojune Song, Alex Szymczak, Rachelle Rosiles, Pratap Kumar Pal, Jinho Lim, Kab-Jin Kim, Axel Hoffmann, Valentine Novosad, Yi Li
- Server: arXiv (cond-mat.mes-hall), arXiv:2612.39127v1, submitted 23 Dec 2026. 4 pages. Publicly available.
- Landing page https://arxiv.org/abs/2612.39127v1 (opened in this run): no withdrawal, correction or retraction notice; no journal reference; no ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

"Magnons, the fundamental excitation of magnetic spins, exhibit rich nonlinear properties that are promising for unconventional information processing such as pattern recognition, reservoir computing, and neuromorphic computing. In this paper, we show that a magnetic delay line fabricated by a yttrium iron garnet (YIG) thin film can be used to excite robust nonlinear microwave magnon signals，called spontaneous mode, that are highly power-efficient and spectrally narrow, up to 25% of the pump power and down to 2 kHz in linewidth. We show the time-domain measurements of the spontaneous mode using an IQ-mixing technique, which allows us to analyzer the transient property during pump ramping. Furthermore, we show the capability of modulating the frequency of the spontaneous mode by modulating the pump power in the time domain. The results open up new potential for implementing information processing and communications with magnonics."

The listing abstract has the same text.

## 3. Figures, tables, equations

- Eq. (1), p. 1: f ≅ f0(B) + fk(k), with f0 = γ/2π √(B(B+μ0M)), γ/2π = 28 GHz/T.
- Fig. 1(a,b), p. 2: schematic and micrograph. 100 nm YIG; input antenna labelled "pitch 500 nm", detection antenna "pitch 200 nm"; separation 10 µm (text).
- Fig. 1(c), p. 2: SA spectrum, 6.89-7.27 GHz. Pump peak label −38.9 dBm (line top read −39 ± 1 dBm). Spontaneous-mode line top ≈ −56 ± 1 dBm and idler ≈ −91 ± 1 dBm, read from the embedded 300 dpi image (no printed label for either).
- Fig. 1(d), p. 2: zoom on fspon. Label fspon = 7.25203 GHz, peak −45.9 dBm, RBW 2 kHz, "SA single sweep"; the measured trace follows the drawn RBW filter curve down to about 25 dB below the peak.
- Text p. 2: fpump = 7.08 GHz, Ppump = −16.5 dBm, "around 5 dB higher than the nonlinear threshold"; fspon = 7.2503 GHz, fidler = 6.9097 GHz; spontaneous mode "only 10 dB lower than the pump mode", "20%".
- Fig. 2(a), p. 2: IQ-mixer circuit. Fig. 2(b-d): CW record 0-1000 µs, ΔIF = 1 MHz. I(t) amplitude about ±17 mV; r(t) ≈ 16.5 ± 1 mV with excursions about 9-24 mV; φ(t) wanders about ±40°. Inset: I and Q about 90° apart, period ≈ 1 µs.
- Fig. 3, p. 3: 15 µs pump pulse, ΔIF = 10 MHz. r(t): pump ≈ 45 ± 2 mV; spontaneous ≈ 23 ± 2 mV; off-pulse floor ≈ 0-10 mV. Spontaneous mode rises between about 0.5 and 0.7-0.8 µs. Pump r(t) is slightly higher (≈ 47 mV) in the first 0.7 µs.
- Fig. 4, p. 3: pump −16.5 → −14.5 → −16.5 dBm for 0-3 µs. (b) 1 µs zoom at low pump, f1 = 7.2516 GHz; (c) at high pump, f2 = 7.2538 GHz; (d) FFT of the three sections, Δf = 2.17 MHz; before and after peaks coincide. I(t) amplitude ≈ ±20 mV low, ≈ ±30 mV high.
- p. 3 text: pump and spontaneous amplitudes "23 mV and 45 mV, respectively"; ratio 50% amplitude, 25% power; SA ratio "7 dB or 20%".

## 4. Methods

- Sample: one YIG(100 nm) delay line. No film parameters (Ms, damping), substrate only mentioned generically, antenna widths given only as "pitch" labels. One sample in all of abstract, text, figures and conclusion.
- Field 0.17 T parallel to the antennas; transmission band 6.9-7.4 GHz (stated, not shown).
- Spectrum analyzer (model not stated). IQ mixer (model not stated), reference signal generator at fspon − ΔIF or fpump − ΔIF, Tektronix TDS 3052B oscilloscope with "a low bandwidth" setting.
- r = √(I² + Q²); φ = θ − ΔIF t with θ = tan⁻¹[I/Q].
- Not stated: whether signal generators share a frequency reference; oscilloscope bandwidth setting and sample rate; IQ-mixer imbalance or offset correction; averaging or single shot; number of repeats; FFT window; reference planes and cable losses for Ppump and SA powers; SA sweep settings of Fig. 1(c); uncertainties on any number.

## 5. Supplementary material

None supplied; none referred to by the main text.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Spontaneous mode is highly power-efficient, up to 25% of the pump power | Abstract | 2 |
| 2 | Linewidth below / down to 2 kHz | Abstract, Sec. VI | 2 |
| 3 | Time-domain measurement by IQ mixing | Abstract, Sec. III | 1 |
| 4 | Up to 20% of pump output power (SA) | Sec. VI | 2 |
| 5 | Up to 25% of pump output power (oscilloscope) | Sec. VI | 2 |
| 6 | Onset 700 ns after a pump pulse | Sec. IV, VI | 2 |
| 7 | Frequency modulated by pump power (2.2 MHz) | Abstract, Sec. V | 2 |
| 8 | Robust generation of the mode | Abstract, Sec. VI | 2 |

## 8. Open questions

- Q-1 (p. 2): Why is the fspon line in Fig. 1(c) near −56 dBm when Fig. 1(d) is labelled −45.9 dBm?
- Q-2 (p. 2-3): Is the SA power ratio 10 dB (Sec. II) or 7 dB (Sec. IV)?
- Q-3 (p. 1-4): Is "efficiency" relative to the input pump or to the transmitted pump?
- Q-4 (p. 2): fspon = 7.2503 GHz (text), 7.25203 GHz (Fig. 1d), 7.2516 GHz (Fig. 4) at nominally the same settings; which drifts?
- Q-5 (p. 3): Are the 23 mV and 45 mV values assigned to the right modes?
- Q-6 (p. 2): Is 2 kHz a measured linewidth or the RBW?
- Q-7 (p. 2): What oscilloscope bandwidth and sample rate were used, and could the ~169 MHz pump IF alias into the record?
- Q-8 (p. 2): Where are the data for the transmission band and the threshold?
- Q-9 (p. 2): Do the two signal generators share a reference?
- Q-10 (p. 4): What supports "order-of-magnitude better output performance"?
- Q-11 (p. 2): θ = tan⁻¹(I/Q) and φ = θ − ΔIF t: missing 2π and argument order?
- Q-12 (p. 2): Is the efficiency gain over [14] due to the narrower detection antenna?
