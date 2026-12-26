# Group B: NQR spectra

### B-01: One line above TN

**Check.** Fig. 3 (100.4 K) shows one strong line at 9.44 ± 0.05 MHz in 7.5–14 MHz, as expected for the 3νQ line of 139La with νQ = 3.147 MHz, η = 0 (3 x 3.147 = 9.44 MHz). The earlier NQR work [17] reports the 3νQ line "at ∼ 9.4 MHz" in the paramagnetic phase [C-003], and the NMR work [9] gives νQ = 3.1 MHz with η = 0 [C-001]. The weak bump near 3.15 MHz at 100.4 K is the νQ line, not contradicted by "only one line between 7.5 and 14 MHz".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Single 3νQ line at 9.44 MHz above TN, consistent with [9] and [17].

### B-02: Three additional lines spaced by νQ with order-parameter-like shift

**Claim (verbatim).** "Below the ordering temperature three additional resonance peaks appear in the investigated frequency regime. These lines are equidistantly separated by νQ at all measured temperatures but exhibit an order parameter like shift as a function of temperature." (Sec. III, p. 3)

**Internal evidence.** I read the peak positions from the native Fig. 3 raster (about 108 pixels per MHz, ±0.07 MHz): at 4.2 K 9.92, 13.09, 16.22 MHz; 30.1 K 9.87, 13.00, 16.15; 49.5 K 9.63, 12.78, 15.93; 70.0 K 9.08, 12.20, 15.35; 85.7 K 8.00, 11.13, 14.28 (Phase 0 table). Spacings are 3.12–3.17 MHz at all five temperatures, against νQ = 3.147 MHz (3νQ/3). That is, spacing equals νQ within the reading uncertainty (about 2%). The lines move monotonically upward on cooling by 1.9 MHz between 85.7 K and 4.2 K, flattening below about 30 K. As an independent check I computed the order-parameter function of Fig. 5 (B ∝ (1 − (T/Tc)^1.6)^0.134, Tc = 89.99 K): with one scale constant fixed at 4.2 K the predicted positions of the three lines at 85.7, 70.0, 49.5 and 30.1 K differ from the readings by +0.04 to +0.13 MHz, comparable to the reading uncertainty (my calculation, Phase 0 readings). The lines at 9.92, 13.09 and 16.22 MHz (4.2 K) have ratios 1 : 1.32 : 1.63, not the 1 : 2 : 3 of the νQ', 2νQ', 3νQ' lines of any EFG alone (see D-05). I also diagonalised Eq. (1) myself for B ∥ Vzz at 1.127 T: lines at 6.83, 9.977, 13.124 and 16.271 MHz, the equidistant ladder the paper describes (my calculation, γ = 6.06 MHz/T as in Fig. 4). Signal to noise is lowest at 85.7 K (peaks about 3–4 units against baseline noise near 0.7), but all three lines appear at the expected spacing, which makes a chance coincidence unlikely.

**Literature.** Hussain et al. [C-003] scanned 5.5–10 MHz and describe one shifting La 2 line in this range; the new lines extend the observation. Günther et al. [C-001] find a field of 1040 mT at 50 K parallel to c at the second site from NMR; the model value at 50 K from this paper's parameters is about 1.06 T (B(50 K) = 0.937 x 1.127 T), which agrees to about 2%.

**Alternatives.** (i) A change of the EFG alone cannot produce lines above 3νQ for η = 0 (see D-05); (ii) spurious signals or ringing would not move with temperature as an order parameter; (iii) a second phase would not track the Fe hyperfine field (Fig. 5) in a one-scale-parameter fashion. Instrumental pickup at fixed frequencies is excluded by the temperature dependence.

**Standard practice.** Spectra at several temperatures with the same procedure (P-23, P-18); no signal-to-noise or temperature uncertainty is stated (P-3, P-5), which affects the precision of the quoted spacing, not the observation.

**Strongest reading.** The claim as written: three additional lines with spacing νQ, shifting with temperature like the Fe hyperfine field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 3; C-001; C-003
- **Summary:** Three lines at kνQ + γB with spacing 3.12–3.17 MHz at five temperatures; the shifts follow the Fe order parameter.

### B-03: Unshifted line

**Check.** The unshifted line reads 9.45 ± 0.05 MHz at 85.7, 70.0, 49.5, 30.1 and 4.2 K, and 9.44 MHz at 100.4 K, so the frequency statement holds to about 0.1 MHz (about 1%). Hussain et al. [C-003] report the La 1 line constant "within a few per mil down to 10 K", consistent. "Considerably reduced in intensity" is not quantified: the line height above baseline is about 14 units at 100.4 K and about 5–8 units below TN on the plotted I·T scale. The intensity axis is not stated to be corrected for the frequency dependence of the excitation and detection chain, so a ratio between lines at 9.45 and 16 MHz, or between temperatures, cannot be read from the figure (P-25). Half of the La is expected in the La 1 population, so some reduction is expected; the paper does not compare it with the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Would settle it:** intensity-corrected integrated line areas of the La 1 and La 2 lines compared with the simulated intensities of Fig. 4.
- **Summary:** The position is temperature independent; the intensity reduction is not quantified or corrected.

### B-04: No signal in 2.8–3.5 MHz below TN

**Check.** The two sentences are inconsistent as written: the range 2.8–3.5 MHz "has been performed at 100.4 K" (above TN = 90 K), and in the next sentence "No signal has been observed in that frequency regime below TN". Fig. 3 shows the weak νQ bump at 100.4 K and no trace below TN in that range. Whether the range was scanned below TN is therefore not shown. My simulation (Eq. (1), B ∥ Vzz, 1.127 T) puts La 2 lines at 2.61 and 3.68 MHz, just outside the window; a La 1 νQ line at 3.15 MHz would fall inside it (see Phase 0 Q-1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 2; Fig. 3
- **Would settle it:** spectra in 2.8–3.5 MHz at temperatures below TN, with the noise level.
- **Summary:** The text places the scan above TN and states a null result below TN; none is shown.

### B-05: "Resonances at νQ, 2νQ, and 3νQ … fully consistent"

**Claim (verbatim).** "The measured resonances at νQ , 2νQ , and 3νQ are fully consistent with the previous NMR studies and also with the magnetic structure." (Abstract, p. 1)

**Internal evidence.** The paper measures a 3νQ line (all temperatures), a νQ bump at 100.4 K (paramagnetic) and three Zeeman-shifted lines; no 2νQ line at 6.29 MHz is shown at any temperature (gap 3.5–7.5 MHz; B-06). The shifted lines are at kνQ + γB, not at νQ, 2νQ, 3νQ. Consistency with NMR [C-001] holds for νQ (3.147 MHz against 3.1 MHz) and for the field at the second site (about 1.06 T at 50 K against 1.04 T). "Fully consistent" is not a quantified comparison (P-14, P-16). The claim is not headline because the sentence restates what E-02 and E-03 carry; its description of the measured resonances is a wording point.

**Literature.** [C-001], [C-003] as above.

**Strongest reading.** The measured 3νQ line, the paramagnetic νQ line and the three shifted lines agree with the NMR parameters (νQ ≈ 3.1 MHz, field at the second site ≈ 1 T).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 3; Sec. III, p. 2; C-001
- **Would settle it:** a measured 2νQ line in the paramagnetic phase and the shifted central line (6.8 MHz at 4.2 K), or rewording of the abstract.
- **Summary:** The abstract names lines the data do not contain (2νQ); the NMR consistency holds for what was measured.

### B-06: Missing lines due to the LC circuit

**Check.** My calculation (Eq. (1), B ∥ Vzz, 1.127 T, νQ = 3.147 MHz) gives seven lines at 0.54, 2.61, 3.68, 6.83, 9.98, 13.12 and 16.27 MHz; only the last three were observed. The unobserved lines lie below the scanned range (7.5 MHz and up at 4.2 K). A 2.8–3.5 MHz scan was made at 100.4 K, so low-frequency detection was possible with some circuit; the statement that the LC circuit is the reason is plausible but not shown. The statement that not all seven were observed is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Four of seven lines lie below the scanned range; the cause given is plausible and not shown.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
