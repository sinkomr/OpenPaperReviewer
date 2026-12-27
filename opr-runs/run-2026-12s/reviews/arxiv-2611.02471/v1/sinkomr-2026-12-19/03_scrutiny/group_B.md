# Group B: Transport signatures of coupling through the spacer

### B-01: Two persistent peaks against decoupled behaviour

**Claim (verbatim).** "two dominant peaks persist and shift only weakly with increasing D. This is in a big contrast to the typical behavior observed in devices with decoupled graphene layers, which show only a single peak at D = 0 that splits under increased displacement field into charge neutrality points of the individual layers35." (p. 2)

**Internal evidence.** Fig. 1b (manual D1, ±0.45 V/nm) shows two ridges that move little with D; Fig. 1e (CVD D1) shows the same over ±0.2 V/nm only. The comparison with decoupled layers is made to [35], a different structure (large-angle twisted graphene); no decoupled control measured in this geometry and no 3-layer decoupled calculation is shown for Fig. 1b. ED4d (electrostatics only) gives a single bright central feature that narrows with D, which does support the contrast within the paper's model.

**Literature.** [35] was not opened; its role is a benchmark for behaviour of decoupled layers. Unverified.

**Alternatives.** Peaks that move little with D could also arise from the gate geometry (equal top and bottom capacitances) combined with screening by the middle layer; the electrostatic model in ED4d is the paper's answer.

**Standard practice.** A control with the same layer count and a large outer-layer angle (P-6). Optional here, since [35] and the model supply a comparison.

**Strongest reading.** The peaks do not split with D as a purely electrostatic three-layer model predicts; the contrast with [35] is as reported by the authors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,e, ED4d
- **Would settle it:** a device from the same flake with the outer layers at a large angle, measured in the same geometry.
- **Summary:** the persistence is shown; the contrast rests on [35] and the model, not on a matched control.

### B-02: CVD devices show the same signatures at zero field

**Check.** Fig. 1e shows two resistance peaks (colour bar 10-400 Ω) and Fig. 1f shows BZ fractions down to 1/4 with θ ≈ 0.18° (flux 1 at 0.75-0.8 T, read from plot); ED3b-f show the same for CVD D1 in other regions. Fig. 1e is limited to D = ±0.2 V/nm. The statement is an observation of what the figures show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** peaks and BZ lines are present in the CVD D1 maps.

### B-03: Multiple fans and zero-field offsets as miniband edges

**Claim (verbatim).** "In this figure, multiple fans converge to distinct zero-field offsets, revealing the features typically related to moiré minibands edges." (p. 2)

**Internal evidence.** Fig. 1c and ED1b,c show several fans converging at different densities near n = 0. The attribution to miniband edges is stated as "typically related"; it rests on the model comparison in Fig. 2. A zero-field offset of a fan marks a Dirac point or a van Hove/Lifshitz point of a band, so the observation is real; the assignment to moiré minibands as opposed to the individual outer layers' Dirac points shifted by the gates is not tested here. In a three-layer device with three Dirac points that are displaced in density by electrostatics, multiple fans at distinct offsets are expected even for decoupled layers (Fig. 2a,d show single-layer Landau levels).

**Literature.** none needed.

**Alternatives.** Offsets from the three layers' own charge neutrality points (a decoupled stack with electrostatic offsets). Fig. 1c appears to show more distinct fan origins than three independent Dirac points would give, but the number cannot be counted reliably at the figure's resolution, and the paper does not list the offsets.

**Standard practice.** Compare fan offsets with the model's density positions of the miniband edges (P-27). Not done in a quantitative way.

**Strongest reading.** The fans show structure beyond that of three independent Dirac systems; the identification as moiré miniband edges is consistent with the model but is not separately tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, ED1b,c, Fig. 2a-c
- **Would settle it:** a table of fan-offset densities against the calculated miniband-edge densities for the same θ.
- **Summary:** fans with several offsets are shown; the assignment to miniband edges is by consistency with the model.

### B-04: Minibands and BZ oscillations persist across the spacer

**Claim (verbatim).** "moiré minibands and pronounced Brown-Zak oscillations persist even when twisted graphene layers are separated by an atomically thin spacer, such as a misaligned graphene monolayer." (Abstract)

**Internal evidence.** The BZ oscillations are shown in six Hall bars of two kinds (Fig. 1c,f, Fig. 3, Fig. 4, ED1-3), with lines at flux 1, 1/2, 1/3, 1/4 and further fractions, and a moiré cell of 65-80 nm that cannot come from graphene/hBN (largest period about 14 nm). A periodic potential of that period acts on the carriers. The only structure with that period is the outer-layer moiré. Beyond BZ oscillations, Hall-sign reversals and n-D features near the neutrality points match features of the calculated miniband structure (Fig. 2c, ED4f). The model's parameters were not shown and were not fitted visibly (Supplementary Note 5). Scale: the model gives minigaps of order 2γ̃ ≈ 10 meV and Fermi surfaces that hybridize at ∼10 meV (p. 5), against ħvδK = 35 meV at 0.18° (recomputed with v = 10^6 m/s, a = 0.246 nm), so the effect sits in the low-energy window of ±40 meV shown in Fig. 2g.

**Literature.** BZ oscillations arise when a periodic potential of cell area S has flux Φ0 per cell [C-001]. Related experimental work with a one-to-four-layer hBN spacer shows moiré side peaks at about 1.3°-1.45° [C-007], so the idea that a spacer preserves moiré effects is not contradicted by outside work.

**Alternatives.** (1) A periodic modulation of one layer produced by lattice relaxation or strain that the mechanical coupling through the spacer imprints, without electronic tunnelling. Not excluded by transport alone, but also no sign of it. (2) Heterostrain moiré instead of twist moiré (A-03): does not affect the existence of a moiré of that size. (3) An unintended contact between the outer layers (pinholes, folded edges): would produce a moiré with direct tunnelling; not excluded by the data, and made unlikely by the six bars and the CVD route, where the layers are grown over each other.

**Standard practice.** A clear, repeated observation of BZ lines in multiple devices, with the cell area consistent between D1, D2 (0.18° and 0.16°) and between regions. Done.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c,f, 3, 4, ED1-3
- **Summary:** BZ oscillations at a moiré period of 65-80 nm are seen in six bars across a monolayer spacer.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
