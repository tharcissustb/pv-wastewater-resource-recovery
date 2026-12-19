import csv,json
from pathlib import Path
from Codes.models import allocation,donor,fluoride,water
out=Path(__file__).resolve().parents[1]/'Data'/'regenerated'/'engineering'; out.mkdir(parents=True,exist_ok=True)
def write(name,rows):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
write('donor_grid.csv',[dict(B=B,x=i/100,delta_d=donor(100,B,i/100)[2]) for B in (0,50,100,150) for i in range(101)])
write('price_threshold_grid.csv',[dict(f=i/100,e=j/100,**allocation(100,100,1,i/100,e=j/100,aux=10)) for i in range(20,101) for j in range(50,151)])
write('value_grid.csv',[dict(B_ratio=i/100,q=j/100,**allocation(100,i,1,.8,q=j/100,h=20,aux=10)) for i in range(151) for j in range(201)])
(out/'baseline.json').write_text(json.dumps(dict(carbon=allocation(100,100,1,.8,q=.8,h=20,aux=10),lower_duty=allocation(100,50,1,.8,q=.8,h=20,aux=10),fluoride=fluoride(180,.9,100,10,5,5),water=water(100,.85,.7)),indent=2)+'\n')
from Codes.archetypes import examples
(out/'decision_archetypes.json').write_text(json.dumps(examples(),indent=2)+'\n')
