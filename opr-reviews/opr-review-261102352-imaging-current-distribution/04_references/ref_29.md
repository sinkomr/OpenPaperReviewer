# Reference [29]: Clement, Sethna and Nowack, Reconstruction of current densities from magnetic images by Bayesian inference, arXiv:1910.12929 (2019)

**Why it is on the reading list.** Medium priority: basis of the reconstruction (A-03).

## 1. Record

Record check: matches (arXiv:1910.12929; v2 dated 2021).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v2). Read at: https://arxiv.org/abs/1910.12929

## 3. What the source reports

- Method: Bayesian current reconstruction with priors penalizing unphysical features; an empirical way to choose the prior strength; tests on numerically generated images; open-source package pysquid.
- Limitations its authors state: choice of prior strength is challenging; reconstruction is ill-posed with noise and finite height.

Supporting quotation: "A challenging aspect of imposing a prior is choosing the optimal strength. We describe an empirical way to determine the appropriate strength of the prior." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p2 (|j|29,30), S5 Eq. S1 | Reconstruction framework | A-03 |

## 5. Alignment

- Same quantity? Yes. The paper's regularizer (second derivatives of g, Eq. S3) is one of the source's options. The paper does not state σ or how it was chosen, which the source identifies as the delicate step.

## 6. Citation verdict

Supports: the framework is as cited.

## 7. Consequence

None; the missing σ is recorded under A-03 and Methods Topic 3.

Citation id in the citations table: C-008
