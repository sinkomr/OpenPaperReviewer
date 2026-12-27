# Group C: electrons coexisting with valence-band states

### C-01: oscillations visible after background subtraction

**Claim (verbatim).** "they become clearly discernible once the monotonic component is subtracted" (p. 4, Fig. 7(a))

**Internal evidence.** Fig. 7(a) shows oscillations above noise from −1 to −3.25 V; the −0.5 V trace is noisy. The amplitudes are of order 1 % (scale bar 0.01). The background method is not described (P-8), and no unprocessed Rxx(B) over these windows is shown apart from the fit panels of Fig. 5.

**Alternatives.** Ripple left by background removal could mimic slow oscillations; the gate-voltage dependence of the frequencies and their sums argue against this for most traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a)
- **Summary:** Reproducible-looking oscillations appear in most traces, though only two to four periods.

### C-02: two peaks clearly distinguishable

**Claim (verbatim).** "As seen two peaks are clearly distinguishable in the Fourier spectra." (p. 4, Fig. 7(b))

**Internal evidence.** At −1.25, −1.5 and −2 V two peaks of similar height stand out. At −0.5 V there is one broad peak. At −1 V side peaks at 0.6 and 1.1 T reach a third to half the height of the main ones. At −3.25 V the peaks (0.82, 1.42 T) lie where such side structure lies. Resolution Δf = 1/Δ(1/B), from the plotted windows: 0.41 T (−1 V), 0.54 T (−1.5), 0.56 T (−2), 0.42 T (−3.25), against separations of 0.65, 0.85, 0.88 and 0.60 T, or 1.4–1.6 Δf. At −3.25 V the lower frequency completes about two periods.

**Alternatives.** Window side lobes or background residue can make a second peak; no window or background variation is shown (P-9).

**Standard practice.** P-16: separations are only marginally above the resolution.

**Strongest reading.** Two frequencies are resolved between about −1 and −2.5 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b)
- **Would settle it:** Fits of two Lifshitz–Kosevich terms in 1/B, or spectra for several windows.
- **Summary:** Two peaks are clear from −1 to −2 V, weaker elsewhere, and absent at −0.5 V.

### C-03: both branches populated in either regime

**Claim (verbatim).** "electrons populate both spin branches regardless of whether the Fermi level lies exclusively in the conduction band or within the conduction–valence band overlap region" (conclusions, p. 4)

**Internal evidence.** Above the valence-band top the FFT sums equal the Hall density (B-03). In the overlap region two peaks appear, and their sum is 0.8–1.1×10^11 cm^-2 from −2.5 to −0.75 V against a two-carrier n of 0.84–1.14 (Fig. 8). A single spin-resolved branch holding all electrons would need f = n h/e, about 4 T at n = 1.0×10^11; Fig. 7(b) shows nothing comparable there.

**Literature.** C-003 finds one unsplit component near (1.4–1.5)×10^11 cm^-2, where its calculation makes the well symmetric. That agrees with the single peak at the 1.25 V label and with splitting reappearing on the other side.

**Alternatives.** One spin-degenerate band at the higher frequency would also give about the right density (2f e/h = 1.11×10^11 at 2.3 T), but then the lower peak of equal height is unexplained and the positive-voltage continuity is lost. Density inhomogeneity would give two degenerate frequencies summing to about half of 2n, which is not excluded by the sum alone; a single Hall bar with a Hall density matching the sums at Vg > 0 makes it less likely.

**Standard practice.** No temperature dependence or second field window is shown for the overlap region (P-9, P-17).

**Strongest reading.** In this 32 nm structure two electron-like frequencies, consistent with two spin-resolved branches, are present in the conduction-band regime and in the overlap region down to about −2.5 V, with weaker evidence to −3.75 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 7, 8
- **Summary:** Two frequencies summing to roughly the electron density appear in both regimes.

### C-04: two-carrier density matches n1 + n2

**Claim (verbatim).** "the electron density found in the conductivity model with two types of carriers within the error margin matches the sum of the electron concentrations in the two spin branches" (p. 4, Fig. 8)

**Internal evidence.** Read from Fig. 8 (10^11 cm^-2), two-carrier n against sum: −3.75: 0.55/0.49; −3.25: 0.65/0.54; −2.75: 0.76/0.51; −2.5: 0.84/0.81; −2.0: 0.98/0.90; −1.5: 1.08/0.92; −0.75: 1.14/1.07. The sum is lower at every voltage. At −2.75 V the gap, 0.25 (33 % of n), exceeds 0.15, the quadrature of 15 % of n (0.11) and the plotted ±0.10.

**Alternatives.** The paper itself warns (p. 3) that the field-independent two-carrier n may be poor for small overlap, which could explain a bias; or one peak may be misassigned.

**Standard practice.** Error bars are shown on few points and their origin is not given (P-3, P-4).

**Strongest reading.** The two agree within about 15 % at most voltages, with the sum systematically lower and a clear miss at −2.75 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Uncertainties on every point and a re-analysis of the −2.75 V trace, which is not shown.
- **Summary:** The sum lies below the two-carrier density throughout, by 0.25×10^11 at −2.75 V.

### C-05: such oscillations not reported before

**Claim (verbatim).** "To the best of our knowledge, oscillations originating from electronic states that coexist with valence-band states have not been reported previously." (pp. 3–4)

**Internal evidence.** Asserted, hedged by 'to the best of our knowledge'.

**Literature.** C-001 (arXiv:2308.01745) analyses Rxx oscillations of a 32 nm HgTe well at Vg = −4 V and assigns the low-frequency Fourier component to electrons and the high-frequency one to holes, using their temperature dependence. C-002 (the paper's [12]), for an 80 nm strained film, plots low-field SdH electron densities below the valence-band edge, where it states surface electrons and bulk holes coexist.

**Alternatives.** The sentence may be meant narrowly, as two resolved spin branches in the overlap region; neither source reports that.

**Authorship of C-001.** Five of the paper's six authors are on it (Germanenko is not; Aleshkin is added).

**Defence.** The authors could say that the sentence means two spin-branch oscillations. As written it covers any oscillations from electrons coexisting with valence-band states. The abstract (p. 1) and both summaries (p. 4) make no novelty statement and rest on the two-branch result, which neither source reports, so every conclusion stands once the sentence is corrected: Minor.

**Strongest reading.** No earlier report of two resolved spin branches in the overlap region was found in this review's limited search.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A restated novelty claim that cites the earlier component and reconciles its frequency with the present ones.
- **Summary:** An earlier preprint sharing five of the six authors reports an electron SdH component coexisting with holes.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
