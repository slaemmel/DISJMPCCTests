Variable Z;
POSITIVE VARIABLES Y;
VARIABLES X;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, OBJECTIVE;

EQUAT1.. power(X,2)=L=2;
EQUAT2.. power((X-1),2)+power((Y-1),2)=L=3;
EQUAT3.. 10**(-15)-(Y-power(X,2)+1)=G=0;
EQUAT4.. 10**(-15)-Y=G=0;
EQUAT5.. X=G=-1;
EQUAT6.. X=L=2;
OBJECTIVE.. Z=E=power((X-1-Y),2);
X.L=0;
Y.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT2 else EQUAT3
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Df1 /ALL/;
SOLVE Df1 USING EMP MINIMIZING Z;
V=max(-min(0,2- power(X.L,2)),-min(0,3-(power((X.L-1),2)+power((Y.L-1),2))),-min(0,X.L+1),-min(0,2-X.L),
abs(min(Y.L-power(X.L,2)+1,Y.L)));
T=Df1.resusd*1000;
FILE results /Df1results.txt/;
PUT results;

PUT "Df1:"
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