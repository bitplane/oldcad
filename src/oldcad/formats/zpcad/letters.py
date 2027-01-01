"""The program's own letters, traced from plots that it made of them.

Each font has the letters of the Atari's numbers from 33 on, with an underscore for one that isn't there. The
first sign of a letter is how far it is to the next one. Then there are an x and a y for each point of its
lines, with a full stop between two lines. Every sign stands for a number, and they're in the order of `_SIGNS`.
"""

import string
from dataclasses import dataclass

from oldcad.formats.gem.tables import decode
from oldcad.shared.lettering import KNOWN, Lettering

_SIGNS = {
    sign: number - 16
    for number, sign in enumerate(string.ascii_uppercase + string.ascii_lowercase + string.digits + "+-*/<>=;:")
}
_FIRST = 33
TALL = 21  # steps of the grid in a capital, and in the width that a file has
BLANK = 16  # steps from a space to the next letter

# fmt: off
_ISONORM = """
aVlVY.VSURVQWRVS fVlVjUhTg.agbhcjcl ifcTc.TVfV.ZNdl.ZlVN hTSURWQaQcRdSeUeWdYcZaaUeTgTiUkWlaldk.apaM.WMWp
xYlWlUkTiTgUeWdYdaebgbiakYl.olaQ.rZpZnYmWmUnSpRrRtSuUuWtYrZ jgWaRYQWQURTTTVUXXaaebgbiakYlWlUkTiTgUeXaeQ YVlVjUhTg
bXlWjUdUVWPXN bUlVjXdXVVPUN gTXdX.bcVS.VcbS gYcYS.TXdX WTRTPSN fTXcX WTSSRTQURTS hTNel
galWlVkUiTfTWUTVRWQaQbRcTdWdfcibkal bTgYlYQ gTiUkWlZlbkcjdhdfcdTQdQ fTlXlakbjchcfbdac.VcacbbcYcUaRXQTQ gXlSVeV.aaaQ
fclTlTbZbbacYcTbRZQTQ galWhUeTaTUUSVRXQZQbRcSdUdZcbZcUc gTiTldlXQ hWcUgUiVkXlalckdidgbcdaeXeUdSaQXQUSTUTXUaWcbc
gcZXZUaTcThUjVkXlZlbkcjdhdbcXaUXRVQ WTbSaTZUaTb.TSSRTQURTS WTbSaTZUaTb.TRTPSN ifkTafQ gTcdc.dVTV iTkfaTQ
fTkWlYlbkcjcfbdZcYbYW.YSXRYQZRYS
rlTkSiRfQcQZRXSVUUWTZTcUfVhXjZkclflikkjmhnfocoanXlVjViWiYjg.ighYhWjV.idhffgcgaeZbZYaW.cgafZeYbYYZWbVeVgWhY
kTQalhQ.fWVW iUQUlbldkeiefddbcdbeafYfUeScQUQ.Ucbc gdlXlVkUiUTVRXQdQ iUlUQaQdReSfUfhejdkalUl gdlUlUQdQ.bbUb
gdlUlUQ.Ubdb iflXlVkUiUUVSWRYQfQfccc kUlUQ.gQgl.gbUb YUlUQ dZlZUYSWQSQ iUlUQ.UbVbfl.YefQ gUlUQdQ mUQUlbbiliQ
kUQUlgQgl iXlVkUjTgTVUSVRXQbQdReSfVfgejdkblXl iUQUlaldkfifddaaZUZ lXlVkUjTgTVUSVRXQbQdReSfVfgejdkblXl.bViQ
jUQUlbldkfigggefcdabZfQ.bZUZ hdkalWlUkTiTgUeaacZdYeWeUdScRaQWQURTS iflTl.ZlZQ kUlUWVTXRZQbQdRfTgWgl iSlZQgl
mSlWQbegQkl kTlhQ.hlTQ iSlZdgl.ZdZQ iTlflTQfQ aXlUlUNXN hTleN aTlWlWNTN gTcYjdc hTOeO YTlTjUhVg
gceWeUdTbTTURWQZQbRcS.cecSeQ gUlUQaQcRdTdbcdaeUe ebeWeUdTbTTURWQbQ gclcQWQURTTTbUdWece fcQWQURTTTbUdWeZebdcbcXTX
eblYlWkViVQ.Seae gcQWQURTTTbUdWececMbKZJUJ hUlUQ.UeaecddbdQ YUQUe.UlTkUjVkUl aSJUJWKXMXe.XlWkXjYkXl fUlUQ.UYde.XacQ
YTlTTURWQ mUQUeaebdbQ.bdcefehdibiQ hUQUeaecddbdQ gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe gUJUeaecddbdTcRaQUQ
gcQWQURTTTbUdWececJ eUQUeZebdcb fccbdZeXeVdUbVZbWcVcTbRYQWQURTS cVQVl.Seae hUeUTVRXQdQde eSeXQce kTeWQaZeQhe
gTedQ.deTQ gTeYS.deYSWMVKTJ fTeceYYTQcQ bYlWlVkVaTZVYVOWNYN YUlUN bTlVlWkWaYZWYWOVNTN mTaUbWcYcabcZeYgYiZja _ _
hUeUTVRXQdQde.VlUkVjWkVl.clbkcjdkcl fcQWQURTTTbUdWeZebdcbcXTX.Whcl gceWeUdTbTTURWQZQbRcS.cecSeQ.ViYlbi
gceWeUdTbTTURWQZQbRcS.cecSeQ.UlTkUjVkUl.blakbjckbl gceWeUdTbTTURWQZQbRcS.cecSeQ.Vlbh
gceWeUdTbTTURWQZQbRcS.cecSeQ.YiXhYgZhYi ebeWeUdTbTTURWQbQ.XQXOZOaNaLZKXJ fcQWQURTTTbUdWeZebdcbcXTX.UiXlai
fcQWQURTTTbUdWeZebdcbcXTX.UlTkUjVkUl.blakbjckbl fcQWQURTTTbUdWeZebdcbcXTX.Vlbh aVQVe.SiRhSgThSi.YiXhYgZhYi
aVQVe.SiVlYi aVQVe.SlYh kTQalhQ.fWVW.WqVpWoXpWq.eqdpeofpeq kTQalhQ.fWVW.ambnboapZoZnam gdlUlUQdQ.bbUb.Vmbq
jTaTbUdVeWeYdZbZUYRWQVQURTTTUUWWXgXgbfddeceadZb.ZUaScQdQfRgTgU hSQZlZQfQ.ebWb.Zlfl
gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe.ViYlbi gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe.UlTkUjVkUl.blakbjckbl
gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe.Vlbh hUeUTVRXQdQde.WiZlci hUeUTVRXQdQde.Vlbh _
iXlVkUjTgTVUSVRXQbQdReSfVfgejdkblXl.VqUpVoWpVq.dqcpdoepdq kUlUWVTXRZQbQdRfTgWgl.WqVpWoXpWq.eqdpeofpeq _
khRfQeQcRaTXVVVUUURVQXQYRYUXWVcVfWiYkalbldkei.YaTa _
ibQYQ.dRbQ.eSdR.fUeS.fafU.ecfa.cdec.cdad.eecd.fgee.fifg.ekfi.clek.Wlcl.UkWl.TiUk.TiTJ _
gceWeUdTbTTURWQZQbRcS.cecSeQ.Whcl aVQVe.ShYl gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe.Xhdl hUeUTVRXQdQde.Whcl
hUQUeaecddbdQ.VjVkWlYlajbjckcl kUQUlgQgl.fpfoencnZqWqUpUn _ _ fcRZQXQURTSTWUYWZXaXf.XnWmXlYmXn _ _ _ _
WTQTd.TlSkTjUkTl _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _ _ _ _ _ _ gXeVdUcTaTUUSVRXQZQbRcSdUdaccbdZeXe.SQee
"""
_ROMAN = """
bVaUiUkVlVXWXWlVl.WlXkXiWa.VTUSURVQWQXRXSWTVT.VSVRWRWSVS iUeWkVlUkUeVk.defkeldkdeek _
kYpYM.cpcM.ggghfhffhfhhgjfkclYlVkTiTfUdXbdZfYgWgTfR.UfVdXcdafZgX.VkUiUgVeXddbgZhXhUgSfRcQYQVRUSTUTWVWVUUUUV _
qmcmdldlbnbndmelekdjbhWfTdRbQXQVRUTUWVYbcdeegeidkblZkYiYfZcbZfUiRkQmQnSnT.WRVTVWWYXZ.deei.egdk.ZkYg.ZdbafViSkR.ZQXRWTWWXYbc.YiZecagVjSlRmRnS
ZUeWkVlUkUeVk eapYnWkUgTbTXUSWOYLaJ.WjVgUcUWVSWP.YnXlWiVcVWWQXNYL
eUpWnYkagbbbXaSYOWLUJ.YjZgacaWZSYP.WnXlYiZcZWYQXNWL gYZYlXkZaYZXaZkYl.dcTiUiccdcddThTi.TcdiciUcTcTddhdi
pdRcRcididR.lZlaUaUZlZ bUMWNXPXSWTVTUSURVQWQXRWN.VSVRWRWSVS.WQXP plZlaUaUZlZ bVTUSURVQWQXRXSWTVT.VSVRWRWSVS
nTJSJkplpTJ kZlblekghhchZgUeRbQZQWRUUTZTcUhWkZlXkWiVdVYWTXRZQ.WjVhUdUYVUWS.eSfUgYgdfhej.bQdReTfYfdeidkbl
kZjZQ.ajaR.bQblYiWh.VQfQ.ZRXQ.ZSYQ.bScQ.bRdQ
kUhUgVgVhUh.UiViWhWgVfUfTgThUjVkYlclfkgjhhhfgddbYZWYUWTTTQ.fjghgffd.clekfhffedcbYZ.TSUTWTbSfShT.gSfRbRWTbQfQgRhThV
kUhUgVgVhUh.UiViWhWgVfUfTgThUjVkYlclfkgigffdcc.ekfiffed.bldkeiefddbcdbeafXfUeRcQ.ZcccebgZhXhUgSfRcQYQVRUSTUTVUWVWWVWUVTUT.fZgXgUfS.UVUUVUVVUV
kbibQ.cjcR.dQdlSWiW.YQgQ.bRZQ.bSaQ.dSeQ.dRfQ
kUTVTWUWVVWUWTVTUUSVRYQbQeRgThWhYgbedbeYeVdTbVlfldkZjVj.fbgZgVfT.beddecfZfVeSdRbQ.UVUUVUVVUV.Vkdk
keiehfhfiei.fjejdidhegfgghgifkdlalXkViUgTcTWUTWRZQbQeRgThWhXgaecbdZdXcWbVZ.WiVgUcUWVTWS.fTgVgYfa.alYkXjWhVdVWWTXRZQ.bQdReSfVfYebdcbd
kTlTf.gfbaZXYUYQaQaUbYcagfhihlgjfidiYlWlUjThUiWjYjdi.bZaXZUZQ.VjWkYkaj
kYlclfkgigffdccYcVdUfUiVkYlXkWiWfXdYcVbUaTYTUUSVRYQcQfRgShUhYgafbccddefeidkcl.WkViVfWd.edfffiek.VaUYUUVS.fSgUgYfa.YcWbVYVUWRYQ.cQeRfUfYebcc
kVUVTWTWUVU.fceadZbYZYWZUbTeTfUiWkZlblekgihfhZgVfTdRaQXQVRUTUUVVWVXUXTWSVS.VbUdUgVi.ejfigfgZfVeT.ZYXZWaVdVgWjXkZl.bldkeifffYeUdScRaQ
bVeUdUcVbWbXcXdWeVe.VdVcWcWdVd.VTUSURVQWQXRXSWTVT.VSVRWRWSVS
bVeUdUcVbWbXcXdWeVe.VdVcWcWdVd.UMWNXPXSWTVTUSURVQWQXRWN.VSVRWRWSVS.WQXP _ pldleUeUdld.lVlWUWUVlV _
jUgUhVhVfTfThUjVkXlblekfjghgffdecaa.ejfifeed.bldkeieedccb.ZaZXaXaaZa.ZTYSYRZQaQbRbSaTZT.ZSZRaRaSZS _
khQalTRSQ.ZifQ.aigQ.VWeW.RQXQ.cQjQ.TRVQ.fRdQ.fSeQ.gSiQ
mVlVQ.WkWR.XlXQ.Slelhkijjhjfidhcebgchehigkel.hjihifhd.XbebhaiZjXjUiShReQSQ.hZiXiUhS.ebgahYhTgReQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ
lhiilifhifkdlalXkViUgTdTYUVVTXRaQdQfRhTiV.WiVgUdUYVVWT.alYkWhVdVYWUYRaQ
mVlVQ.WkWR.XlXQ.SlclfkhiigjdjYiVhTfRcQSQ.gihgidiYhVgT.clekghhdhYgUeRcQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ
lVlVQ.WkWR.XlXQ.Slilifhl.Xbdb.dXdfcbdX.SQiQiWhQ.TlVk.UlVj.YlXj.ZlXk.dlik.flij.glii.ddbbdZ.dcZbda.VRTQ.VSUQ.XSYQ.XRZQ.dQiR.fQiS.gQiT
kVlVQ.WkWR.XlXQ.Slilifhl.Xbdb.dXdfcbdX.SQaQ.TlVk.UlVj.YlXj.ZlXk.dlik.flij.glii.ddbbdZ.dcZbda.VRTQ.VSUQ.XSYQ.XRZQ
nhiilifhifkdlalXkViUgTdTYUVVTXRaQdQfRhRiQiY.WiVgUdUYVVWT.alYkWhVdVYWUYRaQ.hXhS.gYgSfR.dYlY.eYgX.fYgW.jYiW.kYiX
oVlVQ.WkWR.XlXQ.hlhQ.ikiR.jljQ.Slal.elml.Xbhb.SQaQ.eQmQ.TlVk.UlVj.YlXj.ZlXk.flhk.glhj.kljj.lljk.VRTQ.VSUQ.XSYQ.XRZQ.hRfQ.hSgQ.jSkQ.jRlQ
cVlVQ.WkWR.XlXQ.Slal.SQaQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ
gZlZUYRXQ.akaUZR.blbUaRXQVQTRSTSVTWUWVVVUUTTT.TVTUUUUVTV.Wlel.XlZk.YlZj.clbj.dlbk
mVlVQ.WkWR.XlXQ.XZikhl.abhQ.bbiQ.bdjQ.Slal.flll.SQaQ.eQlQ.TlVk.UlVj.YlXj.ZlXk.klik.VRTQ.VSUQ.XSYQ.XRZQ.fQhSkQ
iVlVQ.WkWR.XlXQ.Slal.SQhQhWgQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ.cQhR.eQhS.fQhT
qTQVRVlcQjljQ.WlcT.dTXlSl.kkkR.lllQ.jlol.SQYQ.gQoQ.TlVk.mllj.nllk.VRXQ.jRhQ.jSiQ.lSmQ.lRnQ
oTQVRVljQjkhl.WliT.jTXlSl.glml.SQYQ.TlVk.lljk.VRXQ
malclfkhiigjcjZiVhTfRcQaQXRVTUVTZTcUgViXkalYkWhVdVYWUYRaQ.WiVgUdUYVVWT.gThViYidhggi.cQeRgUhYhdghekcl
mVlVQ.WkWR.XlXQ.SlelhkijjhjeichbeaXa.hjihiehc.elgkhihdgbea.SQaQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ
malclfkhiigjcjZiVhTfRcQaQXRVTUVTZTcUgViXkalYkWhVdVYWUYRaQ.WiVgUdUYVVWT.gThViYidhggi.cQeRgUhYhdghekcl.XTYVaWbWdVeTfNgLiLjNjP.fPgNhMiM.eTgOhNiNjO
mVlVQ.WkWR.XlXQ.SlelhkijjhjfidhcebXb.hjihifhd.elgkhihegceb.bbdaeYgShQjQkSkU.gUhSiRjR.daeZhTiSjSkT.SQaQ.TlVk.UlVj.YlXj.ZlXk.VRTQ.VSUQ.XSYQ.XRZQ
kgihlhfgiekblYlVkTiTfUdXbdZfYgWgTfR.UfVdXcdafZgX.VkUiUgVeXddbgZhXhUgSfRcQZQWRUTTWTQUT
kTlSfSlilifhl.ZlZQ.akaR.blbQ.WQeQ.UlSi.VlSj.XlSk.dlik.flij.glii.ZRXQ.ZSYQ.bScQ.bRdQ
oVlVWWTYRbQdQgRiTjWjkhl.WkWVXT.XlXVYSZRbQ.Slal.glml.TlVk.UlVj.YlXj.ZlXk.lljk
kTlaQaTUl.VlbT.aQhkfl.RlYl.dljl.SlUj.WlVj.XlVk.ilhk
oUlYQYVVl.WlZV.YQZVclgQgVdl.hVelcl.gQkkil.RlZl.hlnl.SlVk.TlVj.XlWj.YlWk.mlkk
kTlfQ.UlgQ.VlhQ.elgkURSQ.RlYl.dljl.RQXQ.cQjQ.SlVjWl.XlVk.ilgk.URWQ.fRdQ.eQfSiQ
mTlaaaQ.UlbabR.VlcacQ.caikgl.RlYl.flll.XQfQ.SlUk.XlVk.klik.aRYQ.aSZQ.cSdQ.cReQ
kVQhlTlTfUl.flTQhQhWgQ.glUQ.VlTi.WlTj.YlTk.cQhR.eQhS.fQhT _ _ _ _ _ _
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ
lVlVQWRYR.WkWS.SlXlXR.XbYdaecefdhbiYiWhTfRcQaQYRXT.gbhZhVgT.ceedfcgZgVfSeRcQ.TlVk.UlVj
jfafbebeZgZgbedceZeWdUbTYTWUTWRZQbQeRgT.VbUZUVVT.ZeXdWcVZVVWSXRZQ
leleQjQ.fkfR.blglgQ.ebddbeZeWdUbTYTWUTWRZQbQdReT.VbUZUVVT.ZeXdWcVZVVWSXRZQ.clek.dlej.gShQ.gRiQ
jVYgYgafcedbeZeWdUbTYTWUTWRZQbQeRgT.fZfaec.VbUZUVVT.eYebddbe.ZeXdWcVZVVWSXRZQ
ecjckbkbididkclZlXkWjVgVQ.XjWgWR.ZlYkXiXQ.Sebe.SQaQ.VRTQ.VSUQ.XSYQ.XRZQ
jfdgchdgefeddccdadYcW.YeaecddceaeYdWcVaUYUWVVWUYUaVcWdYeXdWbWXXVYU.WcVaVYWW.aUbVcXcbbdae.VWUVTTTSUQVPYOcOfNgM.VQYPcPfO.TSURXQcQfPgNgMfKcJWJTKSMSNTPWQUPTNTMUKWJ
nVlVQ.WkWR.SlXlXQ.XaYcZdbeeegdhciZiQ.gchZhR.eefdgagQ.SQaQ.dQlQ.TlVk.UlVj.VRTQ.VSUQ.XSYQ.XRZQ.gReQ.gSfQ.iSjQ.iRkQ
cVlVjXjXlVl.WlWj.VkXk.VeVQ.WdWR.SeXeXQ.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ
dXlXjZjZlXl.YlYj.XkZk.XeXNWKVJ.YdYOXL.UeZeZOYLXKVJSJRKRMTMTKSKSL.VeXd.WeXc
mVlVQ.WkWR.SlXlXQ.XUgdee.bYiQ.bXhQ.aXgQ.deke.SQaQ.dQkQ.TlVk.UlVj.jegd.VRTQ.VSUQ.XSYQ.XRZQ.gSeQ.fSjQ
cVlVQ.WkWR.SlXlXQ.SQaQ.TlVk.UlVj.VRTQ.VSUQ.XSYQ.XRZQ
vVeVQ.WdWR.SeXeXQ.XaYcZdbeeegdhciZiQ.gchZhR.eefdgagQ.iajckdmeperdsctZtQ.rcsZsR.peqdrarQ.SQaQ.dQlQ.oQwQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.gReQ.gSfQ.iSjQ.iRkQ.rRpQ.rSqQ.tSuQ.tRvQ
nVeVQ.WdWR.SeXeXQ.XaYcZdbeeegdhciZiQ.gchZhR.eefdgagQ.SQaQ.dQlQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.gReQ.gSfQ.iSjQ.iRkQ.ScTZTR.QeRdSaSQ.PQXQ.SRQQ.SSRQ.USVQ.URWQ
kZebeedgbhYhWgTeRbQZQWRUTTWTYUbWdZeXdWcVZVVWSXRZQ.VbUZUVVT.fTgVgZfb.bQdReSfVfZecddbe
lVeVJ.WdWK.SeXeXJ.XbYdaecefdhbiYiWhTfRcQaQYRXT.gbhZhVgT.ceedfcgZgVfSeRcQ.SJaJ.TeVd.UeVc.VKTJ.VLUJ.XLYJ.XKZJ
kedeJ.fcfK.ddfdgegJ.ebddbeZeWdUbTYTWUTWRZQbQdReT.VbUZUVVT.ZeXdWcVZVVWSXRZQ.bJjJ.eKcJ.eLdJ.gLhJ.gKiJ
hVeVQ.WdWR.SeXeXQ.eceddddbfbfdeeceadYbXY.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ
hdceeeadccdaeWeUdTcTaUYWXbWdVeS.UdTa.UZWYbXdW.eVdR.TcUaWZbYdXeVeSdRbQXQVRUSTUTQUS
feTdRbQZQXRWSVVVjXlXUYRZQ.WjWUXS.Sebe nVeVVWSXRZQcQeRfSgU.WdWUXS.SeXeXUYRZQ.gegQlQ.hdhR.deieiQ.TeVd.UeVc.iSjQ.iRkQ
iTeZQaSfdde.UeZS.VeaS.ReYe.behe.SeVc.XeVd.gefd oUeYQZTcegQhTkdie.VeYT.WeZT.degT.ceeehT.ReZe.hene.SeVd.YeWd.mekd
kUeeQ.VefQ.WegQ.defdVRTQ.SeZe.ceie.SQYQ.bQiQ.TeVd.YeWd.hefd.VRXQ.eRcQ.fRhQ
jUeaQ.VeaS.WebS.SLSKTKTMRMRKSJUJWKYMbSgdee.SeZe.ceie.TeWc.YeWd.hegd
ideTQfQfUeQ.eeUQ.VQfeTeTaUe.VeTb.WeTc.YeTd.aQfR.cQfS.dQfT _ _ _ _ _ _
nVeVVWSXRZQcQeRfSgU.WdWUXS.SeXeXUYRZQ.gegQlQ.hdhR.deieiQ.TeVd.UeVc.iSjQ.iRkQ.WiVhVgWfXfYgYhXiWi.WhWgXgXhWh.fiehegffgfhghhgifi.fhfgggghfh
jVYgYgafcedbeZeWdUbTYTWUTWRZQbQeRgT.fZfaec.VbUZUVVT.eYebddbe.ZeXdWcVZVVWSXRZQ.YgblcmdmelekdjYg.ZhcldldkZh.bjdl
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ.VfZldfZkVf
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ.UiThTgUfVfWgWhViUi.UhUgVgVhUh.dichcgdfeffgfheidi.dhdgegehdh
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ.VkVlWmXmYlbgWjVk.WkWlXlahWk.WlYj
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ.akYkWiWgYeaecgciak.ajYjXiXgYfafbgbiaj
jfafbebeZgZgbedceZeWdUbTYTWUTWRZQbQeRgT.VbUZUVVT.ZeXdWcVZVVWSXRZQZOdLdJaHZHYI.aHcHeIeMbObQ.aQaObN
jVYgYgafcedbeZeWdUbTYTWUTWRZQbQeRgT.fZfaec.VbUZUVVT.eYebddbe.ZeXdWcVZVVWSXRZQ.WfalefakWf
jVYgYgafcedbeZeWdUbTYTWUTWRZQbQeRgT.fZfaec.VbUZUVVT.eYebddbe.ZeXdWcVZVVWSXRZQ.ViUhUgVfWfXgXhWiVi.VhVgWgWhVh.eidhdgefffggghfiei.ehegfgfheh
jVYgYgafcedbeZeWdUbTYTWUTWRZQbQeRgT.fZfaec.VbUZUVVT.eYebddbe.ZeXdWcVZVVWSXRZQ.WlWmXnYnZmchXkWl.XlXmYmbiXl.XmZk
cVeVQ.WdWR.SeXeXQ.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.RiQhQgRfSfTgThSiRi.RhRgSgShRh.aiZhZgafbfcgchbiai.ahagbgbhah
cVeVQ.WdWR.SeXeXQ.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.SfWlafWkSf
cVeVQ.WdWR.SeXeXQ.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.SkSlTmUmVlYgTjSk.TkTlUlXhTk.TlVj
khQalTRSQ.ZifQ.aigQ.VWeW.RQXQ.cQjQ.TRVQ.fRdQ.fSeQ.gSiQ.VoUnUmVlWlXmXnWoVo.VnVmWmWnVn.eodndmelflgmgnfoeo.enemfmfnen
khQalTRSQ.ZifQ.aigQ.VWeW.RQXQ.cQjQ.TRVQ.fRdQ.fSeQ.gSiQ.brZrXpXnZlbldndpbr.bqZqYpYnZmbmcncpbq
lVlVQ.WkWR.XlXQ.Slilifhl.Xbdb.dXdfcbdX.SQiQiWhQ.TlVk.UlVj.YlXj.ZlXk.dlik.flij.glii.ddbbdZ.dcZbda.VRTQ.VSUQ.XSYQ.XRZQ.dQiR.fQiS.gQiT.YnbsctdteserdqYn.ZocsdsdrZo.bqds
nTbTcUcUaSaScTdVeZebdbTaRYQVQSRRTRUSWaYbZ.bbadZe.aYUWTUTTURVQ.TRSTSUTW.bVcSdRfQhQjRlT.fQcRbS.bYlYlakcjdgeeebdbbcdee.geidjbjY.kYkajc
mRQWQ.VQTRSQ.TRbllllg.lVlQbQbl.aiaQ.bScQ.dQbR.gQlR.lSiQ.jQlT.lVkQ.Xbhb.hXhfgbhX.hZfbhd.hcdbha.bjcl.dlbk.gllk.ljil.jlli.lgkl
kZebeedgbhYhWgTeRbQZQWRUTTWTYUbWdZeXdWcVZVVWSXRZQ.VbUZUVVT.fTgVgZfb.bQdReSfVfZecddbe.WfalefakWf
kZebeedgbhYhWgTeRbQZQWRUTTWTYUbWdZeXdWcVZVVWSXRZQ.VbUZUVVT.fTgVgZfb.bQdReSfVfZecddbe.ViUhUgVfWfXgXhWiVi.VhVgWgWhVh.eidhdgefffggghfiei.ehegfgfheh
kZebeedgbhYhWgTeRbQZQWRUTTWTYUbWdZeXdWcVZVVWSXRZQ.VbUZUVVT.fTgVgZfb.bQdReSfVfZecddbe.WkWlXmYmZlcgXjWk.XkXlYlbhXk.XlZj
nVeVVWSXRZQcQeRfSgU.WdWUXS.SeXeXUYRZQ.gegQlQ.hdhR.deieiQ.TeVd.UeVc.iSjQ.iRkQ.XgbmfgblXg
nVeVVWSXRZQcQeRfSgU.WdWUXS.SeXeXUYRZQ.gegQlQ.hdhR.deieiQ.TeVd.UeVc.iSjQ.iRkQ.XkXlYmZmaldgYjXk.YkYlZlchYk.Ylaj _
malclfkhiigjcjZiVhTfRcQaQXRVTUVTZTcUgViXkalYkWhVdVYWUYRaQ.WiVgUdUYVVWT.gThViYidhggi.cQeRgUhYhdghekcl.WpVoVnWmXmYnYoXpWp.WoWnXnXoWo.fpeoenfmgmhnhogpfp.fofngngofo
oVlVWWTYRbQdQgRiTjWjkhl.WkWVXT.XlXVYSZRbQ.Slal.glml.TlVk.UlVj.YlXj.ZlXk.lljk.YpXoXnYmZmanaoZpYp.YoYnZnZoYo.hpgognhmimjnjoiphp.hohninioho
_ mjThRfQeQcRaTXVUVTTTRUQWQXSXUWWUcUfViXkZlalckdi.XbSb _
naQUQ.UQWR.VQWS.WQWe.WeXi.XiZk.Zkbl.blel.elhk.hkjh.jhjf.jfhd.hdec.ecdc.dcce.ceca.cadc.echb.hbjY.jYjW.jWiU.iUeT.eTdT.cRdT.cVcR.dTcV.hUiW.iWiZ.iZhb.hdif.ifii.iihk.bkdl.Zibk.YgZi.YQYg.YRaQ.YSZQ.XfXR.YiXf.akYi
_
kVbVcWcWaUaUcVdXebeddecfafTgRhQ.dceaeTfR.becddbdTeRhQiQ.dZcYXXUWTUTTURXQaQcRdT.VWUUUTVR.cYYXWWVUVTWRXQ.XgalbmcmdldkcjXg.YhblclckYh.ajcl
cVeVQ.WdWR.SeXeXQ.SQaQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.UgXlYmZmalakZjUg.VhYlZlZkVh.XjZl
kZebeedgbhYhWgTeRbQZQWRUTTWTYUbWdZeXdWcVZVVWSXRZQ.VbUZUVVT.fTgVgZfb.bQdReSfVfZecddbe.YgblcmdmelekdjYg.ZhcldldkZh.bjdl
nVeVVWSXRZQcQeRfSgU.WdWUXS.SeXeXUYRZQ.gegQlQ.hdhR.deieiQ.TeVd.UeVc.iSjQ.iRkQ.ZgcldmemflfkejZg.ahdlelekah.cjel
nVeVQ.WdWR.SeXeXQ.XaYcZdbeeegdhciZiQ.gchZhR.eefdgagQ.SQaQ.dQlQ.TeVd.UeVc.VRTQ.VSUQ.XSYQ.XRZQ.gReQ.gSfQ.iSjQ.iRkQ.VfWhYjZjbidgeghjghefdfZiYiVf
oTQVRVljQjkhl.WliT.jTXlSl.glml.SQYQ.TlVk.lljk.VRXQ.WmXoZqaqcpenfniqhofmemapZpWm _ _
jZlYkYjZiaibjbkalZl.ZkZjajakZk.ZdZaaaadZd.ZaVYUXTVTTURVQYPcPeQfRgTgVeVeTfTfU.YPWQVSVWWYXZ.VXUWUSVR _ _ _ _
bVlUkUjViWiXjXkWlVl.VkVjWjWkVk.VdVPWPWdVd.VaUSUPVOWOXPXSWa _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
iXeZecdebfYfWeTcRZQXQURSTRWRYSbUdXeVdUcTZTVUSVRXQ.TbSZSVTT.dTeVeZdb.ZQbRcSdVdZccbdZe.feRQ
"""
_GOTHIC = """
cWXXiZjXkWlVkTjViWXWiVjWkXjWi.WTURWQYRWT.WSVRXRWS iUeWkVlUkUeVk.defkeldkdeek _
kYpYM.cpcM.clekfifghhgjfkclYlVkTiTfUdXbdZfYgWgTfR.ghfj.UfVdXcdafZgX.VSUU.VkUiUgVeXddbgZhXhUgSfRcQYQVRUSTUVVVTWRYQ _
qeXkdlcmcndmblakajb.jckbmb.dWXQTVZb.acegalVfbZfThRjQlQmRnTmSjShTgUcaWg.XRUV.dgak.WfbafUhSjRmR.YRUW.dfZk
ZUeWkVlUkUeVk eapYnWkUgTbTXUSWOYLaJ.WjVgUcUWVSWP.YnXlWiVcVWWQXNYL
eUpWnYkagbbbXaSYOWLUJ.YjZgacaWZSYP.WnXlYiZcZWYQXNWL gYZYlXkZaYZXaZkYl.dcTiUiccdcddThTi.TcdiciUcTcTddhdi
pdRcRcididR.lZlaUaUZlZ cWNWPURWTXRXPWNUM.WSVRWQWS plZlaUaUZlZ cWTURWQYRWT.WSVRXRWS nTJSJkplpTJ
kgSeSZRXQWRUSSSUTUjWjbkdlekgjijgigS.ViVTYR.WjWTYSZR.bkcjeieS.ckfifT keSdSbTbjalXjYiZgZTXSYSaRbQcReS.ZiYjZkaiaScR
kbkajYiWiUjWjYkZlbkejgjgbZbWaUYTVTQXSbTeTiSgQdRYRTQ.Yjak.ejeb.fifc.WRZSeShR
kakYiWiUjVjXkYlakejgjgcecbbZa.XjZk.ejec.fifd.ZbbaeZgZgSeSaRYQXRVSTSVTXTZSaR.fYfT.eZeS.XSZR
kcWTWTbdlfjeheTgShSfReQdRbSaScTck.eWiWjVjXiW.UbUX.VdVW.dhejdkdSfR
kUjdjfkglUlUcXcbddeeffehdidgcgSeSaRYQXRVSTSVTXTZSaR.Vkek.bdcdeceS.defdfT.XSZR
kakcieigjfjdkclakWjUjUTSSUSWRXQZReSgSgbichcfdeeddbcXbWb.ViVTYR.WjWTYSZR.bkdj.bcccebeS.ddfbfT
kilejaiXiTjVlYkdkilhjfgbcZZYWYTZQbSaVaYbbde.UkXjcjfk.aaZXZUaR
kSSUSWRXQZReSgSgZeZWcUcUiWibjdkelfkhjijgigcecWZUZUTSS.VhVd.WiWc.bjcjeiec.dkfjfd.VYVTYR.WZWTYSZR.eZeS.fYfT
keadaZZXYWXVYTZSZUaUjWjbkdlekgjijgigSeSaRYQXRVSTSVTXTZSaR.ViVZXY.WjWaYZZZ.bkcjeieS.ckfifT.XSZR
cWeUcWbYcWe.WdVcXcWd.WTURWQYRWT.WSVRXRWS cWeUcWbYcWe.WdVcXcWd.WNWPURWTXRXPWNUM.WSVRWQWS _ pldleUeUdld.lVlWUWUVlV _
iYlWkViVgThUjVkYlaldkejfhffedcbaaccdedickal.UhVj.djeieedd.ZaZXaaYaZX.ZTXRZQbRZT.ZSYRaRZS _
mViXkZlblckjUkTmTkQjQiRhTajZkXk.akbjiTjRkSiT.VeWfYgZgaf.ZfZe.WfYfZd.ZSXTUTSSQQTRWRXQZS.TSXSYR.bhVT.XYfY
oblZkXlUlSjUkWjZjbl.VkYk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.aWafbhcicZbXaW.bgbY.ciilkklilgjefcfT.ikkikg.gkijjijfhdkblZlTjThSfQdRYRUQXSaTeThS.jbkZkU.hdicjajT.WRZSeSgR.fZjZ.fWjW
omWlUjShReQbQYRVTUVTYTcUfVhXjZkXiWgVdVZWWZTcSfSiTkUmW.VgUdUYWUZScRfRiS.didYcWbVbhdiglikkkllkjiigiej.chcX.fkhjjj.iiiT
nhThigjVjTkSlglikjijThTfSdQbRWRSQVSYTcTfS.UkgkiiiU.WVWaUaTZTbUcWcWdXfYgYYXWWV.XeXX.UbXb.URXScSeR.bjbT.beddfdhe.bYdZfZhY
malYkWlUlSjUkWjYjal.VkXk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.aTaebhcjdkflhlkkiigjejcibh.djfkhkjj.aWbZcbdcfchbfZeacabZ.dbfbga.kSgTbTXSUQYRfRiQkS.WRZSgSjR
ndlbkZlWlUjWkYjbjdl.Xkak.YVYaWaVZVbWcYcYdZfagaYZWYV.ZeZX.WbZb.iafafUeSaQYQWRURRQTSVTXTbRcRdSdhfiilkkmknlmjkiiigj.eheT.ebib.aRZRXSUS.fifcic.hkjjlj.iiiU
pZRXTWVVYVdWgXiZkXjVhUfTcTZUWVUXSZRcQgQjRlTmVmYlakbicgcibjakYkUjSiRgQgckj.VgUdUYVV.kTlUlYka.didXcVbUbhdiglikkkllkjiigiej.chcW.fkhjjj.gYkY.gVkV
oblZkXlUlSjUkWjZjbl.VkYk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.fSdQbRYRUQXSaTdTfSfchdjfkelblXkTiQjWjbidhd.WRZScSeR.aWafbhcicZbXaW.bgbY.ciekglilkkiigkek.hkikjj.iejdkbkWjT.fZjZ.fWjW
jdlbkYlVlTjVkYjbjdl.Wkak.YVYaWaVZVbWcYcYdZfagaYZWYV.ZeZX.WbZb.QQSSUTWTaRcRdTdeehgjfhfVeTcRaQXQVRSRQQ.egeU.ZRYRWSTS
kelckZlWlUjWkZjcjel.Xkbk.ZVZaXaWZWbXcZcZdafbgbYaWZV.aeaX.Xbab.dReTeefhhjghgVfTdRaQXQURSTSVTWUWVVUUTU.fgfU.SVVV
oblZkXlUlSjUkWjZjbl.VkYk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.fSdQbRYRUQXSaTdTfSfcifjeldjdhe.WRYScSeR.aWafbhcicZbXaW.bgbY.ciekglilkkiigkek.hkikjj.ldjafW.mRlRkTjXhYiXjRkQlQmR.jVkR
mblZkXlUlSjUkWjZjbl.VkYk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.kSgTbTXSUQYRfRiQkS.WRZSgSjR.aWafbhcicZbXaW.bgbY.ciekglilkkiigkek.hkikjj.gkgT
sWWWaUaTZTbUcWcWeXgYhYZXXWW.XfXY.UbXb.bTaRZQYQWRTRRQTSVTXTZSaSbTbj.USXSZR.YhclghgUhSiS.ckfhfTeSfRgSfT.cbfb.ajbjegecbc.baeaeTdSfQiSjTjj.ghklohoUpSqSoQmSmaja.kknhnTpR.kbnb.ijjjmgmcjc
pSiUkWlYlakchhWjTkS.YkaihUkR.UkWkYjagfVhSiRkQki.olnjlijihjjllknkol.ikkjmj.WcUcTbTZUaWa.UbWb.bSZTWTUSSQVRYRZQbS.VSYSaR.WkWT.dfeegdidke.WXYYcYeX
qZRXTWVVYVeWhXjZlXkViUgTdTZUWVUXSZRcQeQhRjSlUmWnZndmglijkhlgkdiahaUbVcXch.VhUeUYVV.lVmYmekijj.hRjTkVlYlekgijgkgR.bhbW.geidjdle.gYiZjZlY
mXLVJVRSQVSVaTaSZSbTcVcViUkTlVkWjXhXL.VjWhWL.TbWb.XgaielihiTgSeQcRaR.ekhhhT.cjdjgggSdTaT.bSdSfR.aiaM.aecdedge.aYcZeZgY
qZRXTWVVYVeWhXjZlXkViUgTdTZUWVUXSbQfQjSlUmWnZndmglijkhlgkdiahaUbVcXch.VhUeUYVV.lVmYmekijj.hRjTkVlYlekgijgkgR.bhbW.geidjdle.gYiZjZlY.bQcRdRfQjLlKmKlJjJhKeQdR.fPhMjKkK
oblZkXlUlSjUkWjZjbl.VkYk.VUVaTaSZSbTcVcVdWfXgXXWVVU.WeWW.TbWb.fScTaTXSUQYRbRdQfS.WRYScSeR.aWafbhcicZbXaW.bgbY.cifkhljkkikfjdiccZ.hkikjijeid.fkhjihiehceagZhYkTlSmSkQiSgYea.hXjTlR
neidjbkYl.fjdk.iWjZjbicgdYdVeUfThUjVkYlclgkeicf.UgVfYehejdkckajY.UjUhVgYfifkelclaiWeQbRWRSQVSZTcTfS.eWfYfZeaVaTbScSbTZVYcYeXeW.TaVZdZeY.URXSbSeR.bdZa.YYWWUVTVTWUV
omWlUjShReQbQYRWSUVTYTcUfVhUeUaVXXUZTcSfSiTkUmW.UYVVXTZScRfRiS.mlkkgkalWlUkTiUjWkZkfiiikjml.bkfjjj.eidhbgbVcWdYdh.cgcX.iiiT
oblZkWlUlSjUkXjZjbl.VkYk.hjiiiTfSbSYTWVVXUaUdVhUfTcTYUVVTXRaQdQgRiSkQmSlSkUkimjkkjlhjfibhafaVbWcYch.UYVVYSbReR.bgbX.jikjjkijjijTlR.fifS.fdid.fZiZ
neSbTXTXhWjVkTlUkViVcTcSbSZTaVaVTTSWSZRbQeShTjTjiljjkilgjeibhbT.VjWhWT.TbWb.XSaScR.iijjikhjiiiU.gjhihT.beddfdhe.bYdZfZhY
rkSiTfTfjdlajcjdidTcSaTXTXhWjVkTlUkViVcTcSbSZTaVaVTTSWSZRaQcSfThSiQkSnTnjllijkjlilTkS.VjWhWT.TbWb.XSZSbR.dkejeT.iSjR.lkmjmT.ajaT.ijiT.addd.aZdZ.idld.iZlZ
mRiTkVlXlYkgShRjR.WkXjfSgR.TkVkWjeRfQhQjRlT.ccglikkkllkjiigifj.gkhjjj.XSWTUTSSRQSRURWQaZ.TSVSWR.VbZb.cbhb
neSbTXTXhWjVkTlUkViVcTcSbSZTaVaVTTSWSZRbQeShT.VjWhWT.TbWb.XSaScR.bTbheigjiljkljjijNiLgJeKaLVLZMfMiL.iijjikhjiiiS.gjhihTjQ.hKfLcL.beddfdhe.bYdZfZhY
kURWSaTeTiSgQdRXRSQVUXYacfigkejaiWiSjUlXkdkilfhddaZVTUR.egWV.TkXjbjfk.VRZSdShR.VbZb.cbgb _ _ _ _ _ _
hWZUXTVTTURWQYSbT.TVUTVSXR.UXUVVTXSYS.UbWbZcbdceecdbdTeSfSdQbSbbYcWdVeTcYX.VdUcXc.acdccdcSdR
iZRYSWTWlTjUhUTSSUSWRXQZRcSeSebgcfcddcebdZcWb.VhUjVkVTYR.bddcdT.ZcaccbcS
eWcWTYSZSXRWQVRTSSSUTUcYdaebddceccbabYdWc.VcVSXR.Zdaccc
hZRYSWTWcZeXdUcUTSSUSWRXQZRcSeSecYiXlUjcbcS.VcVTYR.XiVjWkXidcdT eWWbZdaaeYdUcUTSSTSVRWQXRZSYSWTWcYdbZ.VcVSXR.Zdca
dWjWTYSZSXRWQVRTSSSUTUjXkZlakcjdjbiZiXkWj.VjVSXR.YkZjbj.ReUe.Weae
icTZSXRWQVRTSSSUTUcWcZdbecdecgcebePdMbKZJYKWLULWMYMaLbK.VbVSXR.WcWTYSZS.addbdP.aKYLXL.ZdaccbcRdOdM
iWQVRTSSSUTUhTjWlWTYSWQ.VhUjVkVSXR.WbZcbdceddfcgcebeScQbO.bddcdScQ.ZcaccbcSbObLcJdJbL
aVlTjViXjVl.VkUjWjVk.YSWQUSUbScUdVeWdYcWbWTXSYS.VbWcVdUcVbVSWR
aVlTjViXjVl.VkUjWjVk.XOWQUSUbScUdVeWdYcWbWSXOXLVJTJTKVJ.VbWcVdUcVbVSWQ
hWQVRTSSSUTUhTjWlWTYSWQ.VhUjVkVSXR.WbZdbedbaZWW.adcb.Zdba.aZbYdTeSfSdQbSaXZY.aYbXcSdR
aWQVRTSSSUTUhTjWlWTYSZSXRWQ.VhUjVkVSXR
qWQVRTSSSUTUbTcScUeWcWTYSWQ.UdVcVSXR.WbZcbdceeceTgSeQdRbScTcbacZc.bddcdSfR.ebhcjdkeldncocmbmTnSoSmQkSkbichc.jdlclSmR
iWQVRTSSSUTUbTcScUeWcWTYSWQ.UdVcVSXR.WbZcbdceddfcgcebeTfSgSeQcScbacZc.bddcdSeR
ieSebgceccdbeZdWcUcUTSSUSWRXQZRcSeS.VbVTYR.WcWTYSZR.addbdT.ZdaccbcS
iZRYSWTWcVdTeUcUTSSUSUJXLWNWRXQZRcSeSebgcfcddcebdZcWb.UdVcVKWLVN.VSWSYR.bddcdT.ZcaccbcS
icTZSXRWQVRTSSSUTUcWcZdbecdecgcebeJbLcNcbacZd.VbVSXR.WcWTYSZS.addbdKcLdN
eWQVRTSSSUTUbTcScUeWcWTYSZSXRWQ.TdVcVSXR.WcaebddceccbabYd.Zdaccc
gSQVUaZccdecdadYeWdTcTYVXbXdWdSaRYQWRURSQVSYSaRbSbWZX.UcUY.cWcS.XXVYVcWdYcaccd.XdZd.ZRXR
aWQVRTSSSUTUhTjWlWTYSZSXRWQ.VhUjVkVSXR.ReUe.WeZe
iZSYSWTWcUeScTcUbUTSSTSVRWQXRZScT.TdVcVSXR.gSfSeTebgcfcddceaccbcSeQgS.bddcdSeR
iZSXTWUWcVdTeUcUTXQZScTeTebgcfcddceaccbcT.UdVcVTYR.bddcdU
qcTZSXQUTUcTeVdWcWUXTZS.UdVcVTYR.hSfTeUebfcddceaccbcTfQhSkTmTmbocncldkeickbkT.bddcdTgR.jdlclU
jgSeQcRbSXaWbUcTcVeXdYccUdTfSgS.VdXccSeR.aYdeedgdhegcebcc.ddecfc.ZWWQVRTRSQTSVTXS.WRVSUS.VXYX.bXeX
iZSYSWTWcUeScTcUbUTSSTSVRWQXRZScT.TdVcVSXR.dMdOcRcbacceddfcgcebePdMbKZJYKWLULWMYMaLbK.bddcdP.aKYLXL
ifebdXdVeTcVbYbbcfeTQXSaTdTfSdQbRXRTQ.UdWcac.YScSeR.VXdX
"""
_MATH = """
iTQfQ.ZQZe bTQTe.YeYQ gTVdV.dcTc.TSdf mUlilbQUl mTWTYUZWaXaZZdVfUgUiVjWjYiZgafadZZVXUWUUVTW
eTSURWQYQaRbSbUaVUYTZTbUcWdYdacbbbZaYYXWX.YdUfTgTiUjWkYkajbi _ bYNWNVOVYTZVaVkWlYl bTNVNWOWYYZWaWkVlTl _
gTZdZ.YeYU.TQdQ _ _ YUWTXUYVXUW dTeWQap _ _ _ _ _ _ _ _ _ _ _ _ gTWdQ.dUTadg
kTVUWWXXXZWbUdTeTgUhV.hagZeYdYbZZbXcWcUbTa gTQdW.TUdaTg _ hTOUOVPWRblcndoeo _ _ _ kTQhQalTQ _ _ _ _ _ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _ _ _ _ _ _ gTVdV.dcTc.TgYldg _ _ _ _ _ jThUjVkYlaldkfhgcgZfTdRaQZQWRUUUXWaZbabda _ _ _ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ kTaUbWcXcZbbZdYeYgZha
"""
_GREEK = """
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ iRQZlhQ.eXUX iUcbcdbeafYfUeScQUQUlbldkeiefddbc
iSQgQ.dbVb.Slgl kTQhQalTQ jhQUQUlhl.cbUb kaQal.ZhWgUeTbTZUWWUZTbTeUgWhZhbgeegbhZh jUQUlhl kUQUl.glgQ.gbUb YUQUl _
iUQUl.flVbUb.YefQ iRQZlhQ mUQUlbbiliQ mUQUliQil iXQVRUSTVTgUjVkXlbldkejfgfVeSdRbQXQ kUQUlglgQ
iXQVRUSTVTgUjVkXlbldkejfgfVeSdRbQXQ.Wbcb iUQUlaldkfifddaaZUZ jhQTQZbTmhm iaQal.Tlhl _ mbQbl.TlThUeWbaZcZgbiejhjl
kUQYQYWWXUZTbTgUiWkYlclekgihghbgZeXcWcQgQ kTQgl.TlgQ iZQZbgl.ZbSl khQTQhlTl _ _ _ _ _ _
khebSaRYQWQURTTTbUdWeYeadbchQ jTJTeUhVjZlblfjghggfedcYc.acdbfZgXgVfTdRYR
gVlWjZici.ZiXhWgWeXdZccc.ZcVbUaTYTUUSXQaQcPdOdMcKaJVJ gWfUcTaTUUSVRXQZQbRcSdUdaccbdZeWfUgThTkVlcl
ebRYQVQTSTUUWVXYX.VXUYTaTcVeYebd kaJabbddeeegdhbhWgTfRdQZQWRUSTVTe fSeVbZWaSaMZKYJXJWKVMVSWWabde
ieJebddbeYeWdVbVQ.WdVeTf bTeTTURVQXQZR _ fSeTdUbUQ.UXde.XZbQcQdR iSQTSYdZf.VlWlXkeRfQgQ
lUJUe.fefTgRhQiQ.fVcRaQXQVRUU hTeVeWdXXYQaScVdXebee gXQVRUSTUTaUcVdXeZebdccdadUcSbRZQXQ kTRUQWQXRXe.Tehe.dedReQgQhR
iSVTVUUVSXQbQdSeWefdjckalYlWkViVfWdYcgc gXJXQVRUSTUTaUcVdXeZebdccdadUcSbRZQXQ hdcdUcSbRZQXQVRUSTUTbUdVeaeeffg
gcQaQYSYe.Seee _ kalaJ.TeTWUTWRYQcQeRgThWhe mVeUcTZTTURWQYQaRbUbX.bUcReQgQiRjTjZiche lTdUeVeWdfKgJhJiK.ieTJ
kTeVeWdWUXSYRaQcQeRfSgUge gTlUjViYhchVaTWTUUSXQaQcPdOdMcKaJVJ
"""
# fmt: on


@dataclass(frozen=True)
class Font:
    """One of the program's letterings, whose sizes in a file are those of its capitals."""

    name: str
    lettering: Lettering

    def length(self, text):
        """How far the last line in a text is from where it starts, in widths."""
        return max(map(self._length, text.splitlines()), default=0)

    def _length(self, row):
        return self.lettering.starts(row)[1] / TALL


def _font(name, signs):
    letters, steps = {" ": []}, {decode([number]): BLANK for number in range(32, 256) if decode([number])}
    for number, code in enumerate(signs.split(), _FIRST):
        letter = decode([number])
        if code == "_" or not letter:
            continue
        values = [[_SIGNS[sign] for sign in line] for line in code[1:].split(".")]
        letters[letter] = [list(zip(line[::2], line[1::2], strict=True)) for line in values]
        steps[letter] = _SIGNS[code[0]]
    KNOWN[name] = Lettering(letters, TALL, TALL, TALL, 4, 0, steps)
    return Font(name, KNOWN[name])


# In the places that the program loads them into when it starts.
FONTS = tuple(
    _font(f"ZPCAD {name}", signs)
    for name, signs in (
        ("Isonorm", _ISONORM),
        ("Roman", _ROMAN),
        ("Gothic", _GOTHIC),
        ("Math", _MATH),
        ("Greek", _GREEK),
    )
)
NUMBERS = {font.name: number for number, font in enumerate(FONTS)}
