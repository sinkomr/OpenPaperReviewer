# Group D: abundance and significance

### D-01: four defects in one dataset

**Claim (verbatim).** "Using Fourier analysis we are able to identify at least four defects in the dataset shown in Fig. 2e" (p. 5; Fig. 4; Fig. S14)

**Internal evidence.** Fig. 4: ridges 3 and 4 are strong with different distance dependence (ratio 2.5 to 3.3 across positions) and Fig. S15 shows distinct ring centres. Ridge 1 is faint but peaks elsewhere; ridge 2 is marginal. An unlabelled ridge at 1.9 to 2.0 times the main ridge at every position is evidently a harmonic. In Fig. S14, the example of four defects, peaks are at 0.92, 1.85, 2.74, 3.53 V^-1: the first three are 1:2:3 within the bin width, although the caption argues they are not harmonics because the ratios change with position. The tip position of S14 is not given, and that variation is not plotted for these labels.

**Literature.** Not a literature claim.

**Alternatives.** Non-sinusoidal Sisyphus peaks necessarily produce harmonics at integer multiples.

**Standard practice.** Show each labelled frequency versus position and its ratio (P-12).

**Strongest reading.** At least two, probably three, spatially distinct sources on resonator C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. S14
- **Would settle it:** Frequency-versus-position curves and ratios for all four labelled peaks.
- **Summary:** Two sources are clear and a third is faint; peaks listed as separate defects in Fig. S14 include a 1:2:3 sequence.

### D-02: very common

**Claim (verbatim).** "we have only imaged small regions of each of three different resonators, always finding Sisyphus defects, suggesting that they are very common." (p. 5)

**Internal evidence.** Resonator A: one defect in about 400 um (p. 9-10); B: one clear ridge and one faint one (Fig. S17); C: at least two (D-01). Scanned areas and any regions without defects are not listed.

**Literature.** No outside comparison.

**Alternatives.** Regions may have been chosen because they showed features; 'always finding' cannot be checked without the list of scans.

**Standard practice.** Scan log with areas, including nulls, would give a density (P-8).

**Strongest reading.** Present on all three devices examined (two chips).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At least one clear periodic defect is shown on each of three resonators, and the wording is hedged.

### D-03: as common and debilitating as TLS

**Claim (verbatim).** "we find such defects to be as common and as debilitating to device performance as two-level system (TLS) defects, while originating from a fundamentally different physical mechanism." (Abstract)

**Internal evidence.** No TLS density, count or loss budget is compared. In Fig. S7c power saturation removes about 16 kHz (85 to 69 kHz), while single defects add about 2 to 4 kHz at degeneracy (Figs. 2d, 2f), and only for part of each voltage period. No qubit or coherence time is measured.

**Literature.** No cited source provides the comparison.

**Alternatives.** Many weak TLS can dominate single-photon loss even if few are individually visible.

**Standard practice.** Count both defect kinds in the same scans and compare single-photon loss contributions (P-6, P-11).

**Strongest reading.** A mechanism different from TLS, present on each device examined, producing kHz-level loss at peaks.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S7c, 2d, 2f
- **Would settle it:** A single-photon loss budget splitting TLS and Sisyphus contributions.
- **Summary:** The different mechanism is shown; no TLS count or loss comparison supports 'as common and as debilitating'.

### D-04: handful limits coherence

**Claim (verbatim).** "means only a handful of defects are required to, on average, limit device coherence to ms timescales." (p. 6)

**Internal evidence.** δκ = 3.7 kHz corresponds to 1/(2π x 3.7 kHz) = 43 us at degeneracy; with a 10 to 25 % active fraction, 0.2 to 0.4 ms per defect. The plotted peaks are 1.8 and 3.7 kHz.

**Literature.** Not a literature claim.

**Alternatives.** Coupling depends on the local field per unit stored energy, which differs in qubits.

**Standard practice.** State the averaging and participation (P-2).

**Strongest reading.** A few such defects would limit this kind of resonator to about 1 ms or below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 2f
- **Would settle it:** Voltage-averaged loss and a participation estimate for a qubit mode.
- **Summary:** The order of magnitude holds for this resonator geometry; qubit participation is not addressed.

### D-05: misattribution

**Claim (verbatim).** "conventional characterisation techniques would misattribute this loss to other, microwave power-independent processes." (Abstract)

**Internal evidence.** The premise is power independence, shown for the frequency shift and predicted for loss.

**Literature.** Power-independent terms are routinely lumped in resonator loss fits, for example by Drimmer et al. [C-004].

**Alternatives.** Temperature or gate dependence could separate it, but a standard power sweep does not.

**Standard practice.** Conditional statement; no further control needed.

**Strongest reading.** As claimed, for standard power-sweep analysis.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A loss that power sweeps cannot saturate would be grouped with other power-independent terms.

### D-06: gates cannot detune

**Claim (verbatim).** "a particularly lossy TLS can be detuned by voltage gates to improve coherence, a strategy that does not work for Sisyphus defects." (p. 6)

**Internal evidence.** In Fig. 2d the loss returns to baseline everywhere except narrow windows around degeneracy, controlled by Vtip, so a gate voltage does move this defect off resonance. Fig. 2a shows offset-charge jumps on a timescale of minutes, which would undo a static setting.

**Literature.** Persson et al. show strong gate dependence of the Sisyphus resistance [C-001].

**Alternatives.** A single on-chip gate cannot park many islands at once and offset charge drifts (Fig. 2a), so the practical scheme would need tracking; that narrower point is not what is written.

**Standard practice.** Demonstrate or argue with the drift rate.

**Strongest reading.** Static gating does not work reliably: the response is periodic and the offset charge jumps (p. 6, Fig. 2a), so a setting would need tracking.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Hold the tip at an off-degeneracy voltage and log loss for hours.
- **Summary:** A gate voltage does detune the defect in Fig. 2d; what the data support is that static gating is unreliable.

### D-07: challenges TLS paradigm

**Claim (verbatim).** "Our observations thus reveal a widespread source of decoherence in superconducting circuits, challenging the prevailing paradigm that coherence lifetimes are primarily limited by TLS defects." (Abstract)

**Internal evidence.** Three resonators, no qubit, no single-photon loss budget. Power-independent loss of 45 to 70 kHz remains largely unassigned.

**Literature.** Not a literature claim.

**Alternatives.** TLS may still dominate at single-photon level.

**Standard practice.** A lifetime or single-photon budget (P-11).

**Strongest reading.** A non-TLS loss source exists on the devices studied and merits budgeting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S7c
- **Would settle it:** The same budget as for D-03, ideally on a qubit.
- **Summary:** A further loss channel is shown; no data show it rivals TLS in limiting qubit lifetimes.

### D-08: eliminating grains

**Claim (verbatim).** "Eliminating metallic grains during fabrication provides a clear and practical route to suppress this mechanism" (Abstract)

**Internal evidence.** No comparison between processes is made. p. 6 allows other origins of electron boxes.

**Literature.** Cited materials routes were not opened for this claim.

**Alternatives.** If islands are dopant clusters or residues, grain engineering may not help.

**Standard practice.** A before/after process comparison (P-6).

**Strongest reading.** Removing tunnel-isolated islands would remove this loss; grain control is a candidate route.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract; p. 6
- **Would settle it:** Defect density versus growth or capping condition.
- **Summary:** A reasonable proposal if the islands are grains; no film with fewer defects is shown.

### D-09: immune to charge engineering

**Check.** Charge-insensitive designs reduce the device's sensitivity to static offset charge; the Sisyphus channel dissipates through the electric field of the mode (Eq. S37) and so is a separate matter. Not tested on a qubit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Loss through capacitive coupling to the microwave field is not removed by making the qubit's own island charge insensitive.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
