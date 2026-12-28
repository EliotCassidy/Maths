"""mkpairs.py OUT: derive the cell-pair verifier from the KF verifier code/nine/cover.cpp.
Four changes, each asserted to apply exactly once:
 1. no cutoff on the number of common bases,
 2. relative labellings are always applied to bases,
 3. the uniform interior point is replaced by an exact test for dimension eight; labellings
    whose intersection has lower dimension are counted and skipped,
 4. after 100 pivots the simplex uses Bland's smallest-index rule, which cannot cycle (the
    largest-coefficient rule does cycle on some cell pairs).  The pivot rule does not affect
    soundness: "feasible" is read off a nonnegative dictionary and "infeasible" is still
    certified in the original variables."""
import subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
s = (here / '../nine/cover.cpp').read_text()
def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
out = Path(sys.argv[1])
kf, s = s, (here / '../adaptive/cover.cpp').read_text()
sub('  int id[N]{};\n', '  int id[N]{};\n  int freeName[N]{};\n  vector<int> basicName;\n')
sub('id[j] = j, freeForm[j][j] = 1;', 'id[j] = j, freeName[j] = j, freeForm[j][j] = 1;')
sub('    basicForm.push_back(form);\n', '    basicForm.push_back(form);\n    basicName.push_back(variables + (int)basicName.size());\n')
sub('rows[h][variables] < rows[i][variables]))', '(it < 100 ? rows[h][variables] < rows[i][variables] : basicName[h] < basicName[i])))')
sub('(j < 0 || r[c] > r[j]))', '(j < 0 || (it < 100 ? r[c] > r[j] : freeName[c] < freeName[j])))')
sub('      swap(freeForm[j], basicForm[i]);\n', '      swap(freeForm[j], basicForm[i]);\n      swap(freeName[j], basicName[i]);\n')
lp = out.with_suffix('.lp.cpp'); lp.write_text(s); s = kf
sub('#include "../adaptive/cover.cpp"', f'#include "{lp.resolve()}"')
sub('  if(i1>=12 && countBits(A.bases&y)>55) continue;\n', '')
sub('  if(i1<12){', '  if(true){')
sub('''  tested++;
  if((tested-1)%total!=shard) continue;
  hist[countBits(W)]++;''', '''  tested++;
  if((tested-1)%total!=shard) continue;''')
a = s.index('  // Uniform interior point proves dimension eight.'); b = s.index('  Region top;')
s = s[:a] + '''  {
   Dictionary D;
   for(auto h:H) D.add(h->a,1);
   if(!D.feasible()){thin++;continue;}
   for(auto h:H) for(Mask q=W;q;q&=q-1) assert(h->d[first(q)]>=0);
  }
  hist[countBits(W)]++;
''' + s[b:]
sub(' int tested=0,failed=0;', ' int tested=0,failed=0,thin=0;')
sub('<<" adaptive "<<adaptive<<', '<<" thin "<<thin<<" adaptive "<<adaptive<<')
out.with_suffix('.cpp').write_text(s)
subprocess.run(['c++', '-O3', '-std=c++17', str(out.with_suffix('.cpp')), '-o', str(out)], check=True, stderr=subprocess.DEVNULL)
