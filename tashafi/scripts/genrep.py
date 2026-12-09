import json,sys
from openpyxl import load_workbook
wb=load_workbook(sys.argv[1],data_only=True); out={}
m=wb['موازنة 2027']
def mrow(r): return [m.cell(r,c).value or 0 for c in range(3,15)]
q=lambda v,agg=sum:[agg(v[i*3:i*3+3]) for i in range(4)]
rev,eb,cf,fund,cash,vis=mrow(42),mrow(61),mrow(72),mrow(74),mrow(75),mrow(21)
assert m.cell(42,2).value=="صافي الإيراد" and m.cell(75,2).value.startswith("رصيد النقد")
out.update(q_rev=q(rev),q_eb=q(eb),q_cf=q(cf),q_fund=q(fund),q_cash=[cash[i*3+2] for i in range(4)],q_vis=q(vis),
           m_rev=rev,m_eb=eb,m_cum=mrow(73),m_cash=cash)
y=wb['توقعات 7 سنوات']
for row in y.iter_rows(min_row=1,max_row=y.max_row,min_col=2,max_col=10,values_only=True):
    if row[0] and isinstance(row[1],(int,float)): out.setdefault("a_"+row[0],list(row[1:]))
d=wb['لوحة الملخص']; out["dash"]={}
for row in d.iter_rows(min_row=4,max_row=40,min_col=2,max_col=3,values_only=True):
    if row[0]: out["dash"][row[0]]=row[1]
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False)
print({k:out["dash"][k] for k in list(out["dash"])[:4]})
