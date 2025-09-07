# Rewriting Bias: Automated Rewriting to Reduce Media Bias Polarisation in News Recommender Systems

This repository contains the source code and additional resources for our paper:

**Qin Ruan, Brian Mac Namee, Aonghus Lawlor, Susan Leavy, and Ruihai Dong.**
_Rewriting Bias: Automated Rewriting to Reduce Media Bias Polarisation in News Recommender Systems._
ACM Transactions on Recommender Systems (TORS), Accepted for production. [PDF link]()

## Problem Statement and Goals
Media bias in news reporting can significantly shape public perception and deepen societal polarisation. Personalised news recommender systems often exacerbate this issue by reinforcing users’ pre-existing preferences, creating echo chambers and ideological divides.

This project aims to address the challenge of mitigating media bias polarisation in news recommender systems through automated rewriting of biased news content. Specifically, we investigate whether rewriting biased sentences into neutral alternatives can:

  - Reduce bias in news content while preserving meaning and readability.

  - Mitigate the propagation of media bias within different components of recommender pipelines (user reading histories, candidate news datasets, training data).

  - Maintain or improve recommendation accuracy while reducing polarisation risks.

To this end, we design and conduct simulation experiments that integrate rewriting methods at various stages of the recommendation process, combined with multidimensional evaluation metrics (bias reduction, thematic diversity, user- and group-level effects).

## Relation to Prior Work
This paper is an extended version of our previous work published at **ACM UMAP 2024**:

**Qin Ruan, Jin Xu, Susan Leavy, Brian Mac Namee, and Ruihai Dong.**
_Rewriting Bias: Mitigating Media Bias in News Recommender Systems through Automated Rewriting._
In Proceedings of the 32nd ACM Conference on User Modeling, Adaptation and Personalization (UMAP ’24).  
[PDF link](https://dl.acm.org/doi/pdf/10.1145/3627043.3659541)

Compared to the UMAP version, the TORS article provides several major extensions:

1. **Expanded methodology**  
   - Introduced a sentence rewriting method based on the open-source LLaMA model.  
   - Clarified the technical description of the rewriting process with more detail.  

2. **Stronger experimental reporting**  
   - Provided multidimensional evaluation measures (bias reduction, thematic diversity, user/group-level effects).  
   - Added examples and statistical analyses of different rewriting methods across subsets.  
   - Included scatter plots for better visualization of bias–diversity interactions.  

3. **Expanded Related Work**  
   - Provides an overview of the definitions, forms, and societal impacts of media bias.  
   - Discusses how news recommender systems amplify media bias and surveys existing strategies for mitigation in the broader news media domain.  
   - Highlights the specific research gap in mitigating media bias polarisation in news recommender systems.  

4. **New Discussion Section**  
   - Examines the responsibilities of platforms in balancing commercial benefits with social responsibility.  
   - Explores ethical and professional concerns surrounding automated content rewriting.  
   - Considers implications for users’ freedom and awareness in news consumption.  
   - Emphasises the importance of multi-stakeholder collaboration in addressing the complex issue of media bias dissemination. 

## Repository Structure

This repository is organized into several modules, each with its own README for details:

- **rewriting/**  
  Methods for automated rewriting of biased news text.  
  - [`rewrite_using_llama.py`](rewriting/rewrite_using_llama.py): rewriting with the open-source LLaMA model.  
  - [`rewrite_using_openai.py`](rewriting/rewrite_using_openai.py): rewriting with OpenAI models.  
  - See [rewriting/README.md](rewriting/README.md) for usage and configuration.

- **observers/**  
  Human-in-the-loop simulation framework to study bias propagation in recommender systems.  
  - Implements the pipeline: generate pseudo behaviors → recommender inference → top-K prediction → user decision.  
  - See [simulation/README.md](observers/README.md) for details on inputs, outputs, and configuration.  

Each submodule can be run independently. Please check the corresponding README for installation instructions, parameters, and examples.

