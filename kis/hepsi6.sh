cd /tmp/claude-0/s/974029130000/scratchpad/b3d; rm -f z6/BITTI
f(){ for v in $@; do nice python3 zaman6.py $v 1 >z6/$v.log 2>&1 && nice python3 isik6.py $v >>z6/$v.log 2>&1; done; }
(f seher aksam alaca batim; nice python3 zaman6t.py gunduz 1 >z6/takim.log 2>&1) & (f safak dogus kusluk ikindi) & wait; touch z6/BITTI
