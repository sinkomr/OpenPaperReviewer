# Group D: Nernst effect

### D-01: Nernst field and temperature dependence

**Check.** Figs. 3(a) and 3(b) agree at matching temperatures. The maximum is at about 17 K. The sign convention behind the positive values in Fig. 3(b) is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b)
- **Summary:** Field sweeps are linear and the 9 T curve matches them; the maximum is near 17 K.

### D-02: phonon drag not dominant in the Nernst signal

**Claim (verbatim).** "Although a phonon-drag contribution may generate a peak-like Nernst response, it is unlikely to be the dominant contribution, particularly over the intermediate-temperature range of 30–80 K." (p.5)

**Internal evidence.** For it: 30–80 K lies mostly above the paper's own drag window, 18–37 K (p.4, p.6); S_yx grows from near zero at 77 K to 2.3 uV/K at 40 K while l_ph changes only about twofold (Fig. 2(d)). Against dominance being excluded: the window is a rule of thumb; the semiclassical estimate is 4.9 and 23 times the data at 50 and 70 K as plotted (1.5 and 7 with the mobility of Fig. 1(c,e)); no measurement separates drag.

**Literature.** Behnia's relation is a zero-temperature-limit statement [C-008].

**Alternatives.** Drag above the nominal window; multiband Nernst signal.

**Standard practice.** P-7, P-18, P-19.

**Strongest reading.** The steep onset makes a quasiparticle contribution plausible; that drag is not dominant is indicated, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 3(b), p.4-6; C-008
- **Would settle it:** Vary phonon mean free path (thickness, disorder) and see whether the 30–80 K Nernst signal changes.
- **Summary:** The drag window and steep onset make drag an unlikely sole cause, but no measurement separates it from quasiparticles.

### D-03: point near the semiclassical line

**Claim (verbatim).** "the Nernst coefficient ν = Syx/B falls close to the semiclassical scaling relation" (p.5, Fig. 3(c))

**Internal evidence.** At 20 K nu/T = 4.33/(9 x 19.6) = 0.0245 uV/K^2 T. With mu = 50 cm^2/Vs and E_F/kB = 36 K the line gives 0.039 (data 0.63 of it); with mu = 17.4 cm^2/Vs it gives 0.014 (data 1.8 times it).

**Literature.** The relation is established in the zero-temperature limit [C-008]; 20 K is not far below E_F/kB = 36 K.

**Alternatives.** On an eight-decade plot many parameter choices lie close to the line.

**Standard practice.** P-19.

**Strongest reading.** Order-of-magnitude agreement at 20 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); C-008
- **Would settle it:** Replot the point with the mobility from Fig. 1(c,e) and state the temperature limit.
- **Summary:** Within about a factor of two on a logarithmic plot, but the plotted abscissa uses a mobility 2.9 times too large for the paper's data.

### D-04: semiclassical estimate of the Nernst signal

**Claim (verbatim).** "Ssc yx reproduces the order of magnitude and the overall broad low-temperature enhancement of the measured Nernst signal." (p.5, Fig. 3(b))

**Internal evidence.** Plotted S_sc over measured: 2.0 (2 K), 1.3 (10 K), 1.6 (20 K), 4.9 (50 K), 23 (70 K). It uses the mobility of Fig. 1(f). With mobility from Fig. 1(c,e), S_sc is about 0.7 (2 K), 1.8 (10 K), 2.4 (20 K), 2.5 (30 K), 2.0 (50 K), 1.4 (70 K) uV/K against 0.8, 3.4, 4.3, 3.5, 1.4, 0.2: still the right order up to 50 K. The paper itself states the overestimate above about 20 K (p.5).

**Literature.** Zero-temperature-limit relation [C-008].

**Alternatives.** An estimate with adjustable E_F would match the order of magnitude for a range of physics.

**Standard practice.** P-14, P-19: departs.

**Strongest reading.** Order-of-magnitude agreement with a low-temperature maximum, under either mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,e), Fig. 3(b), p.5
- **Would settle it:** Recompute S_sc with the corrected mobility and compare over 2–100 K.
- **Summary:** Order-of-magnitude agreement at low temperature holds, but the plotted curve uses a mobility 2.3–4 times above that implied by Fig. 1(c,e).

### D-05: low-temperature magnitude and renormalized quasiparticles

**Claim (verbatim).** "while its low-temperature magnitude is consistent with strongly renormalized quasiparticles characterized by a small effective Fermi energy and enhanced mobility." (Summary, p.7)

**Internal evidence.** With the bare mass, E_F would be 60 times larger and the estimate 60 times smaller. The plotted mobility is too high if Fig. 1(c) is right (A-10), but the corrected one, about 17 cm^2/Vs at 20 K, still rises steeply on cooling (from about 1 at 200 K to 24 at 2 K) and gives 2.4 against 4.3 uV/K measured.

**Literature.** Ref. 26 also reports a large mass [C-001].

**Alternatives.** Multiband ambipolar Nernst signal; phonon drag near the peak. The claim says "consistent with", which these do not remove.

**Standard practice.** P-11, P-17, P-18.

**Strongest reading.** The claim as written, as a consistency statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,e), Fig. 3(b)
- **Summary:** A small Fermi energy and a mobility rising on cooling give the magnitude within a factor of two under either resistivity; the plotted mobility values need correction (A-10).

### D-06: universal scaling form at 30-80 K

**Claim (verbatim).** "The Nernst coefficient in the intermediate-temperature range of ∼ 30–80 K further follows the universal scaling reported for prototypical heavy-fermion compounds" (Abstract; p.6, Fig. 3(d))

**Internal evidence.** Refit of the Fig. 3(b) data with nu* fixed at the measured high-temperature value: T* = 83 K (79–88 K for twice the best residual). The paper's parameters give rms 0.014 uV/K T against a maximum of 0.38.

**Literature.** Eq. (5) matches Yang's form, with T*, nu* and nu0 as free constants [C-005].

**Alternatives.** An exponential or a (1 - T/T0)^2 form with offset fits the 14 points from 30 to 80 K as well (rms 0.004), so agreement does not single out this function.

**Standard practice.** P-9, P-20: the range is short and the test of form is weak.

**Strongest reading.** The claim as written, as a description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); C-005
- **Summary:** Eq. (5) with a fitted onset and amplitude describes the 30–80 K data; other smooth forms do too.

### D-07: onset temperature close to ARPES crossover

**Claim (verbatim).** "Importantly, T∗ ≈ 80 K is close to the incoherence-to-coherence crossover of the flat-band resonance directly observed by ARPES experiments [29]. This suggests that the enhanced Nernst signal" (p.6)

**Internal evidence.** T* refits to 79–88 K when the background is fixed; it is looser (70–160 K) if background and range are left free. The Nernst onset in Fig. 3(b) is itself near 75 K.

**Literature.** Ref. 29 reports the crossover around 72 K [C-003].

**Alternatives.** Coincidence; ambipolar onset as carrier density changes.

**Standard practice.** P-20.

**Strongest reading.** The claim as written, as a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,d); C-003
- **Summary:** T* of about 80–85 K is near the 72 K crossover; the link is offered as a suggestion.

### D-08: scaling and renormalized quasiparticles

**Claim (verbatim).** "consistent with the development of strongly renormalized quasiparticles associated with hybridization." (Abstract)

**Internal evidence.** Worded as consistency only. The scaling shape does not measure a mass; the large gamma (C-01) and the small E_F do support renormalization.

**Literature.** Yang calls the microscopic explanation of the scaling tentative [C-005].

**Alternatives.** Other mechanisms giving a smooth rise below 80 K are also consistent.

**Standard practice.** P-10.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), p.5; C-005
- **Summary:** The data are compatible with the heavy-fermion picture; renormalization itself is evidenced by gamma, not by the scaling.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
