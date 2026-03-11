#!/usr/bin/env python3
"""strftime_fmt - strftime format tester. Zero deps."""
import sys,datetime
def main():
    fmt=sys.argv[1] if len(sys.argv)>1 else '%Y-%m-%d %H:%M:%S'
    dt=datetime.datetime.now()
    if len(sys.argv)>2:
        for f in('%Y-%m-%d %H:%M:%S','%Y-%m-%d','%m/%d/%Y'):
            try:dt=datetime.datetime.strptime(sys.argv[2],f);break
            except:pass
    print(dt.strftime(fmt))
    if '--all' in sys.argv:
        fmts=['%Y-%m-%d','%d/%m/%Y','%m/%d/%Y','%H:%M:%S','%I:%M %p','%A %B %d','%Y%m%d','%s','%c']
        for f in fmts:print(f'  {f:20s} → {dt.strftime(f)}')
if __name__=='__main__':main()
