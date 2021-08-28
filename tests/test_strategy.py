# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hardcore
import iamraw
import power
import pytest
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


def doubles():
    failing = {12, 13}
    resources = power.DOUBLE_COLUMNS + list(hardcore.DOUBLE_COLUMN)
    result = [
        pytest.param(
            item,
            id=f'{index}',
            marks=pytest.mark.xfail(reason='rotated not supported'),
        ) if index in failing else pytest.param(item, id=f'{index}')
        for index, item in enumerate(resources)
    ]
    return result


@pytest.mark.parametrize('source', doubles())
@utilatest.longrun
def test_strategy_double_layout(source):
    result = layout.document_layout(source)
    assert iamraw.Layout.DOUBLECOLUMN in result
