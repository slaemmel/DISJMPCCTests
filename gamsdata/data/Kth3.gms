Variable Z;
POSITIVE VARIABLES Z1, Z2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, OBJECTIVE;

EQUAT1.. 10**(-15)-Z1=G=0;
EQUAT2.. 10**(-15)-Z2=G=0;
OBJECTIVE.. Z=E=0.5*power((Z1-1),2)+power((Z2-1),2);
Z1.L=1;
Z2.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Kth3 /ALL/;
SOLVE Kth3 USING EMP MINIMIZING Z;
V=abs(min(Z1.L,Z2.L));
T=Kth3.resusd*1000;
FILE results /Kth3results.txt/;
PUT results;

PUT "Kth3:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT Z1.L, Z2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;