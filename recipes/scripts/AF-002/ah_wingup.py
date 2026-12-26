"""D-096: the two chosen wing sets sharpened to 3456 px wide with SeedVR2."""
import re; src=open("local-assets/night-2026-12-26/ww_foalyup.py",encoding="utf-8").read()
src=src.replace('work("AF-004"),"AF-004"','work("AF-002"),"AF-002"').replace("resolution=2688","resolution=1728").replace("af004/up-body-","af002/up-").replace('"up-body-"+k,','"up-"+k,')
exec(re.sub(r"for k,p in \(.*\):\n",'for k,p in (("df2","trial/df-blank.png"),("hb2","trial/hb-nolight.png")):\n',src))
