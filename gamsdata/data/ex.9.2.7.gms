Variable Z;
POSITIVE VARIABLES X, Y, S1, S2, S3, S4, L1, L2, L3, L4;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, OBJECTIVE;
EQUAT1.. 10**(-15)-S1=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-S2=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. 10**(-15)-S3=G=0;
EQUAT6.. 10**(-15)-L3=G=0;
EQUAT7.. 10**(-15)-S4=G=0;
EQUAT8.. 10**(-15)-L4=G=0;
EQUAT9.. -3*X+Y+S1=E=-3;
EQUAT10.. X-0.5*Y+S2=E=4;
EQUAT11.. X+Y+S3=E=7;
EQUAT12.. -Y+S4=E=0;
EQUAT13.. 2*(Y-1)-1.5*X+L1-0.5*L2+L3-L4=E=0;
OBJECTIVE.. Z=E=(X-5)*(X-5)+(2*Y+1)*(2*Y+1);
X.L=0;
Y.L=0;
S1.L=0;
S2.L=0;
S3.L=0;
S4.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
L4.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
disjunction * EQUAT7 else EQUAT8
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ex927 /ALL/;
SOLVE Ex927 USING EMP MINIMIZING Z;
V=max(abs(-3*X.L+Y.L+S1.L+3),abs(X.L-0.5*Y.L+S2.L-4),abs(X.L+Y.L+S3.L-7),abs(-Y.L+S4.L), abs(2*(Y.L-1)-1.5*X.L+L1.L-0.5*L2.L+L3.L-L4.L),
abs(min(S1.L,L1.L)),abs(min(S2.L,L2.L)),abs(min(S3.L,L3.L)),abs(min(S4.L,L4.L)));
T=Ex927.resusd*1000;
FILE results /Ex927results.txt/;
PUT results;

PUT "Ex927:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y.L, S1.L, S2.L, S3.L, S4.L, L1.L, L2.L, L3.L, L4.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;