Variables X, Z;
POSITIVE VARIABLES Y1, Y2, S1, S2, S3, L1, L2, L3;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, OBJECTIVE;
EQUAT1.. 10**(-15)-S1=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-S2=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. 10**(-15)-S3=G=0;
EQUAT6.. 10**(-15)-L3=G=0;
EQUAT7.. X=G=2;
EQUAT8.. X=L=4;
EQUAT9.. X-Y1-Y2+S1=E=-4;
EQUAT10.. -Y1+S2=E=0;
EQUAT11.. -Y2+S3=E=0;
EQUAT12.. -L1-L2=E=-2;
EQUAT13.. -L1-L3=E=-X;
OBJECTIVE.. Z=E=X+Y2;
X.L=0;
Y1.L=0;
Y2.L=0;
S1.L=0;
S2.L=0;
S3.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ex929 /ALL/;
SOLVE Ex929 USING EMP MINIMIZING Z;
V=max(-min(0,X.L-2),max(0,X.L-4),abs(X.L-Y1.L-Y2.L+S1.L+4),abs(-Y1.L+S2.L),abs(-Y2.L+S3.L),abs(-L1.L-L2.L+2),abs(-L1.L-L3.L+X.L),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)),abs(min(S3.L,L3.L)));
T=Ex929.resusd*1000;
FILE results /Ex929results.txt/;
PUT results;

PUT "Ex929:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y1.L, Y2.L, S1.L, S2.L, S3.L, L1.L, L2.L, L3.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;