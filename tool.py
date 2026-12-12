# Created and owned by Shoukhin.
import argparse,json
def uint(x,hi=2**63-1):
    if type(x) is not int or not 0<=x<=hi:raise ValueError("invalid integer")
    return x
def positive(x,hi=2**63-1):
    if uint(x,hi)==0:raise ValueError("positive integer required")
    return x
def label(x,limit=256):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid label")
    return x
def rows(x,limit=100000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid inventory")
    return x
def unique_labels(x):
    values=[label(v) for v in rows(x)]
    if len(values)!=len(set(values)):raise ValueError("duplicate label")
    return values
def pairs(xs):
    d={}
    for k,v in xs:
        if k in d:raise ValueError("duplicate JSON key")
        d[k]=v
    return d
def reject(_):raise ValueError("nonfinite JSON")
import ipaddress
def run(d):
    now=uint(d["as_of"]); table={}
    for x in rows(d["leases"]):
        client=label(x["client"]); a=ipaddress.IPv4Address(x["address"])
        if str(a)!=x["address"]:raise ValueError("canonical IPv4 required")
        start,end=uint(x["start"]),uint(x["end"])
        if end<=start:raise ValueError("invalid lease interval")
        if start<=now<end:table.setdefault(str(a),[]).append(client)
    findings=[{"address":a,"clients":sorted(set(cs))} for a,cs in sorted(table.items()) if len(set(cs))>1]
    return {"active_leases":sum(map(len,table.values())),"conflicts":findings,"passed":not findings}

def main():
    p=argparse.ArgumentParser();p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:d=json.load(f,object_pairs_hook=pairs,parse_constant=reject)
        if not isinstance(d,dict):raise ValueError("object required")
        r=run(d);print(json.dumps(r,indent=2,allow_nan=False))
        return 0 if r['passed'] else 1
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):p.error("invalid input inventory")
if __name__=="__main__":raise SystemExit(main())
