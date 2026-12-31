from pathlib import Path
p=Path('tools/chaos.py')
s=p.read_text()
s=s[:s.index('def henon(')]+'''def quadratic():
    # Measurements of the plotted points and centre lines in Goldstein,
    # Poole & Safko, Fig. 11.10, calibrated to each panel's ticks. The
    # original scan and 2011 adaptation show the same island chains.
    for panel in 'ab':
        fig,ax=plt.subplots(figsize=(4.4,4.4))
        x,y,line=np.loadtxt(base/f'islands-{panel}.csv',delimiter=',',unpack=True)
        if panel=='a':
            box(ax,(-1,1),(-1,1),.5,.5)
            ax.plot([-1,1],[-.7829,.7829],lw=.55,c='.3',ls='--')
            ax.plot(0,0,'o',color=red,ms=2.5)
            ax.text(0,-.07,r'$I_1$',fontsize=8)
            groups=np.where(x*x+y*y>.57,2,np.where(line>0,0,1))
        else:
            box(ax,(.52,.62),(.1,.2),.025,.025)
            groups=np.where(line>0,0,np.where((x>.59)&(y>.14),2,1))
        ax.set(xlabel='$X$',ylabel='$Y$')
        for j,color in enumerate([blue,green,red]):
            keep=groups==j
            points(ax,np.column_stack([x[keep],y[keep]]),color,.8 if j==0 else 1.04)
        save('11.10'+panel)

'''+s[s.index("if __name__"):]
p.write_text(s)
p=Path('chapter11.tex')
s=p.read_text()
a=r'0.4$ are plotted in Fig.~\fr{11.10}(a).'
assert a in s
p.write_text(s.replace(a,a+r'\ednote{The two panels of Fig.~\fr{11.10} were redrawn from the plotted points and curves. Iteration with the stated value of $\cos\alpha$ did not reproduce the positions of the five islands.}'))
