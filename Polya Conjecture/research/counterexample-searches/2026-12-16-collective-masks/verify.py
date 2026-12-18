"""Replay square-frame checks and the affine benchmark. Writes stdout only."""
from pathlib import Path
import json
import os
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory


def execute(*args):
    env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', VECLIB_MAXIMUM_THREADS='1',
             OPENBLAS_NUM_THREADS='1')
    return check_output(args,env=env,text=True).splitlines()


def main():
    results={}
    folder=Path(__file__).resolve().parent
    with TemporaryDirectory() as temp:
        for src in ['frames.cpp','medium.cpp']:
            exe=Path(temp)/Path(src).stem
            execute(os.environ.get('CXX','c++'),'-std=c++17','-O3',folder/src,'-o',exe)
            results[src]=execute(exe)
    results['exceptions.py']=execute(sys.executable,'-B',folder/'exceptions.py')
    if '--all' in sys.argv:
        for name in ['affine.py','moves.py','tensor.py']:
            results[name]=execute(sys.executable,'-B',folder/name)
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
