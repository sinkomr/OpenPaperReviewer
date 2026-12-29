# Checklist and reference triage

All seven core cards retained. No user concerns. Growth and sample conditioning use core checks. Additional questions address Josephson STM, atomic spectroscopy and continuum BdG modelling. Benchmarks below identify comparison methods, with access recorded in the source ledger. Treat any unresolved benchmark as unverified judgement.

|Item|Source|Question|Where|
|---|---|---|---|
|P-1|C-AVAILABILITY §1|Are primary data retrievable?|pp.16–17|
|P-2|C-AVAILABILITY §2|Can analysis and calculations be reimplemented?|pp.16–17|
|P-3|C-UNCERTAINTY §1|Are energy and node errors given?|Figs.1–2|
|P-4|C-UNCERTAINTY §2|Are errors carried into fits and assignments?|Figs.1–2|
|P-5|C-UNCERTAINTY §3|Are tip and scale calibrations documented?|Figs.1–2|
|P-6|C-CONTROLS §1|Is a negative sample tested?|Figs.1–3|
|P-7|C-CONTROLS §2|Are position and field choices protected from expectation?|Figs.1–3|
|P-8|C-CONTROLS §3|Do tests separate apparatus and sample alternatives?|Figs.1–3|
|P-9|C-PROCESSING §1|Are filters, fits and normalization specified?|Figs.1–3|
|P-10|C-PROCESSING §2|Are raw measurements accessible?|Figs.1–3|
|P-11|C-PROCESSING §3|Do features survive processing changes?|Figs.1–3|
|P-12|C-EVIDENCE §1|Do tier 3 inferences exclude ordinary alternatives?|pp.1–7|
|P-13|C-EVIDENCE §2|Are measurements independent across techniques?|pp.1–7|
|P-14|C-EVIDENCE §3|Do conclusions track observations?|pp.1–7|
|P-15|C-EVIDENCE §4|Are magnitudes physically possible?|pp.1–7|
|P-16|C-CONSISTENCY §1|Do conditions and values agree across listing and PDF?|Figs.1–4 and Methods|
|P-17|C-CONSISTENCY §2|Can conductances and scales be recomputed?|Figs.1–4 and Methods|
|P-18|C-CONSISTENCY §3|Do axes and captions support the prose?|Figs.1–4 and Methods|
|P-19|C-CONSISTENCY §4|Are distinct acquisitions distinguishable?|Figs.1–4 and Methods|
|P-20|C-STATISTICS §1|What is the independent replication count?|Figs.1–2|
|P-21|C-STATISTICS §2|Are contrasts given with intervals?|Figs.1–2|
|P-22|C-STATISTICS §3|How were examples and stopping chosen?|Figs.1–2|
|P-23|C-STATISTICS §4|Is scatter consistent with noise?|Figs.1–2|
|P-24|ad hoc Josephson STM [13,43]|Do peak, dips and I–V share a phase diffusion scale?|Fig.1|
|P-25|ad hoc Josephson STM [43,44]|Does quadratic scaling distinguish transport channels?|Figs.1–2|
|P-26|ad hoc atomic spectroscopy [19]|Does the contrast survive local junction normalization and height changes?|Fig.2|
|P-27|ad hoc atomic spectroscopy [15]|How is tip symmetry separated from lattice contrast?|Figs.2–4|
|P-28|ad hoc BdG [15]|Are signed continuum projections converted to the measured observable?|pp.15–16|
|P-29|ad hoc BdG [40]|Is the gap stable to folding and spin mixing?|Fig.3b|
|P-30|ad hoc BdG [15]|Are competing states compared with the same tunnelling weights?|p.7|

## Records

An entry for a range applies to each number in that range. Low priority denotes background. [37–39] motivate possibilities in another family. [40] carries the direct material-specific theory. The comparison cited as Supplementary Fig.5 comes from the paper’s own calculation. [46–49] give the candidate context. The numerical fit on p.16 relies on [51–53].

In Phase 1, verify_citations.py ran once on all 53 rows. For title-only lookups I treated the phase record and any identifier I could infer as separate evidence. Only [50] prints an arXiv identifier or DOI. I inferred DOI candidates for the rest and checked failed candidates separately by title or corrected DOI. The initial PRL abbreviation and candidate DOIs for [17,27,29] failed lookup or pointed elsewhere. Those were lookup errors. Corrected identifiers below supersede them. A match indicates work identity, allowing typography, online year and contracted page spans. No attached notices found in retrieved records. Notice coverage was limited for JETP and OpenAlex-only records. Metadata alone leaves content unverified. C-001 through C-053 correspond to printed numbers with leading zeros.

|Ref|Location and use|Role|Priority|Record|Identifier or locator|
|---|---|---|---|---|---|
|1|pp.1–2 phase tests|background|low|matches|doi:10.1016/0031-9163(62)91369-0|
|2|pp.1–2 phase tests|background|low|matches|doi:10.1103/PhysRevLett.71.2134|
|3|pp.1–2 phase tests|background|low|matches|doi:10.1103/PhysRevLett.73.593|
|4|pp.1–2 phase tests|background|low|matches|doi:10.1103/RevModPhys.67.515|
|5|pp.1–2 phase tests|background|low|matches|doi:10.1103/RevModPhys.72.969|
|6|pp.1–2 phase tests|background|low|matches|doi:10.1103/PhysRevLett.85.182|
|7|p.2 symmetry and gap probes|background|low|matches by JETP index|https://www.jetp.ras.ru/cgi-bin/e/index/e/61/4/p843?a=list|
|8|p.2 symmetry and gap probes|background|low|matches|doi:10.1103/RevModPhys.63.239|
|9|p.2 symmetry and gap probes|background|low|matches|doi:10.1103/RevModPhys.75.473|
|10|p.2 symmetry and gap probes|background|low|matches|doi:10.1103/RevModPhys.79.353|
|11|pp.2,3,6,16 STM / pair response|several supports|medium|matches|doi:10.1063/1.122654|
|12|pp.2,3,6,16 STM / pair response|several supports|medium|matches|doi:10.1103/PhysRevB.64.212506|
|13|pp.2,3,6,16 STM / pair response|main spectral precedent|high|matches|doi:10.1103/PhysRevLett.87.097004|
|14|pp.2,3,6,16 STM / pair response|several supports|medium|matches|doi:10.1103/PhysRevB.96.184501|
|15|pp.2,3,6,16 STM / pair response|theoretical basis|high|matches|doi:10.1103/PhysRevB.110.184519|
|16|pp.2–3 imaging precedents|background|low|matches|doi:10.1038/nature17411|
|17|pp.2–3 imaging precedents|background|low|matches|doi:10.1126/science.abd4607|
|18|pp.2–3 imaging precedents|background|low|matches|doi:10.1103/PhysRevLett.101.037002|
|19|pp.2–3 imaging precedents|atomic benchmark|high|matches|doi:10.1103/PhysRevB.93.161115|
|20|pp.2–3 imaging precedents|background|low|matches|doi:10.1038/s41586-019-1408-8|
|21|pp.2–3 imaging precedents|background|low|matches|doi:10.1038/s41563-025-02290-y|
|22|pp.3–4 gaps / registry, pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1088/0256-307X/29/3/037402|
|23|pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1038/ncomms1946|
|24|pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1038/nmat3648|
|25|pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1038/nmat3654|
|26|pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1038/nature13894|
|27|pp.3–4 gaps / registry, pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1038/nphys3450|
|28|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1038/nmat4155|
|29|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1038/nphys3530|
|30|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1103/PhysRevLett.117.117001|
|31|pp.2–3,5,7 FeSe context|background|low|2017 online, cited here by 2018 issue|doi:10.1038/nphys4299|
|32|pp.3–4 gaps / registry, pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1146/annurev-conmatphys-031016-025242|
|33|pp.2–3,5,7 FeSe context|several supports|medium|matches|doi:10.1088/0034-4885/74/12/124508|
|34|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1146/annurev-conmatphys-020911-125055|
|35|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1038/natrevmats.2016.17|
|36|pp.2–3,5,7 FeSe context|background|low|matches|doi:10.1038/s41586-021-04073-2|
|37|pp.3,5,15 pocket argument|comparison|medium|matches|doi:10.1103/PhysRevB.84.024529|
|38|pp.3,5,15 pocket argument|comparison|medium|matches|doi:10.1103/PhysRevB.83.100515|
|39|pp.3,5,15 pocket argument|comparison|medium|matches|doi:10.1209/0295-5075/93/57003|
|40|pp.3,5,15 pocket argument|main theory|high|matches|doi:10.1103/PhysRevLett.119.267001|
|41|pp.3–4 gaps and registry|several supports|medium|matches by title, volume 136, 066502 verified by OpenAlex|doi:10.1103/f3w1-rn6p|
|42|p.4 finite bias|sole spectral citation|medium|matches|doi:10.1103/PhysRevB.74.132501|
|43|p.4 diffusion|theoretical basis|high|English edition checked through p.1276|https://www.jetp.ras.ru/cgi-bin/e/index/e/28/6/p1272?a=list|
|44|p.4 Andreev scaling|theoretical basis|high|matches|doi:10.1103/PhysRevB.54.7366|
|45|p.4 registry|several supports|medium|matches|doi:10.1021/acs.nanolett.6b01163|
|46|p.7 candidate classes|several supports for taxonomy|medium|matches|doi:10.1103/PhysRevX.1.011009|
|47|p.7 candidate classes|several supports for taxonomy|medium|matches|doi:10.1103/PhysRevB.83.140512|
|48|p.7 candidate classes|several supports for taxonomy|medium|matches|doi:10.1038/ncomms3783|
|49|p.7 candidate classes|several supports for taxonomy|medium|matches|doi:10.1103/PhysRevB.92.224514|
|50|pp.15–16 minimal band|method basis|high|matches|arXiv:2510.15788|
|51|pp.15–16 bilayer|method basis|high|matches|doi:10.1103/PhysRevResearch.4.013219|
|52|pp.15–16 fit data|source of parameters|high|matches|doi:10.1038/s43246-024-00661-7|
|53|pp.15–16 fit data|source of parameters|high|matches|doi:10.1073/pnas.1211387110|

Low rows collectively serve as background. No dangling reference numbers. The extraction joins 23–26 and drops the dash in [2]'s page span. No specific omitted source independently established at triage.

## Additional reading completed in Phase 4

I checked three further sources in depth because they constrain interpretation. [21] varies transparency on cleaved FeSe, [27] favours a same-sign state in a monolayer and [30] resolves strong angular variation. The latter two test the distinction between a gap magnitude and an inferred sign. No correction or retraction surfaced on these records.

## Source ledger

The ledger links each manuscript number to the copy read. Crossref and OpenAlex provided bibliographic records. Phase 7 recovered both JETP articles, the Josephson paper and the Si et al. preprint abstract. Abstract checks cover the stated context only. The manuscript and its listing appear in 00_extraction.md.

|ID|Identifier|Access point|Access|Status|Supporting text|Scope or version|
|---|---|---|---|---|---|---|
|C-001|doi:10.1016/0031-9163(62)91369-0|https://physics.umd.edu/courses/Phys798C/AnlageSpring22/Josephson-1962-Possible%20New%20Effects.pdf|full_text|confirmed|pairs may tunnel through the barrier|Published article, Maryland scan, p.251. Pair tunnelling.|
|C-002|doi:10.1103/PhysRevLett.71.2134|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.71.2134|abstract|confirmed|From the magnetic flux modulation of YBCO-Pb dc SQUIDs, we determine the spatial anisotropy of the phase of the order parameter|Cuprate SQUID flux modulation, published abstract. Phase 7 checked the abstract for context. The decisive test uses the submitted figures, equations or missing supplement.|
|C-003|doi:10.1103/PhysRevLett.73.593|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.73.593|abstract|confirmed|Spontaneous magnetization of a half magnetic flux quantum|Junction count and half flux. The abstract contrasts the three-junction and two-junction rings.|
|C-004|doi:10.1103/RevModPhys.67.515|https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.67.515|abstract|confirmed|Recently, a new class of experiments has been presented that are sensitive to the phase of the superconducting|review of symmetry · published abstract|
|C-005|doi:10.1103/RevModPhys.72.969|https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.72.969|abstract|confirmed|The recent development of phase-sensitive tests, combined with the refinement of several other symmetry-sensitive techniques, has for the|phase-sensitive review · published abstract|
|C-006|doi:10.1103/PhysRevLett.85.182|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.85.182|abstract|confirmed|This evidence was obtained by observing the half-flux quantum effect, using a scanning SQUID microscope, in $c$-axis-oriented films|electron-doped half flux · published abstract|
|C-007|Sov Phys JETP 61, 843|https://www.jetp.ras.ru/cgi-bin/dn/e_061_04_0843.pdf|full_text|confirmed|whole lines of zeros are possible in singlet pairing|English JETP edition, p.843. Symmetry classification. Used the archive transliteration of the second surname.|
|C-008|doi:10.1103/RevModPhys.63.239|https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.63.239|abstract|confirmed|This article is a review of recent developments in the phenomenological description of unconventional superconductivity.|classification context · published abstract|
|C-009|doi:10.1103/RevModPhys.75.473|https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.75.473|abstract|confirmed|The last decade witnessed significant progress in angle-resolved photoemission spectroscopy (ARPES) and its applications. Today,|ARPES capabilities · published abstract|
|C-010|doi:10.1103/RevModPhys.79.353|https://api.openalex.org/works/https://doi.org/10.1103/RevModPhys.79.353|abstract|confirmed|Tunneling spectroscopy has played a central role in the experimental verification of the microscopic theory|tunnel spectra · published abstract|
|C-011|doi:10.1063/1.122654|https://api.openalex.org/works/https://doi.org/10.1063/1.122654|abstract|confirmed|We report on the study of atomically sharp superconducting tips for scanning tunneling microscopy and|superconducting tips · published abstract|
|C-012|doi:10.1103/PhysRevB.64.212506|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.64.212506|abstract|confirmed|Most important anticipated results of such an experiment include the position-resolved measurement of the superconducting order parameter and|proposal only · published abstract|
|C-013|doi:10.1103/PhysRevLett.87.097004|https://arxiv.org/abs/cond-mat/0103229v1|full_text|confirmed|the Josephson current appears as a peak centered at small finite voltage|arXiv:cond-mat/0103229v1, publisher copy unavailable, open deposit read, ref_13.md|
|C-014|doi:10.1103/PhysRevB.96.184501|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.96.184501|abstract|confirmed|We demonstrate that the spatial oscillations in the superconducting order parameter induced by defects can be spatially imaged|defect theory · published abstract|
|C-015|doi:10.1103/PhysRevB.110.184519|https://arxiv.org/abs/2406.09878v1|full_text|confirmed|changes sign under four-fold rotation|arXiv:2406.09878v1, publisher copy unavailable, open deposit read, ref_15.md|
|C-016|doi:10.1038/nature17411|https://www.nature.com/articles/nature17411|abstract|confirmed|Scanned Josephson tunnelling microscopy is used to image Cooper pair tunnelling from a superconducting microscope|pair imaging · published abstract|
|C-017|doi:10.1126/science.abd4607|https://api.openalex.org/works/https://doi.org/10.1126/science.abd4607|abstract|confirmed|Liu et al. used Josephson tunneling microscopy, modified for the task, to detect PDW in niobium diselenide|publisher summary only, PDW precedent|
|C-018|doi:10.1103/PhysRevLett.101.037002|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevLett.101.037002|abstract|confirmed|A Josephson current is observed with a peak centered at a small finite voltage due to the thermal-fluctuation-dominated|Josephson and quasiparticle current · published abstract|
|C-019|doi:10.1103/PhysRevB.93.161115|https://arxiv.org/abs/1603.04370v1|full_text|confirmed|we find a 10-15% suppression of the critical current|arXiv:1603.04370v1, publisher copy unavailable, open deposit read, ref_19.md|
|C-020|doi:10.1038/s41586-019-1408-8|https://www.nature.com/articles/s41586-019-1408-8|abstract|confirmed|Here we use atomic-resolution Josephson scanning tunnelling microscopy to reveal a strongly inhomogeneous superfluid in the iron-based superconductor|inhomogeneity · published abstract|
|C-021|doi:10.1038/s41563-025-02290-y|https://www.nature.com/articles/s41563-025-02290-y.pdf|full_text|confirmed|the directly measurable quantities are the overall Josephson current and junction resistance|published version, ref_21.md|
|C-022|doi:10.1088/0256-307X/29/3/037402|https://api.openalex.org/works/https://doi.org/10.1088/0256-307X/29/3/037402|abstract|confirmed|A superconducting gap as large as 20 meV and the magnetic field induced vortex state revealed by in|growth and gap scale · published abstract|
|C-023|doi:10.1038/ncomms1946|https://www.nature.com/articles/ncomms1946|abstract|confirmed|consisting only of electron-like pockets near the zone corner without indication of any Fermi surface around the zone centre. Nearly isotropic superconducting gap|electron pockets · published abstract.|
|C-024|doi:10.1038/nmat3648|https://www.nature.com/articles/nmat3648|abstract|confirmed|Using an annealing procedure to control the charge-carrier concentration, the behaviour of an FeSe monolayer deposited on SrTiO3|film context · published abstract|
|C-025|doi:10.1038/nmat3654|https://www.nature.com/articles/nmat3654|abstract|confirmed|we map out the phase diagram of FeSe as a function of lattice constant|film phase diagram · published abstract|
|C-026|doi:10.1038/nature13894|https://www.nature.com/articles/nature13894|abstract|confirmed|High-resolution angle-resolved photoemission spectroscopy reveals bosonic modes in a SrTiO3 substrate coupling to electrons in|interface modes · published abstract|
|C-027|doi:10.1038/nphys3450|https://www.nature.com/articles/nphys3450.pdf|full_text|confirmed|only magnetic impurities can locally induce in-gap states|published version, ref_27.md|
|C-028|doi:10.1038/nmat4155|https://www.nature.com/articles/nmat4155|abstract|confirmed|Here, we report the synthesis of an air-stable material, (Li0.8Fe0.2)OHFeSe|different compound · published abstract.|
|C-029|doi:10.1038/nphys3530|https://www.nature.com/articles/nphys3530|abstract|confirmed|Here, we investigate the high-Tc superconductivity in ultrathin FeSe using an alternative top-down electrochemical etching technique in a|etching · published abstract.|
|C-030|doi:10.1103/PhysRevLett.117.117001|https://arxiv.org/abs/1512.06322v1|full_text|confirmed|The superconducting gap is nodeless but moderately anisotropic|arXiv:1512.06322v1, publisher copy unavailable, open deposit read, ref_30.md|
|C-031|doi:10.1038/nphys4299|https://www.nature.com/articles/nphys4299|abstract|corrected|we show that in LiOH-intercalated FeSe compound the OP does change sign, albeit within the electronic pockets.|Related selenide, published abstract. Used the 2018 issue year for volume 14. Online publication was in 2017. Phase 7 checked the abstract for context. The decisive test uses the submitted figures, equations or missing supplement.|
|C-032|doi:10.1146/annurev-conmatphys-031016-025242|https://api.openalex.org/works/https://doi.org/10.1146/annurev-conmatphys-031016-025242|abstract|confirmed|when a single atomic layer of FeSe is grown on SrTiO3, its Tc can skyrocket by an order|review context · published abstract|
|C-033|doi:10.1088/0034-4885/74/12/124508|https://api.openalex.org/works/https://doi.org/10.1088/0034-4885/74/12/124508|abstract|confirmed|The recently discovered Fe-pnictide and chalcogenide superconductors display low-temperature properties suggesting superconducting gap structures which|gap diversity · published abstract|
|C-034|doi:10.1146/annurev-conmatphys-020911-125055|https://api.openalex.org/works/https://doi.org/10.1146/annurev-conmatphys-020911-125055|abstract|confirmed|I review recent works on the symmetry and the structure of the superconducting gap in|gap classification · published abstract|
|C-035|doi:10.1038/natrevmats.2016.17|https://arxiv.org/abs/1604.03566|abstract|confirmed|Iron pnictides and chalcogenides are materials that have high superconducting transition temperatures.|Author preprint abstract, 12 April 2016. General context only.|
|C-036|doi:10.1038/s41586-021-04073-2|https://www.nature.com/articles/s41586-021-04073-2|abstract|confirmed|In the case of the iron-based superconductors, this includes the different ways in which the presence of multiple|materials overview · published abstract|
|C-037|doi:10.1103/PhysRevB.84.024529|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.84.024529|abstract|confirmed|Yet a more careful analysis shows that it is not possible, given the particular 122 crystallography|122 caveat · published abstract|
|C-038|doi:10.1103/PhysRevB.83.100515|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.83.100515|abstract|confirmed|but without any symmetry-imposed nodes for the given Fermi surface.|theory in K system · published abstract|
|C-039|doi:10.1209/0295-5075/93/57003|https://api.openalex.org/works/https://doi.org/10.1209/0295-5075/93/57003|abstract|confirmed|Our results suggest the leading and subleading pairing symmetries are nodeless dx2−y2 and nodal extended s, respectively|FRG · published abstract|
|C-040|doi:10.1103/PhysRevLett.119.267001|https://arxiv.org/abs/1706.01978v3|full_text|confirmed|the relevant spin-orbit coupling has an energy scale smaller than the superconducting gap|arXiv:1706.01978v3, publisher copy unavailable, open deposit read, ref_40.md|
|C-041|doi:10.1103/f3w1-rn6p|https://api.openalex.org/works/https://doi.org/10.1103/f3w1-rn6p|abstract|confirmed|We observe distinct dual tunneling spectra within the pairing gap energy corresponding to the two sublattices|Published abstract on local spectra. Check whether the two sublattices contribute different contrast.|
|C-042|doi:10.1103/PhysRevB.74.132501|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.74.132501|abstract|confirmed|The temperature dependence and tip-sample distance dependence of the spectra show a pronounced subgap structure|asymmetric junction · published abstract|
|C-043|Sov Phys JETP 28, 1272|https://jetp.ras.ru/cgi-bin/dn/e_028_06_1272.pdf|full_text|corrected|fluctuations result in an anomalous behavior of the Josephson current|English JETP edition, p.1272 and Eq.9 on p.1273. Full PDF via indexed journal copy after direct timeout and unsuccessful arXiv and OpenAlex searches. ref_43.md. Aligned translated title and initials with the English JETP archive.|
|C-044|doi:10.1103/PhysRevB.54.7366|https://arxiv.org/abs/cond-mat/9605023v1|full_text|confirmed|the steps inside the gap are due to the opening of a new Andreev reflection channel|arXiv:cond-mat/9605023v1, publisher copy unavailable, open deposit read, ref_44.md|
|C-045|doi:10.1021/acs.nanolett.6b01163|https://api.openalex.org/works/https://doi.org/10.1021/acs.nanolett.6b01163|abstract|confirmed|We use STM and density functional theory to characterize and identify the dumbbell defects|defect mechanism · published abstract|
|C-046|doi:10.1103/PhysRevX.1.011009|https://journals.aps.org/prx/pdf/10.1103/PhysRevX.1.011009|full_text|confirmed|the s-wave pairing is the leading instability|published text, introduction on electron doping, pairing competition only|
|C-047|doi:10.1103/PhysRevB.83.140512|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.83.140512|abstract|confirmed|orbital fluctuations give rise to the fully gapped|K compound · published abstract.|
|C-048|doi:10.1038/ncomms3783|https://www.nature.com/articles/ncomms3783|abstract|confirmed|to their iron pnictide counterparts. We show that the strong-coupling approach leads to similar pairing amplitudes in these materials|selenide and pnictide comparison · published abstract|
|C-049|doi:10.1103/PhysRevB.92.224514|https://api.openalex.org/works/https://doi.org/10.1103/PhysRevB.92.224514|abstract|confirmed|pairing on incipient bands may be significant and important in several Fe-based materials|incipient pairing · published abstract.|
|C-050|arXiv:2510.15788|https://arxiv.org/abs/2510.15788v1|full_text|confirmed|supporting two Fermi surfaces located close to each other near the M point|arXiv:2510.15788v1, cited preprint, ref_50.md|
|C-051|doi:10.1103/PhysRevResearch.4.013219|https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.4.013219|full_text|confirmed|we focus on the cases of monolayer, AB-stacked bilayer, and ABA-stacked trilayer|published version, ref_51.md|
|C-052|doi:10.1038/s43246-024-00661-7|https://www.nature.com/articles/s43246-024-00661-7.pdf|full_text|confirmed|the bonding and anti-bonding combinations|published version, ref_52.md|
|C-053|doi:10.1073/pnas.1211387110|https://arxiv.org/abs/1212.4087v1|full_text|confirmed|Tight-binding parameters for the two Nb bands|arXiv:1212.4087v1, publisher copy unavailable, open deposit read, ref_53.md|

A confirmed abstract supports only its stated context. References [37–39] on alkali selenides differ in folding and pairing conclusions. [46–49] do not each derive every candidate in p.7. [28,29,31] concern hydroxide, etched or substituted systems. They cannot directly determine this film's order. [42] places an asymmetric feature at a gap difference. Its abstract gives limited support for the specific finite-bias assignment. [41,45] supply sublattice or defect context. Neither independently fixes Fig.2's drift. [24–26] establish aspects of the film setting, with [23] the direct pocket evidence here. Tier 3 decisions follow from the present figures and equations. Additional literature comparisons are in 04_references. See 06_synthesis for the publication titles, access limits and unverified rows.
