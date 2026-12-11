# Created and owned by Shoukhin.
"""Compare JSON configurations without exposing values."""
import argparse
import json
import math

def unique_object(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k]=v
    return result

def reject_constant(_):
    raise ValueError("nonfinite JSON constant")

def load_document(path):
    with open(path,encoding="utf-8") as f:
        return json.load(f,object_pairs_hook=unique_object,parse_constant=reject_constant)

def pointer(parent,key):
    return parent+"/"+str(key).replace("~","~0").replace("/","~1")

def validate(value):
    if isinstance(value,float) and not math.isfinite(value):
        raise ValueError("nonfinite JSON value")
    if isinstance(value,dict):
        if any(not isinstance(k,str) for k in value):
            raise ValueError("object keys must be strings")
        for item in value.values(): validate(item)
    elif isinstance(value,list):
        for item in value: validate(item)
    elif type(value) not in (str,int,float,bool,type(None)):
        raise ValueError("not a JSON value")

def compare(before,after,include_paths=False):
    validate(before)
    validate(after)
    counts={k:0 for k in ("added","removed","value_changed","type_changed")}
    changes=[]
    def record(kind,path):
        counts[kind]+=1
        if include_paths:
            changes.append({"kind":kind,"path":path})
    def visit(a,b,path):
        if type(a) is not type(b):
            record("type_changed",path)
        elif isinstance(a,dict):
            for k in sorted(a.keys()-b.keys()):
                record("removed",pointer(path,k))
            for k in sorted(b.keys()-a.keys()):
                record("added",pointer(path,k))
            for k in sorted(a.keys()&b.keys()):
                visit(a[k],b[k],pointer(path,k))
        elif isinstance(a,list):
            for i in range(min(len(a),len(b))):
                visit(a[i],b[i],pointer(path,i))
            for i in range(len(b),len(a)):
                record("removed",pointer(path,i))
            for i in range(len(a),len(b)):
                record("added",pointer(path,i))
        elif a!=b:
            record("value_changed",path)
    visit(before,after,"")
    result={"equal":not any(counts.values()),"counts":counts}
    if include_paths: result["changes"]=changes
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline")
    p.add_argument("current")
    p.add_argument("--paths",action="store_true")
    a=p.parse_args()
    try:
        r=compare(load_document(a.baseline),load_document(a.current),a.paths)
    except (OSError,ValueError,RecursionError):
        p.error("invalid JSON input or unreadable file")
    print(json.dumps(r,indent=2))
    return 0 if r["equal"] else 1
if __name__=="__main__":
    raise SystemExit(main())
