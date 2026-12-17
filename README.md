# saudi-ai-statistics

**Saudi Arabia AI Statistics 2026** — an open dataset of official Saudi AI
indicators, compiled by [SaudiWe](https://saudiwe.com) from primary official
sources. Licensed **CC BY 4.0**.

## Install

```bash
pip install saudi-ai-statistics
```

## Usage

```python
from saudi_ai_statistics import load, load_dataframe, metadata

rows = load()                 # list of dicts
df = load_dataframe()         # pandas DataFrame (pip install "saudi-ai-statistics[pandas]")
meta = metadata()             # title, publisher, licence, ...
```

Command line:

```bash
saudi-ai-stats                # print the indicator table
saudi-ai-stats --format csv   # CSV output
saudi-ai-stats --format json  # JSON output
```

## About the dataset

19 source-traceable indicators of Saudi Arabia's AI economy, each with its
primary source and as-of date:

- AI / cloud / cybersecurity commercial registrations (Saudi Ministry of
  Commerce via SPA, Q3 2026): 24,693 AI registrations (+31% YoY), 7,362
  cloud (+35%), 11,274 cybersecurity (+22%).
- Public AI awareness and training (SDAIA State of AI): 84% know what AI
  is; 74% know real-world uses; 1.2M+ people trained under SAMAI; 1.56M+
  total training beneficiaries; 69,300+ tech graduates 2021–2025; 90% of
  government bodies have an AI strategy; 97% use or develop AI.
- Establishment adoption (GASTAT): 33.1% of internet-using establishments
  used AI in 2025 (27.6% in 2024); 61.1% in the ICT sector.
- Policy and ecosystem dates: WhatsApp general-purpose AI assistant
  enforcement (14 Dec 2026), UK CMA case opening, HUMAIN+ launch,
  Muse Gulf launch.

Each record carries: `statistic`, `value`, `change`, `source`,
`source_url`, `as_of`.

## Citation

Please cite the dataset DOI:

> SaudiWe (2026). *Saudi Arabia AI Statistics 2026* [Data set].
> Zenodo. https://doi.org/10.5281/zenodo.25190857

```bibtex
@dataset{saudiwe_2026_saudi_ai_statistics,
  author    = {{SaudiWe} and Al-Turki, Khaled},
  title     = {Saudi Arabia AI Statistics 2026},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25190857},
  url       = {https://doi.org/10.5281/zenodo.25190857}
}
```

## Links

- Open-data portal: https://saudiwe.com/en/data/
- Bilingual statistics page: https://saudiwe.com/en/saudi-arabia-ai-statistics-2026/
- DOI: https://doi.org/10.5281/zenodo.25190857
- Repository: https://github.com/saudiwe/saudi-arabia-ai-statistics-2026

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). Attribution:
"SaudiWe (saudiwe.com), Saudi Arabia AI Statistics 2026, DOI
10.5281/zenodo.25190857".
