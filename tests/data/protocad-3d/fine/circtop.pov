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
camera { location <27.07 -12.25 20.00> 
         look_at <20.00 0.00 20.00> }

// Sky------- 
object { sphere { <0 0 0> 1 }
         texture { gradient <0 1 0>
  color_map { [0 1 color White color Blue] }
 ambient 1 diffuse 0 }
 color White 
scale <1000.00 1000.00 1000.00> }

// Floor-------
object {plane { <0 1 0> -3.0}
 texture { color White phong 1.0} }

// light---------
object { light_source { <1000.00 1000.00 -1000.00>  color White } }

// SCENE DESCRIPTION
object {
union {
triangle {<24.92 0.00 19.13> <24.70 0.00 18.29> <25.00 0.00 20.00> }
triangle {<24.33 0.00 17.50> <23.83 0.00 16.79> <24.70 0.00 18.29> }
triangle {<23.21 0.00 16.17> <22.50 0.00 15.67> <23.83 0.00 16.79> }
triangle {<21.71 0.00 15.30> <20.87 0.00 15.08> <22.50 0.00 15.67> }
triangle {<19.13 0.00 15.08> <18.29 0.00 15.30> <20.00 0.00 15.00> }
triangle {<17.50 0.00 15.67> <16.79 0.00 16.17> <18.29 0.00 15.30> }
triangle {<16.17 0.00 16.79> <15.67 0.00 17.50> <16.79 0.00 16.17> }
triangle {<15.30 0.00 18.29> <15.08 0.00 19.13> <15.67 0.00 17.50> }
triangle {<15.08 0.00 20.87> <15.30 0.00 21.71> <15.00 0.00 20.00> }
triangle {<15.67 0.00 22.50> <16.17 0.00 23.21> <15.30 0.00 21.71> }
triangle {<16.79 0.00 23.83> <17.50 0.00 24.33> <16.17 0.00 23.21> }
triangle {<18.29 0.00 24.70> <19.13 0.00 24.92> <17.50 0.00 24.33> }
triangle {<20.87 0.00 24.92> <21.71 0.00 24.70> <20.00 0.00 25.00> }
triangle {<22.50 0.00 24.33> <23.21 0.00 23.83> <21.71 0.00 24.70> }
triangle {<23.83 0.00 23.21> <24.33 0.00 22.50> <23.21 0.00 23.83> }
triangle {<24.70 0.00 21.71> <24.92 0.00 20.87> <24.33 0.00 22.50> }
triangle {<25.00 0.00 20.00> <24.70 0.00 18.29> <24.92 0.00 20.87> }
triangle {<23.83 0.00 16.79> <22.50 0.00 15.67> <24.70 0.00 18.29> }
triangle {<20.87 0.00 15.08> <20.00 0.00 15.00> <22.50 0.00 15.67> }
triangle {<18.29 0.00 15.30> <16.79 0.00 16.17> <20.00 0.00 15.00> }
triangle {<15.67 0.00 17.50> <15.08 0.00 19.13> <16.79 0.00 16.17> }
triangle {<15.00 0.00 20.00> <15.30 0.00 21.71> <15.08 0.00 19.13> }
triangle {<16.17 0.00 23.21> <17.50 0.00 24.33> <15.30 0.00 21.71> }
triangle {<19.13 0.00 24.92> <20.00 0.00 25.00> <17.50 0.00 24.33> }
triangle {<21.71 0.00 24.70> <23.21 0.00 23.83> <20.00 0.00 25.00> }
triangle {<24.33 0.00 22.50> <24.92 0.00 20.87> <23.21 0.00 23.83> }
triangle {<24.70 0.00 18.29> <22.50 0.00 15.67> <24.92 0.00 20.87> }
triangle {<20.00 0.00 15.00> <16.79 0.00 16.17> <22.50 0.00 15.67> }
triangle {<15.08 0.00 19.13> <15.30 0.00 21.71> <16.79 0.00 16.17> }
triangle {<17.50 0.00 24.33> <20.00 0.00 25.00> <15.30 0.00 21.71> }
triangle {<23.21 0.00 23.83> <24.92 0.00 20.87> <20.00 0.00 25.00> }
triangle {<22.50 0.00 15.67> <16.79 0.00 16.17> <24.92 0.00 20.87> }
triangle {<15.30 0.00 21.71> <20.00 0.00 25.00> <16.79 0.00 16.17> }
triangle {<24.92 0.00 20.87> <16.79 0.00 16.17> <20.00 0.00 25.00> }
} //end of union
texture { color layer1 specular 1.0 phong 10 phong_size 75 }
}

