Variables Z, Z1;
POSITIVE VARIABLES Z2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, OBJECTIVE;
EQUAT1.. 10**(-15)-Z2=G=0;
EQUAT2.. 10**(-15)-(Z2-Z1)=G=0;
EQUAT3.. Z2-Z1=G=0;
OBJECTIVE.. Z=E=power((Z1-1),2)+power(Z2,2);
Z1.L=0;
Z2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Jr1 /ALL/;
SOLVE Jr1 USING EMP MINIMIZING Z;
V=abs(min(Z2.L,Z2.L-Z1.L));
T=Jr1.resusd*1000;
FILE results /Jr1results.txt/;
PUT results;

PUT "Jr1:"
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