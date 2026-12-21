# Group D: Longitudinal-field muSR and Redfield analysis

### D-01: LF suppression of λ2

**Check.** At 5 K λ2 falls from about 0.71 per µs at 25 G to 0.05 per µs at 3000 G. The text cites Fig. 6a; the rates are in Fig. 7a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Summary:** The suppression is plain in the figure.

### D-02: Amplitude trends with field at 5 K

**Claim (verbatim).** "the amplitude of the fast-relaxing component A1 increases gradually with LF, while the slow component A2 decreases correspondingly" (Sec. III)

**Internal evidence.** Fig. 6a: A1 rises irregularly from 2.6 to 6.8 %, A2 stays near 2.0 % and rises to 3.05 % at 3000 G. The text cites Fig. 5a. At 10 K (Fig. 6b) A2 is likewise flat to slightly rising (3.2 to 3.45 %), although the text says it decreases.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-17.

**Strongest reading.** A1 rises with field at 5 and 10 K; A2 does not fall.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** Correct the text.
- **Summary:** A2 rises or stays flat in Fig. 6a,b.

### D-03: Redfield local fields

**Claim (verbatim).** "with values of about 1488 G at 5 K, 1412 G at 10 K, and 1102 G at 30 K" (Sec. III, Table I, Eq. (4))

**Internal evidence.** Eq. (4) at H = 0 gives λ(0) = 2(γµ Hloc)² τc. With γµ = 0.08516 rad/µs per G and Table I: 691, 362, 108, 57 and 47 per µs at 5, 10, 30, 50 and 60 K. The fitted curves in Fig. 7 start at 0.61, 0.84, 0.39, 0.31 and 0.28 per µs, smaller by factors of 170 to 1100. Using the plotted plateaus and half-height fields (about 900, 1070, 2450, 2400, 1880 G, ±20 %) gives Hloc of about 57, 73, 75, 66 and 55 G, factors of 13 to 26 below Table I. Table I also gives γµ Hloc τc = 2.7 and 1.5 at 5 and 10 K, outside the fast-fluctuation condition under which Eq. (4) holds.

**Literature.** Eq. (4) is the standard motional-narrowing form for fast fluctuations [C-009 describes the fast-dynamics exponential regime].

**Alternatives.** A different unit or prefactor convention could explain Table I; the paper states none, and no choice makes the plotted curves and the table agree with Eq. (4) as written.

**Standard practice.** Fitted parameters are checked against the plotted curve (P-16, P-26).

**Strongest reading.** λ2 decreases with longitudinal field, implying a fluctuating field component with a scale of order tens of gauss on a nanosecond to 10 ns time scale if Eq. (4) applies.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (4), Table I, Fig. 7a-e
- **Would settle it:** Publish the fit parameters with uncertainties and refit Fig. 7 with Eq. (4).
- **Summary:** Table I does not reproduce the plotted fits under Eq. (4).

### D-04: Correlations far above ordering, from Hloc

**Claim (verbatim).** "This clearly demonstrates that short-range magnetic correlations survive far above the long-range ordering temperature." (Sec. III)

**Internal evidence.** The inference uses 842 and 781 G at 50 and 60 K, which fail with D-03. A fluctuating-field amplitude from a Redfield fit is finite in any paramagnet and does not measure correlation.

**Literature.** Ref. 18 infers short-range correlations from susceptibility below about 100 K [C-001].

**Alternatives.** Ordinary paramagnetic fluctuations of Ho3+ moments.

**Standard practice.** Correlations are shown by their temperature dependence against a paramagnetic baseline (P-7).

**Strongest reading.** Relaxation persists at 50 and 60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 7d,e; C-001
- **Would settle it:** Diffuse neutron scattering, or λ(T) compared with a paramagnetic model to 150 K.
- **Summary:** The values used fail and finite fluctuating field is not correlation.

### D-05: Correlation times

**Claim (verbatim).** "the correlation time τc decreases steadily with increasing temperature, decreasing from about 0.0215 µs at 5 K to about 0.0053 µs at 60 K" (Sec. III, Table I)

**Internal evidence.** The half-height of Eq. (4) lies at H = 1/(γµ τc), here 546, 940, 1920, 2130 and 2220 G. The plotted curves fall to half at about 900, 1070, 2450, 2400 and 1880 G, giving τc of about 0.013, 0.011, 0.0048, 0.0049 and 0.0062 µs: not monotonic, and 1.7 times shorter than tabulated at 5 K. No uncertainties are given.

**Literature.** Not needed.

**Alternatives.** Reading error of about 20 % in the half-height does not cover the 5 K difference.

**Standard practice.** P-3, P-16.

**Strongest reading.** τc of order 5 to 13 ns, shorter at high than at low temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-e, Table I
- **Would settle it:** Refit and tabulate with uncertainties.
- **Summary:** Plotted curves give different, non-monotonic times.

### D-06: Distributed timescales confirm inhomogeneity

**Claim (verbatim).** "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract)

**Internal evidence.** Each temperature is fitted with one Hloc and one τc for λ2 only; λ1 is not fitted. A single correlation time is not a distribution. The stated strong fields fail (D-03).

**Literature.** Fast and slow components from two muon sites would also give two field dependences [C-009].

**Alternatives.** Two muon sites in one homogeneous fluctuating state.

**Standard practice.** A distribution of timescales needs a stretched or distributed fit that beats a single time (P-10, P-26).

**Strongest reading.** Two fitted components respond differently to longitudinal field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (4), Table I, Fig. 7
- **Would settle it:** A global LF fit that tests a single correlation time against a distribution.
- **Summary:** One time per temperature shows no distribution, and the fields fail.

### D-07: Incomplete decoupling and persistent dynamics

**Check.** At 3000 G the spectra still relax at all temperatures from 5 to 60 K. At 5 and 10 K part of the initial asymmetry is also still missing; at 30 to 60 K it is complete and only the relaxation persists. Relaxation of the longitudinal signal under fields well above the low-field rate is the usual sign of dynamics [C-009]. Missing asymmetry alone could also come from static fields comparable to or larger than the applied field (D-08), but the late-time relaxation could not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. 8a; C-009
- **Summary:** Relaxation survives strong longitudinal field at all temperatures.

### D-08: Incomplete recovery at 2000 G

**Claim (verbatim).** "This incomplete decoupling again demonstrates that the low-temperature magnetic state is neither fully homogeneous nor purely static" (Sec. III, Fig. 8a)

**Internal evidence.** Two observations are offered. Relaxation persists under 2000 G (Fig. 8a), which static fields would not produce: this supports 'not purely static', as in D-07. The asymmetry also does not recover, which by itself does not show inhomogeneity. For a powder with one static field B and longitudinal field BL = bB, the held polarization is P = 3/4 - 1/(4b²) + (b²-1)²/(8b³) ln|(b+1)/(b-1)| (the average of the squared field projection), so any uniform static field comparable to or above 2000 G also leaves it incomplete. For the paper's calculated fields, 777 to 1678 G, P would be 0.90 to 0.61. The data show much less: A1+A2 is about 5.9 % at 2 K against about 20.7 % at 60 K (Fig. 8b), a ratio near 0.3. So fields of the calculated size, taken as static and uniform, do not explain the spectra; larger fields or relaxation too fast to resolve would be needed. Neither case tests spatial homogeneity.

**Literature.** Recovery needs BL well above the static field [C-009].

**Alternatives.** A homogeneous state with large quasi-static fields that also fluctuate.

**Standard practice.** LF much larger than the internal field (P-24).

**Strongest reading.** The low-temperature state is not purely static. Whether it is inhomogeneous is not shown by the incomplete recovery.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a,b; C-009
- **Would settle it:** LF recovery curve to fields several times the internal field, compared with static and dynamic models of a single phase.
- **Summary:** Persistent relaxation shows the state is not purely static; incomplete recovery does not show it is inhomogeneous.

### D-09: Fluctuations above 46 K

**Claim (verbatim).** "Both relaxation components remain finite at high fields, showing that correlated spin fluctuations survive well above the long-range ordering temperature near 46 K." (Sec. III, Fig. 7d,e)

**Internal evidence.** Finite rates at 3000 G at 50 and 60 K are shown. 'Correlated' is not tested. The same paragraph calls the 46 K order long-range, while elsewhere 'long-range order' is attached to 10 K.

**Literature.** Short-range correlations below about 100 K are inferred from bulk data in Ref. 18 [C-001].

**Alternatives.** Paramagnetic fluctuations of large Ho moments.

**Standard practice.** P-7.

**Strongest reading.** Spin fluctuations relax the muon at 50 and 60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7d,e; C-001
- **Would settle it:** Compare λ(T, H) with a paramagnetic model.
- **Summary:** Fluctuations are shown; their correlated character is not.

### D-10: Rate maxima at 2000 G

**Claim (verbatim).** "The relaxation rates λ1 and λ2 shown in Fig. 7c, display clear maxima around 5-8 K, characteristic of the slowing down of spin fluctuations near the magnetic ordering region." (Sec. III, Fig. 8c)

**Internal evidence.** Fig. 8c (the text says Fig. 7c) shows maxima at 4 K (λ1) and 8 K (λ2). But λ2 at 2000 G is about 0.96 per µs at 6 K and 0.97 at 10 K, while the field scans at 5 and 10 K give 0.24 and 0.61 per µs at 1000 G and 0.05 and 0.09 at 3000 G (Fig. 7a,b). The 2000 G values exceed the zero-field ones (about 0.62 at 10 K, Fig. 3b) although field suppresses λ2 in Fig. 7. The same mismatch appears at 30, 50 and 60 K (about 0.38, 0.30 and 0.21 per µs in Fig. 8c against about 0.23, 0.18 and 0.12 on the Fig. 7c-e curves at 2000 G). Reading uncertainty is about 0.03 per µs.

**Literature.** Not needed.

**Alternatives.** A different fixed background (2.4 % against 1.5 %) and correlated free parameters can move λ2; the paper does not test this. A different run or sample state is not mentioned.

**Standard practice.** The same observable at the same T and H agrees between data sets (P-15, P-18, P-27).

**Strongest reading.** The fixed-field fits have rate maxima near 4 to 8 K; their absolute λ2 values do not agree with the field scans.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 7a,b, Fig. 8c
- **Would settle it:** Overlay the 2000 G point from a common analysis on each field scan.
- **Summary:** λ2 at 2000 G is several times what the field scans imply.

### D-11: Amplitude covariance is harmless

**Claim (verbatim).** "Thus, the partial covariance between A1 and A2 does not affect the interpretation of the magnetic behavior discussed in this work." (Sec. III)

**Internal evidence.** The paper uses the amplitudes as evidence (B-07, C-06, 'spectral weight transfer'), and the rates and fields it says it relies on are fitted jointly with them. A1 and A2 swap between 3000 G and low field even at 30-60 K (Fig. 6c-e).

**Literature.** Ref. 37 shows amplitude trading between paramagnetic and ordered components as volume fraction [C-005]; this is not shown to apply here.

**Alternatives.** Fit degeneracy.

**Standard practice.** Show a constrained refit (P-10, P-27).

**Strongest reading.** The authors argue, without a test, that the correlation reflects redistribution of muons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 6c-e; C-005
- **Would settle it:** Refits with fixed total asymmetry or fixed fractions, showing which conclusions survive.
- **Summary:** No refit is shown and conclusions use the amplitudes.

### D-12: Precedent for correlated amplitudes

**Check.** Ref. 37 (full text) has two amplitudes exchanging weight as paramagnetic volume becomes ordered [C-005]. Ref. 38 was read only as an abstract, which reports one ordered phase and a DFT muon site and nothing on amplitude correlation [C-006].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Quote the passage of Ref. 38 relied on.
- **Summary:** One source shows volume-fraction exchange; the other could not be checked.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07
- Registry changes made in this phase: none
