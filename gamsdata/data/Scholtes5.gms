Variable Z;
POSITIVE VARIABLES Z1, Z2, Z3;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, OBJECTIVE;
EQUAT1.. 10**(-15)-Z1=G=0;
EQUAT2.. 10**(-15)-Z2=G=0;
EQUAT3.. 10**(-15)-Z3=G=0;
OBJECTIVE.. Z=E=power((Z1-1),2)+power((Z2-2),2)+power((Z3+1),2);
Z1.L=1;
Z2.L=1;
Z3.L=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT3
disjunction * EQUAT2 else EQUAT3
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Scholtes5 /ALL/;
SOLVE Scholtes5 USING EMP MINIMIZING Z;
V=max(abs(min(Z1.L,Z3.L)),abs(min(Z2.L,Z3.L)));
T=Scholtes5.resusd*1000;
FILE results /Scholtes5results.txt/;
PUT results;

PUT "Scholtes5:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT Z1.L, Z2.L, Z3.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;