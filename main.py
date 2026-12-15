import bisect,glob
f=glob.glob('/input/*')[0];w=open(f'/output/{f[7:-2]}out','w')
for s in[*open(f)][2::2]:
 a=[]
 for n in map(int,s.split()):i=bisect.bisect(a,n-1);a[i:i+1]=n,
 print(len(a),file=w)