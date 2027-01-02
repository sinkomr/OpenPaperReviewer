# Phase 3: Group D: Imaging and reconstruction

### D-01: Single sites resolved

**Check.** Airy radius ≈370 nm against a 379.65 nm spacing (β = 0.97); 0.61×399 nm/0.66 = 369 nm, consistent. Individual occupations are recovered with the network, not by eye alone.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, SI S.IV
- **Summary:** Resolution and reconstruction are consistent with single-site readout.

### D-02: PSF, NA 0.66

**Check.** Recomputed NA = 0.61×399/370 = 0.66; below the design 0.70. Uncertainty from spread between data sets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S.IV B
- **Summary:** Arithmetic and method consistent.

### D-03: Simple threshold fails

**Check.** At β ≈ 1 the neighbouring-site spillover is large; this is the premise of Ref. [57] [C-002]. No threshold comparison is shown, which the claim does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Expected at this resolution ratio.

### D-04: Unsupervised training on experimental images

**Check.** SI S.V A: the near-magic network trains on 599 experimental images only. The non-magic network also uses 2000 simulated images, which the SI states; the sentence is made about the near-magic network.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S.V A
- **Summary:** Matches the SI for the network concerned.

### D-05: Reconstruction fidelity 99.82(2) %

**Claim (verbatim).** "The on-site occupations are reconstructed with a fidelity of 99.82(2) % per atom by a convolutional autoencoder trained on experimental snapshots without supervision" (Abstract)

**Internal evidence.** SI S.V C solves δ(1) = 2.35(4) % and δ(2) = 4.35(8) %. Recomputed: to first order p = 2.00 % and ε = 0.175 %; Eq. (S.7) at Δ = 1 with p = 2.01 % gives F = 99.82 %. Triplets give 0.16(1) % missed plus false detections. The SI states that errors repeated in every exposure escape both methods. The data are dilute (training fillings 0.5 to 8.1 %).

**Literature.** The double-imaging estimator is that of Impertro et al. [C-002], who call it a reconstruction fidelity and also test their network on simulated data.

**Alternatives.** A site misread identically in all exposures (dim atom, unresolved neighbour) would not lower F. No ground-truth or simulation test of the near-magic network is shown.

**Standard practice.** Operationally the standard field definition (P-15); a simulation at matched noise and filling would close the gap.

**Strongest reading.** Reconstruction is reproducible to 99.82 % per atom between exposures at few-percent filling; accuracy against truth is not measured. The number is the field's usual definition, so the claim stands as worded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI S.V C; C-002
- **Summary:** Standard estimator, correctly computed; it measures reproducibility at low filling.

### D-06: Decoder output close to PSF

**Check.** Fig. 3(d) shows the two azimuthal profiles close, the network slightly narrower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Summary:** Visible in Fig. 3(d).

### D-07: Fast reconstruction

**Check.** 50 ms per 112×112-site image against 1 s exposure (SI S.IV A).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S.IV A
- **Summary:** Stated timing.

## Group D summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-05
- Registry changes made in this phase: none
