# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import iamraw

import layout.double

LAYOUT_RATE_MIN = 0.6  # TODO: HOLY VALUE
LAYOUT_DOUBLECOLUM_RATE = 0.7


def document_layout(path: str, pages: tuple = None) -> iamraw.Layout:
    doubles = layout.double.percentage(path=path, pages=pages)
    page_count = len(doubles)
    double_count = len([
        item for item in doubles if item != 'rotated' and item > LAYOUT_RATE_MIN
    ])
    if page_count:
        double_rate = double_count / page_count
    else:
        double_rate = 0.0
    result = iamraw.Layout.STANDARD
    # double column layout
    if double_rate > LAYOUT_DOUBLECOLUM_RATE:
        result |= iamraw.Layout.DOUBLECOLUMN
    return result


def pages_layout(path: str, pages: tuple = None) -> 'iamraw.Layouts':
    doubles = layout.double.percentage(path=path, pages=pages)
    result = []
    for double_column in doubles:
        current = iamraw.Layout.SINGLE
        if double_column > LAYOUT_RATE_MIN:
            current = iamraw.Layout.DOUBLECOLUMN
        result.append(current)
    return result
