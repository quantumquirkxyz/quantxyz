# References — Track 08

## Reproducibility and research software

- Wilson, G. et al. (2014). “Best Practices for Scientific Computing.” *PLoS Biology*, 12(1), e1001745. [DOI](https://doi.org/10.1371/journal.pbio.1001745)
- Sandve, G. K. et al. (2013). “Ten Simple Rules for Reproducible Computational Research.” *PLoS Computational Biology*, 9(10), e1003285. [DOI](https://doi.org/10.1371/journal.pcbi.1003285)
- FAIR principles, [GO FAIR](https://www.go-fair.org/fair-principles/).
- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).

## Model documentation and publication

- Mitchell, M. et al. (2019). “Model Cards for Model Reporting.” FAT* 2019. [DOI](https://doi.org/10.1145/3287560.3287596)
- GitHub, [citation files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files), for software citation metadata.
- GitHub, [artifact attestations](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations-to-establish-provenance), for CI provenance concepts.

## Repository linkage

- Reproducibility implementation: `src/quantxyz/core/reproducibility.py`.
- Monitoring: `src/quantxyz/core/monitoring.py`.
- Release tooling: `scripts/build_release_manifest.py` and `scripts/reproduce_run.py`.
- Model-card templates: `research/model-cards`.
- Notebook: `notebooks/reproducibility-and-publication.ipynb`.

## Limitations

Reproducibility metadata cannot repair biased data, a misspecified model, weak identification, or an invalid causal claim. Publication quality requires scientific review in addition to successful execution.
