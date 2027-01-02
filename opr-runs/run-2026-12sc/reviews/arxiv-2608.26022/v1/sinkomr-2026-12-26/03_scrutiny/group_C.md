# Group C: Activation by oxidation and etching

### C-01: Oxidation changes the transition

**Check.** Fig. 2a, b show the change from one peak to two. The quoted 115 and 37 uA are onset values with no criterion; at 300 dpi Fig. 2a starts to rise near 125-135 uA and Fig. 2b near 40 uA, consistent within reading error and the choice of criterion. Fig. 2a is at the same temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, b
- **Summary:** Peak splitting and lower onset are visible.

### C-02: Clear diode response on further oxidation

**Claim (verbatim).** "With further oxidation, a clear field-free diode response developed (Fig. 2c&d)." (Results, p.5)

**Internal evidence.** Fig. 2c, d show forward and backward curves that separate at the foot and in peak height, and coincide at higher current. Supplementary text and S3 say that of three consecutive sweeps after the second oxidation only the second showed this, none of the three after the third, and only the second after the fourth. Fig. 2 therefore shows the two sweeps, of nine at these stages, that differ. Fig. 2 is labelled Device 11; S3 calls the same curves Device 12.

**Literature.** Not applicable.

**Alternatives.** A foot difference that appears in one sweep of three can be ramp-to-ramp variation of the onset of dissipation, a small change of temperature or a change of contact or flux state between the two branches, which are measured one after the other. None is excluded.

**Standard practice.** A response attributed to oxidation is normally shown reproducibly, with the sweep-selection rule stated in the main text (P-7, P-8, P-10). Panels state Iac = 10 uA.

**Strongest reading.** Some individual sweeps of the oxidized device show a forward/backward difference near the onset; most do not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, d; Fig. S3; supplementary text p.18
- **Would settle it:** Many repeated sweeps per oxidation stage with the distribution of Ic+ - Ic- reported.
- **Summary:** The difference is intermittent: it is in one of three sweeps at two stages and absent at another.

### C-03: Efficiency of 83.61%

**Claim (verbatim).** "In the second oxidation step of Device 11, 𝜂 reaches 83.61% (Fig. 2C)." (Results, p.5)

**Internal evidence.** Eq. 1 applied to the dashed lines of Fig. 2c (about 45 and 4 uA) gives (45-4)/(45+4) = 0.84, matching 83.61%. The onset criterion is not stated. Reading the same curves at fixed dV/dI levels on a 300 dpi render (about +/-3 uA) gives forward/backward currents of about 53/43 uA at 0.05 ohm (eta about 10%), 56/50 uA at 0.1 ohm (6%), 60/57 uA at 0.25 ohm (3%) and 66/63 uA at 0.5 ohm, half the normal resistance (2%). The value therefore depends strongly on the threshold. The S3 panels state an AC excitation of 10 uA, which exceeds the 4 uA assigned to the backward onset; a lock-in dV/dI averages over that excitation (P-10). Four significant figures with no uncertainty (P-2).

**Literature.** No outside source is needed.

**Alternatives.** A noise-floor threshold on a slowly rising foot produces a large ratio from a small difference in curve shape.

**Standard practice.** Critical currents are normally defined by a stated voltage or resistance criterion, with eta shown not to depend strongly on it, and an AC amplitude small against the currents compared (P-5, P-10).

**Strongest reading.** The foot of the backward branch of this one sweep starts at lower current than the forward branch. The efficiency is not determined: it lies between a few percent and the quoted value depending on the criterion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Eq. 1, p.5; Fig. S3 panel labels
- **Would settle it:** Raw V(I) with a stated voltage criterion, a small AC amplitude or DC-only measurement, and eta against threshold.
- **Summary:** 83.61% depends on an unstated onset criterion applied below the AC excitation.

### C-04: Activation of a large nonreciprocal supercurrent

**Claim (verbatim).** "surface oxidation or asymmetric etching activates a large nonreciprocal supercurrent." (Abstract)

**Internal evidence.** Individual sweeps of etched devices show unequal switching currents (Fig. 3a, c; S6; S7). Their sign varies. From S6 (Device 13, six sweeps, read at 300 dpi, about +/-0.2 uA) Ic+ - Ic- is -6.7, +0.7, +2.6, +1.1, +4.0, +0.1 uA: mean +0.3 uA with standard error 1.5 uA. From S7 (Device 14): mean -0.5 +/- 1.2 uA. The single-polarity values themselves scatter as much (S6: Ic+ 35.6 to 46.2 uA; Ic- 39.2 to 45.4 uA). The large oxidized-device values rest on onset criteria (C-03, D-03). Pooled over the 24 pairs of S6-S9, the root-mean-square difference between Ic+ and Ic- of a pair (4.5 uA) equals that between two ramps of the same polarity (4.6 uA). The Fig. 3e temperature run averages +0.8 +/- 0.5% over 36 sweeps, although all six values at 1.25 K are negative (-0.8 +/- 0.2%). The pristine baseline was not swept repeatedly.

**Literature.** Switching currents of superconducting strips are random variables with a distribution that depends on sweep rate and temperature (C-010).

**Alternatives.** Two independent draws from one switching-current distribution, one for +I and one for -I, give eta of random sign and magnitude with zero mean. This reproduces the data with no diode effect. The authors could answer that the diode itself changes sign between sweeps; a diode state shared by the two ramps of a pair would make unlike-polarity differences exceed same-polarity ones, which is not seen, and a state that changes between the two ramps cannot be told from switching scatter. The scatter is large (several uA) and its origin unexplained; the etched Ti device does not show it (S14). Trapped or residual flux changing between ramps is a second ordinary source. The paper tests neither by measuring the distributions of each polarity.

**Standard practice.** A nonreciprocity claim from stochastic switching normally compares the distributions of Ic+ and Ic- from many ramps, with same-polarity pairs as a null (P-9).

**Strongest reading.** Single forward and backward ramps of etched and oxidized devices often switch at different currents. A reproducible nonreciprocal supercurrent, large or small, is not shown at zero field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, S3, S4, S6, S7; C-010
- **Would settle it:** At least several hundred alternating-polarity ramps per device: histograms of Ic+ and Ic-, the difference of their means, and the same analysis on same-polarity pairs; repeated on a pristine device.
- **Summary:** Zero-field asymmetries average to zero within error and match the single-polarity scatter.

### C-05: Etched device shows SDE

**Claim (verbatim).** "A field-free superconducting diode effect is again observed (Fig. 3a-c), consistent with the extrinsic inversion symmetry breaking." (Results, p.5)

**Internal evidence.** Fig. 3a-c show sweeps #1, #6 and #5 with eta of about -8.6%, +0.1% and +4.9%. S6 shows all six. The sign changes and the six-sweep mean of Ic+ - Ic- is consistent with zero (C-04).

**Literature.** See C-04.

**Alternatives.** Ramp-to-ramp switching scatter; flux trapped in the etched teeth; self-heating after switching. The order of branches is not reversed and no pulsed measurement is reported (P-11).

**Standard practice.** As C-04 (P-9, P-12).

**Strongest reading.** Individual sweeps of Device 13 show unequal switching currents of up to about 9% in eta.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c, Fig. S6
- **Would settle it:** Switching distributions for both polarities.
- **Summary:** Asymmetry appears in single sweeps but has no reproducible sign or nonzero mean.

### C-06: Continued oxidation destroys transition

**Claim (verbatim).** "Continued oxidation suppresses the critical current and smears the transition, indicating that excessive disorder eventually degrades the superconducting channel." (Results, p.5)

**Internal evidence.** The supplementary text (p.18) says that at the final oxidation stage all three sweeps showed a monotonic rise of resistance in the backward branch from 0 to 50 uA, no discernible critical current, and complete suppression of superconductivity. Fig. S3j-l, labelled final oxidation, show zero resistance at low current and transition peaks near 90 and 140 uA in both branches, essentially as at earlier stages.

**Literature.** Not applicable.

**Alternatives.** The text may describe data that are not shown, or another device.

**Standard practice.** Text and figures should describe the same data (P-7).

**Strongest reading.** Exposure to air lowered the onset and split the peak (Fig. 2a, b). In S3, from the second to the final stage, the upper peak moves only from about 148 to 141 uA and no further smearing or loss of superconductivity is visible. The supplementary sentence on complete suppression is inconsistent with S3j-l.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3j-l; supplementary text p.18
- **Would settle it:** Show the data that the final-oxidation sentence describes, or correct it.
- **Summary:** Later stages shift the peaks only slightly; the stated complete suppression is not seen in the final-stage curves.

### C-07: Fixed polar axis allows the SDE

**Claim (verbatim).** "A fixed polar axis imposed by oxidation or etching can make a field-free superconducting diode effect symmetry-allowed" (Discussion, p.7)

**Internal evidence.** Eq. 2 and the accompanying text. The relevant term is (P x B_eff) . I. For oxidation of a top surface the polar axis is the surface normal, P parallel to c. The paper's proposed B_eff is orbital (loop-current-like) and is trained by an out-of-plane field, so B_eff parallel to c. Then P x B_eff = 0. A nonzero term needs an in-plane component of P (an edge or lateral asymmetry) or of B_eff.

**Literature.** The invariant is the polar-superconductor one (C-006).

**Alternatives.** Not applicable.

**Standard practice.** A symmetry argument should state the direction of each vector in the device (P-4).

**Strongest reading.** Lateral asymmetry (etched or uneven edges) can allow the effect with out-of-plane B_eff; a purely surface-normal oxidation gradient cannot through this term. The paper's p.7 names edges and disorder, with a local axis P_j, as sources of inversion breaking, so the conclusion that oxidized or etched flakes can allow the effect survives; the direction of P_j needs stating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3, Eq. 2, p.7; C-006
- **Would settle it:** State the in-plane polar direction for each device and test it, for example with devices of mirrored edge asymmetry.
- **Summary:** A surface-normal polar axis gives zero in Eq. 2 for out-of-plane moments.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
