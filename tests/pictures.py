"""Compares pictures, where lines can be a pixel away from where they should be."""

from PIL import ImageChops, ImageFilter


def wrong_pixels(ours, theirs, tolerance=128, reach=1):
    """How many pixels in a thousand are lighter or darker than anything next to them in the other picture."""
    counts = []
    size = 2 * reach + 1
    for one, other in ((ours, theirs), (theirs, ours)):
        darker = ImageChops.subtract(one.filter(ImageFilter.MinFilter(size)), other)
        lighter = ImageChops.subtract(other, one.filter(ImageFilter.MaxFilter(size)))
        counts.append(sum(ImageChops.lighter(darker, lighter).histogram()[tolerance + 1 :]))
    return max(counts) * 1000 / (ours.width * ours.height)
