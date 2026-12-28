import sys
sys.setrecursionlimit(10000)
GR=[0]*16; GC=[0]*16
for t in range(1,16): GR[t]=(t-1)//4; GC[t]=(t-1)%4
MD=[[0]*16 for _ in range(16)]
for t in range(1,16):
 for p in range(16): MD[t][p]=abs(GR[t]-p//4)+abs(GC[t]-p%4)
NEIGH=[]
for p in range(16):
 r,c=p//4,p%4; ns=[]
 if r>0: ns.append(p-4)
 if r<3: ns.append(p+4)
 if c>0: ns.append(p-1)
 if c<3: ns.append(p+1)
 NEIGH.append(tuple(ns))

def row_lc(b,r):
 lc=0; base=r*4; a=-1; bb=-1; cc=-1
 # collect goal cols in order, count inversions
 vals=[]
 for c in range(4):
  t=b[base+c]
  if t and GR[t]==r: vals.append(GC[t])
 for i in range(len(vals)):
  vi=vals[i]
  for j in range(i+1,len(vals)):
   if vi>vals[j]: lc+=2
 return lc
def col_lc(b,c):
 lc=0; vals=[]
 for r in range(4):
  t=b[r*4+c]
  if t and GC[t]==c: vals.append(GR[t])
 for i in range(len(vals)):
  vi=vals[i]
  for j in range(i+1,len(vals)):
   if vi>vals[j]: lc+=2
 return lc
def total_lc(b):
 return sum(row_lc(b,r) for r in range(4))+sum(col_lc(b,c) for c in range(4))

def solve(board):
 blank=board.index(0)
 md=sum(MD[t][i] for i,t in enumerate(board) if t)
 h0=md+total_lc(board)
 if h0==0: return 0
 bound=h0
 neigh=NEIGH; mdtab=MD
 while True:
  min_next=10**9; found=-1
  # iterative stack to avoid function call overhead? recursion ok
  def dfs(blank,prev,g,h):
   nonlocal min_next,found
   f=g+h
   if f>bound:
    if f<min_next: min_next=f
    return True
   if h==0:
    found=g; return False
   br,bc=blank//4,blank%4
   cands=[]
   for nb in neigh[blank]:
    if nb==prev: continue
    t=board[nb]
    cands.append((mdtab[t][blank]-mdtab[t][nb],nb,t))
   cands.sort()
   for dmd,nb,t in cands:
    nr,nc=nb//4,nb%4
    if nr==br: # horizontal, cols bc,nc and row br
     old=row_lc(board,br)+col_lc(board,bc)+col_lc(board,nc)
     board[blank]=t; board[nb]=0
     new=row_lc(board,br)+col_lc(board,bc)+col_lc(board,nc)
    else:
     old=col_lc(board,bc)+row_lc(board,br)+row_lc(board,nr)
     board[blank]=t; board[nb]=0
     new=col_lc(board,bc)+row_lc(board,br)+row_lc(board,nr)
    if not dfs(nb,blank,g+1,h+dmd+new-old): return False
    board[nb]=t; board[blank]=0
   return True
  dfs(blank,-1,0,h0)
  if found>=0: return found
  bound=min_next

def py_main():
 data=list(map(int,sys.stdin.read().split()))
 if len(data)>=16: print(solve(data[:16]))


C_SRC = '#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\nint board[16], GR[16], GC[16], MD[16][16], neigh[16][4], ncnt[16];\nint row_lc(int r){int vals[4],n=0,lc=0;for(int c=0;c<4;c++){int t=board[r*4+c];if(t&&GR[t]==r)vals[n++]=GC[t];}for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(vals[i]>vals[j])lc+=2;return lc;}\nint col_lc(int c){int vals[4],n=0,lc=0;for(int r=0;r<4;r++){int t=board[r*4+c];if(t&&GC[t]==c)vals[n++]=GR[t];}for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(vals[i]>vals[j])lc+=2;return lc;}\nint bound,min_next,found;\nint dfs(int blank,int prev,int g,int h){\n int f=g+h;\n if(f>bound){if(f<min_next)min_next=f;return 1;}\n if(h==0){found=g;return 0;}\n int br=blank/4,bc=blank%4;\n int cand_nb[4],cand_t[4],cand_d[4],nc=0;\n for(int i=0;i<ncnt[blank];i++){int nb=neigh[blank][i];if(nb==prev)continue;int t=board[nb];int d=MD[t][blank]-MD[t][nb];int j=nc++;while(j>0&&cand_d[j-1]>d){cand_d[j]=cand_d[j-1];cand_nb[j]=cand_nb[j-1];cand_t[j]=cand_t[j-1];j--;}cand_d[j]=d;cand_nb[j]=nb;cand_t[j]=t;}\n for(int i=0;i<nc;i++){int nb=cand_nb[i],t=cand_t[i],nr=nb/4,nc2=nb%4,old,newv;\n  if(nr==br){old=row_lc(br)+col_lc(bc)+col_lc(nc2);board[blank]=t;board[nb]=0;newv=row_lc(br)+col_lc(bc)+col_lc(nc2);}\n  else{old=col_lc(bc)+row_lc(br)+row_lc(nr);board[blank]=t;board[nb]=0;newv=col_lc(bc)+row_lc(br)+row_lc(nr);}\n  if(!dfs(nb,blank,g+1,h+cand_d[i]+newv-old))return 0;\n  board[nb]=t;board[blank]=0;\n }\n return 1;\n}\nint main(){\n for(int t=1;t<16;t++){GR[t]=(t-1)/4;GC[t]=(t-1)%4;}\n for(int t=1;t<16;t++)for(int p=0;p<16;p++)MD[t][p]=abs(GR[t]-p/4)+abs(GC[t]-p%4);\n for(int p=0;p<16;p++){int r=p/4,c=p%4,n=0;if(r>0)neigh[p][n++]=p-4;if(r<3)neigh[p][n++]=p+4;if(c>0)neigh[p][n++]=p-1;if(c<3)neigh[p][n++]=p+1;ncnt[p]=n;}\n int blank=-1,md=0;\n for(int i=0;i<16;i++){if(scanf("%d",&board[i])!=1)return 0;if(board[i]==0)blank=i;else md+=MD[board[i]][i];}\n int h=md;for(int i=0;i<4;i++)h+=row_lc(i)+col_lc(i);\n bound=h;found=-1;\n while(found<0){min_next=1000000;dfs(blank,-1,0,h);if(found<0)bound=min_next;}\n printf("%d\\n",found);return 0;\n}\n'
def main():
    data = sys.stdin.read()
    try:
        import hashlib, os, subprocess, tempfile
        key = hashlib.sha256(C_SRC.encode()).hexdigest()[:16]
        exe = os.path.join(tempfile.gettempdir(), "sliding15_" + key)
        if not os.path.exists(exe):
            src_path = exe + ".c"
            with open(src_path, "w") as fh: fh.write(C_SRC)
            subprocess.run(["cc", "-O2", "-o", exe, src_path], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
        out = subprocess.run([exe], input=data, text=True, capture_output=True, timeout=3600)
        if out.returncode == 0 and out.stdout.strip():
            sys.stdout.write(out.stdout); return
    except Exception:
        pass
    # fallback pure python
    nums=list(map(int,data.split()))
    if len(nums)>=16: print(solve(nums[:16]))
if __name__ == "__main__":
    main()
