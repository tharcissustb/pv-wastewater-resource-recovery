from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
out=Path(__file__).resolve().parents[1]/'Data'/'regenerated'/'figures';out.mkdir(parents=True,exist_ok=True)
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none','axes.titleweight':'bold','figure.dpi':150})
blue='#356784';teal='#237f76';ochre='#ad743a';grey='#e9edf0';ink='#24323c'
def save(fig,name):
 for ext in ['pdf','svg','png']:fig.savefig(out/(name+'.'+ext),bbox_inches='tight',pad_inches=.12,dpi=300)
 plt.close(fig)
def panel(ax,title):ax.set_title(title,loc='left',pad=8,fontsize=10)
def diagram(ax):ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
def box(ax,x,y,w,h,t,c=blue,fs=9):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=0.012',facecolor=c+'16',edgecolor=c,linewidth=1));ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=ink)
def arrow(ax,x,y,xx,yy,style='-'):ax.annotate('',(xx,yy),(x,y),arrowprops=dict(arrowstyle='-|>',color='#657680',lw=1,linestyle=style,shrinkA=0,shrinkB=0))
fig,axs=plt.subplots(2,2,figsize=(10,6.8),layout='constrained'); ax=axs[0,0];diagram(ax);panel(ax,'(a) Manufacturing origins and candidate duties')
for i,(l,r) in enumerate([('Texturing / etching','Acidic F, nitrate\nSelective separation'),('PECVD scrubbing','Alkaline ammonium\nConditioning / N treatment'),('Wafering / cleaning','Particles, variable COD\nPretreatment / reuse')]):
 y=.72-i*.30;box(ax,.02,y,.39,.19,l);box(ax,.56,y,.42,.19,r,teal);arrow(ax,.41,y+.095,.56,y+.095)
q=np.array([700,900,3000]);f=q*np.array([45,6000,70])/1000;c=q*np.array([60,50,40])/1000;n=q*np.array([350,1300,200])/1000
names=['Alkaline','Acidic','General'];colors=[blue,ochre,teal]
for ax,vals,title in [(axs[0,1],[f],'(b) Nominal fluoride load'),(axs[1,0],[c,n],'(c) Nominal COD and TN loads')]:
 panel(ax,title)
 for i,v in enumerate(vals): ax.scatter(v,np.arange(3)+(.13 if i else -.13 if len(vals)>1 else 0),s=55,label=['COD','TN'][i] if len(vals)>1 else None,color=[blue,teal][i],zorder=3)
 ax.set_xscale('log');ax.set_yticks(range(3),names);ax.invert_yaxis();ax.set_xlabel('Load (kg/day; logarithmic)');ax.grid(axis='x',alpha=.2)
 if len(vals)>1:ax.legend(frameon=False)
ax=axs[1,1];panel(ax,'(d) Stream shares of nominal totals');V=np.array([q,f,c,n],float);V=V/V.sum(axis=1)[:,None]*100;left=np.zeros(4)
for i in range(3):ax.barh(range(4),V[:,i],left=left,color=colors[i],label=names[i]);left+=V[:,i]
ax.set_yticks(range(4),['Flow','Fluoride','COD','TN']);ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Share (%)');ax.legend(frameon=False,ncol=3,loc='lower center',bbox_to_anchor=(.5,-.35));save(fig,'Figure_1_manufacturing_and_loads')
fig,axs=plt.subplots(3,1,figsize=(10,7.2),layout='constrained')
rows=[('Fluoride-bearing feed',[('Precipitation','Mixed solids'),('Seeded crystallization','Candidate mineral'),('Selective separation','Concentrate / media')]),('Species-specific N feed',[('Nitrate reduction','N₂ + residuals'),('Ammonium conversion','N₂ + residual N'),('Ammonia capture','Candidate N product')]),('Accessible organic COD',[('Donor utilization','N treatment service'),('Fermentation','Candidate VFAs'),('Anaerobic digestion','Candidate methane')])]
for i,(ax,(feed,paths)) in enumerate(zip(axs,rows)):
 diagram(ax);panel(ax,f'({chr(97+i)}) '+['Fluoride separation','Nitrogen transformation','Competing carbon uses'][i]);box(ax,.015,.36,.22,.26,feed); 
 for j,(proc,prod) in enumerate(paths):
  y=.71-j*.31;box(ax,.35,y,.27,.22,proc,'#657680');box(ax,.73,y,.25,.22,prod,teal if 'Candidate' in prod else ochre);arrow(ax,.235,.49,.35,y+.11);arrow(ax,.62,y+.11,.73,y+.11)
 ax.text(.5,.015,'All routes: verify compatibility, outlet quality and secondary streams.',ha='center',fontsize=8,color=ink)
save(fig,'Figure_2_resource_mechanisms')
fig=plt.figure(figsize=(10,6.8),layout='constrained');gs=fig.add_gridspec(2,2,height_ratios=[1,1]);ax=fig.add_subplot(gs[0,:]);diagram(ax);panel(ax,'(a) Conditional treatment and reuse')
for i,(t,r) in enumerate([('F-rich feed','Selective F treatment'),('N-rich feed','Species-compatible treatment'),('Other / rinse feed','Compatible pretreatment')]):
 y=.72-i*.28;box(ax,.01,y,.21,.20,t);box(ax,.29,y,.28,.20,r,'#657680');arrow(ax,.22,y+.10,.29,y+.10);arrow(ax,.57,y+.10,.66,.49)
box(ax,.66,.37,.15,.24,'UF / RO\nif compatible','#657680');box(ax,.86,.37,.13,.24,'Accepted\nreuse',teal);arrow(ax,.81,.49,.86,.49);box(ax,.66,.04,.33,.18,'Residuals: controlled outlets',ochre);arrow(ax,.735,.37,.735,.22)
ax=fig.add_subplot(gs[1,0]);panel(ax,'(b) Ideal single-stage concentration factor');R=np.linspace(.1,.95,150)
for r,col in [(1,blue),(.9,teal)]:ax.plot(R*100,(1-R*(1-r))/(1-R),label=f'{r:.0%} rejection',color=col,lw=2)
ax.set(xlabel='Water recovery (%)',ylabel='Concentrate / feed');ax.legend(frameon=False);ax.grid(alpha=.2)
ax=fig.add_subplot(gs[1,1]);panel(ax,'(c) Once-through water balance (m³)');ax.barh([0,1,2],[100,85,59.5],color=[blue,blue,teal]);ax.set_yticks([0,1,2],['Feed','UF permeate','RO permeate']);ax.invert_yaxis();ax.set_xlim(0,115);ax.set_xlabel('Volume (m³)');
for y,v in enumerate([100,85,59.5]):ax.text(v+1,y,str(v),va='center');
ax.text(.02,-.28,'UF reject: 15; RO concentrate: 25.5.\nNo recycle, loss or acceptance assumed.',transform=ax.transAxes,fontsize=9);save(fig,'Figure_3_integrated_reclamation')
fig,axs=plt.subplots(2,2,figsize=(10,7),layout='constrained');ax=axs[0,0];panel(ax,'(a) Electricity accounting');v=[97.72756,-15,82.72756,-5,87.72756];ax.bar(range(5),v,color=[blue,ochre,teal,ochre,teal]);ax.set_xticks(range(5),['Gross','AD aux.','AD net','Ref. net','Increment'],rotation=15);ax.set_ylabel('kWh');ax.axhline(0,color=ink,lw=.6)
ax=axs[0,1];panel(ax,'(b) Incremental donor demand');x=np.linspace(0,1,101)
for B,col in [(0,ochre),(50,teal),(100,blue)]:ax.plot(x,np.maximum(0,B-(1-x)*100)-max(0,B-100),color=col,label=f'B={B}' if B!=100 else 'B=100 or 150',lw=2)
ax.set(xlabel='Diversion fraction',ylabel='Additional donor (kg COD)');ax.legend(frameon=False);ax.grid(alpha=.15)
ax=axs[1,0];panel(ax,'(c) Break-even donor-price ratio');f=np.linspace(.2,1,81);e=np.linspace(.5,1.5,101);F,E=np.meshgrid(f,e);z=(.35*F*100*9.9722*.35-10)/(100*E);im=ax.contourf(F,E,z,levels=12,cmap='viridis');fig.colorbar(im,ax=ax,label='kWh/kg purchased COD');ax.set(xlabel='Delivered methane-COD fraction',ylabel='Replacement multiplier')
ax=axs[1,1];panel(ax,'(d) Normalized operating value');b=np.linspace(0,1.5,151);q=np.linspace(0,2,201);B,Q=np.meshgrid(b,q);z=87.72756-Q*np.minimum(B*100,100)-20;im=ax.contourf(B,Q,z,levels=np.linspace(-140,80,12),cmap='RdBu',extend='both');ax.contour(B,Q,z,levels=[0],colors='black',linewidths=1);fig.colorbar(im,ax=ax,label='kWh-equivalent');ax.set(xlabel='Donor duty / inventory',ylabel='Donor price (kWh/kg COD)');save(fig,'Figure_4_carbon_allocation')
fig,ax=plt.subplots(figsize=(9,6.7));diagram(ax)
gates=['G1  Stream characterization','G2  Common water services','G3  Treatment compatibility','G4  Resource allocation','G5  Output qualification','G6  Equivalent-service comparison']
for i,g in enumerate(gates):
 y=.84-i*.12;box(ax,.06,y,.55,.08,g,blue,10)
 if i<5:arrow(ax,.335,y,.335,y-.04)
 ax.plot([.61,.68],[y+.04,y+.04],color='#657680',lw=1,ls='--')
ax.plot([.68,.68],[.28,.88],color='#657680',lw=1,ls='--');arrow(ax,.68,.54,.72,.54,'--')
box(ax,.72,.36,.26,.36,'Mandatory unmet:\nexclude / redesign\n\nMandatory unresolved:\ninvestigate',ochre,10)
box(ax,.06,.04,.55,.10,'Admissible for comparison\nNot automatically optimal',teal,10);arrow(ax,.335,.24,.335,.14)
ax.text(.72,.27,'Unsupported optional credits:\nwithhold; retain physical burdens.',ha='left',va='top',fontsize=9,color=ink)
ax.text(.5,.98,'Six-gate equivalent-service screening',ha='center',va='top',fontsize=13,fontweight='bold',color=ink);save(fig,'Figure_5_equivalent_service_framework')
