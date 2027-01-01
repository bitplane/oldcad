camera{
	location < 0.000, 5.000, -20.000 >
	look_at < 0.000, 0.000, 0.000 >
	angle 40.000
}

background{ rgb <0/255,0/255,0/255> }


light_source{<100,100,-100> rgb 1}
light_source{<0,10,-1000> rgb 1}

//material_00
#declare hama_mat0=material{
	texture{
		pigment{
			rgbft<10/255,200/255,30/255,0.502,0.251>
		}
	}
}


global_settings{
	adc_bailout 0.0039
	ambient_light rgb <255/255,255/255,255/255>
	assumed_gamma 2.200
	hf_gray_16 0
	irid_wavelength rgb <68/255,46/255,36/255>
	max_intersections 64
	max_trace_level 10
	number_of_waves 10
	radiosity{
		brightness 3.300
		count 100
		distance_maximum 0.000
		error_bound 0.400
		gray_threshold 0.500
		low_error_factor 0.800
		minimum_reuse 0.0150
		nearest_count 6
		recursion_limit 1
	}
}

//patch_obj_00
union{
	material{hama_mat0
	         scale <1.000,1.000,1.000>
	         rotate <0.000,0.000,0.000>
	         translate <0.000,0.000,0.000>
	}
}

