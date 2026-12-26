# Reference [24]: Maurer et al., PNAS 122, e2515704122 (2025)

**Why it is on the reading list.** High priority: model, band data and density spread.

## 1. Record

Record check: matches
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2407.07676 (v2, with its supplement); published main text read in Phase 7 at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12745787/fullTextXML (an earlier fetch from the PMC page returned an error page). Published SI not opened.
Version read: arXiv:2407.07676v2 and the published main text

## 3. What the source reports

- System, material or population: human RBCs in Percoll gradients
- Method: continuum model and centrifugation of pre-formed linear gradients
- Conditions or regime: 2000 g, 30 min for linear gradients; hematocrit series designed over 8 mg/mL, meniscus 5 cm; simulation drag 8.97e-8 kg/s, sigma_rho 4 mg/cm^3
- Main results: bands above a critical hematocrit; model reproduces them with a fitted interaction amplitude
- Limitations its authors state: the interaction is assumed, not measured

Supporting quotation (within the rubric's limit): "there is currently no reference measurement to quantify the relationship between its concentration and the RBC aggregation force or energy" (preprint supplement)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2-3, Eq. 1 | model and band data; assumed interaction | E-03, D-05 |
| p. 8 | sigma_rho = 4 kg/m^3 | D-04 |
| SI S1(vi) | earlier kernel moments | D-01 |

## 5. Alignment

- Same system: yes. Same regime: the protocol spins 30 min, not the 60 min used in D-10 for the comparison; the published text prints its simulated gradient as 1.6 g (mL cm)^-1, evidently mg (160 kg/m^4), near the present solver's 134; the hematocrit series (8 mg/mL over 5 cm) agrees.
- Same quantity: yes. Theory and experiment treated correctly. No null result.

## 6. Citation verdict

Supports for the statements on the earlier model and sigma_rho.

## 7. Consequence

D-03 and D-10 use its gradient and spin time.

Citation id in the citations table: C-001
