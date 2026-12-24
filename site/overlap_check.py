"""The page's overlap areas against shapely's. python overlap_check.py"""
import json, subprocess, os
from shapely.geometry import Polygon
d = json.loads(subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'overlap_dump.mjs')],capture_output=True,text=True,check=True).stdout)
e = [abs(Polygon(a).intersection(Polygon(b)).area-o) for a, b, o in d]; print(len(e),'pairs; worst difference %.6f mm2;'%max(e),sum(x > 1e-6 for x in e),'differ by more than a millionth')
