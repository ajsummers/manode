from manim import *
from .multi_terminal import IC


class ATtiny85(IC):
    def __init__(self, width=1.2, color=WHITE,
                 label=None, stroke_width=DEFAULT_STROKE_WIDTH, **kwargs):

        left_pins = [(1, 'RESET'), (2, '3'), (3, '4'), (4, 'GND')]
        right_pins = [(5, '0'), (6, '1'), (7, '2'), (8, '5V')]

        super().__init__(
            width=width,
            color=color,
            label='ATtiny85',
            stroke_width=stroke_width,
            left_pins=left_pins,
            right_pins=right_pins,
            **kwargs
        )


