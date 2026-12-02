# SCT Plugin: NISAR format reader

[![PyPI version](https://img.shields.io/pypi/v/sct-nisar-reader)](https://pypi.org/project/sct-nisar-reader/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.txt)

[![CI](https://github.com/aresys-srl/sct_plugins/actions/workflows/nisar.yml/badge.svg?branch=main)](https://github.com/aresys-srl/sct_plugins/actions/workflows/nisar.yml)

[SCT (SAR Calibration Toolbox)](https://github.com/aresys-srl/sct) plugin for reading NISAR
Level 1A (SLC) products. This package integrates with SCT through its input products plugin system, enabling all SCT
analyses on NISAR data.

## Supported Acquisition Modes

- **Stripmap SweepSAR**

## Installation

```bash
pip install sct-nisar-reader
```

SCT is automatically installed as a dependency.

## Compatibility

This plugin must be installed in the same Python environment as SCT. Once installed,
the plugin is automatically discovered and registered by SCT through its entry-point
based plugin system; no additional configuration is required.

## Documentation

- [SCT documentation](https://opensource.aresys.it/sct/)
- [Plugins documentation](https://opensource.aresys.it/sct_plugins)

## License

This project is licensed under the MIT License. See the [LICENSE.txt](LICENSE.txt) file for details.

Copyright &copy; 2026-present Aresys S.r.l. <info@aresys.it>
