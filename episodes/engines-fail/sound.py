import numpy as np
CHORDS=[(52, 59, 64, 67), (48, 55, 60, 64), (55, 59, 62, 67), (50, 57, 62, 66)]
def fx(k):
    put,thunder,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','thunder','whoosh','A','N','R','bp','t','sr')]
    f=np.where(t<.4,1,np.clip(1-(t-.4)/3.2,0,1));ph=np.cumsum(f)/sr*2*np.pi;g=f**1.2*(t<3.7)
    x=bp(R.normal(size=N),150,1500);x/=x.std();k['fx'][:]+=.10*g*(np.sin(ph*1050)+.5*np.sin(ph*1590))*.5+.07*g*x*.4
    w=bp(R.normal(size=N),300,900);w/=w.std();k['fx'][:]+=.022*w*np.clip((t-3)/1.5,0,1)*(t<A[6])
    for q in(.7,1.05): y=np.arange(int(.16*sr))/sr;put(q,np.sin(2*np.pi*880*y)*np.sin(np.pi*y/.16),.10)
    for i in(4,5,6): put(A[i]-.35,whoosh(),.12)
