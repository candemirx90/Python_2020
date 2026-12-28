import sys;sys.path.insert(0,'/tmp/claude-0/s/334097276221/scratchpad/film7')
import os;os.environ['KOKORO_DIR']='/tmp/claude-0/s/334097276221/scratchpad/tts'
import narr,numpy as np,pickle,soundfile as sf
L=[("Curious about how things work?",1.06,.22),("Follow for more technology explained.",1.05,.3),("If you liked this one, save it and share it with your friends.",1.05,0)]
t=.25;o=[]
for s,sp,g in L:
    x,sr=narr.say_(s,sp);o.append((round(t,3),x));print(round(t,3),round(t+len(x)/sr,3),s);t+=len(x)/sr+g
pickle.dump((sr,o),open('v_out.pkl','wb'));y=np.zeros(int((t+.5)*sr))
for a,x in o:i=int(a*sr);y[i:i+len(x)]+=x
sf.write('voice.wav',y,sr)
