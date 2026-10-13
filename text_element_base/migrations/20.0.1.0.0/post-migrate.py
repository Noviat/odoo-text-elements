# Copyright 2026 Noviat
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging

from odoo.tools import sql

from odoo.addons.text_element_base.legacy_pairs import LEGACY_PAIRS

_logger = logging.getLogger(__name__)


def _mark_personalized(cr):
    """Former custom texts copied from the catalogue are personalised lines."""
    cr.execute(
        """
        UPDATE text_element_custom
           SET is_personalized = TRUE, origin = 'manual'
         WHERE text_element_id IS NOT NULL
        """
    )
    _logger.info("text_element: %s custom texts marked as personalised", cr.rowcount)


def migrate(cr, version):
    # The table only exists when the pre script found a legacy database.
    if not version or not sql.table_exists(cr, LEGACY_PAIRS):
        return
    _mark_personalized(cr)
