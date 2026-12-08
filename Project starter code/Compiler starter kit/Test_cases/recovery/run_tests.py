from pathlib import Path
import subprocess
root = Path(__file__).resolve().parents[2]
cases = [(f'program{i}', 0, []) for i in range(1,10)]
cases += [(f'Test_cases/{n}.lille', 0, []) for n in ('valid_declarations','valid_nested')]
cases += [('Test_cases/invalid_missing_then.lille',1,['THEN symbol','1 errors found']),('Test_cases/recovery/multiple.lille',1,['semicolon','Assignment type mismatch','4 errors found']),('Test_cases/recovery/numeric.lille',1,['explicit + or - sign','unexpected decimal point','digit before the decimal point','6 errors found']),('Test_cases/recovery/truncated.lille',1,['errors found']),('Test_cases/recovery/limit.lille',1,['Error limit reached'])]
cases += [(f'Test_cases/recovery/{n}.lille',1,['expression expected','Assignment type mismatch','2 errors found']) for n in ('first','follow')]
failed = 0
for name, status, expected in cases:
    try:
        r = subprocess.run(['./compiler',name],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=5)
        ok = r.returncode == status and all(x in r.stdout for x in expected) and (status != 0 or '0 errors found' in r.stdout)
    except subprocess.TimeoutExpired:
        ok = False
    print(('PASS' if ok else 'FAIL'),name)
    failed += not ok
print(f'{len(cases)-failed}/{len(cases)} passed')
raise SystemExit(bool(failed))
