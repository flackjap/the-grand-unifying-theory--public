import subprocess
p='REPLAY_PORTABILITY.md'; s=open(p).read()
def tab(t): 
    o=subprocess.run(['python3','-I','table.py',t],capture_output=True,text=True).stdout
    return [l for l in o.split('\n') if l.startswith('| ') and not l.startswith('| Row')]
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep('@@X86@@','\n'.join(tab('gcc142_amd64_O3')))
o=['| Build | Row | Reference | Historical arm | Difference | Row SE | Diff / SE | Corrected arm |','|---|---|---:|---:|---:|---:|---:|---:|']
for t,n in [('mac_O3_nofma','Mac, no FMA'),('gcc14_arm64_O3','arm64 GCC, FMA'),('gcc14_arm64_O3_nofma','arm64 GCC, no FMA'),('clang_arm64_libcxx_O3','arm64 clang, FMA'),('gcc142_amd64_O3_mfma','x86-64 GCC, `-mfma`')]:
    o+=[f'| {n} '+l for l in tab(t)]
rep('@@OTHER@@','\n'.join(o))
rep('In all 7 non-reference builds with CSV output, every table mean from the corrected arm agrees with the reference to 1.4e-8 or better.','In all 8 non-reference builds in the table below, every table mean from the corrected arm agrees with the reference to 1.6e-8 or better.')
rep('The clang/libc++ `contract=off` build fails the same rows as GCC arm64 `contract=off`.','The clang `contract=off` build is omitted because its output is byte-identical to GCC arm64 `contract=off`. The clang/libstdc++ build is byte-identical to clang/libc++.')
rep('| Math library / compiler version | Linux clang with FMA against the Mac | 79, not 82. `cos`, `log` and `hypot` return different last bits on glibc and macOS. **Small extra contribution**; library and compiler version not separated |',
'| Compiler | GCC 14.4 against clang 19, both without FMA, same Linux image | All CSV/JSON files byte-identical (57/82 each). **No effect once contraction is off**; with it on, compilers choose different operations to fuse (77 against 79) |\n| Math library | Mac against Linux arm64, both without FMA | 63 against 57. `cos`, `log` and `hypot` return different last bits on glibc and macOS, and `hypot` also differs between my two glibc images. **Second contributor**, by elimination |')
rep('mostly FMA contraction, amplified','mainly FMA contraction and secondly the math library, amplified')
rep('| Linux GCC `-O0` | no | @@O0@@ | | |\n','')
rep('Phase E2 is in the publication and','Phase E2 is in the publication. `sim/e2_poisson_causal_network.cpp`')
open(p,'w').write(s)
