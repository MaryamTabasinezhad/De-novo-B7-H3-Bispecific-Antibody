# 07_26 · Interview speaker notes

## 1 · Opening

My starting point is a question shared by protein engineers and tumor immunologists. What does a predicted interaction tell us about recognition on a living cell? I will show two computational examples and then propose how I would work with a CAR T team. The scFv illustration comes from my separate TfR1 modeling study and illustrates the format only. I have not tested these designs as CARs.

## 2 · Recognition and signaling

The drawing is a conventional scFv-based receptor, not a proposed construct. The six complementarity-determining regions contribute to a binding surface. Signaling and target-cell killing are downstream biological outcomes. Healthy-tissue recognition is a safety concern even when a receptor binds its intended antigen. A clinical EGFRvIII glioblastoma study documented antigen loss and adaptive resistance. That example motivates the question and does not establish the same outcome for B7-H3.

https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy

https://pubmed.ncbi.nlm.nih.gov/32193224/

https://pubmed.ncbi.nlm.nih.gov/28724573/

## 3 · Epitope evidence

This is a biparatopic antibody project. The ribbon depicts one four-domain B7-H3 ectodomain, with the membrane shown schematically. I distinguish the experimentally supported region from the separate exposure hypothesis. The measured patch-centroid distances were 61.6 Å in the unbound prediction and 62.0 Å in the 20G5-bound structure. Those values neither establish dual engagement nor define the geometry of a CAR. The transferable skill is connecting a structural claim to its evidence.

https://pubmed.ncbi.nlm.nih.gov/26487718/

## 4 · The two apparent hits

An Fv comprises a paired heavy and light variable domain. The modeled complexes contained two Fvs and antigen. Only 282 of the 1,160 possible combinations were modeled, with four predictions per combination. Our descriptive contact rule required at least two residues at each intended patch within 4.5 Å of the corresponding Fv. Two samples met that rule. One had crossed partners, and one had two heavy-atom overlaps. I would not advance either on this evidence. These are model-level findings and say nothing about the success rate of CAR T cells. The lesson is to inspect alternative explanations before committing experimental resources.

## 5 · What RMSD measures

The protein shown illustrates the scFv format. TfR1 is a separate computational case study, not a proposed CAR target. Each construct had two samples from each of two seeds. I took the median of the four cross-seed comparisons for each construct, then summarized those 184 values. Fitting the two domains together removes changes in their overall placement relative to the receptor. A small RMSD can therefore coexist with uncertainty about binding. Repeated predictions are not independent biological replicates.

## 6 · Clinical context

These are published findings from other groups. The numbers refer to different endpoints and should never be compared as response rates. The first study establishes clinical investigation of B7-H3 in diffuse intrinsic pontine glioma. The second describes paired tumor observations in an EGFRvIII-directed study in recurrent glioblastoma. It motivates measuring heterogeneity without assuming that B7-H3 follows the same course.

https://www.nature.com/articles/s41591-024-03451-3

https://pmc.ncbi.nlm.nih.gov/articles/PMC5762203/

## 7 · Proposed hypothesis

Here is a falsifiable postdoctoral question. Does the distribution of accessible antigen improve prediction of recognition beyond the sample mean? The drawn counts illustrate the logic only. They do not imply expression levels, a threshold or a clinical outcome. A phase 1 B7-H3 CAR T study in diffuse intrinsic pontine glioma provides a clinical rationale for asking about antigen context. That trial concerned a different disease setting from adult glioblastoma and cannot validate my designs. I would want input from tumor biologists and clinicians on appropriate comparison populations.

https://pubmed.ncbi.nlm.nih.gov/39775044/

## 8 · Closing

I can own the structural analysis, reproducible computing and model evaluation, while working with colleagues who bring cellular and clinical expertise. My first deliverable would be an evidence map of matched samples, with missing observations explicit. I would keep all observations from one donor together in evaluation to avoid leakage. The central comparison would be whether distribution information improves prediction over a mean-only baseline. An informative negative result would redirect the biology rather than disappear from the analysis. I would welcome discussion of where this question intersects with the lab’s current work.
