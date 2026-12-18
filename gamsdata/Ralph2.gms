Variable Z;
POSITIVE VARIABLES X, Y;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, OBJECTIVE;
EQUAT1.. 10**(-15)-X=G=0;
EQUAT2.. 10**(-15)-Y=G=0;
OBJECTIVE.. Z=E=power(X,2)+power(Y,2)-4*X*Y;
X.L=1;
Y.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ralph2 /ALL/;
SOLVE Ralph2 USING EMP MINIMIZING Z;
V=abs(min(X.L,Y.L));
T=Ralph2.resusd*1000;
FILE results /Ralph2results.txt/;
PUT results;

PUT "Ralph2:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;