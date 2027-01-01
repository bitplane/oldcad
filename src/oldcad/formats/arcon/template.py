"""An empty project, and one of each thing that the writer adds to it. ArCon+ saved them, from drawings of ours.

They name none of the program's own files, so surfaces have plain colours.
"""

import base64
import struct
import zlib

PARTS = (
    b"c-rlp3vd)g8i4=V&0~|SW=WPu<h4S?Ah6jyfS_b|Hbmg+atO)EU13fEL(F*y2%?_ixd^_{as!?~kV7$m5fv3wP%JZ{uny|t6?a!xp*$a;9x5h^"
    b"iieb%y}zfsvoo_Z$v%?u!Ti)uch7Wx^Y^=ZveTbb0r;0rS-i+K&NXxC;_Dau;U)kO;1j$)34NugC56xjB7l21z~MZAJvkV32ykW^Ko)vE@_h@W"
    b"O$XSEz7rRc@NkeYELi}8w~+8K$gRM%=(|6ggiGKZwAqfn0y%v;yi!TSb~$W^;v|5B=)1Qc31`3?cpnk60*r-zRm%8-An;3oT=cyx#FIZ4d_5Cj"
    b"C8qUXLc&AgzZiA^Re+IjGd_O``tGzs--}IvZJ3_`dY9Yd0ZfFUSUwW^M)i*-{t#%ZQ06xYKEkjQeOYpT`$6_hWqCVbqAJ`U#;C$>`1}fGI3H3~"
    b"_XoffRX7W-P=&MMDpfcSmZ`!{_&~)U2;Zv0TFHUos`R6wO%?wF_*=K>dy>I$=gdUXYsCr=Aa4%(9>RXm85$4QCBV0{KKu=`p29v^Tt)lr)>ME~"
    b"7@jeZK67n4J_{SbH$(9vq(E@6@|j8SD283wN3z@`oDBPi0Bl6xEpqx)s2U3J2>MnHBjGgo7{j~K*XoX^49<g1$oVt+{@IVWOY#(eYnXrf@mIZq"
    b"oU=DuTfJQIf{!Umz(-VwuF&~lM|D#}Lto)Z`34Ux?<+j<7Znxt6+VfK@OOV&+DG_gRD|^vK84ITZH;|}FQ0d9-MHDF@otaDAoedr%AYE#!jQ|{"
    b"V&;}G*TvjC&3!IBo|Cz5F|omiKd+FvV>Qps)3`?WCouQdn)@zI*sFh?m(ScAHTjvLF1G-`?@*_YNcZCt!9e5TSXeu>vK|DA0rPM#+N=GK56qX5"
    b"n$*b~802eR`aQmN=_$T1k8SY1+G-ccA`jcrXW7<v%)+rTx{133t>1K=@BL87M?r6gD5$1DE}2+Bf4XMA@8u^sXtTvBgQO~mcImeRK|2t%YuZ|0"
    b"TO){c2K_FHf)@Xgj-XmIk_4)eG(y^nB+|ffiiT58N_t{KvJNL%psLSV$t)tA>VcF~=Sk64GLw{UIozH@Ih3=zB2~wpRDo*G9LEsKS(0zl;ozcJ"
    b")}A@5hfz*`Wtt8rO`vLAW1Mr^MLAbhrYFRy8%a6$c`|f3=>pZBIjt8_&Y@zv4krUW_NX}f@+fDu=R6(GdFVO6TaJfu#*U$!rrPskEFWS^*q&|U"
    b"DChOJG7~E2Q>@SbZ@eR}p2|5jUs2A@<NN8@lPOT`IbYut(R@94dzKCdH_@{8Y|q>Ylymch?3l~vxPo)EgmT(nbm~k%oTFq#=8LpE@iNM}G@tDJ"
    b"Vz05<+7w1=Dy5|N^U0ntlGIP2+I<-j()3Z3R9i`QgOMXymS9}_)xi;rMEYk_86{m3fI&JYWeZe$uC`<MP*7ohPTb9r7*u{g<G6938flPIpsEl0"
    b"2Lq9we)Itf`l=OR|KJ!=ZH+cDjJoL|in{d_$lJgKP)TbkYW^LF8k$fB>mR15E3Zb>u$WP66)4+!iV77YYIw{UbSN^oZ6ifhU`yWbN(g1!Oi?fV"
    b"3$3~^A=Jh#tn1<8aQ}#eiamELMOjxNYGguI?Q5i{`T(MG6SAse2SrV-N7O|zt^v>f)+Qe8LVegoQO|vds8I=J@V=)hYToCFx;P=!pj{Mo;v}N-"
    b"bWr^Ts`_Kze7PTz_cQ>nv2nO*v<_x~K-IX@*w`Q}?WdR(IGkUiGsSSy0Np7D6jRK?21;6lq%kp0o-}KGk$dn1N?Jd0tj@Hcx7$)~D9CJw%OT>N"
    b"V2kdFI3mNixNNd9o1XcYvMOucG1|0Z?gE8Pxt~(busOu0{1|PbCC+Wy+(B7+J3Trz$2kten&ag?XeDb(6AE-VeDRbi7<FIHDZh)=+q}XU+oZbw"
    b"r+-N~14@c?%Gc5DvOrm9O{Xcxc3-g$=lpIsZH=PbvIV)<ZvLKf=4{72j*rnKHOdbCWz_8J5j7zp)Cvnly?YQ*6LnB&QK0Cs)Sg69-@SmSk{D6#"
    b"v+5P7>Qss<ehE>NV$2{%(G0exQPk0;h`Kb&*??~^r-WvR(~qYkii}Mqc8V%1P`{4nn+~$MFK7PtS^K<1i;9Zmw^4#1NV^MtT=`o@7Ms0&6x3q@"
    b"Nl$Ks8K7n;-&#_?DkB!gs1BCJ&9KsUvff?O=Eco$DD2_oL*B6yH7p-Jrlx$zi*%y#+Vw~mD<{<H<*Ke4otMFV8~u5O|IOA4FIP20@fR+G>qO4h"
    b"zQ^G{&MQ28sFalstB4#QNlRS3FZ(OLU*T2q^?2cKQw{X5HK#+Nkn-vEEUMKajPNi0{k(-yY=mZCY4xwUZi7VsRt(^ZPiWaHi;rq+DYg|fy`%+q"
    b"Y4SrXPSR}1%qrekx(2&!i5E;U#S~LaF~t;9Ofkh2Q%o_%6jMww#S~LaF~t;9Ofkh2Q%o_%6jMww#S~LaG38vA-uOY_xh`2u<)TYU20;h~$q!*I"
    b"R`yZyS<6wu3Z2$PE%$D?sHM~Tng8Am+x<NG9*nilLX+dgdJ&++AEvt$e)79{B3-{tmGF{8;~W!pOnV$}JdQUG`S&zhQ13z=L4Yq|;+Hz*FS5A="
    b"eB_fliG7jHe>)lqX2WfGt;wP$Yd?#BRuX+&Po~=O+F;ad7zHiX?|+ppjccFP^($YU&*|q*yYk=7ZVjKynY_3B+m@{LYjY>ioJ*L&JY|WsL>5G#"
    b"Ihqm^Vl6Qfm^e`T!~T$FNQz!^BTWI?G@7`XVgTsbP0Ak_tNoE8C@fXn7Zu^IABpc9mMkCb!VgK|@qqoldm~Fs+y>N5sE?v<M*R!w7SzW`&qdve"
    b"`UGkt>NeEvs5?-fL~TNS3Uw#y)2PpoK8U&t^*NxwQGWsG89$^y0_%^%VPr%W2X|kr4&CAa__hMz2o4MHVEWhC@Q?!OZ6ja1-RTy|F)rwrf2xh{"
    b"Wc~$!DL;D=$N@(_u2Fn_5o2_P1P^>YIZg)urX8F*S+M`a{on$ar5?4FA2W3?<g3$xduQ#7YBX>vN|2W^`I_?vA$;v?MSOBdAUy=&P#Mu?#eEXD"
    b"ShecWTC5i~QvPvHtNdk&Uhak1Th2hu`iEydg#XAGNKcQMet>D2!d3W(06#5}rbtqmRegY}>@U;!%M@|Sc(s$$56PE-Ra3{!_7u211-ffAq95t?"
    b"B)g`5dP|gCd2xw)tKu5@niWf3{`j+wWFaN|^;y`!LuKK`Y`DnC5dt-u;h=Kg-$nA75QvoNWEDnS?Eyg^rpifu%BE`%9^ZaKB(AXIgg9_v%YcO~"
    b"Q+=5bK5Q?CP0)|AG!{4|k@aO~C@6;4nfw5}n2s=u^~fn@mM+lT`+_Mb%p6_4q02mCt};xXBl^M`#Q+*p^tcKlhDC}jcPf;m-_npK*Nq^zjV<1y"
    b"qGj?!|C4#xH@Z3#d;G&);o90AXvCh~g+8u&xiWn8-OOE{5^nZZ;AgOgdpKzpxEvD62rx8-nmM*Qwad)TPGDcVg=Ol3MaynluoSzt$31D1rX^R?"
    b"Rh4wL!Rji{Ty+_X4a725ezSYMoP;R4Ex^U>xj8+!Ka}v33x|m6cMzux`a<pxX77?OI}~M3&IZ86O2DV-AGwk`UlC1$U3Y8JITOy8h3QX2_=$~!"
    b"4C|c?Y4!6vsJplW{53TT7S$}j0V=Q-i1x<I#m_xcBwu=CGoKRvdX9}y^U1l_ykPB$k|&ddg()eRGx%Q+brm+T(>*}h2;^&MXz-rJxsQ%kMswds"
    b"x8?YVYNqHPRdnMuyunyZF8n4#e_KITD;1@Q)f*vH)m>h5y6fSUsBfdTCqSLUXmxTW+CXY1uj6(J;WY;tVAd$MUMC&vCl#-IuUYRn4ZR79ynTy2"
    b"wUfM=9W)^EKQpYd#y=ALZheY(?B0=5ya%!V5TZP!jx;uYR^>dVy)i<57aA_gD`*Sbx)a8?8FaTL88m)dOM2VgQXu%m>%=|U*wid17tZv8LHu#c"
    b"N;gOo-)NMK;+@Ipne`%5&P`?R!pm*e)4gPC^~raAXHsA3dYxOKi4#1qd~(+^Ut_b;;jA@^-6_#W8~V4r*}6?Gi$u>=$<8o-&a%>-Qt-fb`8kQ6"
    b"Z!<>moX2edlNI?SGf)Y0?Y8i>Axw!J*_&*2r>NfqkT_O0WAQ_EySpbqUJJnUk_C=PVb>+m>n`c%bfPycdgBwlyT5Oq=-pF4|EZnmt-n{`>u+8!"
    b"<?4D5%wn!zRLA4>tlj5&4X&GFBxIa&JW2OGfzk`ekOfCx=>T}O1LmT7P_-f-@%rItYxM1HhTPwm?37tKP*+dqQO`<ACmgYagQ(kgxw!I+P-e#+"
    b"Gy3@bhgZ&z=UF*Fg)noq(td3?{`~Y|J682a>}SN5xw|y^5f@83;RN#I7h7xB=T+yH_j<n6@1ct6{IXTk-l+ZB@Q<>7{tv?bWqk"
)


def _parts():
    data, place = zlib.decompress(base64.b85decode(PARTS)), 0
    while place < len(data):
        size = struct.unpack_from("<I", data, place)[0]
        yield data[place + 4 : place + 4 + size]
        place += 4 + size


(
    EMPTY,
    WALL,
    SIDE,
    CUTOUT,
    WINDOW,
    BLOCK,
    DOOR,
    TEXT,
    DIMENSION,
    ROOM,
    SUPPORT,
    CHIMNEY,
    ROOF,
) = _parts()
