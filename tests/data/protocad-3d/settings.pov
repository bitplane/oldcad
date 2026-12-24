// ProtoCAD (C) Copyright 1993,1994, Trius Inc.
// Output to POV Ray tracer

#include "shapes.inc"
#include "colors.inc"
#include "textures.inc"
#declare layer1 = color red 1.00 green 0.00 blue 0.00
#declare layer2 = color red 0.00 green 1.00 blue 0.00
#declare layer3 = color red 0.00 green 0.00 blue 1.00
#declare layer4 = color red 1.00 green 1.00 blue 0.00
#declare layer5 = color red 1.00 green 0.00 blue 1.00
#declare layer6 = color red 0.00 green 1.00 blue 1.00
#declare layer7 = color red 1.00 green 1.00 blue 1.00
#declare layer8 = color red 0.50 green 0.00 blue 0.00
#declare layer9 = color red 0.00 green 0.50 blue 0.00
#declare layer10 = color red 0.00 green 0.00 blue 0.50
#declare layer11 = color red 0.50 green 0.50 blue 0.00
#declare layer12 = color red 0.50 green 0.00 blue 0.50
#declare layer13 = color red 0.00 green 0.50 blue 0.50
#declare layer14 = color red 0.50 green 0.50 blue 0.50
#declare layer15 = color red 0.25 green 0.00 blue 0.00
#declare layer16 = color red 0.25 green 0.25 blue 0.00
#declare layer17 = color red 1.00 green 0.00 blue 0.00
#declare layer18 = color red 0.00 green 1.00 blue 0.00
#declare layer19 = color red 0.00 green 0.00 blue 1.00
#declare layer20 = color red 1.00 green 1.00 blue 0.00
#declare layer21 = color red 1.00 green 0.00 blue 1.00
#declare layer22 = color red 0.00 green 1.00 blue 1.00
#declare layer23 = color red 1.00 green 1.00 blue 1.00
#declare layer24 = color red 0.50 green 0.00 blue 0.00
#declare layer25 = color red 0.00 green 0.50 blue 0.00
#declare layer26 = color red 0.00 green 0.00 blue 0.50
#declare layer27 = color red 0.50 green 0.50 blue 0.00
#declare layer28 = color red 0.50 green 0.00 blue 0.50
#declare layer29 = color red 0.00 green 0.50 blue 0.50
#declare layer30 = color red 0.50 green 0.50 blue 0.50
#declare layer31 = color red 0.25 green 0.00 blue 0.00
#declare layer32 = color red 0.25 green 0.25 blue 0.00
// Camera definition
camera { location <20.10 1.08 -0.14> 
         look_at <6.00 7.00 8.00> }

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
object { light_source { <400.00 600.00 -800.00>  color White } }

// SCENE DESCRIPTION
