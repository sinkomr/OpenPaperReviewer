# Group C: Carbon thickness and attenuation correction

### C-01: N2 and N3 share grows with carbon thickness

**Check.** Curve 2 of Fig. 5a (2.57 nm C) has much less weight near 397.2 eV than curve 1 (1.11 nm C) at the same 5%, visible without fitting. Curves 1 and 2 also differ in period number (20 and 200).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The redistribution is plain in the raw spectra.

### C-02: Attenuation factor from Eq. (1)

**Claim (verbatim).** "The transmission factor F (by which the intensity should be multiplied) for component N1 in the N 1s spectra was calculated using Eq. (1), which accounts for the periodic multilayer structure." (p. 16)

**Internal evidence.** As typeset, Eqs. (1) and (2) sum (1 + q^k) over k = 1 to n−1, with q = exp(−dα/λα)·exp(−dβ/λβ). That sum exceeds n−1, so F is far above 1: with assumed λ(Cr) = 1.8 nm and λ(C) = 2.8 nm, F from Eq. (1) is about 3-4 for n = 20 and 61 for n = 200 (Eq. (2): about 10 and 98). The paper says F < 1 and Table 3 lists 0.61-0.79. The intended sum is probably 1 + Σq^k. With that reading, a Cr-layer signal under a carbon top layer (the stated geometry) is (1−exp(−dCr/λCr))·exp(−dC/λC)/(1−q): about 0.51 for stack 1 and 0.25 for stack 2, not 0.79 and 0.61. Dropping the top-layer factor gives 0.75, 0.62, 0.73, 0.76, within 0.04 of the table (best usual λ pair: within about 0.02), but that omits the carbon overlayer. The mean free paths are not reported, so Table 3 cannot be reproduced (P-13, P-18). The text also says to multiply by F where Table 3 divides.

**Alternatives.** A typographical error in the equations (α and β look swapped) with correct numbers; no usual pair (λ between 1.5 and 3.5 nm) reproduced all four values to the quoted two decimals under either corrected form.

**Standard practice.** State λ and give an equation that reproduces the table.

**Strongest reading.** Some attenuation factor that decreases with carbon thickness was applied. With the overlayer the F ratio of stacks 1 and 2 is about 2.1, not 1.3, which would change the Conclusions' 32% to 13%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1)-(2), Table 3, p. 16-17
- **Would settle it:** The λ values and the code or formula actually evaluated.
- **Summary:** As printed, Eq. (1) gives F far above 1, and Table 3 cannot be reproduced.

### C-03: Nitride formation suppressed in thicker carbon

**Claim (verbatim).** "it is reasonable to assume that the formation of chromium nitride is suppressed during the nitriding of systems with thicker carbon layers" (p. 16)

**Internal evidence.** Table 3 N1 values are shares of the total N 1s intensity divided by F. A share depends on how much N sits in the carbon as much as on how much sits on Cr. Raw shares (value × F) are 25% for stack 1 and 8% for stack 2.

**Alternatives.** Unchanged nitride per interface, diluted by more carbon-bonded N. Estimate for this review (same assumed λ): going from stack 1 to stack 2, the depth-weighted number of interfaces seen falls (0.51 → 0.25) while the carbon-layer weighting rises (0.49 → 0.75). Starting from a 25% share and holding N per interface and N per carbon volume fixed, the predicted share is about 25·r/(0.75 + 0.25·r) with r = (0.25/0.51)/(0.75/0.49) = 0.32, that is about 10%, against 8% observed. Most of the drop is therefore expected with no change in nitride formation.

**Standard practice.** Compare the absolute N1 intensity, or N1/Cr 2p, corrected for each layer's attenuation (P-7, P-18).

**Strongest reading.** The share of nitrogen bonded to Cr is lower in the thick-carbon stack.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Table 3, Fig. 5a
- **Would settle it:** N1 intensity ratioed to Cr 2p for stacks 1 and 2.
- **Summary:** A falling share of N 1s is expected from dilution alone and does not show less nitride.

### C-04: Carbide falls faster than attenuation explains

**Claim (verbatim).** "With an increase in the carbon layer thickness at a fixed nitriding concentration, the intensity of the CrxC component decreases much more sharply than can be explained solely by the enhanced inelastic scattering of photoelectrons." (p. 16)

**Internal evidence.** The quantity is C1 divided by all C 1s intensity, then by F. Thickening the carbon from 1.11 to 2.57 nm adds non-carbidic carbon to the denominator, so the share falls even if carbide per interface is constant. The same estimate as in C-03 predicts a fall by about a factor of three from dilution and interface sampling (raw share 19.8% → about 7%); Table 3 has a raw 3.6%, and the Fig. 5b peak is correspondingly small. A residual of about two may remain, but Table 3's stack-1 value is itself not borne out by the figures (C-05); with a stack-1 share near 9% the prediction is about 3%, matching the data. Carbide-peak heights in Fig. 5b (areas normalized) give stack 2 about 0.46 of stack 1.

**Alternatives.** Dilution; different deposition history (n = 200 against 20).

**Standard practice.** C1/Cr 2p, or a layered model for both signals.

**Strongest reading.** The carbide share of C 1s is smaller in the thick-carbon stack.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Table 3, Fig. 5b
- **Would settle it:** Absolute carbide intensity per interface for both stacks.
- **Summary:** Adding carbon lowers the carbide share without any change in interface chemistry.

### C-05: Carbide fraction 25% to 6-7%

**Claim (verbatim).** "after correction for photoelectron attenuation, the CrₓC fraction in the C 1s spectra falls from about 25% at φ(N₂) = 5% to 6–7% at φ(N₂) = 10%." (Conclusions)

**Internal evidence.** Fig. 5b draws the paper's own fit for stack 1: its C1 component is about 8-9% of the spectrum's area (measured for this review). Stacks 1 (5%) and 4 (10%) have matched thicknesses and the same F = 0.79, so their raw shares would be 25.1×0.79 = 19.8% (not the 8-9% drawn) and 7.3×0.79 = 5.8%, a ratio of 3.4. Fig. 5b shows the two carbide peaks at similar relative size. From curves digitized for this review, the 282.9 eV height over total area is 0.105-0.119 for stack 1 and 0.096 for stack 4, and five-component fits give C1 shares of 0.09-0.15 and 0.08: a ratio of about 1.1-1.8. Fig. 4a, the 5% and 10% series at the same thickness, gives 0.076 and 0.064. Stack 2, also at 5%, is 5.9% corrected, so "25% at 5%" is one stack only.

**Alternatives.** Stack 1 in Table 3 was taken from a different fit model or denominator (C1 over C1-C3 alone would be near 17-20%, against the caption's "total integrated intensity"), or is a typographical error. Either way the spectra shown do not give it.

**Standard practice.** Fit parameters and component areas for each tabulated stack (P-9).

**Strongest reading.** The carbide share is somewhat lower at 10% than at 5%, by of order 20% in Fig. 4a.

Not marked headline: the abstract claims only a monotonic suppression (B-01), which stands; this number is the conclusions' quantification of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Figs. 4a, 5b (stack-1 fit), Table 3
- **Would settle it:** The C 1s component areas and backgrounds for stacks 1 and 4.
- **Summary:** The paper's own spectra show a modest change between 5% and 10%, not a fourfold one.

### C-06: N kept in the spacer as it thickens

**Claim (verbatim).** "As the carbon spacer thickens, nitrogen is preferentially retained within the spacer bulk rather than at the metal interface." (abstract)

**Internal evidence.** Fig. 5a shows that a larger fraction of the detected N is carbon-bonded in the thick-carbon stack (C-01). The conclusions add that "less of it reaches the metal interface". That concerns the amount at the interface, which the area-normalized spectra do not give, and the divided shares of Table 3 (32% → 13%) are not a defined concentration: dividing a fraction of the total by the attenuation of one layer corrects neither numerator nor denominator consistently.

**Alternatives.** The same nitrogen at each interface plus more in the thicker carbon (estimate in C-03: share about 10% predicted, 8% observed). Since N is supplied only during carbon growth, more carbon means more N in the bulk.

**Standard practice.** Angle-resolved XPS or depth profiling, or N1/Cr 2p (P-7, P-18). One stack per thickness.

**Strongest reading.** In thicker-carbon stacks a larger fraction of the incorporated nitrogen is in the carbon layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Table 3
- **Would settle it:** N1 intensity per Cr atom against carbon thickness.
- **Summary:** The bulk fraction of N rises, but reduced delivery of N to the interface is not shown.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
