# 01 Checklist and reference triage

## Part A: Checklist

Techniques used: (i) mid-IR pump, mid-IR field-resolved probe; (ii) depth-profile reconstruction of THz pump-probe conductivity; (iii) two-fluid and power-law/saturation model fitting. Ad hoc items are written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to rewrite? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted and plotted quantities carry uncertainties, propagated into exponents, R², superfluid densities? | C-UNCERTAINTY | Figs 2–4, S1–S3 |
| P-3 | Is there a comparison where the effect should be absent (low fluence, below-resonance pump)? | C-CONTROLS | Figs 3, 4 |
| P-4 | Are the alternatives (saturating profile, field-linear profile, narrow Drude) tested in the conductivity itself? | C-CONTROLS | Fig. 4, S1 |
| P-5 | Is each processing step described, and do results survive other choices (profile, pump frequency window)? | C-PROCESSING | S2, S3 |
| P-6 | Is the evidence proportionate to the tier-3 superconductivity statement, and do conclusions match results? | C-EVIDENCE | abstract, p. 5–6 |
| P-7 | Do values, figure labels and descriptions agree across text, figures, supplement and Ref. [8]? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers (exponents, δ, R, absorbed fluence) be recomputed from what is plotted? | C-CONSISTENCY | Figs 2–4, S2 |
| P-9 | How many repeats or samples lie behind each result? | C-STATISTICS | Figs 2–4 |
| P-10 | Is the depth profile used to extract the mid-IR constants themselves stated? | ad hoc (Dodge et al., PRL 130, 146002) | S2 |
| P-11 | Does the reconstructed conductivity depend on the assumed nonlinear depth profile, and is that shown? | ad hoc (Dodge et al.) | p. 5, Fig. 4 |
| P-12 | Is the pump bandwidth and duration given, and are δ and R averaged over it? | ad hoc (Liu et al., PRX 10, 011053) | Figs 2, 3 |
| P-13 | Are probe and pump spot sizes and geometry accounted for in the fluence? | ad hoc (Liu et al.) | S1 |
| P-14 | Does the two-fluid fit describe σ1 and σ2 jointly within the data scatter, with parameters given? | ad hoc (Ribak et al., PRB 107, 104508) | Fig. 4 |

Card items dropped as not applicable: randomization and blinding (C-CONTROLS 2), duplicated-image check beyond reading the plots (no images of samples).

## Part B: Reference triage

The paper prints no DOIs; identifiers below were found by the reviewer. Record checks used `verify_citations.py`.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Liu et al. 2020 | source of the THz data, comparison curve "Ref [8]" | p. 3, Fig. 4 | matches | none found | high |
| [15] Dodge et al. 2023 | saturation model tested | p. 2, 5, S3 | matches | none found | high |
| [7] Ribak et al. 2023 | superfluid-like response; acquisition scheme | p. 1–5 | matches | none found | medium |
| [23] Homes et al., Can. J. Phys. 1995 | equilibrium r0; Fano description | p. 3, S2 | matches | none found | high |
| [24] Homes et al., Physica C 1995 | equilibrium r0 | p. 3, S2 | matches (10.1016/0921-4534(95)00579-x) | an erratum exists: Physica C 432, 316 (2005), doi:10.1016/j.physc.2005.10.016; not cited | high |
| [5] Hu et al. 2014; [6] Kaiser et al. 2014 | prior superconducting-like response | p. 1, 5 | matches | none found | medium |
| [9] Rosenberg et al. 2025 | prior response | p. 1, 3 | preprint arXiv:2505.00514 read; the journal record could not be resolved by the reviewer | — | medium |

Background, low priority: [1], [18], [22] and supplement [1] match their records; [2]–[4], [10]–[14], [16], [17], [19]–[21] have no identifier printed and were not checked.

Incomplete citations: [25] is "See Supplemental Material". Ref. [4] is printed with "Non-equlibrium".

Uncited work a reader would expect:
- M. Buzzi et al., arXiv:2303.10169 (the group's comment on Ref. [15], comparing linear, square-root and saturation reconstructions of K3C60): it shows the comparison this paper omits for YBCO.
- K. Katsumi et al., arXiv:2209.01633: reports a 1/ω-like σ2 after near-IR pumping of YBCO without the third-harmonic signature of a condensate; relevant to reading 1/ω as superconductivity.
