# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import cv2
import hoverpower
import pytest
import utilotest

import layouta.rectangle
import tests


@tests.ughost
@utilotest.requires(hoverpower.PAPER018_PDF)
def test_image_frompdf():
    image = layouta.rectangle.image_frompdf(hoverpower.PAPER018_PDF, page=0)
    assert image


@tests.ughost
@pytest.mark.parametrize('source, page, expected', [
    pytest.param(hoverpower.PAPER018_PDF, 1, 1, id='paper018page1'),
    pytest.param(hoverpower.PAPER014_PDF,
                 10,
                 9,
                 id='paper014page10',
                 marks=pytest.mark.xfail(reason='software integration')),
])
def test_image_bounding(source, page, expected):
    utilotest.fixture_requires(source)
    image = layouta.rectangle.image_frompdf(source, page=page)
    boundings = layouta.rectangle.image_boundings(image)
    # render detected boundings
    img = cv2.imread(image)  # pylint:disable=E1101
    img = layouta.rectangle.image_render_rectangle(img, boundings)
    cv2.imwrite(image, img)  # pylint:disable=E1101
    assert len(boundings) == expected
