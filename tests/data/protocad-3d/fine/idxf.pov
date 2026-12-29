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
camera { location <38.69 -28.05 9.00> 
         look_at <22.50 0.00 9.00> }

// Sky------- 
object { sphere { <0 0 0> 1 }
         texture { gradient <0 1 0>
  color_map { [0 1 color White color Blue] }
 ambient 1 diffuse 0 }
 color White 
scale <2500.00 2500.00 2500.00> }

// Floor-------
object {plane { <0 1 0> -3.0}
 texture { color White phong 1.0} }

// light---------
object { light_source { <1000.00 1000.00 -1000.00>  color White } }

// SCENE DESCRIPTION
object {
union {
triangle {<34.92 -0.87 15.00> <34.70 -1.71 15.00> <35.00 0.00 15.00> }
triangle {<34.33 -2.50 15.00> <33.83 -3.21 15.00> <34.70 -1.71 15.00> }
triangle {<33.21 -3.83 15.00> <32.50 -4.33 15.00> <33.83 -3.21 15.00> }
triangle {<31.71 -4.70 15.00> <30.87 -4.92 15.00> <32.50 -4.33 15.00> }
triangle {<29.13 -4.92 15.00> <28.29 -4.70 15.00> <30.00 -5.00 15.00> }
triangle {<27.50 -4.33 15.00> <26.79 -3.83 15.00> <28.29 -4.70 15.00> }
triangle {<26.17 -3.21 15.00> <25.67 -2.50 15.00> <26.79 -3.83 15.00> }
triangle {<25.30 -1.71 15.00> <25.08 -0.87 15.00> <25.67 -2.50 15.00> }
triangle {<25.08 0.87 15.00> <25.30 1.71 15.00> <25.00 0.00 15.00> }
triangle {<25.67 2.50 15.00> <26.17 3.21 15.00> <25.30 1.71 15.00> }
triangle {<26.79 3.83 15.00> <27.50 4.33 15.00> <26.17 3.21 15.00> }
triangle {<28.29 4.70 15.00> <29.13 4.92 15.00> <27.50 4.33 15.00> }
triangle {<30.87 4.92 15.00> <31.71 4.70 15.00> <30.00 5.00 15.00> }
triangle {<32.50 4.33 15.00> <33.21 3.83 15.00> <31.71 4.70 15.00> }
triangle {<33.83 3.21 15.00> <34.33 2.50 15.00> <33.21 3.83 15.00> }
triangle {<34.70 1.71 15.00> <34.92 0.87 15.00> <34.33 2.50 15.00> }
triangle {<35.00 0.00 15.00> <34.70 -1.71 15.00> <34.92 0.87 15.00> }
triangle {<33.83 -3.21 15.00> <32.50 -4.33 15.00> <34.70 -1.71 15.00> }
triangle {<30.87 -4.92 15.00> <30.00 -5.00 15.00> <32.50 -4.33 15.00> }
triangle {<28.29 -4.70 15.00> <26.79 -3.83 15.00> <30.00 -5.00 15.00> }
triangle {<25.67 -2.50 15.00> <25.08 -0.87 15.00> <26.79 -3.83 15.00> }
triangle {<25.00 0.00 15.00> <25.30 1.71 15.00> <25.08 -0.87 15.00> }
triangle {<26.17 3.21 15.00> <27.50 4.33 15.00> <25.30 1.71 15.00> }
triangle {<29.13 4.92 15.00> <30.00 5.00 15.00> <27.50 4.33 15.00> }
triangle {<31.71 4.70 15.00> <33.21 3.83 15.00> <30.00 5.00 15.00> }
triangle {<34.33 2.50 15.00> <34.92 0.87 15.00> <33.21 3.83 15.00> }
triangle {<34.70 -1.71 15.00> <32.50 -4.33 15.00> <34.92 0.87 15.00> }
triangle {<30.00 -5.00 15.00> <26.79 -3.83 15.00> <32.50 -4.33 15.00> }
triangle {<25.08 -0.87 15.00> <25.30 1.71 15.00> <26.79 -3.83 15.00> }
triangle {<27.50 4.33 15.00> <30.00 5.00 15.00> <25.30 1.71 15.00> }
triangle {<33.21 3.83 15.00> <34.92 0.87 15.00> <30.00 5.00 15.00> }
triangle {<32.50 -4.33 15.00> <26.79 -3.83 15.00> <34.92 0.87 15.00> }
triangle {<25.30 1.71 15.00> <30.00 5.00 15.00> <26.79 -3.83 15.00> }
triangle {<34.92 0.87 15.00> <26.79 -3.83 15.00> <30.00 5.00 15.00> }
} //end of union
texture { color layer1 specular 1.0 phong 10 phong_size 75 }
}

