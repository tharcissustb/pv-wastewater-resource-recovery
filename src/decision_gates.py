"""Explicit requirement screening, not empirical prediction or optimization."""
from dataclasses import dataclass
import math
GATES = tuple(f'G{i}' for i in range(1,7))
STATES = ('satisfied','unmet','unresolved','not_applicable')
@dataclass(frozen=True)
class Requirement:
    gate: str
    id: str
    mandatory: bool
    status: str
    reason: str

def screen(records):
    records = tuple(records)
    if len({r.id for r in records}) != len(records): raise ValueError('Duplicate requirement identifier')
    for r in records:
        if r.gate not in GATES or r.status not in STATES or not r.id.strip() or not r.reason.strip() or type(r.mandatory) is not bool:
            raise ValueError('Invalid or undocumented requirement')
    if {r.gate for r in records if r.mandatory} != set(GATES): raise ValueError('Missing mandatory gate record')
    failed = [r.id for r in records if r.mandatory and r.status=='unmet']
    unresolved = [r.id for r in records if r.mandatory and r.status=='unresolved']
    eligible = [r.id for r in records if not r.mandatory and r.status=='satisfied']
    withheld = [r.id for r in records if not r.mandatory and r.status in ('unmet','unresolved')]
    return dict(disposition='excluded' if failed else 'unresolved' if unresolved else 'admissible_for_comparison', failed=failed, unresolved=unresolved, eligible_optional_claims=eligible, withheld_optional_claims=withheld)

def operating_screen(value,tolerance=1e-8):
    if not math.isfinite(value) or not math.isfinite(tolerance) or tolerance<0: raise ValueError('Invalid value or tolerance')
    return 'favorable' if value>tolerance else 'unfavorable' if value< -tolerance else 'indifferent'

def supplementary_supply(demand,accepted):
    if not all(math.isfinite(x) for x in (demand,accepted)) or not 0<=accepted<=demand: raise ValueError('Invalid service inventory')
    return demand-accepted

def incremental_impact(gross_reference,gross_candidate,avoided_per_unit,displaced_reference,displaced_candidate):
    vals=(gross_reference,gross_candidate,avoided_per_unit,displaced_reference,displaced_candidate)
    if not all(math.isfinite(x) for x in vals) or min(displaced_reference,displaced_candidate)<0: raise ValueError('Invalid impact inventory')
    return gross_candidate-gross_reference-avoided_per_unit*(displaced_candidate-displaced_reference)

def net_present_cost(initial,annual_net_costs,discount,terminal=0):
    annual_net_costs=tuple(annual_net_costs)
    if not all(math.isfinite(x) for x in (initial,discount,terminal,*annual_net_costs)) or discount<=-1: raise ValueError('Invalid discounted cost inventory')
    return initial+sum(v/(1+discount)**t for t,v in enumerate(annual_net_costs,1))-terminal/(1+discount)**len(annual_net_costs)
