# Reference [18]: Fazel et al., Bayesian Multiple Emitter Fitting using Reversible Jump Markov Chain Monte Carlo, Sci. Rep. 9, 13791 (2019)

**Why it is on the reading list.** Main outside support for the method (B-01, B-02, headline B-02, tier 2) and the source of the "prior calibrated on preliminary experiments" statement of p. 7.

## 1. Record

Record check: matches. Notices on the source: none found.

## 2. Access

Level reached: full text (open access article HTML). Read at: https://www.nature.com/articles/s41598-019-50232-x

## 3. What the source reports

- System, material or population: single-molecule localization microscopy images with overlapping emitters.
- Method: BAMF, a Bayesian multiple-emitter fitting algorithm using RJMCMC, with a separate estimation step for the intensity prior and spatial density; MCMC afterwards for uncertainties.
- Conditions or regime: synthetic data against FALCON, SRRF and single-emitter fitting; experimental dSTORM and DNA-PAINT data.
- Main results: outperforms the other fitting models quantitatively on synthetic data; "can take advantage of any prior information, such as emitter intensity and density."
- Limitations its authors state: "BAMF is somewhat computationally intensive"; about 8 hours for 12,000 frames of 128 × 128 pixels on a 3.64 GHz CPU.

Supporting quotation: "(2) estimation of the intensity prior" (list of the algorithm's steps, Fig. 1a description).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2, 7, 10: Bayesian multi-emitter analysis with RJMCMC; intensity prior from "preliminary experiments with well-resolved peaks" | Method basis; priors calibrated separately | B-01, B-02 |

## 5. Alignment

- Same system? No (fluorescence emitters vs diffraction spots), which the paper acknowledges by adapting the approach.
- Same quantity? Emitter intensity versus integrated spot intensity.
- Does the source report the opposite? No. It has a separate prior-estimation step, consistent with the paper's description, and reports a computing cost that the paper does not report for its own method.

## 6. Citation verdict

Supports.

## 7. Consequence

None to verdicts; the computing-cost report is used in E-03 and F-01.

Citation id in the citations table: C-004
