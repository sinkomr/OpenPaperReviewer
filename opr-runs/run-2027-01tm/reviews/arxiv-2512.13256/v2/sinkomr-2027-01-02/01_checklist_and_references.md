# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven; none dropped. Ad hoc items were written for two techniques that carry the headline: two-terminal helical quantum Hall edge transport (P-1 to P-4, P-9, P-12, P-13) and gate-defined edge-state junctions with contact and edge-network modelling (P-5 to P-8). The simulations share P-7.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Is edge conduction separated from bulk conduction (non-local or Corbino measurement)? Benchmark [C-001], [C-004] | ad hoc | Figs. 2, 3 |
| P-2 | Is the gating shown to be linear and free of hysteresis? | C-PROCESSING, C-EVIDENCE | p. 3 |
| P-3 | Is each resistance value given with an uncertainty and the window it was read over? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are plateaus tested against temperature, length and contact configuration? Benchmark [C-001] | ad hoc | Figs. 2, S2 |
| P-5 | Do junction plateaus reach the predicted values, and do those values discriminate between limits of the model? Benchmark [C-003] | ad hoc | Figs. 3, S3 |
| P-6 | Are junction plateaus followed against field or temperature, and is the equilibration regime justified? Benchmark [C-003] | ad hoc | Fig. 3 |
| P-7 | Are models fitted to the data with all parameters stated, and do they reproduce them? | C-CONSISTENCY | Methods, SI |
| P-8 | Is contact doping measured? Benchmark [C-009] | ad hoc | Fig. 4 |
| P-9 | Is there a control that varies one factor (spacer, contact width, doping) at a time? | C-CONTROLS | Figs. 2, 4, 5 |
| P-10 | Do quoted conditions and derived numbers agree with each other and with Table I? | C-CONSISTENCY | text, SI |
| P-11 | Is the number of devices made and measured, and of those quantized, stated? | C-STATISTICS | SI |
| P-12 | Are novelty claims set against prior junction experiments? | C-EVIDENCE | Abstract, p. 5 |
| P-13 | Is each prospective capability backed by a measurement? | C-EVIDENCE | Abstract, Conclusion |
| P-14 | Are data and code available? | C-AVAILABILITY | whole paper |

## Part B: Reference triage

Record lookup (verify_citations.py, Crossref) on 56 references: all matched on first author and year; titles matched for all but [55], whose registered title contains markup and agrees by hand. No correction or retraction notice was reported. [34] is a private communication (not checkable).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [21] Veyrat 2020 | main outside support for screening-induced QHTI | pp. 2-4 | matches | high |
| [22] Coissard 2022 | identification of the insulating phase | pp. 3-4 | matches | high |
| [38] Amet 2014 | basis of the equilibration model | Fig. 3, Methods | matches | high |
| [17] Wei 2025 | stated theoretical support for the mechanism | pp. 3-4 | matches | medium |
| [19] Young 2014 | helical counting, moiré | pp. 2-3, SI | matches | medium |
| [35] König 2007 | 3/2 counting | p. 3 | matches | medium |
| [50] Domaretskiy 2025 | independent confirmation | p. 7 | matches | medium |
| [49] Kane and Fisher 1995 | contact equilibration | p. 6 | matches | medium |

Background, low priority (records match): [1]-[16], [18], [20], [23]-[33], [36], [37], [39]-[48], [51]-[57]. [34]: private communication, used for one of the stated drawbacks of SrTiO3.

- Incomplete or placeholder citations: none. [34] cannot be checked by a reader.
- Mis-pointed internal reference: p. 5 points to SI Fig. S3 for the insulating device, which is Fig. S4.
- Relevant uncited work: Calvo et al., arXiv:1702.08561 [C-007] (gate-defined junctions between helical and quantum Hall regimes); Sanchez-Yamagishi et al., arXiv:1602.06815 [C-009] (contact doping in a graphene helical system; Cr/Au p-doping).
