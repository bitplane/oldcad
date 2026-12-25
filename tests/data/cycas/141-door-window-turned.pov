global_settings { ambient_light rgb<2,2,2> }

camera { location <-2.000000,1.600000,-8.000000> look_at <0.000000,1.000000,5.000000> angle 60.000000}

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
<0.075000,-0.129904>,<4.405127,2.370096>,<4.255127,2.629904>,<-0.075000,0.129904>,<0.075000,-0.129904>
texture {Wall_white}
}

prism { linear_sweep linear_spline -1.000000, 2.010000, 5,
<1.165711,2.000929>,<0.291025,1.495929>,<1.441025,-0.495929>,<2.315711,0.009071>,<1.165711,2.000929>
texture {Wall_white}
}

prism { linear_sweep linear_spline 1.000000, 2.260000, 5,
<2.897762,3.000929>,<2.023076,2.495929>,<3.173076,0.504071>,<4.047762,1.009071>,<2.897762,3.000929>
texture {Wall_white}
}
}
