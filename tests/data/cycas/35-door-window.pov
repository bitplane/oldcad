global_settings { ambient_light rgb<2,2,2> }

camera { location <9.000000,2.200000,-9.000000> look_at <0.000000,1.600000,0.000000> angle 75.000000}

background { color rgb <0.500000,0.500000,0.800000> }

sky_sphere { pigment { gradient y
color_map { [0 color rgb <1,1,1>] [1 color rgb <0,0,.2>] }
scale 2 translate -1 }
}

#declare Wall_white =
texture {
pigment { color rgbt <1.000000,0.999999,0.999999,0.000000> }
finish {
diffuse 1.000000
specular 0.000000
reflection 0.000000
}}

difference {

prism { linear_sweep linear_spline 0.000000, 2.500000, 5,
<0.000000,-0.150000>,<5.000000,-0.150000>,<5.000000,0.150000>,<0.000000,0.150000>,<0.000000,-0.150000>
texture {Wall_white}
}

prism { linear_sweep linear_spline -1.000000, 2.010000, 5,
<2.010000,1.150000>,<1.000000,1.150000>,<1.000000,-1.150000>,<2.010000,-1.150000>,<2.010000,1.150000>
texture {Wall_white}
}

prism { linear_sweep linear_spline 1.000000, 2.260000, 5,
<4.010000,1.150000>,<3.000000,1.150000>,<3.000000,-1.150000>,<4.010000,-1.150000>,<4.010000,1.150000>
texture {Wall_white}
}
}
