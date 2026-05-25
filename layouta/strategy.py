# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import statistics

import configos
import iamraw

import layouta.double

LAYOUT_RATE_MIN = configos.HV_PERCENT_PLUS(default=60.0)

LAYOUT_DOUBLECOLUM_RATE = configos.HV_PERCENT_PLUS(default=70.0)


def document_layouta(path: str, pages: tuple = None) -> iamraw.Layout:
    doubles = layouta.double.percentage(path=path, pages=pages)
    doubles = [item[0] for item in doubles]
    page_count = len(doubles)
    double_count = len([
        item for item in doubles if item != 'rotated' and item > LAYOUT_RATE_MIN
    ])
    if page_count:  # pylint:disable=W0160
        double_rate = double_count / page_count
    else:
        double_rate = 0.0
    result = iamraw.Layout.STANDARD
    # double column layouta
    if double_rate > LAYOUT_DOUBLECOLUM_RATE:
        result |= iamraw.Layout.DOUBLECOLUMN
    return result


DOUBLE_COLUMN_HIGH_DENSITY = configos.HV_PERCENT_PLUS(default=11)


def pages_layouta(path: str, pages: tuple = None) -> iamraw.Layouts:
    doubles = layouta.double.percentage(path=path, pages=pages)
    result = []
    for double_column, density in doubles:
        current = iamraw.Layout.SINGLE
        if double_column > LAYOUT_RATE_MIN:
            current = iamraw.Layout.DOUBLECOLUMN  # pylint:disable=R0204
            if statistics.mean(density) > DOUBLE_COLUMN_HIGH_DENSITY:
                current = iamraw.Layout.DOUBLECOLUMN_HIGHDENSITY
        result.append(current)
    return result
