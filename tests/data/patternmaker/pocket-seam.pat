
// Created by Version 7.5.2.3

object current_object;
point current_point;
selection current_selection;


LoadObject0()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",0,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",0,1);
    }
  addpoint(0,0,"LINE");
  addpoint(6,0,"LINE");
  addpoint(6,4,"LINE");
  addpoint(0,4,"LINE");
  name_object(current_object,"Pocket");
}

main()
{
  LoadObject0();
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", -1,"NONE","SOLID_LINE",0,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",0,1);
    }
  addpoint(-0.5,-0.5,"LINE");
  addpoint(6.5,-0.5,"LINE");
  addpoint(6.5,4.5,"LINE");
  addpoint(-0.5,4.5,"LINE");

  if (is_function("version") == 1)
    {
    set_layer(0,"ON","Stitch",12582912);
    set_layer(1,"ON","Layer1",49152);
    set_layer(2,"ON","Layer2",12632064);
    set_layer(3,"ON","Layer3",192);
    set_layer(4,"ON","Layer4",12583104);
    set_layer(5,"ON","Layer5",32896);
    set_layer(6,"ON","Layer6",12632256);
    set_layer(7,"ON","Layer7",8421504);
    set_layer(8,"ON","Layer8",16711680);
    set_layer(9,"ON","Layer9",65280);
    set_layer(10,"ON","Layer10",16776960);
    set_layer(11,"ON","Layer11",255);
    set_layer(12,"ON","Layer12",16711935);
    set_layer(13,"ON","Layer13",65535);
    set_layer(14,"ON","Layer14",16777215);
    set_layer(15,"ON","Layer15",12582912);
    set_layer(16,"ON","Layer16",49152);
    set_layer(17,"ON","Layer17",12632064);
    set_layer(18,"ON","Layer18",192);
    set_layer(19,"ON","Layer19",12583104);
    set_layer(20,"ON","Layer20",32896);
    set_layer(21,"ON","Layer21",12632256);
    set_layer(22,"ON","Layer22",8421504);
    set_layer(23,"ON","Layer23",16711680);
   color("USELAYERCOLOR");
    }
  else
    {
    set_layer(0,"ON","Stitch","BLUE");
    set_layer(1,"ON","Layer1","GREEN");
    set_layer(2,"ON","Layer2","CYAN");
    set_layer(3,"ON","Layer3","RED");
    set_layer(4,"ON","Layer4","MAGENTA");
    set_layer(5,"ON","Layer5","BROWN");
    set_layer(6,"ON","Layer6","LIGHTGRAY");
    set_layer(7,"ON","Layer7","DARKGRAY");
    set_layer(8,"ON","Layer8","LIGHTBLUE");
    set_layer(9,"ON","Layer9","LIGHTGREEN");
    set_layer(10,"ON","Layer10","LIGHTCYAN");
    set_layer(11,"ON","Layer11","LIGHTRED");
    set_layer(12,"ON","Layer12","LIGHTMAGENTA");
    set_layer(13,"ON","Layer13","YELLOW");
    set_layer(14,"ON","Layer14","WHITE");
    set_layer(15,"ON","Layer15","BLUE");
    set_layer(16,"ON","Layer16","GREEN");
    set_layer(17,"ON","Layer17","CYAN");
    set_layer(18,"ON","Layer18","RED");
    set_layer(19,"ON","Layer19","MAGENTA");
    set_layer(20,"ON","Layer20","BROWN");
    set_layer(21,"ON","Layer21","LIGHTGRAY");
    set_layer(22,"ON","Layer22","DARKGRAY");
    set_layer(23,"ON","Layer23","LIGHTBLUE");
   color("USELAYERCOLOR");
    }

  pattern("NONE");
	 line("SOLID_LINE");
  grid("OFF");
  origin(-4,-3);
  scale(45);
  marker_area("OFF");
  marker_origin(0,0);
  marker_width(36);
  marker_fabric("Fabric name");
  marker_style("Style name");
  marker_notes(0, "");
  marker_notes(1, "");
  marker_notes(2, "");
}
