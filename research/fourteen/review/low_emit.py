"""Emit the fourteen masks and fourteen proposed owner digits per inventory."""
from pathlib import Path
source=(Path(__file__).resolve().parents[1]/'low/check.cpp').read_text()
start='void verify(){'
if source.count(start)!=1:
    raise SystemExit('Unexpected checker source')
print('#include <cstdio>\n'+source.replace(start, start+'''
        unsigned char buf[28];
        for(int k=0;k<14;k++){
            buf[k]=m[k]; buf[14+k]=255;
            for(int i=0;i<6;i++)if(out[i]>>k&1){
                insist(buf[14+k]==255);
                buf[14+k]=i;
            }
        }
        fwrite(buf,1,28,stdout);
''').replace('Domain d;', 'cout.rdbuf(cerr.rdbuf());Domain d;'))

