"""Midea Local Version."""

# PEP 440 local version identifier marking this as the EcoMaster/iECO fork of
# upstream 6.11.1. Lets the installed build be told apart from the PyPI release,
# so a Home Assistant log line reading plain "6.11.1" means the git pin in
# midea_ac_lan's manifest.json did not take effect and pip fell back to PyPI.
__version__ = "6.11.1+ieco1"
