# Group B: Field dependence and interferograms

### B-01: Sign change of rectified current

**Claim (verbatim).** "Initially, the rectified photoresponse grows monotonically up to E/Emax ∼ 0.25, at which point the current exhibits a striking phase reversal with respect to the driving THz direction" (§2 p.5; Fig. 1c)

**Internal evidence.** Fig. 1c inset: ≈1.5, 3.5, 6 pA at E/Emax 0.01, 0.07, 0.15, then ≈2±3 pA at 0.25 and −6±3 pA at 0.31. The maximum is at 0.15, so growth is not monotonic to 0.25; the sign change lies between 0.25 and 0.31. Points up to 0.25 are within about two error bars of zero. No measurement with inverted field polarity is shown, so "with respect to the driving direction" is not tested.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The single-pulse current is small and positive at low field, negative from about 0.3 to 0.4, and large and positive above 0.47.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Repeats of Fig. 1c with smaller error bars and with inverted THz polarity.
- **Summary:** Current turns negative between 0.25 and 0.31, but peaks at 0.15 and is not monotonic to 0.25.

### B-02: Sign flip as hallmark of strong field

**Claim (verbatim).** "the field-induced phase flip constitutes a definitive hallmark of entering the non-perturbative, strong-field-driven regime" (§2 p.5)

**Internal evidence.** A sign change of a rectified current with drive amplitude does not by itself fix a regime: two contributions of opposite sign with different power laws give one. The paper shows no scaling analysis of the current against field below the sign change.

**Literature.** Higuchi et al. [C-001] report a field-dependent reversal in a CEP-odd current, a different observable. Sun et al. [C-004] report gate-dependent sign reversal from competing photothermoelectric and built-in-field terms.

**Alternatives.** Competition of photothermoelectric, built-in-field and contact-rectification currents with different fluence dependence; heating-dependent Seebeck coefficient. Nothing in the paper excludes them.

**Standard practice.** P-5, P-13.

**Strongest reading.** The rectified current changes sign with drive amplitude at fixed gates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-004
- **Would settle it:** Current against field on a log scale at low field to establish the perturbative power law, plus position- and polarity-dependent measurements.
- **Summary:** A sign change can come from two competing ordinary contributions; no test separates them.

### B-03: Threshold 1000 times below optical

**Claim (verbatim).** "the threshold for this coherent current reversal occurs at a peak THz field strength of 2 mV nm−1 –a thousand-fold reduction compared to the 2 V nm−1 excitation fields required in the optical domain for monolayer graphene" (§2 p.5)

**Internal evidence.** 0.25×80 kV/cm = 2 mV/nm, and 2 V/nm ÷ 2 mV/nm = 1000. The comparison is not like for like: drive frequencies differ by about 600, and the observables differ. Field-driven parameters scale as E/ω or E/ω², so a lower threshold at 0.6 THz is expected. No calibration of the field at the device is given.

**Literature.** The preprint of the cited work [C-001] places the reversal near 1.5 V/nm.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The sign change occurs at a nominal incident field of about 2 mV/nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001
- **Would settle it:** Compare at equal adiabaticity parameter and the same observable.
- **Summary:** Arithmetic holds, but frequency, material and observable differ, so the ratio measures no gain.

### B-04: Interferogram shape varies with field

**Claim (verbatim).** "Strikingly, the temporal profile of the interferogram varies dramatically with the driving field amplitude" (§2 p.5; Fig. 1d)

**Internal evidence.** Fig. 1d and the Fig. 2 insets show peak heights from about 1.5 to 5 and a negative feature at 0.39, well above the baseline noise (about ±0.1–0.3). The waveform also changes somewhat with field (Fig. 2f inset); that does not remove the observed change of the normalized trace.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-10 satisfied.

**Strongest reading.** As written: the normalized correlation depends strongly on field setting.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Traces differ far beyond the baseline noise.

### B-05: Phase flip of interferogram at 0.39

**Claim (verbatim).** "at a lower field amplitude of E/Emax ≈ 0.39 (cyan), the measured interferometric photocurrent undergoes a distinct phase flip relative to the driving pulse phase" (§2 p.5; Fig. 1d inset)

**Internal evidence.** The trace is I(τ)/Irec, where Irec is the separated-pulse current at τ = −6.5 ps (§2 p.5). Taking that baseline as twice the single-pulse current of Fig. 1c (assumption; −12±5 pA at 0.39), a normalized value of −7 means a positive overlap current. The delay does reverse the sign of the current relative to the separated-pulse baseline, which is established by the trace; the paper does not say that it is the baseline, not the overlap signal, that is negative relative to the low-field current direction. The negative extremum sits at τ ≈ +0.2–0.3 ps, not at 0, and the trace is one-sided in τ.

**Literature.** No outside source needed.

**Alternatives.** Sign of the normalization constant; unequal pulse arms (asymmetry in τ).

**Standard practice.** P-12: show I(τ) in pA.

**Strongest reading.** At 0.39 the overlap current and the separated-pulse current have opposite signs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 1d inset, Fig. 2e inset
- **Would settle it:** Plot raw I(τ) in pA for each field.
- **Summary:** Overlap and separated-pulse currents have opposite signs; the wording about the driving pulse phase needs correction.

### B-06: Definitive evidence of quantum interference

**Claim (verbatim).** "the field-dependent I (τ ) evolution and phase flips in Fig. 1d provide definitive evidence of quantum interference between high-order lightwave currents driven into the non-perturbative regime" (§2 pp.5–6)

**Internal evidence.** Departure of I(τ) from S1(τ) shows that the time-integrated current is not linear in intensity. It does not show how. Overlapping pulses add their fields, so any nonlinear function of the local field or absorbed energy, coherent or not, makes I(τ) field-dependent. Fig. 1c itself shows a strongly nonlinear, sign-changing single-pulse response, which alone implies a field-dependent I(τ). A further check from the paper's own data: at τ = 0 identical overlapping pulses are one stronger waveform, so for any mechanism, coherent or not, I(0) should equal the single-pulse current near twice the field. Taking I(0) as the Fig. 1e ratio times twice the Fig. 1c current (assumption), this gives about +7 pA at 0.31 and +2 pA at 0.25, while Fig. 1c shows about 140 pA near 0.62 and 53 pA near 0.50. The two arms are therefore not identical, or the figures are not mutually consistent; the paper does not address this. The mismatch is not evidence for interference between current orders.

**Literature.** Two-pulse photocurrent in graphene shows zero-delay dips from sublinear hot-carrier response [C-004, C-005] and, at some gates, polarity reversal or enhancement [C-004]. Gate-tunable THz nonlinearity of graphene has been described quantitatively by a thermodynamic (hot-carrier) model [C-003].

**Alternatives.** (1) Saturating or sign-changing hot-electron (photothermoelectric) response: not excluded. (2) Instantaneous rectification at contacts with a nonlinear I–V: not excluded. (3) Reflections in substrate and optics (satellites near ±3 ps appear at all fields): not discussed. The paper's replies, the 75 THz control (§2 p.5) and the simulation (Fig. 4), do not close this: the control data are in the missing supplement and probe another excitation regime, and the simulation shows sufficiency of a coherent model at other field values.

**Standard practice.** P-4, P-5, P-13 not met: no control that separates coherent from incoherent nonlinearity at THz frequency. The simulation shows a coherent model can give such traces, not that alternatives cannot.

**Strongest reading.** The two-pulse photocurrent is strongly nonlinear in the field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c–e; C-004; C-005
- **Would settle it:** Compute the prediction of a static nonlinearity I(0)=f(2E) from the measured single-pulse f(E), and repeat with cross-polarized pulses and temperature dependence.
- **Summary:** Any nonlinear response, including incoherent heating, gives a field-dependent two-pulse trace; coherence between current orders is not isolated.

### B-07: Ratio exceeds six times background

**Claim (verbatim).** "the modulation ratio varies strongly as a function of the normalized terahertz field, E/Emax , reaching a magnitude more than six times that of the background rectification current" (§2 p.6; Fig. 1e)

**Internal evidence.** The point at 0.39 reads −7.0±0.4, while its neighbours read −1.4 (0.36) and +3.6 (0.40), as expected where a denominator passes near zero. The denominator is the separated-pulse current at τ = −6.5 ps; the single-pulse current of Fig. 1c at this field is −12±5 pA. The flat baselines of the delay scans (Fig. 2e inset) average many points, so the scan baseline may be better determined than that single point; the paper states neither its value in pA nor how the error bars are formed. Error bars near ±0.5 also appear at E/Emax ≈ 0, where the currents are consistent with zero.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** P-2, P-12 not met.

**Strongest reading.** The plotted ratio is large and negative near 0.39, where the baseline current is small; its uncertainty is not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 1e
- **Would settle it:** Publish I(0), I(−6.5 ps) and their uncertainties for every field.
- **Summary:** The value is as plotted, but its size reflects a small baseline and its uncertainty is not documented.

### B-08: Deviation from 2 shows high-order currents

**Claim (verbatim).** "The profound deviation of our THz modulation ratio from this second-order correlation limit (gray dashed line, Fig. 1e) indicates the emergence of high-order, coherent-lightwave-driven photocurrents" (§2 p.6)

**Internal evidence.** The limit of 2 applies to a response linear in intensity. A deviation shows nonlinearity only. In the paper's own low-field points (0–0.25) the ratio is about 0.6–1.4, not 2, where the response should be most nearly perturbative.

**Literature.** No outside source needed.

**Alternatives.** As in B-06; also a delay-independent offset that pulls the low-field ratio towards 1.

**Standard practice.** P-12, P-13.

**Strongest reading.** The response is not a linear-in-intensity one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** A low-field ratio that tends to 2 with the expected power law, after offset subtraction.
- **Summary:** Deviation from 2 shows nonlinearity, not coherence or high order; low-field data also deviate.

### B-09: Return towards 2 with plateau line shape

**Claim (verbatim).** "at high fields exceeding E/Emax ∼ 0.52–which defines a third region (gray)–the peak ratio declines and asymptotically approaches a value of ≈ 2" (§2 p.6; Fig. 1e)

**Internal evidence.** Points fall from 5.2 to 2.2 (0.71) and 2.1 (0.87), then 1.5 at 1.0. No asymptote at 2 is established; the last point lies below it.

**Literature.** No outside source needed.

**Alternatives.** None material beyond those noted above.

**Standard practice.** —

**Strongest reading.** The ratio declines from about 5 to about 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** More points between 0.7 and 1.0.
- **Summary:** The ratio passes 2 and reaches 1.5 at full field.

### B-10: Three Keldysh regimes

**Claim (verbatim).** "the field-tunable nonlinear photocurrent in BLG demonstrated in Fig. 1e undergoes a distinct THz-field-driven crossover from an interband-dominated multiphoton regime (γ ≫ 1, blue) to an intraband-dominated lightwave-acceleration regime (γ ≪ 1, gray)" (§2 p.6)

**Internal evidence.** γ = Δ/2ħΩR with ΩR ∝ E0 at fixed gates, so γ ∝ 1/E. The blue region ends at ≈0.27 and the gray begins at ≈0.51, a factor 1.9 in field, so γ changes by only 1.9 between them. It cannot be ≫1 on one side and ≪1 on the other; from 0.25 to 1.0 it changes by 4. No ΩR or γ value is given. Reviewer estimate with the cited definition, ΩR = vF e E/(ħω) [C-002], Δ = 3.5 meV, ω = 2π×0.6 THz, E = 2 mV/nm: ħΩR = 0.53 eV for vF = 1×10⁶ m/s (γ ≈ 0.003), or 0.10 eV for a gap-edge-scale velocity 1.8×10⁵ m/s (γ ≈ 0.018). γ = 1 would need a field at the device tens of times or more below the nominal one. The velocity and the on-device field are assumptions.

**Literature.** Heide et al. [C-002] define γ and place the perturbative regime at γ > 1.

**Alternatives.** The field at the device may be much smaller than the free-space value (doped Si, electrodes), which would move γ but not its 1/E scaling.

**Standard practice.** P-14 not met.

**Strongest reading.** The ratio behaves differently in three field ranges.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e, γ definition p.6; C-002
- **Would settle it:** State ΩR and γ with numbers and the on-device field.
- **Summary:** γ scales as 1/E, so it cannot pass from much above to much below 1 across a factor 1.9 in field.

### B-11: Response governed by interband-to-intraband crossover

**Claim (verbatim).** "we reveal extreme THz photocurrent rectification and sub-THz-cycle current generation that are governed by a strong field-driven crossover from interband multi-photon coherence to intraband lightwave acceleration" (Abstract; §2 p.6; §5)

**Internal evidence.** The experiment measures one total current and does not separate interband and intraband parts; the paper calls the zero-crossings "a direct experimental signature" of their competition. The ratio changes sign where Irec does: between 0.25 and 0.31 it goes +0.55 to −0.55 as Irec goes +2 to −6 pA, so I(0) stays positive. The assignment rests on the simulation, whose sign changes are at other fields (E-01).

**Literature.** No outside source needed.

**Alternatives.** Sign change of any single-pulse current term (B-02).

**Standard practice.** P-5, P-8.

**Strongest reading.** The rectified current is nonlinear and changes sign with field, and a two-band model offers an interband-to-intraband crossover as one explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 1e, Fig. 4c,d
- **Would settle it:** An observable that separates the two channels, such as polarization or temperature dependence, or quantitative agreement with the model.
- **Summary:** The crossover is a model reading; the measured sign changes follow the single-pulse current and do not separate two channels.

### B-12: Control of amplitude, flips and zero-crossings

**Claim (verbatim).** "we demonstrate lightwave control over the amplitude, phase flips, and zero-crossings of THz field-driven high-order currents by utilizing phase-locked pairs of single-cycle THz fields in a dual-gated bilayer graphene (BLG) device" (Abstract)

**Internal evidence.** Field and gates change the size and sign of the rectified current and of the two-pulse trace (B-01, B-04, D-07). At 0.31–0.39 the overlap current has the opposite sign to the separated-pulse current (B-05), so delay does switch the sign there. The pulse pair is varied in delay and amplitude, not carrier-envelope phase. "High-order" is not established beyond nonlinearity (B-06, C-03).

**Literature.** No outside source needed.

**Alternatives.** As in B-06.

**Standard practice.** —

**Strongest reading.** Field amplitude, delay and gates control the size and sign of a nonlinear THz photocurrent in one BLG device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c–e, Fig. 3d,e
- **Would settle it:** Raw I(τ) maps with uncertainties and a second device.
- **Summary:** Field and gate control of a nonlinear photocurrent and its sign is shown; high-order and phase control are not.

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
