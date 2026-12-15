"""All statuses are author-assigned scenario judgments, not verified facility outcomes."""
from .decision_gates import Requirement,screen,operating_screen,GATES
from .models import allocation,fluoride,load

def case(name,overrides,claim=None):
    records=[Requirement(g,g+'-mandatory',True,*overrides.get(g,('unresolved','Site-specific evidence not demonstrated'))) for g in GATES]
    if claim: records.append(Requirement('G5',claim,False,'unresolved','Attribution, acceptance and displacement not independently demonstrated'))
    return dict(name=name,records=[r.__dict__ for r in records],**screen(records))

def examples():
    f=fluoride(180,.9,100,10,5,5)
    f.update(intermediate=load(100,25),final=load(100,8),polishing=load(100,25)-load(100,8))
    n=allocation(100,100,1,.8,q=.8,h=20,aux=10)
    low=allocation(100,50,1,.8,q=.8,h=20,aux=10)
    return dict(basis='Class G constructed examples; no site admission or selection',fluoride=f,nitrate=n,lower_duty=low,operating_screen=operating_screen(n['value']),lower_duty_screen=operating_screen(low['value']),cases=[
        case('crystallization_plus_polishing',{},'mineral_credit'),
        case('bulk_only',{'G5':('unmet','Assumed outlet 25 mg/L exceeds illustrative criterion 8 mg/L')},'mineral_credit'),
        case('donor_priority',{}),
        case('full_AD_diversion',{},'methane_credit'),
        case('PNA_alone_for_nitrate_only',{'G3':('unmet','Ammonium/nitrite process cannot alone satisfy stated nitrate-only duty')})])
