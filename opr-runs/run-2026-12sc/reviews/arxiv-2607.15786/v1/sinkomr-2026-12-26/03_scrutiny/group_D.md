# Group D: π shifts and parity

### D-01: two points with opposite modulation

**Check.** Sinusoid fits to Fig. 4b give first-harmonic phases of -9° and 170°, a difference of 179°, with relative amplitudes 0.098 and 0.061. "Zero flux" means I_δR ≈ 0, since Methods B says the absolute phase offset is unknown. The word "parity" for the two configurations is judged under D-02 and D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** The two operating points modulate in antiphase.

### D-02: parity transitions throughout the diagram

**Claim (verbatim).** "This behavior is observed throughout the stability diagram, as illustrated in Fig. 4c, where parity transitions correlate with abrupt shifts in the phase of the nonlocal response." (p. 4)

**Internal evidence.** Fig. 4c is one window of 0.02 V × 0.02 V, with about 37% of its pixels grey (not measured). Within it the sign follows the paper's reading: from the embedded maps of Fig. 4a,c, the ratio G(I=0)/Ḡ is above 1 inside the Λ-shaped ridge pair, including the conductance valley between the two legs (about 1.1, the top of the colour scale, where Ḡ has fallen from 47 to 14), and below 1 outside it, clearly above the apex (mean 0.95) and only weakly beside the left leg (mean 0.99). It passes through about 1 near the ridge crest. The "+" and "-" points are on opposite sides of one ridge. The two exterior configurations the paper labels, (nL-1,nR) and (nL,nR+1), differ in both dots' parity and show the same sign, as total parity predicts.

**Literature.** For a single dot, 0-π reversal accompanies the parity change at a charge degeneracy [C-002]. Theory for a dot-based Andreev molecule finds phase shifts of the local current-phase relation that occur without a parity change [C-007]; that observable differs from Ic(δR).

**Alternatives.** A shift of conductance ridges with δR also changes sign at a crest. One rigid shift does not explain the map well: a regression on the gate gradient of Ḡ explains 48% of the variance and the sign at 76% of pixels in a window around the ridge, and 9% and 64% over all measured pixels, and it predicts no signal in the valley. Two ridges whose separation changes with flux would give the observed pattern; that is also how a flux-dependent parity boundary would appear, so these data do not tell the two descriptions apart.

**Standard practice.** Identify the charge states independently and show the phase in more than one window (P-4, P-9, P-13).

**Strongest reading.** In one window the sign of the nonlocal conductance modulation changes across ridge lines that the paper assigns, plausibly, to parity boundaries.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c; C-002; C-007
- **Would settle it:** Coulomb diamonds or spectroscopy identifying each region, and further windows with the flux dependence measured on both sides.
- **Summary:** One partly masked window supports a sign change across the ridges; "throughout the stability diagram" and the parity identification are not established.

### D-03: abrupt π shifts with gate in device B

**Claim (verbatim).** "the nonlocal modulation of the switching current undergoes abrupt π-phase shifts as the gate voltage is varied." (p. 5)

**Internal evidence.** Fig. 4d,e show clear sign reversals. Inverting the 1 mV-step raster of Fig. 4d and fitting each row with cos and sin of period 161 µA gives sine terms below 0.09: the phase is 0 or π with nothing in between. The amplitude falls to zero and recovers over about 3 mV, for example +0.61 (13.685 V), +0.36 (13.686), -0.04 (13.687), -0.27 (13.688), -0.42 (13.689). Reversals occur near 13.697, 13.687, 13.675 and 13.670 V.

**Literature.** Not applicable.

**Alternatives.** The vanishing amplitude at each reversal can come from broadening of a sharp transition or from a smoothly varying coupling; this bears on the cause (D-04), not on the observed π step.

**Standard practice.** Met for this statement: a gate step small against the reversal spacing (P-7).

**Strongest reading.** As written: the phase of the modulation steps by π as the gate is varied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** The fitted phase takes only the values 0 and π and switches between them several times along the gate.

### D-04: device B reversals are parity changes

**Claim (verbatim).** "The nonlocal response exhibits opposite phases attributed to changes of global parity." (Fig. 4e)

**Internal evidence.** No stability diagram, Coulomb diamonds, subgap spectroscopy or average Isw is shown for 13.66-13.70 V (Figs. S1b and S3 start at 13.7 and 14.0 V, and no charge states are assigned anywhere for device B). The attribution rests on analogy with device T and the model, which assumes U = 10 Γ.

**Literature.** Ref [45] identifies a metallic-nanotube device B, designed for Andreev-molecule experiments, as being in the Fabry-Pérot regime with U ≪ Γ [C-001]. Fig. S1a here reproduces its Fig. 3c data, so it is evidently the same device. That is the opposite limit from the model's, where charge is not quantized and a doublet ground state is not expected. The same preprint also reports fast 17 mV oscillations on top of the Fabry-Pérot ones (Fig. 3 caption) without attributing them to charging; if they are, some charge quantization would survive, which the authors could argue.

**Alternatives.** In a ballistic conductor the coupling between the two junctions depends on the Fermi phase across the structure [C-006 treats k_F l as a parameter that must be fixed to avoid oscillations], which the gate tunes; interference between transport paths could change the sign of the nonlocal modulation without any parity change. This is a hypothesis; nothing in the paper tests it.

**Standard practice.** Identify parity independently (P-13) and establish the regime (P-14).

**Strongest reading.** Device B shows gate-controlled sign reversals whose origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e, Fig. S1a, Methods C; C-001
- **Would settle it:** charge-state identification (diamonds or spectroscopy) of device B at 13.66-13.70 V.
- **Summary:** No independent parity or charge information exists for device B, and its cited description is the weak-interaction regime.

### D-05: parity changes manifest as π shifts

**Claim (verbatim).** "changes in the molecular ground-state parity manifest as characteristic π-phase shifts in the nonlocal response." (Abstract)

**Internal evidence.** The model supports the correspondence (E-01). In device T the sign of the conductance modulation changes across ridges read as charge degeneracies from the same conductance map (D-01, D-02), which is the usual way of assigning 0 and π states and counts in the paper's favour. No diamonds or spectroscopy confirm the charge states, and the signal is not shown to be Ic (A-07). Device B reversals carry no charge information (D-04).

**Literature.** As in D-02 [C-002, C-007].

**Alternatives.** Flux-dependent ridge positions without an independent parity label (device T); interference or other sign changes of the coupling (device B).

**Standard practice.** P-4, P-13.

**Strongest reading.** The nonlocal modulation reverses sign with gate voltage, in the way a double-dot model predicts at parity changes, and in device T across ridges that plausibly mark them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-007
- **Would settle it:** modulation phase mapped across identified even and odd regions, including their interiors.
- **Summary:** Sign reversals are shown and the model links them to parity, but the experiment does not determine parity independently.

### D-06: global parity detected locally

**Claim (verbatim).** "the global fermion parity of a delocalized superconducting state can be detected locally by exploiting the nonlocal Josephson effect." (Abstract)

**Internal evidence.** The model makes the sign of the response a parity indicator for its parameters (E-01). In device T the window of Fig. 4c gives one test of total against single-dot parity: the exterior configurations (nL-1,nR) and (nL,nR+1), which differ in both dots' parity, share a sign opposite to (nL,nR). This favours total parity, but the signal on the (nL-1,nR) side is weak and partly masked, the labels are not independently confirmed, and the result depends on D-05.

**Literature.** [C-007] as above.

**Alternatives.** As D-05.

**Standard practice.** Show the phase well inside identified (even,even), (odd,even), (even,odd) and (odd,odd) regions (P-4).

**Strongest reading.** A local measurement responds in sign to the gate configuration of the molecule; a parity readout is a model-based proposal that the data are consistent with.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4; C-007
- **Would settle it:** A charge-parity map of the modulation phase with independently identified regions, in more than one window.
- **Summary:** The data favour a total-parity readout in one window, but rest on parity assignments that are not independently established.

### D-07: independent of detection scheme

**Claim (verbatim).** "The observation of parity-dependent phase shifts in both conductance and switching-current measurements demonstrates that the effect is robust and independent of the particular detection scheme." (p. 5)

**Internal evidence.** Sign reversals are seen by both methods, on two different devices in different regimes and with different flux periods.

**Literature.** Not applicable.

**Alternatives.** The two sets of reversals may have different causes; method and device change together.

**Standard practice.** Both methods on one device and gate region (P-6).

**Strongest reading.** Sign reversals of the nonlocal modulation appear in both measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4b,e
- **Would settle it:** conductance and switching measurements at the same gate points of one device.
- **Summary:** Both methods show reversals, but their parity origin and equivalence are not tested.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
