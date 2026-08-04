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
import pdflog.pages
import ughost

import layouta
import layouta.rectangle

LAYOUT_WORKER = 14


def percentage(path: str, pages: tuple = None, debug: bool = False) -> tuple:
    utilo.exists_assert(path)
    pdfpages = pdflog.pages.determine(path)
    tmpdir = utilo.tmpdir(layouta.ROOT)
    with utilo.GeorgFork(returncode=False, worker=LAYOUT_WORKER) as fork:
        for page in range(pdfpages):
            if utilo.should_skip(page, pages):
                continue
            fork.fork(
                extract_page,
                path=path,
                page=page,
                debug=debug,
                tmpdir=tmpdir,
            )
    result = tuple(fork.result)
    return result


NO_GHOST = 0.0, 0.0


def extract_page(
    path: str,
    page: int,
    tmpdir=None,
    debug: bool = False,
) -> float:
    if not ughost.HAS_GHOST or not cv2:
        return NO_GHOST
    image = layouta.rectangle.image_frompdf(pdf=path, page=page, tmpdir=tmpdir)
    boundings = layouta.rectangle.image_boundings(image)
    img = cv2.imread(image)  # pylint:disable=E1101
    if debug:
        # render detected rectangle into result image
        layouta.rectangle.image_render_rectangle(img, boundings)
        cv2.imwrite(image, img)  # pylint:disable=E1101
    height, width, _ = img.shape
    if width > height:
        return 'rotated'
    density = layouta.rectangle.density(image, boundings)
    rate = double_column(boundings)
    return rate, density


PAGE_HEIGHT = '3508'  # 300 DPI DINA4

DOUBLE_MIN_HEIGHT = configos.HV_FLOAT_PLUS(default=1000.0)


def double_column(
    boundings,
    stepsize=5.0,
    height_min=DOUBLE_MIN_HEIGHT,
) -> float:
    """\
    >>> double_column(((0, 2, 500, 250), (0, 270, 250, 400), (290, 270, 500, 400)),
    ... stepsize=5.0, height_min=250)
    0.33
    """
    if not boundings:
        return None
    if len(boundings) <= 1:
        # double column requires a least two boundings
        return 0.0
    if not (centered := determine_center(boundings, height_min=height_min)):
        return 0.0
    height, center_left, center_right = centered
    double = bounding_todouble(
        boundings,
        center_left,
        center_right,
        stepsize=stepsize,
    )
    # determine rate of being a double column page
    percent = 1.0 / height
    result = 0.0
    for item in double:
        start, end = item[0], item[-1]
        result += percent * (end - start)
    result: float = utilo.roundme(result)
    return result


def determine_center(boundings, height_min):
    # remove yoffset to ignore space before first rectangle
    y0 = min(item[1] for item in boundings)
    boundings = [
        (item[0], item[1] - y0, item[2], item[3] - y0) for item in boundings
    ]
    # determine rectangle with size of bounding content
    # TODO: DETERMINE X0?
    width = max(item[2] for item in boundings)
    height = max(item[3] for item in boundings)
    if height < height_min:
        # potential area is not high enough
        return 0.0
    # determine center which divides left and right content column
    center_left = width * 0.40
    center_right = width * 0.60
    return height, center_left, center_right


def bounding_todouble(
    boundings,
    center_left,
    center_right,
    stepsize: float,
):
    # TODO: NORMAL IS NOT REQUIRED?
    normal = []
    double = []
    for x0, y0, x1, y1 in boundings:
        doubled = (x1 < center_right or x0 > center_left)
        if x0 < center_left and x1 > center_right:
            doubled = False
        for yn in utilo.ranges(start=y0, stop=y1, step=stepsize):  # pylint:disable=C0103
            yn = int(yn / 5) * 5  # pylint:disable=C0103
            if doubled:
                double.append(yn)
            else:
                normal.append(yn)
    # avoid duplicated content
    double, normal = utilo.unique(double), utilo.unique(normal)
    double = [item for item in double if item not in normal]
    double = utilo.groupby_diff(double, maxdiff=stepsize * 2)
    double.sort()
    normal.sort()
    return double
