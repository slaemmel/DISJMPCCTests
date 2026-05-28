Variable Z;
POSITIVE VARIABLES X, Y;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, OBJECTIVE;
EQUAT1.. 10**(-15)-Y=G=0;
EQUAT2.. 10**(-15)-(Y-X)=G=0;
EQUAT3.. Y-X=G=0;
OBJECTIVE.. Z=E=2*X-Y;
X.L=0;
Y.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Ralph1 /ALL/;
SOLVE Ralph1 USING EMP MINIMIZING Z;
V=abs(min(Y.L,Y.L-X.L));
T=Ralph1.resusd*1000;
FILE results /Ralph1results.txt/;
PUT results;

PUT "Ralph1:"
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