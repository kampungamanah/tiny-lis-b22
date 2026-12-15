import bisect,glob
f,=glob.glob('/input/*');w=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 a=[]
 for n in map(int,s.split()):i=bisect.bisect(a,n-1);a[i:i+1]=n,
 print(len(a),file=w)