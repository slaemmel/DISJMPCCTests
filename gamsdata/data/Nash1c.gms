Variable Z;
POSITIVE VARIABLES X1, X2, L1, L2;
VARIABLES Y1, Y2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, OBJECTIVE;

EQUAT1.. -34+2*Y1+(8/3)*Y2-(-L1)=E=0;
EQUAT2.. -24.25+1.25*Y1+2*Y2-(-L2)=E=0;
EQUAT3.. 10**(-15)-(-X2-Y1+15)=G=0;
EQUAT4.. 10**(-15)-L1=G=0;
EQUAT5.. 10**(-15)-(-X1-Y2+15)=G=0;
EQUAT6.. 10**(-15)-L2=G=0;
EQUAT7.. -X2-Y1+15=G=0;
EQUAT8.. -X1-Y2+15=G=0;
EQUAT9.. X1=L=10;
EQUAT10.. X2=L=10;
OBJECTIVE.. Z=E=(power((X1-Y1),2)+power((X2-Y2),2))/2;
X1.L=10;
X2.L=10;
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
MODEL Nash1c /ALL/;
SOLVE Nash1c USING EMP MINIMIZING Z;
V=max(-min(0,X1.L),-min(0,X2.L),-min(0,10-X1.L),-min(0,10-X2.L),
abs(-34+2*Y1.L+(8/3)*Y2.L-(-L1.L)),abs(-24.25+1.25*Y1.L+2*Y2.L-(-L2.L)),
abs(min(-X2.L-Y1.L+15,L1.L)),abs(min(-X1.L-Y2.L+15,L2.L)));
T=Nash1c.resusd*1000;
FILE results /Nash1cresults.txt/;
PUT results;

PUT "Nash1c:"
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