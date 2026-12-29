import math, csv, sys, signal
from pathlib import Path
from fractions import Fraction

def seed(h,N,A,width):
    u=[i*h*A*math.exp(-.5*(i*h/width)**2) for i in range(N+1)]
    u[N]=0.
    y=[0.,h]
    for i in range(1,N):
        y.append(2*(1+(u[i]/i)**2)*y[i]-y[i-1])
    scale=h/(y[N]-y[N-1])
    return u,[i*h-scale*z for i,z in enumerate(y)]

def solve(h,R,w,a=0.,loose=False):
    N=round(R/h)
    u,v=seed(h,N, .85*(1-w), 1.55/w/math.sqrt(1-w*w))
    if loose:
        return measure(u,v,h,w*w,a)
    k=1-a
    W=a+k*w*w
    # Invert block tridiagonal Newton system with off-diagonal blocks -I.
    for step in range(25):
        A=B=C=D=p=q=0.
        blocks=[]
        for i in range(1,N):
            x=u[i]/i
            y=h-v[i]/i
            m=k*y*y+h*h*(a-W)
            n=2*k*x*x
            t=-2*k*x*y
            l,b,c,d=2+m-A,t-B,2*t-C,2+n-D-(i==N-1)
            det=l*d-b*c
            A,B,C,D=d/det,-b/det,-c/det,l/det
            e=p+(u[i+1]-u[i])+(u[i-1]-u[i])-m*u[i]
            f=q+(v[i+1]-v[i])+(v[i-1]-v[i])+n*i*y
            p,q=A*e+B*f,C*e+D*f
            blocks.append((A,B,C,D,p,q))
        dx=dy=err=0.
        for i in range(N-1,0,-1):
            A,B,C,D,p,q=blocks[i-1]
            dx,dy=p+A*dx+B*dy,q+C*dx+D*dy
            err=max(err,abs(dx),abs(dy))
            u[i]+=dx
            v[i]+=dy
        v[N]=v[N-1]
        if err<1e-10:
            assert u[1]/h>.01 and min(u[1:N])>0, (w,h,u[1]/h,min(u))
            return measure(u,v,h,W,a)
    raise ValueError((w,h,err))

def measure(u,v,h,W=None,a=0.):
    N=len(u)-1
    def grad(z):
        return sum(((z[i+1]-z[i-1])/2-z[i]/i)**2 for i in range(1,N))/h
    F=grad(u)
    H=.5*(grad(v)+h*.5*(v[N]/(N*h))**2+v[N]**2/(N*h))
    I=h*sum(x*x for x in u)
    U=h*sum((a+(1-a)*(1-v[i]/(i*h))**2)*u[i]**2 for i in range(1,N))
    if W is None:
        W=(v[N]-F-H-U)/I
    E=W*I+F+H+U
    return [v[N]/E-1,(W*I-F-U)/E,(H-2*F)/E,I/E,math.sqrt(W),u[1]/h,v[N],4*math.pi*E]

def nullity(M):
    rows=[list(map(Fraction,row)) for row in M]
    rank=0
    for j in range(4):
        for i in range(rank,4):
            if rows[i][j]:
                rows[i],rows[rank]=rows[rank],rows[i]
                pivot=rows[rank]
                for l in range(rank+1,4):
                    scale=rows[l][j]/pivot[j]
                    rows[l]=[x-scale*y for x,y in zip(rows[l],pivot)]
                rank+=1
                break
    return 4-rank

def jordan(k):
    M=[[0,0,1,0],[0,0,0,1],[0,0,0,-1],[0,-k,1,0]]
    P=M
    dims=[]
    for _ in range(4):
        dims.append(nullity(P))
        P=[[sum(x*y for x,y in zip(row,col)) for col in zip(*M)] for row in P]
    assert dims==([1,2,2,2] if k==1 else [1,2,3,4])
    return [k,1+Fraction(1,k),*dims]

def save(name,header,rows):
    with (out/(name+'.csv')).open('w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([format(x,'.11g') if isinstance(x,float) else x for x in row])

def extrap(x,y):
    return (4*y-x)/3

def acceptable(row):
    return all(abs(x)<.001 for x in row[:3])

def main():
    radial=[]
    alpha=[]
    trials=[]
    grids=[(.1,80),(.05,80),(.025,80),(.025,100)]
    for w in [.3,.45,.6,.75,.9]:
        rows=[]
        for h,R in grids:
            z=solve(h,R,w)
            rows.append(z)
            radial.append(['solution',w,h,R,*z])
            if w==.6:
                direct=1+solve(h,R,w,.01)[0]
                pred=1/(1+.02*z[3]/.99)
                old=1/(1+.02*z[3])
                alpha.append([w,h,R,direct,pred,old,direct-pred,direct-old])
        assert acceptable(rows[2])
        rich=[]
        for x,y,z,t in list(zip(*rows))[:3]:
            assert abs(z)<abs(x) or abs(z)<1e-9
            assert abs(z-t)<1e-6
            r=extrap(y,z)
            assert abs(r)<max(1e-7,abs(r-extrap(x,y)))
            rich.append(r)
        radial.append(['extrapolated',w,0,80,*rich,*(['']*5)])
    bad=solve(.025,80,.6,loose=True)
    assert not acceptable(bad)
    radial.append(['loose',.6,.025,80,*bad])
    final=[extrap(x,y) for x,y in zip(alpha[1][3:],alpha[2][3:])]
    assert abs(final[3])<2e-6<abs(final[4])
    assert abs(final[0]-.9793616812)<2e-6 and abs(final[4]+.0002022)<2e-6
    alpha.append([.6,0,80,*final])
    for A in [.2,.32,.45]:
        for width in [2.5,3.6]:
            for h,R in grids:
                z=measure(*seed(h,round(R/h),A,width),h)
                assert abs(z[0])<1e-10 and min(map(abs,z[1:3]))>1e-4
                trials.append([A,width,h,R,*z])
    fields='dev V1 V2 I_over_E omega f_at_h C E'
    save('radial_family','kind w h R '+fields,radial)
    save('alpha_b_direct','w_hat h R direct corrected historical delta_corrected delta_historical',alpha)
    save('nonsolution_ratio','A width h R '+fields,trials)
    save('jordan_control','k S null1 null2 null3 null4',[jordan(k) for k in [1,-1]])
    print('PASS loose seed rejected, omitted factor rejected, tuned trials detected, S=0 chain extended')

if __name__=='__main__':
    signal.alarm(120)
    out=Path(sys.argv[1])
    main()
