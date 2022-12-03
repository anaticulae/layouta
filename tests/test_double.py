# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import statistics

import power
import pytest
import utila
import utilatest

import layout.double
import tests


@pytest.mark.xfail(reason='software integration')
@tests.ghost
@utilatest.longrun
def test_layout():
    percent = layout.double.percentage(power.PAPER014_PDF)
    percent = [item[0] for item in percent]
    expected = (0.61, 1.0, 0.25, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.4, 0.5,
                1.0, 1.0)
    assert utila.nears(percent, expected, 0.10)


@pytest.mark.xfail(reason='software integration')
@tests.ghost
def test_layout_page2_page10():
    percent = layout.double.percentage(power.PAPER014_PDF, pages=2)[0]
    assert utila.near(percent[0], 0.25, diff=0.15)  # VALIDATED
    percent = layout.double.percentage(power.PAPER014_PDF, pages=10)[0]
    assert utila.near(percent[0], 0.55, diff=0.15)  # VALIDATED


@pytest.mark.parametrize('source', [
    pytest.param(power.PAPER016_PDF, id='paper016'),
    pytest.param(power.PAPER018_PDF, id='paper018'),
    pytest.param(power.PAPER023_PDF, id='paper023'),
    pytest.param(power.PAPER042_PDF, id='paper042'),
    pytest.param(power.MASTER072_PDF, id='master72'),
    pytest.param(power.BACHELOR111_PDF, id='bachelor111'),
])
@utilatest.nightly
def test_layout_no_double_column(source):
    """\
    bachelor111: regression test, do not detect pages 100->110 as double
    """
    percent = layout.double.percentage(source)
    percent = [item[0] for item in percent]
    counted = len([item for item in percent if item is not None and item > 0.5])
    assert counted < 5, counted


@tests.ghost
@pytest.mark.parametrize('source', [
    pytest.param(power.PAPER006_PDF, id='paper006'),
    pytest.param(power.PAPER006B_PDF,
                 id='paper006b',
                 marks=pytest.mark.xfail(reason='software integration')),
    pytest.param(power.PAPER006MATH_PDF,
                 id='paper006math',
                 marks=pytest.mark.xfail(reason='software integration')),
    pytest.param(power.PAPER009_PDF, id='paper009'),
    pytest.param(power.PAPER010_PDF, id='paper010'),
])
@utilatest.longrun
def test_layout_double_column(source):
    percent = layout.double.percentage(source)
    percent = [item[0] for item in percent]
    counted = [item for item in percent if item is not None and item > 0.6]
    rate = len(counted) / len(percent)
    assert rate >= 0.8, rate


@tests.ghost
def test_layout_density_book173p170t173():
    source = power.BOOK173_PDF
    pages = utila.rtuple(170, 174)
    percent = layout.double.percentage(source, pages=pages)
    low = [statistics.mean(item[1]) for item in percent]
    source = power.PAPER014_PDF
    percent = layout.double.percentage(source)
    high = [statistics.mean(item[1]) for item in percent]
    low_count = len([item for item in low if item < 0.11])
    high_count = len([item for item in high if item > 0.11])
    assert low_count == 3
    assert high_count == 14
