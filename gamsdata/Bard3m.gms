Variable Z;
POSITIVE VARIABLES X1, X2, Y1, Y2, L1, L2;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, OBJECTIVE;
EQUAT1.. 10**(-15)-((2*Y1+2*L1)-3*L2)=G=0;
EQUAT2.. 10**(-15)-Y1=G=0;
EQUAT3.. 10**(-15)-((-5-L1)+4*L2)=G=0;
EQUAT4.. 10**(-15)-Y2=G=0;
EQUAT5.. 10**(-15)-(X1**2-2*X1+X2**2-2*Y1+Y2+3)=G=0;
EQUAT6.. 10**(-15)-L1=G=0;
EQUAT7.. 10**(-15)-(X2+3*Y1-4*Y2-4)=G=0;
EQUAT8.. 10**(-15)-L2=G=0;
EQUAT9.. ((2*Y1+2*L1)-3*L2)=G=0;
EQUAT10.. ((-5-L1)+4*L2)=G=0;
EQUAT11.. (X1**2-2*X1+X2**2-2*Y1+Y2+3)=G=0;
EQUAT12.. (X2+3*Y1-4*Y2-4)=G=0;
EQUAT13.. (4-(X1**2+2*X2))=G=0;
OBJECTIVE.. Z=E=-X1**2-3*X2+Y2**2-4*Y1;
X1.L=0;
X2.L=0;
Y1.L=0;
Y2.L=0;
L1.L=0;
L2.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used
disjunction * EQUAT1 else EQUAT2
disjunction * EQUAT3 else EQUAT4
disjunction * EQUAT5 else EQUAT6
disjunction * EQUAT7 else EQUAT8
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Bard3m /ALL/;
SOLVE Bard3m USING EMP MINIMIZING Z;
V=max(-min(0,X1.L),-min(0,X2.L),-min(0,4-(X1.L**2+2+X2.L)),
abs(min((2*Y1.L+2*L1.L)-3*L2.L,Y1.L)),abs(min((-5-L1.L)+4*L2.L,Y2.L)),abs(min(X1.L**2-2*X1.L+X2.L**2-2*Y1.L+Y2.L+3,L1.L)),abs(min(X2.L+3*Y1.L-4*Y2.L-4,L2.L)));
T=Bard3m.resusd*1000;
FILE results /Bard3mresults.txt/;
PUT results;

PUT "Bard3m:"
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