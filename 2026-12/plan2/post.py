import sys, importlib.util
from PIL import Image
src,en,tr,code,out=sys.argv[1:6]
sys.argv=['x','/tmp/w4/out/','/tmp/w4/']
sp=importlib.util.spec_from_file_location('wk','/tmp/w4/week2v2.py'); wk=importlib.util.module_from_spec(sp); sp.loader.exec_module(wk)
wk.ai_room(src,en,tr,tuple(code.split('|')),out)
