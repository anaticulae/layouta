# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import iamraw
import power
import utilatest

import layout


@utilatest.longrun
def test_strategy_layout():
    result = layout.document_layout(power.PAPER14_PDF)
    assert iamraw.Layout.DOUBLECOLUMN in result


def test_strategy_pages_layout():
    result = layout.pages_layout(power.PAPER14_PDF)
    result = [item for item in result if iamraw.Layout.DOUBLECOLUMN in item]
    result = len(result)
    assert result == 11  # MAY CHANGE LATER
