"""An empty project, and one of each thing that the writer adds to it. ArCon+ saved them, from drawings of ours.

They name none of the program's own files, so surfaces have plain colours.
"""

import base64
import struct
import zlib

PARTS = (
    b"c-rlp32+ou8i4<v$uUVr6O!SGToED$fyv|mf|5*6h``on5t5bN!juvWG3z2Ah`Nev@V?3fU4bBrVgMs5DtMq+(xI>xYU38WTU()AbwORc5=F&D"
    b"O3m#5`hPFe-RVx|NXn~!>gT=J-S6xF{qO9~^!un1Ah2S_vZYy*vgWQ>cID#VUjqOVe1ylRVXPRnC?5tuB=C*~IFtjhI}?*>5}cX^kd9HGdfov^"
    b"vjJYh*zvPjdNe4QRvZ8g*Rk{{$S%jc7`r=zrHkNgwAqcZJT-qZyj($Px0-fCVI05#jNLhirBmQ_JdX%f0VcwrO6~Q-p#GNt*%*6Kil%&7@YP&^"
    b"HJCSW9!rme|6)1~NCC#ewRry-7`xdC11~NKwqkkeF}lhf4PYvaME@ul8#g$d>qkI)xwgD<@ByYh7)w{nI|wr7YW<xCQ+4UVFhQ60!e<w0)47nS"
    b"J3j<w=+fzMkuIG9m*~<tuu_-yz<WCWQ20idHcBRp*5w}$?YisFg1`2fzb_dMH_weFzfqiUFY*>(?0)PAUBSt4MGSm5@55gs>j~_Wg_YE2w<H3b"
    b"!1SD<bkDWPcrR=KUysCtkN^$CwfBsJhcTUneI(t>(($l&1i%K2U8m+xgvyZs4`J-qQ7oMVA7XkJ#@f8m_}~oKh@3xR>>q<fyJU9(xQxeVAA6-l"
    b"QcLzmTU&`xJmBYwQtxLfh39lJ*pY5*Y8og!^KZlcRRe`*@q&Vafx^eJ5&rg1iU$ZEkBYE?!Y8o#roDNf@MYDP*G-!5o9y-ZEUx~AO#GR$E)Cf{"
    b"EaYJk53_ifV>mBFT<77TSB`D)5%<gI;Y7oIa}1%?`6)d7wc&i0AzfmAT=-|<)rRuS(fh4loKMr|?~(6^Cz6Fm!*TF-=;S>JGy~?Leze#4pBR`g"
    b"U^Qt{Hn1qy1Ic&zA4pE{e{poZ|CKhk%ocgrmOjmJc3=^XPB6{f8))6eEBx;UgMI?N6(mqip6Z!MK!3b!k^jZV1!$AQqk@!52zTkX9YNa>v~$*4"
    b"e|s~?G=qK{N1$bYpb^w)Mw~?2lg3C}ki;4|PSJ3}L!`&1#G7#9B~o+F8g3EeR1GCgoiD*y$y^e8<p_HYW)f#td7_Cui4tkwoU{?dS)S`M;ozcJ"
    b")xJ5mjUrBNMUn|8Ng}nbF~K>RMVw12l4Ii3jU~=qz7!KqvP9Z9r|lf#94vI3a8fYh4vVuVhd8(S&M@Jefsr$N<@h*f;soNf)Selkf0!*Hd$vv@"
    b"&TDU`#^mP{ywCq{a#~b9Rd8y)B+j*y2btKDDv|bGuCEKIT=(6WZo<KbXjS{RXW<m$TstKrV*eb|aE=rar{j5#$pj=gT2{|;v6d%aK%Db)*^^)7"
    b"HC9`jz)3B|M0z)uJrnjM4U$NE_Yot_9!I3w3idSEb0kZbtZTojVGJj+{@GGWr1R=wn2AXl5^3MncJvMc<>zKb-5i-gWp{Iq7oSsm8sw2k%|U<X"
    b"AlB25+)JP@+W__sj}X<~?2<#MYwjo1^(R1m42%I4x0X<gZbH<^m<rhVAfYb46j7rhMy=JLT<ZuGEJW1khzppeDd5%(geu3Dyf-T*lxq{Ap8F?S"
    b"b#_ds4V!t_!^Pp=F)_J4dkdkQw<2n6Ojhk_CRAfRqOxPMs(d@4W;P<~oCw!|r+@2`4|Jp6Zz0q(?;~nlOa;8_NkUbBhNyF6LJiwVsN)|aD#rvh"
    b"SRyqa^A@T7kiDk?c$JUCE#plvLnKn`PUGT(u(Fpht8q9#&t!@bq#>qL3}~j9B~3(Hilhk<PM%aWvB*8}9+B2fooF&Gm_2Q2A1K&thsz-r9OsMf"
    b"sW>9Tq^N9iahsm{kXRM9-Uw}4y>PL{rtD9MGim{|DK|o!$m7DMO`XKb+2J#(Il)P@tU2NDVQY9(nv!S25sRl($*TJbPT4KI-m3E>Y?J!>pZx`K"
    b"h7=W;_&2TBWr4QNT22zjbyuMY=geL>?ai{<vL&_GZu*Wm3$|eyCr4<K9_5C?Dr)|fh?)`;YPEw<?;JqXR1;KE7$_Q+I^qcR?Q@7KiV)Q?uTg`l"
    b"N+eX_3y7K)VF3k-3fPuJs3R*7b$*z$fq1-}5u78>K9-CqHZ~Qx300b>e;qF#I@rT~8IO0&+f%}{prAl~8zo7SvMb*&RJ>*6SM#@zl71{;`PqpO"
    b"1N02-TT6=T3gY05s)o|28BTg9Te5Rjb<~VBjXlCY>>WE(OaGWL4gO&-(wRnU*F)W`%wSiEP<_>yybK=L%b(T6-)Ji@5vqr1{=#K(oXP3h{|LBW"
    b"@bV8GEau+f6_M#@d0B|()p+@Lt4p+eGhV3MQ~~|9=43D!)ZV?3U+Q#7V*)FFSG^>R2ch{FI|KJzv0kCS6$4~NC*)hL`$*f0v8|x#MXmUhrryNi"
    b"Va<lktn$^x_h6STDgj$;vBef!Y_Y`_TWqn#7F%qw#THv^vBef!Y_Y`_TWqn#7F%qw#THv^vBef!Z237$fBYcu=Pv17RoBJEgCqqT*biYHPX1By"
    b"X~z-C30=;mt#__Jr?t!ZY2eQF+X5o{ZoKLN2W7{DjWR${AVkm7#M$rWnRNd)Rl!3FU2{}6G3`-2@hF}+7}(wHK)nTZ3<JJ^nP2EqzsMF+?`NOX"
    b"Dg29U@!Qd0Lk8S{$66eEvhlO{rxn>R^y5S~9vhCD0pp<6`Q5LQl}R1*x_{+s@;Uv&Sr`9npVz<_aw_M|z}Dq!1IE%xRB{Cin4|SrYfnei?+eFc"
    b"QluWUfw2RPKkN@0hNSQ%yQe8YO`}DaDc1w--K712u|D2YB#ot-^Rg!0{Uh-`qvF-AUBo6S;yU2J@7};Ov#<$uBkIGbn^6CZx*7Em)^ky}pgxA$"
    b"jJg$d8|rq{$5C5QpFrJ#`XuU8tPi5@M12P6H|oy;?eW9<Bk=w>8pif0;_%+xnr7+_fN#nH4&$)!Hs*ho4-W~D+&=cz8$Di`ZR3J*^{3hxP8VMQ"
    b"*z%JXiEVJ?7aGRb7ZF~rk%s+WO^=cxzG(-KNfF#X@;GDx%+rtB+K-uf7xvZZ(3j@z32QX)Xgnx<%)aKlN(vqON^?EiB#<@%I9SSbpXNNfwotd~"
    b"F<NYvwo>tNPMi8=iCO8T$Xm`(!}>=QJ&6C<7)ZOv%-+wnR1<3ABS7qyNIBwkW>xJcRpX_Gc&X-^Qc>+}_e1t&VCBq7^L=?<U!Lh2jp+wwJ;`mT"
    b"pZ*dpS6y79UavXEzGg+Qs~>;Xu_7ddzCH^Xc(63Im<_p%Z6Q!&7!E4-{7q(`34u&Z53ev58aD{?an(-hGd5m+;Mlg~G7F{c$K|0*T8AuYo#{`7"
    b"&}Ms?e1d+2=W)OZg{?2Uf(>$LohdfJi)ah8NVlBQ7U?X*xzD+R#?0|m>$}Zk=4#XIKC(ZgVGN)VT^^MqB3PuTa<fKR{>@EEYTZa`+t^%EP_R<H"
    b">AzDC`NvnKVvm2YJ6&759gWz%E8j2FtW=h_zMY4w5<<=131Sb{P!DI#0+&NF8v#ZpkeL&!61&ap>H_|?TS#UuUb^y{#VfFD`@GYp8Cr4`t*Vqu"
    b"Eml`K_NvQTTp*Wn|IP1rKS^P9TYz)<eKY$Azb_Fx7mkqi?;uWC^o8v2&EDl-bZUIg_6ESkO1<CEKe82lxq37Se%x!w=ZU#o4z52A5j!>xv#fVE"
    b"q%|(;q;Od$1Zrv)FRfX16_jHwFzt_*i=X*sDE{Q;ePT-Z%g=0tTEzCf7LIjmJkKTx2Uq5pQ}|y4>aEzsPWA!iBapwTsj1{N&V4jmS<QVP+>q&K"
    b"YM7#bP?uY;;Vs5ucHlQD=8qL@wNhRjTfH$tW!;4}C%bQ6f%+C|M-0>joK~k+q6?IL>~&l<rmFktW&XFp(XzT8bMOa2#`q?M*6xahD_yP0?YArS"
    b"4UfIX!XwQs`_$~xseUj>+-_y@dS&YC&5G4^r&9W6J<nBe6M4AgLYMPoKiOLK@jL!gi7$7*9LzIZ)3ATl^zKEY!Dg$iK5I13I!qsK8r=Fu+g8;V"
    b"vF_55kz#$HmBl-hhW*>r`^36i$^^}Q9(4gs*OZfuXGJ`8yF$lCaAk7%rFf?|LH}IIu5t45Pi)cJ+c^nxS^=I_9B^0(g;@$6&r*I$`$LoKt@nrS"
    b"{k*+DbYK1a$F@JT`N~tQ=0v@e>Fd3I9uEVu{yI_5#;2wdi{rLf2^*)<9;a1weeqdr$b!Q!cLKc92@6qus76sY41IsRGyL{8NA2&+cc`pPsB5Ho"
    b")VD@4N$W)XIWD~RT_&&jJeb;f)0_c*nl4ex<9k{yPd?1OO>4g~9esHQupR6ABla_9%fg+8^2o~+lXMK_3CL}=>vF2H%lf@s`nMW|G{0;yv^TQf"
    b"nEpZ5&;J3|1WGL"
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
    TEXT,
    DIMENSION,
    ROOM,
    SUPPORT,
    CHIMNEY,
    ROOF,
) = _parts()
