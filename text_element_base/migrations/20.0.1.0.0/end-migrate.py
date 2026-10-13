# Copyright 2026 Noviat
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import SUPERUSER_ID, api
from odoo.tools import SQL, sql

from odoo.addons.text_element_base.legacy_pairs import (
    LEGACY_PAIRS,
    convert_legacy_pairs,
)


def _text_element_models(env):
    abstract = env.registry["text.element.abstract"]
    return {
        name
        for name, model in env.registry.items()
        if not model._abstract and issubclass(model, abstract)
    }


def migrate(cr, version):
    """Convert the documents whose own module has no migration script."""
    if not version or not sql.table_exists(cr, LEGACY_PAIRS):
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    targets = _text_element_models(env)
    cr.execute(SQL("SELECT DISTINCT model FROM %s", SQL.identifier(LEGACY_PAIRS)))
    for (model,) in cr.fetchall():
        if model in targets:
            convert_legacy_pairs(env, model)
    cr.execute(SQL("DROP TABLE %s", SQL.identifier(LEGACY_PAIRS)))
