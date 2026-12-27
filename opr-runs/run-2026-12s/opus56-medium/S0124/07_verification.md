# Verification log

Done in a fresh context: yes
Web access: yes (arXiv, Crossref and OpenAlex; publisher sites largely blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 (1999) | metadata | could not open | — | keep as unverified; no verdict rests on it |
| C-012 | Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) | metadata | could not open | — | keep as unverified; no verdict rests on it |
| C-013 | Singh and Senthil Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) | metadata | could not open | — | entry was missing; added as unverified, and the sentence in C-04 reduced to what the record and Eq. 2 show |

Valid: C-001, C-002, C-004 to C-010 (9 sources). The number C-003 is not used.

- **C-009.** The lookup mismatch was the year: the reference gives the journal version (2020), the identifier pointed to the arXiv copy (2021). Crossref confirms ACS Appl. Mater. Interfaces 12, 39926-39934 (2020), and the arXiv copy prints the same DOI. The identifier is now that DOI; the reference was right.
- **C-007.** The arXiv record carries the v1 title; the reference gives the title printed on v2, which is the version read. Kept, with a note.
- **Opened again in this phase.** The passages used from C-005 to C-009 (full text), and the abstracts of C-001, C-002, C-004 and C-010.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, I-1 | bottom layer 60% of the moment; −0.2 M_S after it reverses | 60%; −0.20 | 3.25/5.40; (2.15 − 3.25)/5.40 | yes |
| E-06, D-05 | 4 nm loop: one smooth reversal, crossings −1.09 and +1.15 kOe | same shape; mean 1.13 kOe if the scale is set by Table 1 | 600 dpi crop of Fig. 6a | yes |
| E-06 (added) | Néel coupling field about 10-70 Oe | 11-17 Oe (h = 0.5 nm), 45-68 Oe (h = 1 nm) | (π²/√2)(h²/λ)μ₀M² exp(−2π√2 t/λ)/(M t_Co), λ = 10 nm, t = 5 nm, M = 1422 emu/cc, t_Co = 3.25 and 2.15 nm | new |
| C-04 | M_0 1420, δ 0.769 from Table 1 | 300 K, 4 nm point from Fig. 7c: 1422 and 0.772; Table 1, 175 K: 1434 and 0.757 | least-squares line of M_S·t_Co against t_Co | inputs misdescribed; corrected |
| C-04, I-3 | 3.1 nm per stack | 3.0-3.1 nm | 4 × 0.757 = 3.03; 4 × 0.77 = 3.08 | yes |
| C-05, I-3 | 2.4, 3.1, 3.9, 2.4 nm | 2.43, 3.14, 3.89, 2.38 nm | 2t_Co(1 − M_S/1422) | yes |
| C-05 | 960 and 1114 emu/cc predicted | 960 and 1114 | 1422(1 − 2.6/2t_Co) | yes |
| C-06 | asymmetry 0.6 nm or reversed; 0.7 nm with the Si/Co loss | 0.56, −0.19; 0.67 nm | 1.1 − (3.14 − 2.6); 1.1 − (3.89 − 2.6); 1.1 − 2.1 × 0.2035 | yes |
| A-05 | oxidation adds 0.9 nm | 0.9 nm | 2.0 − 1.1 | yes |
| B-03 | 1.96 nm oxide, 1.11 nm Co; 1.44; 2.45 | 1.957, 1.112; 1.445; 2.446 | λ ln(1 + r × 70/30) | yes |
| D-05 | lower step 49 ± 3% | 49.5% | crop of Fig. 9b: (968 − 818)/(968 − 665) px | yes |
| D-06 | separations 30 and 65 K | 30 and 65 K | 236 − 206; 246 − 181 | yes |
| E-07, I-5 | 25 and 13 Oe; 14 and 7 from 3.5 and 7 | 24.9 and 12.7; 13.7 and 6.9 | 48 × 2.15/4.15, 48 × 2.15/8.15; 48/3.5, 48/7 | yes |
| D-04 (other) | crossings 241 and 235 K | 242 and 234 K | logarithmic interpolation, 175 to 250 K | yes |
| C-02 (other) | M_0 1420-1430 | 1422-1431 | as for C-04, 300 K | yes; range restated |
| C-03 (other) | scatter about 0.4 nm | 0.40-0.47 nm | largest residual/M_0 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text by script: 33 exact, 1 (E-07) apart from symbols, 5 not found (A-08, B-01, B-04, B-05, D-01). Those six were read by hand on pp. 4 and 9-10 and are verbatim; column interleaving and a page break defeat the match. Other quotations in phases 0, 1, 3, 5 and 6 were matched the same way; the few not found (E-05, E-09, the Fig. 12 label, the data statement) were read by hand and are verbatim. The page numbers of the quotations behind Critical and Major findings were checked and are right.

## 4. Consistency

The scrutiny blocks, the synthesis table and `claims.json` agree on verdict, severity and confidence for all 39 claims. `claims.json` was rebuilt from the registry and the blocks. Counts: 17 Supported, 7 Partially Supported, 10 Unsupported, 5 Contradicted; 3 Critical, 9 Major, 9 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The layers may be coupled magnetostatically (p. 4), or reverse gradually and overlap, so the pinned top layer shapes the whole loop; the attribution is called tentative (p. 8). | no for the first two; yes for the third | answered with evidence: size of Néel coupling, and the moment count at M = 0. Critical stands, since the abstract and conclusion drop the caution | — |
| D-07 | The paper names growth on Si against Ir as a second difference (p. 8) and recommends capped references (p. 10). | yes, in the block and I-2 | none; title, abstract and conclusion ignore the caveat | — |
| F-01 | The last paragraph says "can create" (p. 10). | yes | none; the abstract says "produces" | — |
| C-06 | The 1.1 nm is an estimate from XPS, and the Si/Co assumption is stated (p. 4). | yes | none; the conclusion states the difference as a result | — |
| C-04 | The caption of Fig. 7b says the fits used t_ox = 1.1 nm. | yes: that would give δ of about 1.0 nm | inputs of the refit corrected | — |
| C-05 | "Nearly constant" is loose, and the 2 and 10 nm stacks agree. | yes: the other two lack 3.1 and 3.9 nm | none | — |
| B-05 | It is presented as an assumption (p. 4). | yes: the paper says it is tested, and the test cannot do so | none | — |
| A-08 | "We take as sharp" is open about it (p. 4). | yes | none; the asymmetry in the conclusion depends on it without saying so | — |
| A-05 | The wording is "may be", and the deviation is reported (p. 3). | yes: size of the oxide's share | none; later sections use nominal thickness without the caveat | — |
| D-05 | Two decoupled layers of comparable moment are the natural reading, and the step assignment is left open (p. 9). | yes | none; the abstract states layer switching as a result | — |
| D-06 | Only the number of steps is claimed, with a stated condition on step width (p. 8). | no | answered with evidence: the condition restates the observation | — |
| E-07 | With 25 and 13 Oe the shifts would still be near the field offset (p. 10). | yes: neither confirmed nor excluded | none; the dilution statement loses its quantitative support | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 paired the journal reference with the arXiv identifier | journal DOI as identifier; arXiv copy in the note | citations.json | E-09 | no |
| 2 | Ref. [14] was described without an entry in the citations table and without having been read | C-013 added as unverified; sentence reworded; listed among sources not read | group_C, 06, citations.json | C-04 | no |
| 3 | The refit in C-04 was said to use Table 1 and gave rounded values | inputs and values stated for 300 K and 175 K | group_C | C-04, C-02 | no |
| 4 | E-06 did not answer residual coupling or overlapping reversal | both answered; the estimate's assumption stated in the limits | group_E, 06 | E-06 | no |
| 5 | D-06 did not answer the step-width condition | one sentence added | group_D | D-06 | no |
| 6 | C-007 title differs from the arXiv record | note added | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (basics of exchange bias, reference check only), C-012 (Co 2p assignment, mentioned in B-04) and C-013 (origin of the dead-layer equation, mentioned in C-04). No verdict rests on any of them.
