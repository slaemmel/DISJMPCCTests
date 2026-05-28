Variable Z;
POSITIVE VARIABLES X1, X2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, OBJECTIVE;
EQUAT1.. 10**(-15)-X1=G=0;
EQUAT2.. 10**(-15)-X2=G=0;
OBJECTIVE.. Z=E=power((100*X1-1),2)+power((100*X2-1),2);
X1.L=0;
X2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0;
MODEL Scale4 /ALL/;
Scale4.optcr = 0.000001;
SOLVE Scale4 USING EMP MINIMIZING Z;
V=abs(min(X1.L,X2.L));
T=Scale4.resusd*1000;
FILE results /Scale4results.txt/;
PUT results;

PUT "Scale4:"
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