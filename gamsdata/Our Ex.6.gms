Variables X2, Z;
POSITIVE VARIABLE X1;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, OBJECTIVE;
EQUAT1.. 10**(-15)-X1=G=0;
EQUAT2.. 10**(-15)-(1-X2)=G=0;
EQUAT3.. 1-X2=G=0;
OBJECTIVE.. Z=E=power(X1,2)+power(X2,2);
X1.L=0;
X2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL OurEx6 /ALL/;
SOLVE OurEx6 USING EMP MINIMIZING Z;
V=abs(min(X1.L,1-X2.L));
T=OurEx6.resusd*1000;
FILE results /OurEx6results.txt/;
PUT results;

PUT "OurEx6:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;