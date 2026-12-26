import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import f12
print('|',12,len(f12.B1),*sorted(f12.B1),len(f12.B2),*sorted(f12.B2),'p',*[x/64 for x in f12.W])
