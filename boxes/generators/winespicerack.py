# Copyright (C) 2013-2014 Florian Festi
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU General Public License as published by
#   the Free Software Foundation, either version 3 of the License, or
#   (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   You should have received a copy of the GNU General Public License
#   along with this program.  If not, see <http://www.gnu.org/licenses/>.

import math
from functools import partial
from boxes import *


class WineSpiceRack(Boxes):
    """Wine Spice Rack"""

    ui_group = "Part"

    def __init__(self) -> None:
        Boxes.__init__(self)
        self.buildArgParser("x", "y", "h", "outside")
        self.argparser.add_argument(
                '--basefronty', action='store', type=float, default=40.,
                help='Base plate space in front of the spice rack')
        self.argparser.add_argument(
                '--basebacky', action='store', type=float, default=40.,
                help='Base plate space behind the spice rack')
        self.addSettingsArgs(edges.FingerJointSettings)

    def render(self):
        x, y, h = self.x, self.y, self.h
        t = self.thickness

        if self.outside:
            x = self.adjustSize(x, False)
            y = self.adjustSize(y, False)
            h = self.adjustSize(h, False)
            basebacky = self.adjustSize(self.basebacky, False)
            basefronty = self.adjustSize(self.basefronty, False)


        self.rectangularWall(x/2, h, "fFee", move="down", label="front_left", callback=[partial(self.generate_glass_holes)])
        self.rectangularWall(x/2, h, "ffee", move="down mirror", label="front_right", callback=[partial(self.generate_glass_holes)])
        self.rectangularWall(x/2, h, "fFee", move="down", label="back_left", callback=[partial(self.generate_glass_holes, back=True)])
        self.rectangularWall(x/2, h, "ffee", move="down mirror", label="back_right", callback=[partial(self.generate_glass_holes, back=True)])
        self.rectangularWall(x/2, y + basebacky + basefronty, "eFee", move="down", label="base_left", callback=[partial(self.generate_base_finger_holes)])
        self.rectangularWall(x/2, y + basebacky + basefronty, "efee", move="down mirror", label="base_right", callback=[partial(self.generate_base_finger_holes)])
        self.rectangularWall(y, h/5*3, "ffef", move="down", label="side_left")
        self.rectangularWall(y, h/5*3, "ffef", move="down", label="side_right")

    def generate_glass_holes(self, back=False):
        rows = 4
        columns = 11
        d = 44
        extra_y_outer_space = 5
        if back:
            d += 1
        x_width = d + (self.x - columns * d) / (columns+1)
        y_width = d + (self.h - 2 * extra_y_outer_space - rows * d) / (rows+2)
        skip = [(3, 0), (3, 10)]
        extra_circle = [(3, 1), (2, 0), (2, 1)]
        for row in range(rows):
            real_columns = columns
            extra_x_width = 0
            if row % 2 == 1:
                extra_x_width = x_width/2
                real_columns -= 1
            for column in range(math.ceil(real_columns / 2)):
                if (row, column) not in skip:
                    self.circle(x_width - d/2 + x_width * column + extra_x_width, extra_y_outer_space + y_width - d/2 + y_width * row, d/2)
                    if (row, column) in extra_circle:
                        self.circle(x_width - d/2 + x_width * column + extra_x_width, extra_y_outer_space + y_width - d/2 + y_width * row, d/2 + (x_width-d))

        self.fingerHolesAt(self.thickness, 0, self.adjustSize(self.h, False)/5*3, 90)

    def generate_base_finger_holes(self):
        self.fingerHolesAt(0, self.adjustSize(self.basebacky, False), self.adjustSize(self.x, False)/2, 0)
        self.fingerHolesAt(0, self.adjustSize(self.basebacky, False) + self.y, self.adjustSize(self.x, False)/2, 0)
        x = self.thickness
        self.fingerHolesAt(x, self.adjustSize(self.basebacky) + self.thickness, self.y, 90)
