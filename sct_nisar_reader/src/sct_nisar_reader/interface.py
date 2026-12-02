# SPDX-FileCopyrightText: Aresys S.r.l. <info@aresys.it>
# SPDX-License-Identifier: MIT

"""NISAR SCT plugin interface."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Callable

from sct_nisar_reader import __version__

if TYPE_CHECKING:
    from sct.io.extended_protocols import ALECorrectionFunctionType, SCTInputProduct


class NISARInputProductPlugin:
    """Plugin for NISAR product format"""

    version = __version__

    @classmethod
    def get_manager(cls) -> type[SCTInputProduct]:
        from sct_nisar_reader.protocol_implementation import NISARProductManager

        return NISARProductManager

    @classmethod
    def get_detector(cls) -> Callable[[str | Path], bool]:
        from eo_products.nisar.utilities import is_nisar_product

        return is_nisar_product

    @classmethod
    def get_ale_corrector(cls) -> ALECorrectionFunctionType:
        return None
