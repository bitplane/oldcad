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
camera { location <51.84 -31.31 0.50> 
         look_at <25.10 15.00 0.50> }

// Sky------- 
object { sphere { <0 0 0> 1 }
         texture { gradient <0 1 0>
  color_map { [0 1 color White color Blue] }
 ambient 1 diffuse 0 }
 color White 
scale <4620.00 4620.00 4620.00> }

// Floor-------
object {plane { <0 1 0> -3.0}
 texture { color White phong 1.0} }

// light---------
object { light_source { <1000.00 1000.00 -1000.00>  color White } }

// SCENE DESCRIPTION
object {
triangle {<2.00 9.00 0.00> <5.00 12.00 0.00> <8.00 9.00 0.00> }
texture { color layer1 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<14.00 2.00 0.00> <14.00 7.00 0.00> <22.00 2.00 0.00> }
triangle {<22.00 7.00 0.00> <22.00 2.00 0.00> <14.00 7.00 0.00> }
} //end of union
texture { color layer2 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
} //end of union
texture { color layer2 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<30.46 4.07 0.00> <30.35 3.64 0.00> <30.50 4.50 0.00> }
triangle {<30.17 3.25 0.00> <29.92 2.89 0.00> <30.35 3.64 0.00> }
triangle {<29.61 2.58 0.00> <29.25 2.33 0.00> <29.92 2.89 0.00> }
triangle {<28.86 2.15 0.00> <28.43 2.04 0.00> <29.25 2.33 0.00> }
triangle {<27.57 2.04 0.00> <27.14 2.15 0.00> <28.00 2.00 0.00> }
triangle {<26.75 2.33 0.00> <26.39 2.58 0.00> <27.14 2.15 0.00> }
triangle {<26.08 2.89 0.00> <25.83 3.25 0.00> <26.39 2.58 0.00> }
triangle {<25.65 3.64 0.00> <25.54 4.07 0.00> <25.83 3.25 0.00> }
triangle {<25.54 4.93 0.00> <25.65 5.36 0.00> <25.50 4.50 0.00> }
triangle {<25.83 5.75 0.00> <26.08 6.11 0.00> <25.65 5.36 0.00> }
triangle {<26.39 6.42 0.00> <26.75 6.67 0.00> <26.08 6.11 0.00> }
triangle {<27.14 6.85 0.00> <27.57 6.96 0.00> <26.75 6.67 0.00> }
triangle {<28.43 6.96 0.00> <28.86 6.85 0.00> <28.00 7.00 0.00> }
triangle {<29.25 6.67 0.00> <29.61 6.42 0.00> <28.86 6.85 0.00> }
triangle {<29.92 6.11 0.00> <30.17 5.75 0.00> <29.61 6.42 0.00> }
triangle {<30.35 5.36 0.00> <30.46 4.93 0.00> <30.17 5.75 0.00> }
triangle {<30.50 4.50 0.00> <30.35 3.64 0.00> <30.46 4.93 0.00> }
triangle {<29.92 2.89 0.00> <29.25 2.33 0.00> <30.35 3.64 0.00> }
triangle {<28.43 2.04 0.00> <28.00 2.00 0.00> <29.25 2.33 0.00> }
triangle {<27.14 2.15 0.00> <26.39 2.58 0.00> <28.00 2.00 0.00> }
triangle {<25.83 3.25 0.00> <25.54 4.07 0.00> <26.39 2.58 0.00> }
triangle {<25.50 4.50 0.00> <25.65 5.36 0.00> <25.54 4.07 0.00> }
triangle {<26.08 6.11 0.00> <26.75 6.67 0.00> <25.65 5.36 0.00> }
triangle {<27.57 6.96 0.00> <28.00 7.00 0.00> <26.75 6.67 0.00> }
triangle {<28.86 6.85 0.00> <29.61 6.42 0.00> <28.00 7.00 0.00> }
triangle {<30.17 5.75 0.00> <30.46 4.93 0.00> <29.61 6.42 0.00> }
triangle {<30.35 3.64 0.00> <29.25 2.33 0.00> <30.46 4.93 0.00> }
triangle {<28.00 2.00 0.00> <26.39 2.58 0.00> <29.25 2.33 0.00> }
triangle {<25.54 4.07 0.00> <25.65 5.36 0.00> <26.39 2.58 0.00> }
triangle {<26.75 6.67 0.00> <28.00 7.00 0.00> <25.65 5.36 0.00> }
triangle {<29.61 6.42 0.00> <30.46 4.93 0.00> <28.00 7.00 0.00> }
triangle {<29.25 2.33 0.00> <26.39 2.58 0.00> <30.46 4.93 0.00> }
triangle {<25.65 5.36 0.00> <28.00 7.00 0.00> <26.39 2.58 0.00> }
triangle {<30.46 4.93 0.00> <26.39 2.58 0.00> <28.00 7.00 0.00> }
} //end of union
texture { color layer3 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<38.50 4.50 0.00> <38.45 4.01 0.00> <33.92 5.89 0.00> }
triangle {<38.31 3.54 0.00> <38.08 3.11 0.00> <38.45 4.01 0.00> }
triangle {<37.77 2.73 0.00> <37.39 2.42 0.00> <38.08 3.11 0.00> }
triangle {<36.96 2.19 0.00> <36.49 2.05 0.00> <37.39 2.42 0.00> }
triangle {<35.51 2.05 0.00> <35.04 2.19 0.00> <36.00 2.00 0.00> }
triangle {<34.61 2.42 0.00> <34.23 2.73 0.00> <35.04 2.19 0.00> }
triangle {<33.92 3.11 0.00> <33.69 3.54 0.00> <34.23 2.73 0.00> }
triangle {<33.55 4.01 0.00> <33.50 4.50 0.00> <33.69 3.54 0.00> }
triangle {<33.55 4.99 0.00> <33.69 5.46 0.00> <33.50 4.50 0.00> }
triangle {<33.92 5.89 0.00> <38.45 4.01 0.00> <33.69 5.46 0.00> }
triangle {<38.45 4.01 0.00> <38.08 3.11 0.00> <33.69 5.46 0.00> }
triangle {<37.39 2.42 0.00> <36.49 2.05 0.00> <38.08 3.11 0.00> }
triangle {<36.00 2.00 0.00> <35.04 2.19 0.00> <36.49 2.05 0.00> }
triangle {<34.23 2.73 0.00> <33.69 3.54 0.00> <35.04 2.19 0.00> }
triangle {<33.50 4.50 0.00> <33.69 5.46 0.00> <33.69 3.54 0.00> }
triangle {<38.08 3.11 0.00> <36.49 2.05 0.00> <33.69 5.46 0.00> }
triangle {<35.04 2.19 0.00> <33.69 3.54 0.00> <36.49 2.05 0.00> }
triangle {<33.69 5.46 0.00> <36.49 2.05 0.00> <33.69 3.54 0.00> }
} //end of union
texture { color layer3 specular 1.0 phong 10 phong_size 75 }
}

object {
triangle {<30.20 11.00 0.00> <26.90 9.09 0.00> <26.90 12.91 0.00> }
texture { color layer4 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<34.68 8.91 0.00> <32.22 9.71 0.00> <36.20 11.00 0.00> }
triangle {<32.22 12.29 0.00> <34.68 13.09 0.00> <32.22 9.71 0.00> }
triangle {<36.20 11.00 0.00> <32.22 9.71 0.00> <34.68 13.09 0.00> }
} //end of union
texture { color layer4 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<41.10 9.09 0.00> <38.90 9.09 0.00> <42.20 11.00 0.00> }
triangle {<38.90 12.91 0.00> <41.10 12.91 0.00> <37.80 11.00 0.00> }
} //end of union
texture { color layer4 specular 1.0 phong 10 phong_size 75 }
}

object {
union {
triangle {<47.69 9.59 0.00> <46.38 8.83 0.00> <48.20 11.00 0.00> }
triangle {<44.90 9.09 0.00> <43.93 10.25 0.00> <46.38 8.83 0.00> }
triangle {<43.93 11.75 0.00> <44.90 12.91 0.00> <43.93 10.25 0.00> }
triangle {<46.38 13.17 0.00> <47.69 12.41 0.00> <44.90 12.91 0.00> }
triangle {<48.20 11.00 0.00> <46.38 8.83 0.00> <47.69 12.41 0.00> }
triangle {<43.93 10.25 0.00> <44.90 12.91 0.00> <46.38 8.83 0.00> }
triangle {<47.69 12.41 0.00> <46.38 8.83 0.00> <44.90 12.91 0.00> }
} //end of union
texture { color layer4 specular 1.0 phong 10 phong_size 75 }
}

