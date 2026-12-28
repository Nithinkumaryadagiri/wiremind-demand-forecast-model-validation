import json, math
def validate_series(actual, predicted):
    if len(actual)!=len(predicted) or not actual: raise ValueError("series must match and be non-empty")
    if any(a<0 or p<0 for a,p in zip(actual,predicted)): raise ValueError("demand cannot be negative")
def mae(actual,predicted):
    validate_series(actual,predicted); return round(sum(abs(a-p) for a,p in zip(actual,predicted))/len(actual),3)
def bias_pct(actual,predicted):
    validate_series(actual,predicted); total=sum(actual)
    return round(100*(sum(predicted)-total)/total,2) if total else 0.0
def verdict(actual,predicted):
    b=abs(bias_pct(actual,predicted)); m=mae(actual,predicted); scale=max(sum(actual)/len(actual),1)
    if b>=15 or m/scale>=0.35: return "investigate"
    if b>=7 or m/scale>=0.2: return "watch"
    return "healthy"
if __name__=="__main__":
    a=[120,135,98,160]; p=[116,128,104,151]
    print(json.dumps({"mae":mae(a,p),"bias_pct":bias_pct(a,p),"verdict":verdict(a,p)},indent=2))
