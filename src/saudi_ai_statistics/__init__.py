"""Saudi Arabia AI Statistics 2026 — open dataset of official Saudi AI indicators.

Compiled by SaudiWe (https://saudiwe.com) from primary official sources
(Saudi Ministry of Commerce / SPA, SDAIA, GASTAT, UK CMA, Meta). Licensed
CC BY 4.0. Canonical dataset DOI: https://doi.org/10.5281/zenodo.25190857
"""

from .loader import load, load_dataframe, metadata

__all__ = ["load", "load_dataframe", "metadata"]
__version__ = "1.1.2"
