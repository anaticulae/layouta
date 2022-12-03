# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hardcore
import iamraw
import power
import pytest
import utila
import utilatest

import layout
import tests


@pytest.mark.xfail(reason='software integration')
@tests.ghost
@utilatest.longrun
def test_strategy_layout():
    result = layout.document_layout(power.PAPER014_PDF)
    assert iamraw.Layout.DOUBLECOLUMN in result


@tests.ghost
def test_strategy_pages_layout():
    result = layout.pages_layout(power.PAPER014_PDF)
    result = [
        item for item in result
        if iamraw.Layout.DOUBLECOLUMN_HIGHDENSITY in item
    ]
    result = len(result)
    assert result in {9, 11}  # MAY CHANGE LATER


def doubles():
    failing = {'Linuxforbeginners', 'beno'}
    resources = power.DOUBLECOLUMNS + list(hardcore.DOUBLE_COLUMN)
    named = [(item, utila.simple(utila.file_name(item))) for item in resources]
    result = [
        pytest.param(
            path,
            id=name,
            marks=pytest.mark.xfail(reason='rotation not supported'),
        ) if name in failing else pytest.param(path, id=name)
        for path, name in named
    ]
    return result


# @tests.ghost
# @pytest.mark.parametrize('source', doubles())
# @utilatest.longrun
# def test_strategy_double_layout(source):
#     result = layout.document_layout(source)
#     assert iamraw.Layout.DOUBLECOLUMN in result
