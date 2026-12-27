# Verification log

Done in a fresh context: no (no sub-agent tool was available in this session, so the whole method, including this phase, was run by one agent; the checks below were done by re-opening sources and re-running calculations rather than from memory).
Web access: yes

Run notes: not a resumed run (output folder was new). Sub-agents used: none.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | NIST WebBook, neon | none | could not open | | kept as unverified; D-04 Supported on arithmetic only (Medium) |
| C-007 | Acocella et al., PRB 61, 8753 | abstract | could not open (statement not in abstract) | | kept as unverified; B-06 Medium |
| C-008 | Harris-Lowe and Smee, PRA 2, 158 | metadata | could not open | | unverified; A-09 Medium |
| C-009 | Kajita, Surf. Sci. 142, 86 | metadata | could not open | | unverified; E-05 confidence Low |
| C-010 | Iye, JLTP 40, 441 | metadata | could not open | | unverified; P-32 marked unverified judgement |
| C-011 | Mehrotra and Dahm, JLTP 67, 115 | metadata | could not open | | unverified; P-32 |
| C-012 | Lea et al., PRB 55, 16280 | metadata | could not open | | unverified; P-33 |
| C-013 | Troyanovskii and Khaikin, Sov. Phys. JETP 54, 214 | none | could not open | | unverified |
| C-014 | Paalanen and Iye, Surf. Sci. 170, 80 | metadata | could not open | | unverified |
| C-015 | Edel'man and Faley, JLTP 52, 301 | metadata | could not open | | unverified |
| C-016 | Adams and Paalanen, PRL 58, 2106 | metadata | could not open | | unverified |
| C-017 | Kanai et al., PRL 132, 250603 | metadata | could not open (record used only for the article-number mismatch) | | unverified |
| C-018 | Kono et al., JLTP 85, 423 | metadata | could not open (record used only for the volume mismatch) | | unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-019 (6 sources, all at abstract level; each re-read via the OpenAlex or Semantic Scholar abstract and its quotation compared with the abstract text).

Records: every DOI in `citations.json` was resolved through Crossref or OpenAlex in this run; authors, title, venue and year agree with the entries. C-001 volume 44, pages 622-628 and C-002 volume 130, page 1020 confirmed from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 1.44e12 m^-2 | 1.437e12 | eps0 x 1.056 x 32 / (e x 1.3e-3) | yes |
| C-01 | 2.82e12 m^-2 | 2.820e12 | eps0 x 1.244 x 32 / (e x 0.78e-3) | yes |
| A-05 | 0.214 pF | 0.2141 | 164.674 x 13e-6 / 10e-3 | yes |
| C-04 | 0.420 pF, 255 uV | 0.4202 pF, 255.0 uV | 0.214 x 1.244/1.056 x 1.3/0.78; 10 mV x 10 x 0.42/164.674 | yes |
| D-04 | 1.45, 38.7 mbar | 1.452, 38.73 | 10^(3.7564 - 95.599/(T - 1.503)) bar | yes |
| D-01(i) | 1.09 MOhm | 1.091e6 | sqrt(255/45 - 1)/(2 pi x 750e3 x 0.42e-12) | yes |
| D-01(ii) | Vy ~ -92 uV | -92.3 | -V0 wCR/(1+(wCR)^2), wCR = 2.34 | yes |
| D-01(iii) | 0.65, 0.33 uV | 0.649, 0.332 | 255/(1+(wC R)^2) at 10, 14 MOhm | yes |
| B-07 | ~1.2 mV cross-talk | 1.215 mV | 10 mV x 10 x 2.0/164.674 | yes |
| E-04 | 94.5 m^2/Vs | 94.45 | 1/(e x 5.6e10 x 1.18e6) | yes |
| E-06 | 0.57 m^2/Vs | 0.568 | 0.29/(e x 2.7e12 x 1.18e6) | yes |
| E-02 | 1.62e10 m^-2 | 1.624e10 | 5.6e10 x 0.29 | yes |
| D-05 | 0.120-0.127 A; A ratio 9-10x | 0.1201-0.1270 A; 10.0, 8.95 | 0.227, 0.24 x 0.5292 A; (0.38/as)^2 | yes |
| A-04 | mu_He 47 and 1.1 m^2/Vs | 47.5, 1.12 | 8eb/(3 pi hbar A nG), Eq. 4 at 1.17, 2.17 K | yes |
| Group D (neon) | mu_vap(20 K) ~9.6 m^2/Vs (mu^-1 ~0.10) | 9.62 | same formula with P(20 K)/(kB T) | yes (matches Fig. 5 inset range) |
| Topic 4 | 0.81 /K | 0.809 | B ln10/(T + C)^2 at 18 K | yes |
| A-09, B-06 | 3e-4, 6e-3 | 3.2e-4, 5.9e-3 | ((eps-1)/eps) x Delta rho/rho | yes |
| E-01 | R(mu^-1 = 0.1) = 12.3 MOhm | 12.3 | 1.18 + 0.1/(e x 5.6e10) / 1e6 | yes |

## 3. Quotations

All 43 claim texts were compared programmatically with the PDF text (pdftotext, ligatures normalised) as six-word windows; all matched except where the PDF text has mathematical typesetting (C-04, D-05, E-04), which were checked against the page images and are verbatim up to plain-text transcription of symbols and sub/superscripts. Locations were checked against the page images. Quotations from the paper inside blocks ("impossible to make any definite conclusion", "can not be excluded even at high temperatures up to 20 K", "A possible reason", "further improvements of the experimental methods are necessary to confirm the results") were checked verbatim.

## 4. Consistency

A script compared verdict, severity and confidence for every claim between the `03_scrutiny` blocks, `claims.json` and Appendix A of `06_synthesis.md`: no differences. All 43 registry claims have a scrutiny block.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01 / M1 | Eq. 5 was validated on helium, and the paper states openly that the model fails on neon and that R is extracted "nevertheless". | yes, in D-01 and Topic 1: the helium validation is credited; the issue is that the neon regime differs and V0 is not measured | none |
| D-03 | The temperature dependence is not fitted; agreement of a fixed activation shape over a factor 10 in R is strong evidence. | yes, in D-03 (credited as a genuine shape test; verdict Partially Supported because what is measured is conditional on Eq. 5 and shown for one sample) | none |
| D-05 / M3 | The relevant quantity is the momentum-transfer cross section at thermal energies, which for neon exceeds 4 pi as^2 at zero energy; 0.38 A may be an effective value. | yes, in D-05 Alternatives; but the paper writes A = 4 pi as^2 and calls 0.38 A "the scattering length", which the opened sources contradict. Confidence kept at Medium because the effective cross section at 1-2 meV was not checked | none |
| D-06 | The inset is visibly linear. | yes: linearity granted; the issue is the unstated uncertainty and the paper's own caveat about T-dependent RS | none |
| D-07 | Weak T dependence at low T is the textbook signature of roughness scattering [7, 14, 22]. | yes: granted as consistent; plateau level is set by V0/Vx so an artefact is not excluded | none |
| D-08 | The deviation is seen in all samples ("Other samples ... showed a similar behavior"). | yes: noted as asserted without data | none |
| E-01 | Fit values reproduce the inset. | yes: recomputed and confirmed; Partially Supported because of missing uncertainty and A | none |
| E-02 / M4 | A lower cross section would make the density even lower, so the headline "two orders lower" is conservative. | yes, in E-02 Literature: direction survives, magnitude does not; verdict Partially Supported, not lower | none |
| E-04 | Same as above: mu would be even higher. | yes, in E-04 | none |
| E-05 | Earlier works report <= 10 m^2/Vs; 41-94 exceeds that by any reading. | yes: the paper's own E-06 shows that with the earlier works' density assumption its mobility would be ~0.6 m^2/Vs | none |
| C-06 | Several models are "conventional", and none are known to give such a small quadrature. | partly: review notes the Bessel model was not tried; verdict kept Partially Supported | none |
| F-04 | The abstract only says "suggest". | yes: "suggest" is reflected in Partially Supported rather than Unsupported | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Methods Topic 4 stated d ln P/dT ~0.83 /K and an 18% change | recomputed 0.81 /K, ~16% | 05_methods.md, 06_synthesis.md | none | no |
| 2 | Synthesis citation-verification paragraph miscounted confirmed/unverified sources (5/14) | corrected to 6/13 | 06_synthesis.md | none | no |
| 3 | C-002 quotation contained a transcription of TeX markup | quotation trimmed to plain text from the abstract | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found to be in error; unverified sources are labelled as such where used).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (NIST Antoine coefficients): D-04 and the vapour-density input to D-03.
- C-007 (density variation of solid neon): B-06 comparison.
- C-008 (He thermal expansion): A-09.
- C-009, C-013, C-014, C-015, C-016 (prior mobilities on solid substrates): E-05 benchmark "<= 10 m^2/Vs", taken from the paper.
- C-010, C-011, C-012: ad hoc checklist benchmarks P-32, P-33 (unverified judgement).
- C-017, C-018: record mismatches in the reference list only.
