Variables Z, Z3;
POSITIVE VARIABLES Z1, Z2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, OBJECTIVE;
EQUAT1.. 10**(-15)-Z1=G=0;
EQUAT2.. 10**(-15)-Z2=G=0;
EQUAT3.. -4*Z1+Z3=L=0;
EQUAT4.. -4*Z2+Z3=L=0;
OBJECTIVE.. Z=E=Z1+Z2-Z3;
Z1.L=0;
Z2.L=1;
Z3.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Scholtes4 /ALL/;
SOLVE Scholtes4 USING EMP MINIMIZING Z;
V=max(max(0,-4*Z1.L+Z3.L),max(0,-4*Z2.L+Z3.L),
abs(min(Z1.L,Z2.L)));
T=Scholtes4.resusd*1000;
FILE results /Scholtes4results.txt/;
PUT results;

PUT "Scholtes4:"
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