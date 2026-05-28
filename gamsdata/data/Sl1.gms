Variables X1, X2, Z1, Z2, Z3, Z;
POSITIVE VARIABLES L1, L2, L3;
PARAMETER ZL1, ZL2, ZL3, ZU1, ZU2, ZU3, T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7, EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, EQUAT14, EQUAT15, EQUAT16, EQUAT17, OBJECTIVE;
EQUAT1.. 10**(-15)-(10*X1+X2-(10+Z1))=G=0;
EQUAT2.. 10**(-15)-L1=G=0;
EQUAT3.. 10**(-15)-(X1-(2+Z2))=G=0;
EQUAT4.. 10**(-15)-L2=G=0;
EQUAT5.. 10**(-15)-(X2-50*Z3)=G=0;
EQUAT6.. 10**(-15)-L3=G=0;
EQUAT7.. 0.02*X1-10*L1-L2=E=0;
EQUAT8.. 2*X2-L1-L3=E=0;
EQUAT9.. 10*X1+X2-(10+Z1)=G=0;
EQUAT10.. X1-(2+Z2)=G=0;
EQUAT11.. X2-50*Z3=G=0;
EQUAT12.. Z1=G=ZL1;
EQUAT13.. Z2=G=ZL2;
EQUAT14.. Z3=G=ZL3;
EQUAT15.. Z1=L=ZU1;
EQUAT16.. Z2=L=ZU2;
EQUAT17.. Z3=L=ZU3;
OBJECTIVE.. Z=E=power((X1-2),2)+power(X2,2);
X1.L=0;
X2.L=0;
Z1.L=0;
Z2.L=0;
Z3.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
ZL1=10;
ZL2=0.01;
ZL3=0;
ZU1=power(10,10);
ZU2=10;
ZU3=1;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Sl1 /ALL/;
SOLVE Sl1 USING EMP MINIMIZING Z;
V=max(-min(0,10*X1.L+X2.L-(10+Z1.L)),-min(0,X1.L-(2+Z2.L)),-min(0,X2.L-50*Z3.L),
-min(0,Z1.L-ZL1),-min(0,Z2.L-ZL2),-min(0,Z3.L-ZL3),max(0,Z1.L-ZU1),max(0,Z2.L-ZU2),max(0,Z3.L-ZU3),
abs(0.02*X1.L-10*L1.L-L2.L),abs(2*X2.L-L1.L-L3.L),
abs(min(10*X1.L+X2.L-(10+Z1.L),L1.L)), abs(min(X1.L-(2+Z2.L),L2.L)),abs(min(X2.L-50*Z3.L,L3.L)));
T=Sl1.resusd*1000;
FILE results /Sl1results.txt/;
PUT results;

PUT "Sl1:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, Z1.L, Z2.L, Z3.L, L1.L, L2.L, L3.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;