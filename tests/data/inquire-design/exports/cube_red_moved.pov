/* minimum range of the object (2.000000, 1.000000, 0.500000) */
/* maxiumum range of the object (3.000000, 2.000000, 1.500000) */
camera {
look_at <2.500000, 1.500000, 1.000000>
location <2.500000, 1.500000, 3.000000>
direction <0.000000, 0.000000, -1.000000>
up <0.000000, 1.000000, 0.000000>
right <640/480, 0, 0>
}

light_source {<2.500000, 1.500000, 3.000000> color rgb <1, 1, 1>}
light_source {<2.500000, 4.500000, 1.000000> color rgb <1, 1, 1>}

#declare _Mat0 = texture {
pigment {rgbf <0.996109, 0.000000, 0.000000, 0.000000>}
finish {ambient 1.505859 diffuse 1.000000}
}
object {
/* Group Cube1 */
union {
triangle {
<2.5, 1, 0.5>,
<2, 1, 0.5>,
<2.5, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<2.5, 1.5, 0.5>,
<2, 1, 0.5>,
<2, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<2.5, 1.5, 0.5>,
<2, 1.5, 0.5>,
<2.5, 2, 0.5>
texture {_Mat0}
}
triangle {
<2.5, 2, 0.5>,
<2, 1.5, 0.5>,
<2, 2, 0.5>
texture {_Mat0}
}
triangle {
<3, 1, 0.5>,
<2.5, 1, 0.5>,
<3, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<3, 1.5, 0.5>,
<2.5, 1, 0.5>,
<2.5, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<3, 1.5, 0.5>,
<2.5, 1.5, 0.5>,
<3, 2, 0.5>
texture {_Mat0}
}
triangle {
<3, 2, 0.5>,
<2.5, 1.5, 0.5>,
<2.5, 2, 0.5>
texture {_Mat0}
}
triangle {
<2, 1.5, 1.5>,
<2, 1, 1.5>,
<2.5, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 1.5, 1.5>,
<2, 1, 1.5>,
<2.5, 1, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 1.5, 1.5>,
<2.5, 1, 1.5>,
<3, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<3, 1.5, 1.5>,
<2.5, 1, 1.5>,
<3, 1, 1.5>
texture {_Mat0}
}
triangle {
<2, 2, 1.5>,
<2, 1.5, 1.5>,
<2.5, 2, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 2, 1.5>,
<2, 1.5, 1.5>,
<2.5, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 2, 1.5>,
<2.5, 1.5, 1.5>,
<3, 2, 1.5>
texture {_Mat0}
}
triangle {
<3, 2, 1.5>,
<2.5, 1.5, 1.5>,
<3, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<2, 1, 1>,
<2, 1, 0.5>,
<2.5, 1, 1>
texture {_Mat0}
}
triangle {
<2.5, 1, 1>,
<2, 1, 0.5>,
<2.5, 1, 0.5>
texture {_Mat0}
}
triangle {
<2.5, 1, 1>,
<2.5, 1, 0.5>,
<3, 1, 1>
texture {_Mat0}
}
triangle {
<3, 1, 1>,
<2.5, 1, 0.5>,
<3, 1, 0.5>
texture {_Mat0}
}
triangle {
<2, 1, 1.5>,
<2, 1, 1>,
<2.5, 1, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 1, 1.5>,
<2, 1, 1>,
<2.5, 1, 1>
texture {_Mat0}
}
triangle {
<2.5, 1, 1.5>,
<2.5, 1, 1>,
<3, 1, 1.5>
texture {_Mat0}
}
triangle {
<3, 1, 1.5>,
<2.5, 1, 1>,
<3, 1, 1>
texture {_Mat0}
}
triangle {
<3, 1, 1>,
<3, 1, 0.5>,
<3, 1.5, 1>
texture {_Mat0}
}
triangle {
<3, 1.5, 1>,
<3, 1, 0.5>,
<3, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<3, 1.5, 1>,
<3, 1.5, 0.5>,
<3, 2, 1>
texture {_Mat0}
}
triangle {
<3, 2, 1>,
<3, 1.5, 0.5>,
<3, 2, 0.5>
texture {_Mat0}
}
triangle {
<3, 1, 1.5>,
<3, 1, 1>,
<3, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<3, 1.5, 1.5>,
<3, 1, 1>,
<3, 1.5, 1>
texture {_Mat0}
}
triangle {
<3, 1.5, 1.5>,
<3, 1.5, 1>,
<3, 2, 1.5>
texture {_Mat0}
}
triangle {
<3, 2, 1.5>,
<3, 1.5, 1>,
<3, 2, 1>
texture {_Mat0}
}
triangle {
<3, 2, 1>,
<3, 2, 0.5>,
<2.5, 2, 1>
texture {_Mat0}
}
triangle {
<2.5, 2, 1>,
<3, 2, 0.5>,
<2.5, 2, 0.5>
texture {_Mat0}
}
triangle {
<2.5, 2, 1>,
<2.5, 2, 0.5>,
<2, 2, 1>
texture {_Mat0}
}
triangle {
<2, 2, 1>,
<2.5, 2, 0.5>,
<2, 2, 0.5>
texture {_Mat0}
}
triangle {
<3, 2, 1.5>,
<3, 2, 1>,
<2.5, 2, 1.5>
texture {_Mat0}
}
triangle {
<2.5, 2, 1.5>,
<3, 2, 1>,
<2.5, 2, 1>
texture {_Mat0}
}
triangle {
<2.5, 2, 1.5>,
<2.5, 2, 1>,
<2, 2, 1.5>
texture {_Mat0}
}
triangle {
<2, 2, 1.5>,
<2.5, 2, 1>,
<2, 2, 1>
texture {_Mat0}
}
triangle {
<2, 2, 1>,
<2, 2, 0.5>,
<2, 1.5, 1>
texture {_Mat0}
}
triangle {
<2, 1.5, 1>,
<2, 2, 0.5>,
<2, 1.5, 0.5>
texture {_Mat0}
}
triangle {
<2, 1.5, 1>,
<2, 1.5, 0.5>,
<2, 1, 1>
texture {_Mat0}
}
triangle {
<2, 1, 1>,
<2, 1.5, 0.5>,
<2, 1, 0.5>
texture {_Mat0}
}
triangle {
<2, 2, 1.5>,
<2, 2, 1>,
<2, 1.5, 1.5>
texture {_Mat0}
}
triangle {
<2, 1.5, 1.5>,
<2, 2, 1>,
<2, 1.5, 1>
texture {_Mat0}
}
triangle {
<2, 1.5, 1.5>,
<2, 1.5, 1>,
<2, 1, 1.5>
texture {_Mat0}
}
triangle {
<2, 1, 1.5>,
<2, 1.5, 1>,
<2, 1, 1>
texture {_Mat0}
}
}
}
