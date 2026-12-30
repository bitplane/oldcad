xof 0302txt 0064
template Header {
 <3D82AB43-62DA-11cf-AB39-0020AF71E433>
 WORD major;
 WORD minor;
 DWORD flags;
}

template Vector {
 <3D82AB5E-62DA-11cf-AB39-0020AF71E433>
 FLOAT x;
 FLOAT y;
 FLOAT z;
}

template Coords2d {
 <F6F23F44-7686-11cf-8F52-0040333594A3>
 FLOAT u;
 FLOAT v;
}

template Matrix4x4 {
 <F6F23F45-7686-11cf-8F52-0040333594A3>
 array FLOAT matrix[16];
}

template ColorRGBA {
 <35FF44E0-6C7C-11cf-8F52-0040333594A3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
 FLOAT alpha;
}

template ColorRGB {
 <D3E16E81-7835-11cf-8F52-0040333594A3>
 FLOAT red;
 FLOAT green;
 FLOAT blue;
}

template IndexedColor {
 <1630B820-7842-11cf-8F52-0040333594A3>
 DWORD index;
 ColorRGBA indexColor;
}

template Boolean {
 <4885AE61-78E8-11cf-8F52-0040333594A3>
 WORD truefalse;
}

template Boolean2d {
 <4885AE63-78E8-11cf-8F52-0040333594A3>
 Boolean u;
 Boolean v;
}

template MaterialWrap {
 <4885AE60-78E8-11cf-8F52-0040333594A3>
 Boolean u;
 Boolean v;
}

template TextureFilename {
 <A42790E1-7810-11cf-8F52-0040333594A3>
 STRING filename;
}

template Material {
 <3D82AB4D-62DA-11cf-AB39-0020AF71E433>
 ColorRGBA faceColor;
 FLOAT power;
 ColorRGB specularColor;
 ColorRGB emissiveColor;
 [...]
}

template MeshFace {
 <3D82AB5F-62DA-11cf-AB39-0020AF71E433>
 DWORD nFaceVertexIndices;
 array DWORD faceVertexIndices[nFaceVertexIndices];
}

template MeshFaceWraps {
 <4885AE62-78E8-11cf-8F52-0040333594A3>
 DWORD nFaceWrapValues;
 Boolean2d faceWrapValues;
}

template MeshTextureCoords {
 <F6F23F40-7686-11cf-8F52-0040333594A3>
 DWORD nTextureCoords;
 array Coords2d textureCoords[nTextureCoords];
}

template MeshMaterialList {
 <F6F23F42-7686-11cf-8F52-0040333594A3>
 DWORD nMaterials;
 DWORD nFaceIndexes;
 array DWORD faceIndexes[nFaceIndexes];
 [Material]
}

template MeshNormals {
 <F6F23F43-7686-11cf-8F52-0040333594A3>
 DWORD nNormals;
 array Vector normals[nNormals];
 DWORD nFaceNormals;
 array MeshFace faceNormals[nFaceNormals];
}

template MeshVertexColors {
 <1630B821-7842-11cf-8F52-0040333594A3>
 DWORD nVertexColors;
 array IndexedColor vertexColors[nVertexColors];
}

template Mesh {
 <3D82AB44-62DA-11cf-AB39-0020AF71E433>
 DWORD nVertices;
 array Vector vertices[nVertices];
 DWORD nFaces;
 array MeshFace faces[nFaces];
 [...]
}

Header{
1;
0;
1;
}

Mesh {
 32;
 1.00830;0.00000;0.00000;,
 1.50015;0.98370;0.00000;,
 0.59022;2.13955;0.00000;,
 1.00830;3.00030;0.00000;,
 0.71297;0.00000;-0.71297;,
 -0.00000;0.00000;-1.00830;,
 -0.71297;0.00000;-0.71297;,
 -1.00830;0.00000;0.00000;,
 -0.71297;0.00000;0.71297;,
 0.00000;0.00000;1.00830;,
 0.71297;0.00000;0.71297;,
 1.06076;0.98370;-1.06076;,
 -0.00000;0.98370;-1.50015;,
 -1.06076;0.98370;-1.06076;,
 -1.50015;0.98370;0.00000;,
 -1.06076;0.98370;1.06076;,
 0.00000;0.98370;1.50015;,
 1.06076;0.98370;1.06076;,
 0.41735;2.13955;-0.41735;,
 -0.00000;2.13955;-0.59022;,
 -0.41735;2.13955;-0.41735;,
 -0.59022;2.13955;0.00000;,
 -0.41735;2.13955;0.41735;,
 0.00000;2.13955;0.59022;,
 0.41735;2.13955;0.41735;,
 0.71297;3.00030;-0.71297;,
 -0.00000;3.00030;-1.00830;,
 -0.71297;3.00030;-0.71297;,
 -1.00830;3.00030;0.00000;,
 -0.71297;3.00030;0.71297;,
 0.00000;3.00030;1.00830;,
 0.71297;3.00030;0.71297;;

 48;
 4;0,1,17,10;,
 4;0,10,17,1;,
 4;1,2,24,17;,
 4;1,17,24,2;,
 4;2,3,31,24;,
 4;2,24,31,3;,
 4;4,11,1,0;,
 4;4,0,1,11;,
 4;11,18,2,1;,
 4;11,1,2,18;,
 4;18,25,3,2;,
 4;18,2,3,25;,
 4;5,12,11,4;,
 4;5,4,11,12;,
 4;12,19,18,11;,
 4;12,11,18,19;,
 4;19,26,25,18;,
 4;19,18,25,26;,
 4;6,13,12,5;,
 4;6,5,12,13;,
 4;13,20,19,12;,
 4;13,12,19,20;,
 4;20,27,26,19;,
 4;20,19,26,27;,
 4;7,14,13,6;,
 4;7,6,13,14;,
 4;14,21,20,13;,
 4;14,13,20,21;,
 4;21,28,27,20;,
 4;21,20,27,28;,
 4;8,15,14,7;,
 4;8,7,14,15;,
 4;15,22,21,14;,
 4;15,14,21,22;,
 4;22,29,28,21;,
 4;22,21,28,29;,
 4;9,16,15,8;,
 4;9,8,15,16;,
 4;16,23,22,15;,
 4;16,15,22,23;,
 4;23,30,29,22;,
 4;23,22,29,30;,
 4;10,17,16,9;,
 4;10,9,16,17;,
 4;17,24,23,16;,
 4;17,16,23,24;,
 4;24,31,30,23;,
 4;24,23,30,31;;

 MeshMaterialList {
  1;
  48;
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0,
  0;;
  Material {
   0.200000;0.956863;0.050980;1.000000;;
   0.000000;
   0.000000;0.000000;0.000000;;
   0.000000;0.000000;0.000000;;
  }
 }
}
