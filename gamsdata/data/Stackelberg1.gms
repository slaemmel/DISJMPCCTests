Variable Z;
POSITIVE VARIABLES X, Y, L;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, OBJECTIVE;
EQUAT1.. 10**(-15)-Y=G=0;
EQUAT2.. 10**(-15)-L=G=0;
EQUAT3.. X=L=200;
EQUAT4.. 2*Y+0.5*X-100-L=E=0;
OBJECTIVE.. Z=E=0.5*power(X,2)+0.5*X*Y-95*X;
X.L=0;
Y.L=0;
L.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Stackelberg1 /ALL/;
SOLVE Stackelberg1 USING EMP MINIMIZING Z;
V=max(max(0,X.L-200),abs(2*Y.L+0.5*X.L-100-L.L),abs(min(Y.L,L.L)));
T=Stackelberg1.resusd*1000;
FILE results /Stackelberg1results.txt/;
PUT results;

PUT "Stackelberg1:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y.L, L.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;