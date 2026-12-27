# Sources brought in by the review

Phase 4 asks for every source a Major finding rests on to be opened and recorded. Three sources introduced by this review, not cited by the paper, support Major findings or checklist benchmarks. Each was read at abstract level in this run; each is used only for the general point its abstract states.

## C-001: Bowles, Ahmed and Schuld, "Better than classical? The subtle art of benchmarking quantum machine learning models", arXiv:2403.07059

- Access: abstract (arXiv API, v2). URL: https://arxiv.org/abs/2403.07059
- Reports: 12 QML models on 6 binary classification tasks (160 datasets); out-of-the-box classical models outperform the quantum classifiers; removing entanglement often gives as good or better performance.
- Quotation: "We find that overall, out-of-the-box classical machine learning models outperform the quantum classifiers." (abstract)
- Used for: P-24 benchmark; the expectation of classical baselines and entanglement ablations in A-11, B-05, E-10, F-06, F-08.
- Alignment: classification, not regression; small tasks; simulation, not hardware. It shows why a classical baseline is expected, not what this paper's baseline would show.
- Citation verdict (for the use made of it here): Supports in part (different task type; the point used is general).

## C-002: McCusker et al., "Rietveld refinement guidelines", J. Appl. Cryst. 32, 36–50 (1999), doi:10.1107/S0021889898009856

- Access: abstract (Crossref record). URL: https://api.crossref.org/works/10.1107/S0021889898009856
- Reports: IUCr guidelines covering background, peak shape, profile and structural parameters, e.s.d.'s and interpretation of R values.
- Quotation: "The topics covered include … (viii) calculation of e.s.d.'s, (ix) interpretation of R values" (abstract)
- Used for: P-28 benchmark; F-03 and A-14 (what a reference refinement should report).
- Citation verdict: Supports (the guidelines cover the items the review says are missing).

## C-008: Plesch and Brukner, "Quantum-state preparation with universal gate decompositions", PRA 83, 032302 (2011), arXiv:1003.5760

- Access: abstract (arXiv API, v2). URL: https://arxiv.org/abs/1003.5760
- Reports: a state-preparation scheme for arbitrary n-qubit states using ≈ 23/24 · 2ⁿ CNOTs in leading order for even n.
- Quotation: "It also reduces the total number of CNOT gates from 2^n to 23/24 2^n in the leading order for even number of qubits." (abstract)
- Used for: P-25 benchmark; F-02 noise-budget estimate (≈ 61 CNOTs for n = 6 before routing).
- Alignment: arbitrary complex states; a real-amplitude state may need fewer gates, so ≈ 61 is an upper-order estimate, not the paper's count.
- Citation verdict: Supports in part (gives the scale of the encoding cost; the paper's actual circuit is unreported).
