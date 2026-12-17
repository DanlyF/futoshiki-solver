import sys,os,glob
def s(nums):
 p=0;out=[]
 for _ in range(nums[0]):
  n=nums[p+1];k=nums[p+2];p+=3;m=n*n
  f=(1<<(n+1))-2;d=[f]*m
  for i in range(m):
   if nums[p+i]:d[i]=1<<nums[p+i]
  p+=m
  g=[[] for _ in range(m)];l=[[] for _ in range(m)]
  for _ in range(k):
   a=nums[p]*n+nums[p+1];b=nums[p+2]*n+nums[p+3];p+=4
   g[a].append(b);l[b].append(a)
  q=[i for i in range(m) if d[i]&d[i]-1==0]
  while q:
   i=q.pop()
   if not d[i]:break
   v=d[i];lo=(v&-v).bit_length()-1;hi=v.bit_length()-1;r=i//n;c=i%n
   for j in range(n):
    if j!=c:d[r*n+j]&=~v
    if j!=r:d[j*n+c]&=~v
   for j in g[i]:
    ka=~((1<<(lo+1))-1)
    if d[j]&ka!=d[j]:d[j]&=ka;q.append(j)
   for j in l[i]:
    kb=(1<<hi)-1
    if d[j]&kb!=d[j]:d[j]&=kb;q.append(j)
  out.append(" ".join(str(x.bit_length()-1) for x in d))
 return"\n".join(out)
if __name__=="__main__":
 d=os.environ.get("MAKEFUN_INPUT_DIR","/input")
 for f in glob.glob(d+"/*.in"):
  print(s(list(map(int,open(f).read().split()))))
