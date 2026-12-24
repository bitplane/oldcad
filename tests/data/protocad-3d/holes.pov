// ProtoCAD (C) Copyright 1993,1994, Trius Inc.
// Output to POV Ray tracer

#include "shapes.inc"
#include "colors.inc"
#include "textures.inc"
#declare layer1 = color red 1.0 green 0.0 blue 0.0
#declare layer2 = color red 0.0 green 1.0 blue 0.0
#declare layer3 = color red 0.0 green 0.0 blue 1.0
#declare layer4 = color red 1.0 green 1.0 blue 0.0
#declare layer5 = color red 1.0 green 0.0 blue 1.0
#declare layer6 = color red 0.0 green 1.0 blue 1.0
#declare layer7 = color red 1.0 green 1.0 blue 1.0
#declare layer8 = color red 0.5 green 0.0 blue 0.0
#declare layer9 = color red 0.0 green 0.5 blue 0.0
#declare layer10 = color red 0.0 green 0.0 blue 0.5
#declare layer11 = color red 0.5 green 0.5 blue 0.0
#declare layer12 = color red 0.5 green 0.0 blue 0.5
#declare layer13 = color red 0.0 green 0.5 blue 0.5
#declare layer14 = color red 0.5 green 0.5 blue 0.5
#declare layer15 = color red 0.3 green 0.0 blue 0.0
#declare layer16 = color red 0.3 green 0.3 blue 0.0
#declare layer17 = color red 1.0 green 0.0 blue 0.0
#declare layer18 = color red 0.0 green 1.0 blue 0.0
#declare layer19 = color red 0.0 green 0.0 blue 1.0
#declare layer20 = color red 1.0 green 1.0 blue 0.0
#declare layer21 = color red 1.0 green 0.0 blue 1.0
#declare layer22 = color red 0.0 green 1.0 blue 1.0
#declare layer23 = color red 1.0 green 1.0 blue 1.0
#declare layer24 = color red 0.5 green 0.0 blue 0.0
#declare layer25 = color red 0.0 green 0.5 blue 0.0
#declare layer26 = color red 0.0 green 0.0 blue 0.5
#declare layer27 = color red 0.5 green 0.5 blue 0.0
#declare layer28 = color red 0.5 green 0.0 blue 0.5
#declare layer29 = color red 0.0 green 0.5 blue 0.5
#declare layer30 = color red 0.5 green 0.5 blue 0.5
#declare layer31 = color red 0.3 green 0.0 blue 0.0
#declare layer32 = color red 0.3 green 0.3 blue 0.0
// Camera definition
camera { location <39.60 -26.58 1.50> 
         look_at <20.50 6.50 1.50> }

// Sky------- 
object { sphere { <0 0 0> 1 }
         texture { gradient <0 1 0>
  color_map { [0 1 color White color Blue] }
 ambient 1 diffuse 0 }
 color White 
scale <3700.00 3700.00 3700.00> }

// Floor-------
object {plane { <0 1 0> -3.0}
 texture { color White phong 1.0} }

// light---------
object { light_source { <1000.00 1000.00 -1000.00>  color White } }

// SCENE DESCRIPTION
// Group2 Objects
object {
union {
triangle {<2.00 2.00 0.00> <2.00 10.00 0.00> <3.00 3.00 0.00> }
triangle {<9.96 4.85 0.00> <9.75 4.70 0.00> <12.00 2.00 0.00> }
triangle {<9.00 4.50 0.00> <8.74 4.52 0.00> <9.26 4.52 0.00> }
triangle {<9.00 7.50 0.00> <9.26 7.48 0.00> <8.74 7.48 0.00> }
triangle {<9.96 4.85 0.00> <12.00 2.00 0.00> <10.15 5.04 0.00> }
triangle {<2.00 2.00 0.00> <3.00 3.00 0.00> <12.00 2.00 0.00> }
triangle {<3.00 3.00 0.00> <2.00 10.00 0.00> <3.00 6.00 0.00> }
triangle {<2.00 10.00 0.00> <12.00 10.00 0.00> <3.00 6.00 0.00> }
triangle {<9.75 4.70 0.00> <9.51 4.59 0.00> <12.00 2.00 0.00> }
triangle {<10.15 5.04 0.00> <12.00 2.00 0.00> <10.30 5.25 0.00> }
triangle {<3.00 3.00 0.00> <6.00 3.00 0.00> <12.00 2.00 0.00> }
triangle {<3.00 6.00 0.00> <12.00 10.00 0.00> <6.00 6.00 0.00> }
triangle {<12.00 10.00 0.00> <12.00 2.00 0.00> <6.00 6.00 0.00> }
triangle {<9.26 4.52 0.00> <8.74 4.52 0.00> <9.51 4.59 0.00> }
triangle {<8.49 4.59 0.00> <8.25 4.70 0.00> <8.74 4.52 0.00> }
triangle {<8.04 4.85 0.00> <7.85 5.04 0.00> <8.25 4.70 0.00> }
triangle {<7.70 5.25 0.00> <7.59 5.49 0.00> <7.85 5.04 0.00> }
triangle {<7.52 5.74 0.00> <7.50 6.00 0.00> <7.59 5.49 0.00> }
triangle {<7.52 6.26 0.00> <7.59 6.51 0.00> <7.50 6.00 0.00> }
triangle {<7.70 6.75 0.00> <7.85 6.96 0.00> <7.59 6.51 0.00> }
triangle {<8.04 7.15 0.00> <8.25 7.30 0.00> <7.85 6.96 0.00> }
triangle {<8.49 7.41 0.00> <8.74 7.48 0.00> <8.25 7.30 0.00> }
triangle {<9.26 7.48 0.00> <9.51 7.41 0.00> <8.74 7.48 0.00> }
triangle {<9.75 7.30 0.00> <9.96 7.15 0.00> <9.51 7.41 0.00> }
triangle {<10.15 6.96 0.00> <10.30 6.75 0.00> <9.96 7.15 0.00> }
triangle {<10.41 6.51 0.00> <10.48 6.26 0.00> <10.30 6.75 0.00> }
triangle {<10.48 5.74 0.00> <10.41 5.49 0.00> <10.50 6.00 0.00> }
triangle {<6.00 3.00 0.00> <6.00 6.00 0.00> <12.00 2.00 0.00> }
triangle {<8.74 4.52 0.00> <8.25 4.70 0.00> <9.51 4.59 0.00> }
triangle {<7.85 5.04 0.00> <7.59 5.49 0.00> <8.25 4.70 0.00> }
triangle {<7.59 6.51 0.00> <7.85 6.96 0.00> <7.50 6.00 0.00> }
triangle {<8.25 7.30 0.00> <8.74 7.48 0.00> <7.85 6.96 0.00> }
triangle {<9.51 7.41 0.00> <9.96 7.15 0.00> <8.74 7.48 0.00> }
triangle {<10.30 6.75 0.00> <10.48 6.26 0.00> <9.96 7.15 0.00> }
triangle {<10.50 6.00 0.00> <10.41 5.49 0.00> <10.48 6.26 0.00> }
triangle {<8.25 4.70 0.00> <7.59 5.49 0.00> <9.51 4.59 0.00> }
triangle {<7.50 6.00 0.00> <7.85 6.96 0.00> <7.59 5.49 0.00> }
triangle {<8.74 7.48 0.00> <9.96 7.15 0.00> <7.85 6.96 0.00> }
triangle {<10.48 6.26 0.00> <10.41 5.49 0.00> <9.96 7.15 0.00> }
triangle {<7.59 5.49 0.00> <7.85 6.96 0.00> <9.51 4.59 0.00> }
triangle {<9.96 7.15 0.00> <10.41 5.49 0.00> <7.85 6.96 0.00> }
triangle {<9.51 4.59 0.00> <7.85 6.96 0.00> <12.00 2.00 0.00> }
triangle {<10.41 5.49 0.00> <10.30 5.25 0.00> <7.85 6.96 0.00> }
triangle {<7.85 6.96 0.00> <10.30 5.25 0.00> <12.00 2.00 0.00> }
}
texture { color layer1 specular 1.0 phong 10 phong_size 75 }
}
// End of GROUP2
// GROUP1 objects 
object {
union {
// GROUP1 objects 
triangle {<16.00 2.00 0.00> <16.00 6.00 0.00> <20.00 2.00 0.00> }
triangle {<20.00 6.00 0.00> <20.00 2.00 0.00> <16.00 6.00 0.00> }
triangle {<16.00 9.00 0.00> <16.00 11.00 0.00> <20.00 9.00 0.00> }
triangle {<20.00 11.00 0.00> <20.00 9.00 0.00> <16.00 11.00 0.00> }
}
texture { color layer2 specular 1.0 phong 10 phong_size 75 }
}
// End of GROUP1
object {
union {
} //end of union
texture { color layer3 specular 1.0 phong 10 phong_size 75 }
}

