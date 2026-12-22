"""Regenerate the four paths in gibbs-data.tex using only the standard library."""
from math import pi, sin, fsum
from pathlib import Path
def slope(n,y):
	return 2*fsum(sin(k*y)/k for k in range(1,n+1))
def path(name,xy):
	points=['(%.6f,%.6f)'%(x,y) for x,y in xy]
	return '\\def\\'+name+'{%\n'+'\n'.join('\t'+' '.join(points[j:j+5]) for j in range(0,len(points),5))+'}\n'
def data():
	lines=['% Values for the figure of S_N x. Global abscissa x/pi; local abscissa t=N(pi-x).']
	for n,tag in ((8,'Eight'),(32,'ThirtyTwo')):
		lines.append(path('GibbsFull'+tag,((k/512,slope(n,pi*(1-k/512))) for k in range(513))))
		t=sorted([j/40 for j in range(161)]+[pi])
		lines.append(path('GibbsNear'+tag,((v,slope(n,v/n))for v in t)))
		lines.append(('\\def\\GibbsLevel'+tag+'{%.8f}\n\\def\\GibbsExcess'+tag+'{%.3f}')%(slope(n,pi/n),slope(n,pi/n)-pi))
	return '\n'.join(lines)+'\n'
if __name__=='__main__':
	Path(__file__).with_name('gibbs-data.tex').write_text(data(),encoding='utf8',newline='\n')
