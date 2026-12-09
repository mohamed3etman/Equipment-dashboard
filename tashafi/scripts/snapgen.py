import json,sys,subprocess
from openpyxl import load_workbook
R=sys.argv[1]; snap={}
for s in "1234":
    f=f"sc{s}.xlsx"
    subprocess.run(["python3","build_model.py",f,s,"1","4500000"],check=True,capture_output=True)
    out=subprocess.run(["python3",R,f],capture_output=True,text=True).stdout
    assert '"total_errors": 0' in out, out
    d=load_workbook(f,data_only=True)['لوحة الملخص']; snap[s]={}
    for row in d.iter_rows(min_row=4,max_row=40,min_col=2,max_col=3,values_only=True):
        if row[0]: snap[s][row[0]]=row[1]
json.dump(snap,open("snap.json","w"),ensure_ascii=False,indent=1)
