Variable Z;
POSITIVE VARIABLES X, Y, S1, S2, L1, L2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, OBJECTIVE;
EQUAT1.. 10**(-15)-S1=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-S2=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. X=L=1;
EQUAT6.. -Y+S1=E=0;
EQUAT7.. Y+S2=E=1;
EQUAT8.. -(1-4*X)-L1+L2=E=0;
OBJECTIVE.. Z=E=-4*X*Y+3*Y+2*X+1;
X.L=0;
Y.L=0;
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
MODEL Ex928 /ALL/;
SOLVE Ex928 USING EMP MINIMIZING Z;
V=max(max(0,X.L-1),abs(-Y.L+S1.L),abs(Y.L+S2.L-1),abs(-(1-4*X.L)-L1.L+L2.L),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)));
T=Ex928.resusd*1000;
FILE results /Ex928results.txt/;
PUT results;

PUT "Ex928:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y.L, S1.L, S2.L, L1.L, L2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;