Variable Z;
POSITIVE VARIABLES X1, X2, X3, X4, Y;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7, EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, OBJECTIVE;
EQUAT1.. 10**(-15)-((1+0.2*Y)*X1-(3+1.333*Y)-0.333*X3+2*X1*X4)=G=0;
EQUAT2.. 10**(-15)-X1=G=0;
EQUAT3.. 10**(-15)-((1+0.1*Y)*X2-Y+X3+2*X2*X4)=G=0;
EQUAT4.. 10**(-15)-X2=G=0;
EQUAT5.. 10**(-15)-(0.333*X1-X2+1-0.1*Y)=G=0;
EQUAT6.. 10**(-15)-X3=G=0;
EQUAT7.. 10**(-15)-(9+0.1*Y-power(X1,2)-power(X2,2))=G=0;
EQUAT8.. 10**(-15)-X4=G=0;
EQUAT9.. (1+0.2*Y)*X1-(3+1.333*Y)-0.333*X3+2*X1*X4=G=0;
EQUAT10.. (1+0.1*Y)*X2-Y+X3+2*X2*X4=G=0;
EQUAT11.. 0.333*X1-X2+1-0.1*Y=G=0;
EQUAT12.. 9+0.1*Y-power(X1,2)-power(X2,2)=G=0;
EQUAT13.. Y=L=10;
OBJECTIVE.. Z=E=(power((X1-3),2)+power((X2-4),2)+power((X3-1),2)+power((X4-1),2)+power(Y,2))/2;
X1.L=0;
X2.L=0;
X3.L=0;
X4.L=0;
Y.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
disjunction * EQUAT7 else EQUAT8
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Outrata34 /ALL/;
SOLVE Outrata34 USING EMP MINIMIZING Z;
V=max(max(0,Y.L-10),
abs(min((1+0.2*Y.L)*X1.L-(3+1.333*Y.L)-0.333*X3.L+2*X1.L*X4.L,X1.L)),abs(min((1+0.1*Y.L)*X2.L-Y.L+X3.L+2*X2.L*X4.L,X2.L)),
abs(min(0.333*X1.L-X2.L+1-0.1*Y.L,X3.L)),abs(min(9+0.1*Y.L-power(X1.L,2)-power(X2.L,2),X4.L)));
T=Outrata34.resusd*1000;
FILE results /Outrata34results.txt/;
PUT results;

PUT "Outrata34:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X1.L, X2.L, X3.L, X4.L, Y.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;