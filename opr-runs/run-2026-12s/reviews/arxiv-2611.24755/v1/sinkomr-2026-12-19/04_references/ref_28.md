# Reference [28]: Jones, Haran, Caffo, Neath, Fixed-Width Output Analysis for Markov Chain Monte Carlo, J. Am. Stat. Assoc. 101, 1537 (2006)

**Why it is on the reading list.** Basis of the stopping rule (B-03).

## 1. Record

Record check: matches. Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv version math/0601446). Read at: https://arxiv.org/pdf/math/0601446 (introduction and abstract passages on termination).

## 3. What the source reports

- System: MCMC output analysis.
- Method: terminate a simulation when the half-width of a confidence interval built from a Monte Carlo standard error falls below a set value (fixed-width methods), with a minimum run length.
- Main results: conditions for the CLT and for consistent MCSE estimators for the Markov chain; sequential fixed-width termination is valid under those conditions.
- Limitations its authors state: "none of the diagnostics of which we are aware explicitly address how well" the sample mean estimates the expectation (diagnostics of convergence in general).

Supporting quotation: "An alternative is to calculate a Monte Carlo standard error and use it to terminate the simulation when the width of a confidence interval falls below a specified value."

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 11: "Strict sampling success uses Monte Carlo standard errors (MCSE) of the GSD [28]" | MCSE-based sampling precision criterion | B-03 |

## 5. Alignment

Same use: a precision-based stopping rule for expectations of a function of the chain (here the histogram bars). The source concerns precision of an estimate, not detection of unexplored modes, so it does not substitute for a between-chain diagnostic.

## 6. Citation verdict

Supports.

## 7. Consequence

None.

Citation id in the citations table: C-005
