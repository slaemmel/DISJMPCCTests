Variable Z;
POSITIVE VARIABLES X1, X2, L1, L2;
VARIABLES Y1, Y2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, OBJECTIVE;

EQUAT1.. 2*Y1-2*X1+2*(Y1-1)*L1=E=0;
EQUAT2.. 2*Y2-2*X2+2*(Y2-1)*L2=E=0;
EQUAT3.. 10**(-15)-(0.25-power((Y1-1),2))=G=0;
EQUAT4.. 10**(-15)-L1=G=0;
EQUAT5.. 10**(-15)-(0.25-power((Y2-1),2))=G=0;
EQUAT6.. 10**(-15)-L2=G=0;
EQUAT7.. 0.25-power((Y1-1),2)=G=0;
EQUAT8.. 0.25-power((Y2-1),2)=G=0;
EQUAT9.. X1=L=2;
EQUAT10.. X2=L=2;

OBJECTIVE.. Z=E=power(X1,2)-2*X1+power(X2,2)-2*X2+power(Y1,2)+power(Y2,2);
X1.L=0;
X2.L=0;
Y1.L=0;
Y2.L=0;
L1.L=0;
L2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Desilva /ALL/;
SOLVE Desilva USING EMP MINIMIZING Z;
V=max(-min(0,X1.L),-min(0,X2.L),-min(0,2-X1.L),-min(0,2-X2.L),
abs(2*Y1.L-2*X1.L+2*(Y1.L-1)*L1.L),abs(2*Y2.L-2*X2.L+2*(Y2.L-1)*L2.L),
abs(min((0.25-power((Y1.L-1),2)),L1.L)),abs(min((0.25-power((Y1.L-1),2)),L2.L)));
T=Desilva.resusd*1000;
FILE results /Desilvaresults.txt/;
PUT results;

PUT "Desilva:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, Y1.L, Y2.L, L1.L, L2.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;