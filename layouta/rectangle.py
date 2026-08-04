# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2022 by Helmut Konrad Fahrendholz. All rights reserved.
# This file is property of Helmut Konrad Fahrendholz. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import configos
import utilo

try:
    import cv2
except ImportError:
    utilo.error('could not import cv2, libGL.so.1 is missing')
    cv2 = None

import PIL.Image
import ughost

RECTANGLE_WIDTH_MIN = configos.HV_INT_PLUS(default=250)

RECTANGLE_HEIGHT_MIN = configos.HV_INT_PLUS(default=150)

RECTANGLE_SIZE_MIN = configos.HV_INT_PLUS(default=RECTANGLE_WIDTH_MIN *
                                          RECTANGLE_HEIGHT_MIN)


def image_frompdf(pdf: str, page: int, tmpdir: str | None = None) -> str:
    root = ughost.pdfwrite(source=pdf, pages=page, dpi=300, root=tmpdir)
    outpath = utilo.forward_slash(
        utilo.join(root, f'{page}.png'),
        newline=False,
    )
    return outpath


# pylint:disable=E1101
def image_boundings(image: str) -> list:
    if not cv2:
        utilo.error('no cv2: layouta:image_boundings')
        return []
    utilo.exists_assert(image)
    img = cv2.imread(image)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    threshold = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        blockSize=51,
        C=-11,
    )
    # determine contours
    contours, __ = cv2.findContours(
        threshold,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )
    # merge contour to maximized rectangle
    result = []
    for group in contours:
        rectangle = contour_maximize(group)
        if utilo.rect_size(rectangle) < RECTANGLE_SIZE_MIN:
            continue
        if utilo.rect_width(rectangle) < RECTANGLE_WIDTH_MIN:
            continue
        if utilo.rect_height(rectangle) < RECTANGLE_HEIGHT_MIN:
            continue
        result.append(rectangle)
    for _ in range(10):
        # TODO: REMOVE AFTER FIXING RECTANGLE CLUSTER
        result = utilo.rect_intersecting_cluster(result)
        result = [utilo.rect_max(item) for item in result]
    return result


RECTANGLE_BORDER_COLOR = (255, 100, 100)


def image_render_rectangle(
    image,
    boundings: tuple,
    border_color: tuple = RECTANGLE_BORDER_COLOR,
    border_width: int = 10,
):
    for bounding in boundings:
        xleft, ytop, xright, ybottom = bounding
        cv2.rectangle(
            image,
            (xleft, ytop),
            (xright, ybottom),
            border_color,
            border_width,
        )
    return image


def contour_maximize(contour: list[tuple]) -> tuple:
    """\
    Args:
        contour: list of points(x, y)
    Returns:
        maximized rectangle containing contour
    """
    items = [item[0] for item in contour]
    x = [item[0] for item in items]
    y = [item[1] for item in items]
    xleft, xright = min(x), max(x)
    ytop, ybottom = min(y), max(y)
    rectangle = (xleft, ytop, xright, ybottom)
    return rectangle


def density(image, boundings) -> tuple:
    result = []
    utilo.exists_assert(image)
    with PIL.Image.open(image,) as loaded:
        img = loaded.convert('1')
        for bounding in boundings:
            cropped = img.crop(bounding)
            histogram = cropped.histogram()
            black, white = histogram[0], histogram[-1]
            rate = black / (black + white)
            result.append(rate)
    result: tuple = tuple(result)
    return result
