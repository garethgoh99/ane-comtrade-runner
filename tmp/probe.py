import requests, io, time, pandas as pd, sys
H="https://ec.europa.eu/eurostat/api/comext/dissemination/sdmx/2.1/data/DS-045409/"
def get(key, a, b):
    t=time.time(); r=requests.get(H+key, params=dict(startPeriod=a,endPeriod=b,format="SDMX-CSV"), timeout=300)
    print("GET", key[:70], r.status_code, len(r.content), round(time.time()-t,1),"s", "" if r.ok else r.text[:300], flush=True)
    return pd.read_csv(io.StringIO(r.text), dtype=str, keep_default_na=False) if r.ok and r.text.startswith(("DATAFLOW","STRUCT")) else (print(r.text[:300]) or None)
d=get("M.FR+AT+CY+MT..TOTAL.1+2.VALUE_IN_EUROS","2025-01","2026-12")
print(d.columns.tolist()); print(d.head(2).to_string())
d["v"]=pd.to_numeric(d.OBS_VALUE, errors="coerce")
print("LAST", d.groupby("reporter").TIME_PERIOD.max().to_dict())
print("PARTNERS", " ".join(sorted(d.partner.unique())))
w=d[d.TIME_PERIOD.str[:4]=="2025"].groupby(["reporter","flow","partner"]).v.sum().unstack("partner")
print("BIG", w.sum().sort_values(ascending=False).head(25).to_string())
fx=requests.get("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/ERT_BIL_EUR_M/M.AVG.NAC.USD",params=dict(startPeriod="2025-01",format="SDMX-CSV"),timeout=60)
print("FX", fx.status_code, fx.text[-900:])
hs2="+".join(f"{i:02d}" for i in range(1,100) if i!=77)
e=get(f"M.FR..{hs2}.1+2.VALUE_IN_EUROS","2025-01","2025-06"); print(None if e is None else (len(e), e["product"].nunique()))
import string
r=requests.get("https://comtradeapi.un.org/files/v1/app/reference/HS.json",timeout=60).json()["results"]
six=sorted({x["id"] for x in r if len(x["id"])==6 and x["id"].isdigit()}); print("six",len(six))
for n in (100,300,600):
    e=get("M.AT.."+"+".join(six[2000:2000+n])+".1+2.VALUE_IN_EUROS","2025-10","2026-09"); print(n, None if e is None else (len(e), e["product"].nunique()))
