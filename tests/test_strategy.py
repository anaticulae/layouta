# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

# import hardcore
import hoverpower
import iamraw
import pytest
import utilotest

import layouta
import tests


@pytest.mark.xfail(reason='software integration')
@tests.ughost
@utilotest.longrun
@utilotest.requires(hoverpower.PAPER014_PDF)
def test_strategy_layouta():
    result = layouta.document_layouta(hoverpower.PAPER014_PDF)
    assert iamraw.Layout.DOUBLECOLUMN in result


@tests.ughost
@utilotest.requires(hoverpower.PAPER014_PDF)
def test_strategy_pages_layouta():
    result = layouta.pages_layouta(hoverpower.PAPER014_PDF)
    result = [
        item for item in result
        if iamraw.Layout.DOUBLECOLUMN_HIGHDENSITY in item
    ]
    result = len(result)
    assert result in {9, 11}  # MAY CHANGE LATER


# def doubles():
#     failing = {'Linuxforbeginners', 'beno'}
#     resources = hoverpower.DOUBLECOLUMNS + list(hardcore.DOUBLE_COLUMN)
#     named = [(item, utilo.simple(utilo.file_name(item))) for item in resources]
#     result = [
#         pytest.param(
#             path,
#             id=name,
#             marks=pytest.mark.xfail(reason='rotation not supported'),
#         ) if name in failing else pytest.param(path, id=name)
#         for path, name in named
#     ]
#     return result

# @tests.ughost
# @pytest.mark.parametrize('source', doubles())
# @utilotest.longrun
# def test_strategy_double_layouta(source):
#     result = layouta.document_layouta(source)
#     assert iamraw.Layout.DOUBLECOLUMN in result
