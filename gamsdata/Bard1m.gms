Variable Z;
POSITIVE VARIABLES X, Y, SY, L1, L2, L3;
PARAMETER T, V;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, OBJECTIVE;

EQUAT1.. (((2*(Y-1)-1.5*X)-L1*(-1)*1)-L2*0.5)-L3*(-1)*1=E=SY;
EQUAT2.. 10**(-15)-(3*X-Y-3)=G=0;
EQUAT3.. 10**(-15)-L1=G=0;
EQUAT4.. 10**(-15)-(-X+0.5*Y+4)=G=0;
EQUAT5.. 10**(-15)-L2=G=0;
EQUAT6.. 10**(-15)-(-X-Y+7)=G=0;
EQUAT7.. 10**(-15)-L3=G=0;
EQUAT8.. (3*X-Y-3)=G=0;
EQUAT9.. (-X+0.5*Y+4)=G=0;
EQUAT10.. (-X-Y+7)=G=0;
OBJECTIVE.. Z=E=power((X-5),2)+power((2*Y+1),2);
X.L=0;
Y.L=0;
SY.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT2 else EQUAT3 
disjunction * EQUAT4 else EQUAT5 
disjunction * EQUAT6 else EQUAT7
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Bard1m /ALL/;
SOLVE Bard1m USING EMP MINIMIZING Z;
V=max(-min(0,X.L),-min(0,Y.L),-min(0,SY.L),abs((((2*(Y.L-1)-1.5*X.L)-L1.L*(-1)*1)-L2.L*0.5)-L3.L*(-1)*1-SY.L),abs(min(3*X.L-Y.L-3,L1.L)),abs(min(-X.L+0.5*Y.L+4,L2.L)),abs(min(-X.L-Y.L+7,L3.L)));
T=Bard1m.resusd*1000;
FILE results /Bard1mresults.txt/;
PUT results;

PUT "Bard1m:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;
PUT " ms";
PUT /;

PUT X.L, Y.L, SY.L, L1.L, L2.L, L3.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;