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
camera { location <22.50 2.01 2.50> 
         look_at <15.00 15.00 2.50> }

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
// GROUP1 objects 
object {
union {
triangle {<10.00 10.00 0.00> <10.00 20.00 0.00> <20.00 10.00 0.00> }
triangle {<20.00 20.00 0.00> <20.00 10.00 0.00> <10.00 20.00 0.00> }
triangle {<10.00 10.00 5.00> <10.00 20.00 5.00> <20.00 10.00 5.00> }
triangle {<20.00 20.00 5.00> <20.00 10.00 5.00> <10.00 20.00 5.00> }
triangle {<10.00 10.00 0.00> <10.00 20.00 0.00> <10.00 20.00 5.00> }
triangle {<10.00 20.00 5.00> <10.00 10.00 5.00> <10.00 10.00 0.00> }
triangle {<10.00 20.00 0.00> <20.00 20.00 0.00> <20.00 20.00 5.00> }
triangle {<20.00 20.00 5.00> <10.00 20.00 5.00> <10.00 20.00 0.00> }
triangle {<20.00 20.00 0.00> <20.00 10.00 0.00> <20.00 10.00 5.00> }
triangle {<20.00 10.00 5.00> <20.00 20.00 5.00> <20.00 20.00 0.00> }
triangle {<20.00 10.00 0.00> <10.00 10.00 0.00> <10.00 10.00 5.00> }
triangle {<10.00 10.00 5.00> <20.00 10.00 5.00> <20.00 10.00 0.00> }
}
texture { color layer1 specular 1.0 phong 10 phong_size 75 }
}
// End of GROUP1
