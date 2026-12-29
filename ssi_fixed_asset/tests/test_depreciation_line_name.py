# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestDepreciationLineName(YamlTransactionCase):
    """Cover renaming of depreciation lines when the asset code changes."""

    def test_depreciation_line_name(self):
        """Run the depreciation line renaming scenarios."""
        self.run_yaml_scenario("test_data_depreciation_line_name.yaml")
