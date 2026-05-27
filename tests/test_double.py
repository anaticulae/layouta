# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import statistics

import hoverpower
import pytest
import utilo
import utilotest

import layouta.double
import tests

EXPECTED_PAPER014 = (
    0.61,
    1.0,
    0.25,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    0.4,
    0.5,
    1.0,
    1.0,
)


@pytest.mark.xfail(reason='software integration')
@tests.ughost
@utilotest.longrun
@tests.exists(hoverpower.PAPER014_PDF)
def test_layout():
    percent = layouta.double.percentage(hoverpower.PAPER014_PDF)
    percent = [item[0] for item in percent]
    assert utilo.nears(percent, EXPECTED_PAPER014, diff=0.10)


@pytest.mark.xfail(reason='software integration')
@tests.ughost
@tests.exists(hoverpower.PAPER014_PDF)
def test_layout_page2_page10():
    percent = layouta.double.percentage(hoverpower.PAPER014_PDF, pages=2)[0]
    assert utilo.near(percent[0], 0.25, diff=0.15)  # VALIDATED
    percent = layouta.double.percentage(hoverpower.PAPER014_PDF, pages=10)[0]
    assert utilo.near(percent[0], 0.55, diff=0.15)  # VALIDATED


@pytest.mark.xfail(reason='software integration')
@tests.ughost
@tests.exists(hoverpower.PAPER014_PDF)
def test_layout_page1():
    percent = layouta.double.percentage(hoverpower.PAPER014_PDF, pages=1)[0]
    assert utilo.near(percent[0], EXPECTED_PAPER014[1], diff=0.15)


@pytest.mark.parametrize('source', [
    pytest.param(hoverpower.PAPER016_PDF, id='paper016'),
    pytest.param(hoverpower.PAPER018_PDF, id='paper018'),
    pytest.param(hoverpower.PAPER023_PDF, id='paper023'),
    pytest.param(hoverpower.PAPER042_PDF, id='paper042'),
    pytest.param(hoverpower.MASTER072_PDF, id='master72'),
    pytest.param(hoverpower.BACHELOR111_PDF, id='bachelor111'),
])
@utilotest.nightly
def test_layout_no_double_column(source):
    """\
    bachelor111: regression test, do not detect pages 100->110 as double
    """
    tests.exists(source)
    percent = layouta.double.percentage(source)
    percent = [item[0] for item in percent]
    counted = len([item for item in percent if item is not None and item > 0.5])
    assert counted < 5, counted


@tests.ughost
@pytest.mark.parametrize('source', [
    pytest.param(hoverpower.PAPER006_PDF, id='paper006'),
    pytest.param(hoverpower.PAPER006B_PDF,
                 id='paper006b',
                 marks=pytest.mark.xfail(reason='software integration')),
    pytest.param(hoverpower.PAPER006MATH_PDF,
                 id='paper006math',
                 marks=pytest.mark.xfail(reason='software integration')),
    pytest.param(hoverpower.PAPER009_PDF, id='paper009'),
    pytest.param(hoverpower.PAPER010_PDF, id='paper010'),
])
@utilotest.longrun
def test_layout_double_column(source):
    tests.exists(source)
    percent = layouta.double.percentage(source)
    percent = [item[0] for item in percent]
    counted = [item for item in percent if item is not None and item > 0.6]
    rate = len(counted) / len(percent)
    assert rate >= 0.8, rate


@tests.ughost
@tests.exists(hoverpower.BOOK173_PDF)
def test_layout_density_book173p170t173():
    source = hoverpower.BOOK173_PDF
    pages = utilo.rtuple(170, 174)
    percent = layouta.double.percentage(source, pages=pages)
    low = [statistics.mean(item[1]) for item in percent]
    source = hoverpower.PAPER014_PDF
    percent = layouta.double.percentage(source)
    high = [statistics.mean(item[1]) for item in percent]
    low_count = len([item for item in low if item < 0.11])
    high_count = len([item for item in high if item > 0.11])
    assert low_count == 3
    assert high_count == 14
