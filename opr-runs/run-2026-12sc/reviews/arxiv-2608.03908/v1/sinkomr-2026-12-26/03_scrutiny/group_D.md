# Group D: Density of states and specific heat

### D-01: ARPES reproduces bulk specific heat (ref. 2)

**Claim (verbatim).** "the electronic specific heat coefficient γs can be extracted by using the electron density of states (DOS) measured by ARPES, which yields the same result as that of the bulk specific heat measurement [2]." (p. 4)

**Internal evidence.** None; imported.

**Literature.** The cited Bi2212 study states that its Brillouin-zone-summed result "qualitatively agrees" with bulk measurements, that the entropy formula is no longer exact with correlation and gives an approximate measure in the less-correlated overdoped regime, and that it used cuts at several Fermi angles, a tight-binding zone summation, background subtraction and detector-nonlinearity calibration [C-001]. Reference 30 is a theoretical relation between occupied spectral weight and condensation energy [C-007].

**Alternatives.** Not applicable.

**Strongest reading.** In overdoped Bi2212, a zone-summed ARPES entropy agrees qualitatively with calorimetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-001
- **Would settle it:** wording the statement as ref. 2 does.
- **Summary:** The source reports qualitative agreement, under stated conditions, not the same result.

### D-02: Sudden drop of the density of states across TC

**Claim (verbatim).** "A sudden drop of the electron density of states is directly identified across TC, resulting in a peak at ~TC in the temperature derivative" (p. 4)

**Internal evidence.** Fig. 3b changes by 0.13, 0.085, 0.115, 0.11 and 0.125 per 10 K interval from 10 to 60 K, by 0.28 from 60 to 70 K, and by 0.16 over 70-90 K (0.08 per 10 K). The "peak" in Fig. 3c is the one 60-70 K interval, centred at 65 K, above the onset. There are no error bars, and one spectrum per temperature, so the excess (about 0.17 of the normalized range) cannot be weighed against drift in flux, position or surface condition. The curves in the Fig. 3a inset are evenly spread; no jump is visible there. The spectra come from the single diagonal cut, so this is not the density of states of the film. The normal state already changes at 0.008 per K between 90 and 70 K, close to the 0.011-0.012 per K below 60 K.

**Literature.** Momentum integration along one cut is used to trace gap-related weight [C-002]; ref. 2 sums many cuts for thermodynamics [C-001].

**Alternatives.** Thermal or intensity drift at one temperature step; a normal-state temperature dependence; gap closing.

**Standard practice.** Repeat scans or temperature cycling, finer steps and error bars (P-5, P-15), and a stated normalization window (P-2; extended data Fig. 3 is not supplied).

**Strongest reading.** The weight within ±5 meV of EF on the diagonal cut falls on cooling, with one larger step between 70 and 60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; C-001
- **Would settle it:** repeated temperature cycles with 3-5 K steps between 30 and 90 K, with uncertainties.
- **Summary:** One unreplicated interval above the onset carries the sudden drop.

### D-03: Specific-heat jump in γsDOS

**Claim (verbatim).** "Concomitantly, the extracted electronic specific heat coefficient γsDOS exhibits a jump at ~TC (Fig. 3c)." (p. 4)

**Internal evidence.** Read from Fig. 3c (±0.01), γsDOS/γ(80 K) is 0.69, 0.78, 0.835, 0.90, 0.955, 1.06, 1.00 at 15, 25, 35, 45, 55, 65, 80 K. It rises almost linearly; the point just below the onset (55 K) lies below the normal-state value, and the only excess is 6 % at 65 K. That point comes from the 60-70 K interval, so within the 10 K sampling it could belong to the onset, but it is one point without uncertainty, and the next one down is already below normal. A superconducting jump is an excess of γ below TC over the value above it (143 % in weak-coupling BCS, ΔC/γTC = 1.43); none of that kind is resolved. The other analysis of the same paper gives 3.55 at 55 K (Fig. 3e), 3.7 times the γsDOS value. γsDOS also stays at 0.69 of normal at 15 K, whereas a fully gapped state has γ near zero there (Fig. 3e gives 0.00). The paper does not address either difference. The energy range, normalization and background of the integral are not stated, and there are no uncertainties.

**Literature.** The method it follows gives a prominent peak at TC after summing the zone [C-001].

**Alternatives.** The small 65 K point can come from the same single interval as D-02.

**Standard practice.** Zone summation, background and linearity corrections, uncertainties and a calorimetric cross-check (P-18). The paper's caveat that the relations become inexact with correlation does not supply a jump that the data do not show.

**Strongest reading.** γsDOS computed from one cut decreases smoothly on cooling, with a weak maximum at 65 K of unknown significance.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3e; C-001
- **Would settle it:** zone-summed entropy with error bars, or calorimetry.
- **Summary:** Fig. 3c shows no jump: γ below the onset is at or under its normal value.

### D-04: Jump in γsΔ computed from the gap

**Claim (verbatim).** "The resulting SΔ is shown in Fig. 3d, and a specific heat jump is identified at ~TC in γsΔ (Fig. 3e)." (p. 4)

**Internal evidence.** SΔ is the entropy of a BCS density of states with Δ(T) taken from Fig. 2c. Recomputed in this review with the Methods formulae (Gaussian R = 2.5 meV, S normalized at 90 K, finite differences): S/S(90) = 0.00, 0.00, 0.014, 0.076, 0.188, 0.582, 0.778, 1.00 and γ/γ(80) = 0.01, 0.12, 0.57, 1.01, 3.54, 1.76, 1.00, matching Fig. 3d-e. So the figure is a transformation of the eight gap values. The peak depends on the 60 K value, 5 meV with bar 0-10: Δ(60) = 0 gives 4.31 at 55 K and 1.00 at 65 K; Δ(60) = 10 meV gives 1.92 at 55 K and 3.39 at 65 K, moving the maximum above the onset. No propagated uncertainty is shown.

**Literature.** The formulae are standard weak-coupling results; the gap/TC ratio here (2Δ/kBTC = 6.3) is well outside weak coupling.

**Alternatives.** Any gap that closes, of superconducting origin or not, produces a step in S.

**Strongest reading.** A BCS quasiparticle entropy evaluated with the measured gaps has a maximum in γ between 55 and 65 K, of height 3.4 to 4.3 times normal depending on the 60 K point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 3d, 3e, Methods
- **Would settle it:** finer gap data near closing, with the uncertainty carried into γ.
- **Summary:** A model transform of Δ(T), whose peak is set by one poorly constrained point.

### D-05: A specific-heat jump demonstrates a thermodynamic transition

**Claim (verbatim).** "An electronic specific heat jump appears at TC, further demonstrating a thermodynamic phase transition." (Abstract)

**Internal evidence.** Two routes are offered. The direct one (γsDOS) shows no jump (D-03). The other (γsΔ) is a calculation that assumes BCS quasiparticles and inherits its peak from the gap closing (D-04); it adds nothing beyond Fig. 2c, so the two are not independent confirmations (P-10). No heat capacity is measured. A jump computed from an assumed mean-field transition cannot demonstrate that there is a transition.

**Literature.** The entropy formula is justified in ref. 2 for a specific regime and a zone summation [C-001].

**Alternatives.** Pair formation without long-range order, or any gap filling or closing, changes the quasiparticle entropy in the same way; only γ's behaviour in calorimetry or a zone-summed analysis could distinguish.

**Standard practice.** Calorimetry (nano- or membrane calorimetry) or an ARPES analysis summed over sheets with uncertainties (P-18).

**Strongest reading.** The measured gap implies, in a quasiparticle model, a loss of entropy on cooling through roughly 50-70 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3e, Methods; C-001
- **Would settle it:** a measured electronic specific heat, or a zone-summed ARPES entropy showing a jump with its uncertainty.
- **Summary:** No measured jump; the plotted one is computed from the gap.

### D-06: The qualitative jump is valid because fluctuations are absent

**Claim (verbatim).** "a qualitative demonstration of the electronic specific heat jump remains valid, especially when the superconducting fluctuation is absent above TC in our system [2,30]." (p. 4)

**Internal evidence.** No measurement of fluctuations is made. Resistance already falls below about 60 K and reaches zero only near 33-38 K, and the gap is nonzero through that window (B-04).

**Literature.** Neither cited source concerns this film [C-001, C-007]; ref. 2 builds its formula on slow phase fluctuations.

**Alternatives.** Broad resistive transition from phase fluctuations or inhomogeneity.

**Strongest reading.** No pairing gap is resolved at 70 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1b, 2c; C-001
- **Would settle it:** Nernst, diamagnetism or conductivity fluctuation data above 33 K.
- **Summary:** Absence of fluctuations is asserted, and transport shows a wide transition.

### D-07: Missing thermodynamic evidence established

**Claim (verbatim).** "Our results establish the missing thermodynamic evidence for superconducting phase transition in nickelates." (Abstract)

**Internal evidence.** Rests wholly on D-05.

**Literature.** No earlier calorimetric report for a superconducting nickelate was found in this review's searches; that supports the word "missing" as of the paper's date, not that it has been supplied. A calorimetric jump in bulk La6Ni5O12 was posted later [C-012].

**Alternatives.** As D-05.

**Strongest reading.** ARPES offers a model-based indication of entropy change in a film where calorimetry is hard.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3; C-012
- **Would settle it:** as D-05.
- **Summary:** The thermodynamic evidence claimed is not in the data.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
