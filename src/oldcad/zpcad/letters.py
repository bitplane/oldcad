"""The program's own letters, traced from plots that it made of them.

Each font has the letters of the Atari's numbers from 33 on, with an underscore for one that isn't there. The
first sign of a letter is how far it is to the next one. Then there are an x and a y for each point of its
lines, with a full stop between two lines. Every sign stands for a number, and they're in the order of `_SIGNS`.
"""

import string
from dataclasses import dataclass

from oldcad.gem.tables import decode
from oldcad.lettering import KNOWN, Lettering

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

"""
_GOTHIC = """

"""
_MATH = """

"""
_GREEK = """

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
