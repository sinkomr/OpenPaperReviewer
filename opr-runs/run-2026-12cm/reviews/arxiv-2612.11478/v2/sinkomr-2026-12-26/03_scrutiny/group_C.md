# Scrutiny: group C

### C-01: Fourier transform of Ramsey matches injection

**Claim (verbatim).** "For various interactions, we find that the Fourier transform of the timedomain Ramsey response matches corresponding measurements in the frequency domain through injection spectroscopy." (abstract)

**Internal evidence.** Fig. 3b, read from the vector paths (peak position in EF, height in 1/EF), Ramsey transform against injection moving average: (-0.27, 1.44) vs (-0.29, 1.43); (-0.38, 1.11) vs (-0.36, 0.90); (+0.27, 0.78) vs (+0.25, 0.63); (+0.23, 1.38) vs (+0.33, 0.78). Interactions match only at -0.01; the other pairs differ (-0.20/-0.27, +0.21/+0.18, +0.39/+0.31). The last column differs by a factor 1.8 in peak height and 0.1 EF in position. Convolving the Ramsey curve with a 0.135 EF Gaussian still gives 1.27 against 0.78, with rms difference 0.20 /EF against 0.05-0.10 in the other columns. An independent transform of the digitised Ramsey points reproduces the plotted Ramsey curves, so the difference is in the data compared, not in the transform.

**Literature.** The Fourier relation is established [C-002]. Injection data are from paper II [C-004].

**Alternatives.** The interaction mismatch is the paper's stated explanation for the last column; no calculation at +0.31 shows that it accounts for a factor 1.8. Different resolution (21 tauF window against a Blackman pulse) and injection rescaling also enter.

**Standard practice.** Both methods at the same field, on the same day, with one theory passed through both pipelines (P-13).

**Strongest reading.** The two methods give similar line shapes and peak positions at three of the four settings; at the fourth they do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Ramsey and injection at identical fields, or FDA curves at both values of 1/(kF a) processed with each method's resolution.
- **Summary:** Good in three columns; peak height differs by 1.8 in the fourth.

### C-02: Equivalence of time and frequency domain confirmed

**Claim (verbatim).** "our findings for the heavy Fermi polaron are consistent with Eq. (1), confirming the identification of the measured Ramsey response with S(t) on the one hand and the correct determination of A(ω) from injection spectra" (Sec. I B; Summary)

**Internal evidence.** Rests on Fig. 3b. One column has matched interaction (-0.01): positions agree within 0.02 EF and heights are 1.11 against 0.90, with an injection window deviation of roughly 0.1 to 0.15. The other comparisons mix interaction settings. At +0.39/+0.31 the spectra disagree well beyond the plotted bands.

**Literature.** Cetina et al. showed Ramsey and linear response agreement for K-Li at low concentration [C-001]; the relation itself is theory [C-002].

**Alternatives.** A common error in EF, field or theory cannot be distinguished from agreement when settings differ.

**Standard practice.** P-13.

**Strongest reading.** The data are consistent with Eq. (1) at the one matched setting and roughly so at two others; they do not show it across the interaction range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Matched-field comparisons with a quantitative difference and its uncertainty.
- **Summary:** One matched comparison; one clear mismatch.

### C-03: Resolution from coherence time

**Claim (verbatim).** "Note that this resolution limit is significantly above the frequency resolution of 0.023 EF corresponding to the finite Ramsey coherence time τref" (Sec. I B)

**Internal evidence.** 2/tau_ref = 0.023 EF/hbar is correct as a linewidth from technical decoherence. The plotted transform uses data only to 20.8 tauF with zero outside, so its kernel sin(dw T)/dw has a width at half maximum of 3.79/T = 0.18 EF/hbar, broader than the 0.135 EF of the injection pulse.

**Literature.** No reference needed.

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** Coherence alone would allow 0.023 EF; the spectra shown have about 0.18 EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I B, Fig. 3
- **Would settle it:** State the resolution of the transform that is plotted.
- **Summary:** The achieved Ramsey resolution is set by the 21 tauF window.

### C-04: Fourier transform resolves the 2 pi ambiguity

**Claim (verbatim).** "The comparison in frequency domain also resolves the 2π ambiguity of φ(t), cf. third column of Fig. 3." (Sec. I B)

**Internal evidence.** The transform takes |S| exp(i phi). Adding 2 pi to phi leaves this unchanged, so the spectrum of a phase on one branch equals that on the other. The agreement in the third column of Fig. 3b shows that the offset has no physical effect; it cannot select a branch. Between samples the interpolation of phi depends on unwrapping, which is a processing choice and not information.

**Literature.** Eq. (1) of the paper.

**Alternatives.** The authors may mean that the frequency-domain agreement shows the time-domain offset to be harmless. Under that reading the sentence is right but says something else.

**Standard practice.** P-10.

**Strongest reading.** The frequency-domain comparison is insensitive to 2 pi offsets.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1) and the definition S = |S| exp(i phi)
- **Would settle it:** Reword to say the spectrum does not depend on the branch.
- **Summary:** A transform of S(t) cannot tell phi from phi + 2 pi.

### C-05: Slope deviation appears as peak shift

**Check.** At +0.39 the data slope is shallower than theory and the Ramsey transform peaks at +0.23 EF against +0.32 EF for the FDA curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the Fourier shift relation.

### C-06: Field noise limits both domains

**Claim (verbatim).** "we identify magnetic-field noise as a common limiting factor, constraining both coherence times in the time domain and spectral resolution in the frequency domain" (Sec. I B)

**Internal evidence.** App. B infers field noise from the contrast between Ramsey and echo coherence, which supports the time-domain part. In the frequency domain the paper gives the injection resolution as the Fourier limit of the chosen 372 us pulse (0.135 EF), and the Ramsey transform is set by the 21 tauF window; the Ramsey-based noise width of 0.023 EF is several times smaller than both.

**Literature.** Paper I states that field noise restricts the minimal linewidth to 5 kHz (about 0.16 EF) in Raman spectroscopy of the bare Cs transition, measured with 324 us pulses [C-003]. That is close to the Fourier width of such a pulse, and far above the 0.74 kHz inferred here; the two refer to different procedures.

**Alternatives.** Laser power fluctuations are also named in [29].

**Standard practice.** A measured noise budget (P-5).

**Strongest reading.** Field noise plausibly limits Ramsey coherence and the achievable spectroscopic linewidth; the paper does not show that it, rather than pulse length or time window, sets the resolution of the spectra shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I B, App. B; C-003
- **Would settle it:** Echo and Ramsey bare-atom data, and an injection linewidth against pulse length.
- **Summary:** Not shown that noise, rather than pulse length or time window, sets the plotted resolution.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
