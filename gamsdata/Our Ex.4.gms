Variable X1, X2, X3, Z;
POSITIVE VARIABLE X4;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7, OBJECTIVE;
EQUAT1.. 10**(-15)-(X1-X2)=G=0;
EQUAT2.. 10**(-15)-(X1+X2)=G=0;
EQUAT3.. 10**(-15)-(X2-X3)=G=0;
EQUAT4.. 10**(-15)-X4=G=0;
EQUAT5.. X1-X2=G=0;
EQUAT6.. X1+X2=G=0;
EQUAT7.. X2-X3=G=0;
OBJECTIVE.. Z=E=power(X1,2)-power(X2,2)-X2+power(X3,2)+X3+power((X4-1),2);
X1.L=0;
X2.L=0;
X3.L=0;
X4.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL OurEx4 /ALL/;
SOLVE OurEx4 USING EMP MINIMIZING Z;
V=max(abs(min(X1.L-X2.L,X1.L+X2.L)),abs(min(X2.L-X3.L,X4.L)));
T=OurEx4.resusd*1000;
FILE results /OurEx4results.txt/;
PUT results;

PUT "OurEx4:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, X3.L, X4.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;