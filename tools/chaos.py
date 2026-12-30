"""Rebuild the numerical illustrations of chapter 11 (optional).
Run with Python, numpy, scipy, matplotlib and a C compiler. Compiled
results are supplied under figures/plots. No scan data are needed.
"""
from pathlib import Path
import ctypes as ct
import subprocess
import io
import tempfile
import numpy as np
import matplotlib as mpl
mpl.use("pdf")
from matplotlib import pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter
mpl.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'stix',
                     'axes.linewidth':.6,'pdf.fonttype':42,'xtick.labelsize':8,'ytick.labelsize':8})
base=Path(__file__).resolve().parent
dest=base.parent/'figures'/'plots'
dest.mkdir(exist_ok=True)
blue,red,green,purple='#135C87','#A73C1E','#007268','#70438F'
with tempfile.TemporaryDirectory() as td:
    lib=Path(td)/'orbits.so'
    subprocess.run(['cc','-shared','-fPIC','-O3',str(base/'orbits.c'),'-lm','-o',str(lib)],check=True)
    ode=ct.CDLL(str(lib))
ptr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
ode.crossings.argtypes=[ct.c_double]*3+[ct.c_int,ptr]
ode.pendulum.argtypes=[ct.c_double]*3+[ct.c_int]*3+[ptr]
ode.pendulum.restype=None

def hh(E,y,w,n):
    p=np.empty((n,2))
    return p[:ode.crossings(E,y,w,n,p)]
def pend(g,x=0.,v=0.,warm=140,n=80,allsteps=False):
    p=np.empty((n*(180 if allsteps else 1),2))
    ode.pendulum(g,x,v,warm,n,allsteps,p)
    return p
def save(number):
    buf=io.BytesIO()
    plt.savefig(buf,format="pdf",bbox_inches='tight',pad_inches=.045,dpi=480,
                metadata={'CreationDate':None,'ModDate':None})
    plt.close()
    with tempfile.NamedTemporaryFile(dir=dest,delete=False) as tmp:
        tmp.write(buf.getvalue())
    Path(tmp.name).replace(dest/f'{number}.pdf')
def points(ax,p,c,size=.65,dense=False):
    if len(p):
        ax.scatter(*p.T,s=size**2,c=c,edgecolors='none',rasterized=dense)
def box(ax,x,y,dx,dy):
    ax.set(xlim=x,ylim=y)
    ax.xaxis.set_major_locator(MultipleLocator(dx))
    ax.yaxis.set_major_locator(MultipleLocator(dy))
    ax.tick_params(direction='in',top=True,right=True,length=2.5,width=.6)

def driven():
    # q=2, drive frequency 2/3. The phase portraits use the full
    # trajectory. In the diagrams the drive phase is zero.
    fig,axs=plt.subplots(2,figsize=(5,6))
    for ax,g,lab in zip(axs,[.9,1.15],'ab'):
        p=pend(g,n=3 if g<1 else 1400,allsteps=True)
        box(ax,(-3.25,3.25),(-3.25,3.25),1,1)
        ax.axvline(0,lw=.45,c='.4')
        ax.axhline(0,lw=.45,c='.4')
        if g<1: ax.plot(*p.T,c=blue,lw=1.15)
        else: points(ax,p,blue,.61,True)
        ax.set_xlabel(r'$\theta$  ('+lab+')')
        ax.set_ylabel(r'$\omega$',rotation=0,labelpad=8)
    fig.tight_layout()
    save('11.11')
    fig,axs=plt.subplots(2,figsize=(5,5.7))
    for k,ax in enumerate(axs):
        a=1.45 if k else 1
        box(ax,(a-.02*(1.5-a),1.505 if k else 1.52),(-1.2,3.2),.01 if k else .1,1)
        dots=[]
        for g in np.linspace(a,1.5,740):
            p=pend(g,0,warm=185,n=72)
            # Symmetry under (theta,omega,phase) -> (-theta,-omega,phase+pi)
            q=pend(g,*p[-1],warm=0,n=6,allsteps=True)
            v=np.unique(np.r_[p[:,1],-q[90::180,1]].round(4))
            dots.extend((g,u) for u in v)
        points(ax,np.asarray(dots),blue,.9,True)
        ax.set_xlabel(r'$g$  ('+'ab'[k]+')')
        ax.set_ylabel(r'$\omega$',rotation=0,labelpad=8)
    fig.tight_layout()
    save('11.12')

def logistic(ax,left,right,lo,hi,step,ticks,labels=None):
    # Reverse ordinate when appropriate, as in consecutive zooms of 11.14.
    a=np.linspace(left,right,2100)
    x=np.full_like(a,.303)
    for k in range(1600): x=a*x*(1-x)
    data=[]
    for k in range(240):
        x=a*x*(1-x)
        ok=(x>=min(lo,hi))&(x<=max(lo,hi))
        data.append(np.column_stack((a[ok],x[ok])))
    points(ax,np.vstack(data),blue,.56,True)
    ax.set(xlim=(left,right),ylim=(lo,hi),yticks=[lo,hi],xticks=ticks)
    ax.set_yticklabels([str(lo),str(hi)])
    ax.set_xticklabels(labels or [str(v) for v in ticks])
    ax.yaxis.tick_right()
    ax.xaxis.set_minor_locator(MultipleLocator(step))
    ax.tick_params(axis='y',length=0)
def window(ax,bounds):
    x1,x2,y1,y2=bounds[:4]
    ax.add_patch(plt.Rectangle((x1,y1),x2-x1,y2-y1,facecolor='none',edgecolor=red,lw=.95))
def feigenbaum():
    fig=plt.figure(figsize=(5.4,5.4))
    top=fig.add_axes([0,.50,1,.50])
    logistic(top,2.8,4,0,1,.1,[3,4])
    top.set_ylabel(r'$x$',rotation=0)
    top.set_xlabel('(a)')
    ax=fig.add_axes([.5,0,.5,.35])
    a=np.linspace(3.4,4,1201)
    x=np.full_like(a,.302)
    for _ in range(1500): x=a*x*(1-x)
    exponent=np.zeros_like(a)
    for _ in range(2400):
        x=a*x*(1-x)
        exponent+=np.log(np.abs(a*(1-2*x)))/2400
    ax.plot(a,exponent,c=green,lw=.65)
    ax.set(xlim=(3.4,4),ylim=(-1.25,1),xlabel=r'$a$  (b)')
    ax.set_ylabel(r'$\lambda$',rotation=0)
    ax.set_xticks(np.linspace(3.4,4,7))
    ax.axhline(0,color=red,lw=.5)
    save('11.13')
    specs=[(1,4,0,1,.1,[1,4]),(3,3.678,.7287,.2722,.01,[3,3.5,3.678]),
           (3.45122,3.59383,.4105,.594,.002,[3.45122,3.5,3.59383]),
           (3.54416,3.57490,.5357,.4636,.001,[3.54416,3.56,3.5749])]
    fig,axes=plt.subplots(4,figsize=(4.85,7))
    for i,ax in enumerate(axes):
        logistic(ax,*specs[i])
        ax.set_ylabel('('+'abcd'[i]+')',rotation=0,labelpad=13)
        window(ax,specs[i+1] if i<3 else (3.5686,3.5699,.498,.506))
    fig.subplots_adjust(hspace=.34,left=.09,right=.89,bottom=.04,top=.985)
    save('11.14')
    specs=[(3.5699456,4,0,1,.01,[3.5699456,3.8,4],[r'$a_\infty$','3.8','4']),
           (3.82846,3.857,.443,.558,.001,[3.828,3.84,3.85,3.857]),
           (3.8476,3.8498,.491,.508,.0001,[3.8476,3.848,3.849,3.8498])]
    fig,axes=plt.subplots(3,figsize=(4.65,7))
    for i,ax in enumerate(axes): logistic(ax,*specs[i])
    window(axes[1],specs[2])
    for period,g,y,dx,h in [(6,3.627,.29,-8,.16),(7,3.702,.25,-8,.105),
                             (5,3.738,.22,7,.065),(3,3.834,.15,0,.024)]:
        axes[0].annotate(f'period {period}',(g,y),(g+dx/500,h),ha='center',color=red,fontsize=7,
                         arrowprops=dict(arrowstyle='->',lw=.65,color=red))
    fig.subplots_adjust(hspace=.205,left=.05,right=.895,bottom=.04,top=.98)
    save('11.15')

def sections():
    # Seeds selected to recover representative invariant curves.
    groups=[
        (1/12, [(-.29,0),(-.21,0),(-.1207,0),(-.1199,0),(0,0),(.2,0),(0,.155),(0,-.155)],[]),
        (1/8, [(-.386,0),(-.32,0),(0,.22),(0,-.22),(0,.20),(0,-.20),(.19,0),(.10,0),(.022,0),(.35,.16)],[(-.18,0,340)]),
        (1/6,[(.062,0),(-.2,.44),(-.2,-.44)],[(-.21,0,700)])]
    for k,(E,seeds,random) in enumerate(groups):
        fig,ax=plt.subplots(figsize=(4.45,3.15))
        box(ax,[(-.5,.7),(-.5,.7),(-.6,1.01)][k],
            [(-.5,.5),(-.51,.51),(-.6,.6)][k],.1 if k<2 else .2,.1)
        ax.set(xlabel='$y$',ylabel=r'$\dot y$')
        ax.text(.025,.913,f'$E = {E:.5f}$',transform=ax.transAxes)
        left=sorted(np.roots([-1/3,.5,0,-E]).real)
        y=np.linspace(*left[:2],1600)
        w=np.sqrt(np.maximum(0,2*E-y**2+2*y**3/3))
        ax.plot(np.r_[y,y[::-1]],np.r_[w,-w[::-1]],c='.2',lw=.8)
        for u,v in seeds:
            p=hh(E,u,v,1200)
            if k==2 and np.ptp(p[:,0])>.55: continue
            points(ax,p,blue,.78)
            if k==0: points(ax,p[:60],green,1.9)
        for u,v,n in random: points(ax,hh(E,u,v,n),red,1.35)
        save(f'11.8{"abc"[k]}')

def henon(x,y,n):
    # Coordinates of the five islands in the source figure correspond
    # to cos(alpha)=.24. The prose on page 504 instead reports .4.
    c=.24
    s=(1-c*c)**.5
    p=np.empty((n,2))
    for i in range(n):
        if max(abs(x),abs(y))>1.2: return p[:i]
        p[i]=x,y
        x,y=c*x-s*(y-x*x),s*x+c*(y-x*x)
    return p
def quadratic():
    fig,ax=plt.subplots(figsize=(4.4,4.4))
    box(ax,(-1,1),(-1,1),.5,.5)
    ax.set(xlabel='$X$',ylabel='$Y$')
    ax.plot([-1,1],[-.7829,.7829],lw=.55,c='.3',ls='--')
    for x,y,n,r in [(0,.19,2000,.85),(0,.32,260,.85),(0,.42,350,.85),
                    (.563,.15,14000,.7),(.58,.15,16000,.75),(.588,.45,4200,.83),
                    (.58,.54,1800,.95),(.68,.15,280,.98),(.8,.2,800,1.1)]:
        points(ax,henon(x,y,n),green if x>.57 else blue,r)
    ax.plot(0,0,'.',color=red,ms=3)
    ax.text(0,-.06,r'$i_1$',fontsize=8)
    save('11.10a')
    fig,ax=plt.subplots(figsize=(4.4,4.4))
    box(ax,(.52,.62),(.1,.2),.025,.025)
    ax.set(xlabel='$X$',ylabel='$Y$')
    for x,y in [(.551,.15),(.562,.15),(.563,.15),(.61,.19),
                (.58,.113),(.58,.124),(.58,.1275),(.572,.125),(.594,.17),(.593,.184),(.578,.13),(.58,.126),(.61,.155),(.591,.161),(.595,.167),(.585,.185),(.593,.178),(.61,.195)]:
        p=henon(x,y,20000)
        p=p[(p[:,0]>.52)&(p[:,0]<.62)&(p[:,1]>.1)&(p[:,1]<.2)]
        if x<.564 or np.ptp(p[:,0])<.069: points(ax,p,green if x>.569 else blue,.73)
    save('11.10b')

if __name__=='__main__':
    sections()
    quadratic()
    driven()
    feigenbaum()
