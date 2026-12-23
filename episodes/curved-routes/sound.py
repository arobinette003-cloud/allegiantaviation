import numpy as np
CHORDS=[(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)]
BAR=1.92;PAT=[0,1,2,3,2,1];KICK=(0,3);DEC=6;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.005)
    put(0,tone(660,1.2,4),.16);put(.28,tone(523,1.4,4),.16)      # cabin chime
    y=np.arange(int(.5*sr))/sr;put(A[3]+3.3,np.sin(2*np.pi*(190*y+30*y*y))*np.exp(-y*8),.3)  # string snaps tight
    put(A[6]+2.2,tone(196,.6,6),.25);put(A[7]+4.6,tone(784,1,4),.13);put(A[7]+4.75,tone(1047,1.2,4),.13)
    for i in(2,3,5,7): put(A[i]-.3,whoosh(),.12)
