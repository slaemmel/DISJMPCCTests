Variables L, Z;
POSITIVE VARIABLES X, Y1, Y2, S1, S2, L1, L2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, OBJECTIVE;
EQUAT1.. 10**(-15)-S1=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-S2=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. Y1+Y2=E=X;
EQUAT6.. -Y1+S1=E=0;
EQUAT7.. -Y2+S2=E=0;
EQUAT8.. Y1+L-L1=E=0;
EQUAT9.. 1+L-L2=E=0;
OBJECTIVE.. Z=E=0.5*( Y1- 2)*(Y1 - 2) + 0.5*(Y2-2)*(Y2 - 2);
L.L=0;
X.L=0;
Y1.L=0;
Y2.L=0;
S1.L=0;
S2.L=0;
L1.L=0;
L2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ex924 /ALL/;
SOLVE Ex924 USING EMP MINIMIZING Z;
V=max(abs(Y1.L+Y2.L-X.L),abs(-Y1.L+S1.L),abs(-Y2.L+S2.L),abs(Y1.L+L.L-L1.L), abs(1+L.L-L2.L),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)));
T=Ex924.resusd*1000;
FILE results /Ex924results.txt/;
PUT results;

PUT "Ex924:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT L.L, X.L, Y1.L, Y2.L, S1.L, S2.L, L1.L, L2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;