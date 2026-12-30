/* Fixed-step integration for the plots in chapter 11. */
#include <math.h>

typedef struct { double x,y,v,w; } State;
static State advance(State s, double h, State d){
    return (State){s.x+h*d.x,s.y+h*d.y,s.v+h*d.v,s.w+h*d.w};
}
static State field(State s) {
    return (State){s.v,s.w,-s.x*(1+2*s.y),s.y*(s.y-1)-s.x*s.x};
}
static State step(State s, double h){
    State a=field(s), b=field(advance(s,h/2,a));
    State c=field(advance(s,h/2,b)), d=field(advance(s,h,c));
    return advance(advance(advance(advance(s,h/6,a),h/3,b),h/3,c),h/6,d);
}
/* Positive x-crossings. Return the actual count in case of escape. */
int crossings(double E,double y,double w,int n,double *out) {
    const double h=.016;
    State s={0,y,sqrt(2*E-y*y*(1-2*y/3)-w*w),w};
    int i=0;
    if(!(s.v>0)) return 0;
    out[2*i]=y; out[2*i+1]=w; ++i;
    for(int k=0;k<n*1500 && i<n;k++){
        State t=step(s,h);
        if(s.x<0 && t.x>=0){
            double f=-s.x/(t.x-s.x);
            State a=step(s,f*h);
            a=step(a,-a.x/a.v);
            out[2*i]=a.y; out[2*i+1]=a.w; ++i;
        }
        if(fabs(t.x)>2||fabs(t.y)>2) break;
        s=t;
    }
    return i;
}
/* Eq. 11.29. At a common drive phase sample the angular speed
   once per cycle, or store every time step for a phase portrait. */
static double a(double x,double v,double g){return g-v/2-sin(x);}
void pendulum(double g,double x,double v,int warm,int n,int all,double *out){
    enum {N=180};
    const double h=3*M_PI/N;
    double f[N*2+1];
    for(int j=0;j<=2*N;j++) f[j]=g*cos(j*M_PI/N);
    int i=0;
    for(int k=-warm;k<n;k++){
        for(int j=0;j<N;j++){
            if(k>=0 && (all||j==0)){
                out[i++]=remainder(x,2*M_PI);
                out[i++]=v;
            }
            double a1=a(x,v,f[2*j]),v2=v+h*a1/2;
            double a2=a(x+h*v/2,v2,f[2*j+1]),v3=v+h*a2/2;
            double a3=a(x+h*v2/2,v3,f[2*j+1]),v4=v+h*a3;
            double a4=a(x+h*v3,v4,f[2*j+2]);
            x+=h*(v+2*(v2+v3)+v4)/6;
            v+=h*(a1+2*(a2+a3)+a4)/6;
        }
        x=remainder(x,2*M_PI);
    }
}
