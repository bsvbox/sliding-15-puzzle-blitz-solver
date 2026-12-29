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
 lc=0; base=r*4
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


def main():
    import os, glob
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            nums = list(map(int, open(path).read().split()))
            answers = [str(solve(nums[i:i+16])) for i in range(0, len(nums) - 15, 16)]
            out = "/output/" + os.path.basename(path)[:-3] + ".out"
            with open(out, "w") as fh:
                fh.write("\n".join(answers) + "\n")
    else:
        nums = list(map(int, sys.stdin.read().split()))
        for i in range(0, len(nums) - 15, 16):
            print(solve(nums[i:i+16]))
if __name__ == "__main__":
    main()
