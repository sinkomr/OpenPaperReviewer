# Scrutiny, group C: Point-contact spectra and gap values

### C-01: All spectra show two peaks plus shoulders

**Claim (verbatim).** "They all exhibit typical double … peaks in the conductance due to Andreev reﬂection but with additional shoulder or wiggle features." (Results; Fig. 2)

**Internal evidence.** Fig. 2: shoulders are plain in #2 and #3. #1 is a smooth double peak (single gap fits it, rms 0.010 on the deposited data). The Fig. 2 #2 data are the file labelled 0.4 K, and #4 the 0.5 K file, though the text says all are at 0.3 K.

**Literature.** Not applicable.

**Alternatives.** Noise or contact asymmetry can produce weak wiggles.

**Standard practice.** Showing all spectra or a selection rule is usual (P-1).

**Strongest reading.** Some contacts show shoulders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** State the selection and correct the temperatures.
- **Summary:** Contacts #2 and #3 show clear shoulders; #1 does not, and #4 and #5 show at most weak structure.

### C-02: Single-gap fits fail, so there are several gaps

**Claim (verbatim).** "obviously fails to reproduce the experimental data, as evidenced by the pronounced shoulders … supporting the existence of multi-gaps." (Results; Fig. 2)

**Internal evidence.** Refit of the deposited spectra (BTK with Dynes Γ, thermal smearing, Δ, Γ, Z and a scale within ±10% free; two-gap with separate Γ, Z per gap). rms of normalized conductance, single → two gaps: #2 0.0115 → 0.0039; #3 0.0145 → 0.0061; #4 0.0275 → 0.0259; #5 0.0128 → 0.0099; #1 0.0096 → 0.0077. With the gaps and weights printed in Fig. 2 fixed (Γ, Z refitted): #3 0.0149, #4 0.0265, #5 0.0134, no better than one gap; #2 0.0061. Γ and Z are not reported, so the paper’s own curves cannot be reproduced.

**Literature.** Daghero and Gonnelli [C-007] note a two-gap BTK fit has seven parameters and that its uncertainties are hard to estimate.

**Alternatives.** A single anisotropic gap, or two parallel contacts with different local gaps, can also give shoulders. Neither is tested.

**Standard practice.** Fit parameters, a goodness-of-fit measure and an anisotropic alternative are expected (P-6, P-7).

**Strongest reading.** Some contacts need more than one gap scale (or an anisotropic gap).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-011
- **Would settle it:** Tables of all fit parameters with residuals, and an anisotropic single-gap comparison.
- **Summary:** True for #2 and #3 (and #9); for #1, #4 and #5 a single gap fits about as well as the paper’s two-gap parameters.

### C-03: Two consistent gap values

**Claim (verbatim).** "For an optimal ﬁtting by the two-gap BTK model, a larger gap around 0.55-0.6 meV and a smaller one around 0.2- 0.4 meV can be consistently obtained as shown in Fig. 2." (Results; Introduction; Fig. 2)

**Internal evidence.** Legends give ΔL = 0.55–0.61, ΔS = 0.21–0.39 meV. Profile over fixed ΔS: #4 rms stays within 2% for ΔS = 0.2–0.4 (also 0.1–0.5); #5 is flat from 0.1 to 0.4 and best near 0.47 (rms 0.0099 against 0.0118); #3 is flat within 5% for 0.25–0.35; only #2 prefers a value (≈0.40, ΔL then 0.62, ω = 0.15, against the printed 0.35). Fig. 2 prints ΔL = 0.61 meV for #1 with ωL = 0, where it has no effect, and Δ = 0.38 for a file that Fig. 4(d) fits with ≈0.31 (refit 0.33; Δ = 0.38 raises rms 2.6-fold).

**Literature.** Chapai et al. [C-002] report a small gap of 0.37 meV from heat capacity.

**Alternatives.** Fit degeneracy between ΔS, ω, Γ and Z explains a spread in ΔS as well as anisotropy does.

**Standard practice.** Uncertainties or a confidence region on each gap (P-6).

**Strongest reading.** Δ near 0.55–0.6 meV in several contacts, and a lower scale near 0.3–0.4 meV in some.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-011
- **Would settle it:** Confidence intervals from χ² profiles for each contact.
- **Summary:** A large scale near 0.55–0.6 meV recurs; the smaller gap is unconstrained or different in several contacts.

### C-04: 2ΔL = 3.7 kBTc

**Claim (verbatim).** "suggesting the larger gap ∆L with 2∆L =3.7 kB Tc" (Abstract; Summary)

**Internal evidence.** kB = 0.08617 meV/K, so kBTc = 0.3705 meV at 4.3 K. 2×0.55/0.3705 = 2.97; 2×0.60/0.3705 = 3.24; 2×0.61/0.3705 = 3.29. 3.7 kBTc would need Δ = 0.685 meV, which no point-contact fit reports. The value comes from the heat-capacity fit, which fails as shown (B-03); single-gap refits with in-field backgrounds give 3.5–3.7, so the number is not excluded for the bulk, only for the spectroscopy it is attached to.

**Literature.** In a weak-coupling two-band superconductor one gap ratio lies above 3.53 and the other below [C-007].

**Alternatives.** A local Tc lower than 4.3 K at the contact would raise the ratio, but the spectra are said to vanish at 4.3 K.

**Standard practice.** Quote the ratio from the spectroscopy it is attached to, with uncertainty (P-4).

**Strongest reading.** A larger gap with 2ΔL/kBTc between about 3.0 (spectroscopy) and 3.7 (re-analysed heat capacity), near the weak-coupling value; ΔL ≈ 0.55–0.61 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, Introduction, Method, Fig. 3(c); C-011
- **Would settle it:** Correct the ratio, then discuss why both spectroscopic gaps lie below the BCS value.
- **Summary:** The paper’s ΔL = 0.55–0.6 meV and Tc = 4.3 K give 3.0–3.2, not 3.7; only a re-analysed heat capacity allows about 3.5–3.7.

### C-05: 2ΔS = 1.1–2.2 kBTc

**Claim (verbatim).** "the smaller gap ∆S yielding 2∆S =1.1-2.2 kB Tc" (Abstract; Summary)

**Internal evidence.** 2×0.2/0.3705 = 1.08; 2×0.4/0.3705 = 2.16: consistent. But see C-03 (ΔS flat in χ² for #4, #5) and D-06 (contact #9 gives Δ ≈ 0.49 meV as a single gap). Contacts labelled as small-gap only give single-gap values of 0.21–0.49 meV in refits.

**Literature.** No independent work opened constrains the range.

**Alternatives.** Gap anisotropy, fit degeneracy or degraded surfaces all give a spread.

**Standard practice.** Uncertainty on each value (P-6).

**Strongest reading.** Several contacts show a gap scale between 0.2 and 0.4 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5; C-011
- **Would settle it:** Per-contact fit table with intervals.
- **Summary:** The arithmetic follows from 0.2–0.4 meV, but that range is not tied down by the fits.

### C-06: ΔL ratio of 3.54 from contact #2

**Claim (verbatim).** "yielding ∆L =0.61 meV and 2∆L /kB Tc =3.54 roughly in the weak-coupling limit" (Results; Fig. 3(c); Fig. 4(c))

**Internal evidence.** 2×0.61/0.3705 = 3.29. 3.54 would need Tc = 4.0 K. Likewise Fig. 4(c) prints 3.59 with Δ(0) ≈ 0.58 meV (3.1 at 4.3–4.4 K). Fig. 4(d)’s 1.72 with ≈0.31 meV is close (1.6–1.7).

**Literature.** Not applicable.

**Alternatives.** A different local Tc was used without saying so.

**Standard practice.** State the Tc used (P-4).

**Strongest reading.** ΔL(0) ≈ 0.58–0.61 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, Fig. 3(c)
- **Would settle it:** Recompute the ratios.
- **Summary:** 0.61 meV at Tc = 4.3 K gives 3.29, not 3.54.

### C-07: Contacts are ballistic

**Claim (verbatim).** "the absence of dips in G(V) ensures the ballistic nature" (Results)

**Internal evidence.** No contact size or mean free path estimate is given.

**Literature.** Sheet et al. [C-008] attribute dips to non-ballistic contacts; Daghero and Gonnelli [C-007] discuss size estimates from contact resistance.

**Alternatives.** Diffusive contacts can also give dip-free Andreev spectra.

**Standard practice.** Estimate the contact radius against the mean free path (P-8).

**Strongest reading.** No sign of critical-current artefacts is seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-007
- **Would settle it:** Contact resistance and mean free path estimate.
- **Summary:** Dips signal a non-ballistic contact, but their absence does not guarantee a ballistic one.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
