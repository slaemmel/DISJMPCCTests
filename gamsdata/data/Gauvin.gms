Variable Z;
POSITIVE VARIABLES X, Y, U;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7, OBJECTIVE;
EQUAT1.. 10**(-15)-(4*(X+2*Y-30)+U)=G=0;
EQUAT2.. 10**(-15)-Y=G=0;
EQUAT3.. 10**(-15)-(20-X-Y)=G=0;
EQUAT4.. 10**(-15)-U=G=0;
EQUAT5.. 4*(X+2*Y-30)+U=G=0;
EQUAT6.. 20-X-Y=G=0;
EQUAT7.. X=L=15;
OBJECTIVE.. Z=E=power(X,2)+power((Y-10),2);
X.L=7.5;
Y.L=0;
U.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Gauvin /ALL/;
SOLVE Gauvin USING EMP MINIMIZING Z;
V=max(max(0,X.L-15),abs(min(4*(X.L+2*Y.L-30)+U.L,Y.L)),abs(min(20-X.L-Y.L,U.L)));
T=Gauvin.resusd*1000;
FILE results /Gauvinresults.txt/;
PUT results;

PUT "Gauvin:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y.L, U.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;