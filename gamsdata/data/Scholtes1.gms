Variable Y1, Z;
POSITIVE VARIABLES X, Y2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, OBJECTIVE;
EQUAT1.. 10**(-15)-(-exp(X)+Y1-exp(Y2))=G=0;
EQUAT2.. 10**(-15)-X=G=0;
EQUAT3.. -exp(X)+Y1-exp(Y2)=G=0;
OBJECTIVE.. Z=E=power((X+1),2)+power((Y1-2.5),2)+power((Y2+1),2);
X.L=1;
Y1.L=1;
Y2.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Scholtes1 /ALL/;
SOLVE Scholtes1 USING EMP MINIMIZING Z;
V=abs(min(X.L,-exp(X.L)+Y1.L-exp(Y2.L)));
T=Scholtes1.resusd*1000;
FILE results /Scholtes1results.txt/;
PUT results;

PUT "Scholtes1:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y1.L, Y2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;