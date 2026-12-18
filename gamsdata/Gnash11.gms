Variable Z;
POSITIVE VARIABLES X, Y1, Y2, Y3, Y4, L1, L2, L3, L4, L5, L6, L7, L8, Q;
PARAMETER T, V, C1, C2, C3, C4, C5, K1, K2, K3, K4, K5, B1, B2, B3, B4, B5, LN, GN, GG;
EQUATIONS
EQUAT1, EQUAT2, EQUAT3, EQUAT4, EQUAT5, EQUAT6, EQUAT7,EQUAT8, EQUAT9, EQUAT10, EQUAT11, EQUAT12, EQUAT13, EQUAT14, EQUAT15, EQUAT16, EQUAT17, EQUAT18, EQUAT19,
EQUAT20, EQUAT21, EQUAT22, EQUAT23, EQUAT24, EQUAT25, EQUAT26, OBJECTIVE;

EQUAT1.. X+Y1+Y2+Y3+Y4=E=Q;
EQUAT2.. (C2+1/(rpower(K2,(1/B2)))*Y1)-(GG*1/(rpower(Q,(1/GN))))-Y1*(-1/GN*GG*1/(rpower(Q,(1+1/GN))))-(L1-L2)=E=0;
EQUAT3.. (C3+1/(rpower(K3,(1/B3)))*Y2)-(GG*1/(rpower(Q,(1/GN))))-Y2*(-1/GN*GG*1/(rpower(Q,(1+1/GN))))-(L3-L4)=E=0;
EQUAT4.. (C4+1/(rpower(K4,(1/B4)))*Y3)-(GG*1/(rpower(Q,(1/GN))))-Y3*(-1/GN*GG*1/(rpower(Q,(1+1/GN))))-(L5-L6)=E=0;
EQUAT5.. (C5+1/(rpower(K5,(1/B5)))*Y4)-(GG*1/(rpower(Q,(1/GN))))-Y4*(-1/GN*GG*1/(rpower(Q,(1+1/GN))))-(L7-L8)=E=0;
EQUAT6.. 10**(-15)-Y1=G=0;
EQUAT7.. 10**(-15)-L1=G=0;
EQUAT8.. 10**(-15)-(LN-Y1)=G=0;
EQUAT9.. 10**(-15)-L2=G=0;
EQUAT10.. 10**(-15)-Y2=G=0;
EQUAT11.. 10**(-15)-L3=G=0;
EQUAT12.. 10**(-15)-(LN-Y2)=G=0;
EQUAT13.. 10**(-15)-L4=G=0;
EQUAT14.. 10**(-15)-Y3=G=0;
EQUAT15.. 10**(-15)-L5=G=0;
EQUAT16.. 10**(-15)-(LN-Y3)=G=0;
EQUAT17.. 10**(-15)-L6=G=0;
EQUAT18.. 10**(-15)-Y4=G=0;
EQUAT19.. 10**(-15)-L7=G=0;
EQUAT20.. 10**(-15)-(LN-Y4)=G=0;
EQUAT21.. 10**(-15)-L8=G=0;
EQUAT22.. X=L=LN;
EQUAT23.. LN-Y1=G=0;
EQUAT24.. LN-Y2=G=0;
EQUAT25.. LN-Y3=G=0;
EQUAT26.. LN-Y4=G=0;
OBJECTIVE.. Z=E=C1*X+B1/(B1+1)*1/(rpower(K1,(1/B1)))*rpower(X,((1+B1)/B1))-X*(GG*1/(rpower(Q,(1/GN))));

X.L=75;
Y1.L=0;
Y2.L=0;
Y3.L=0;
Y4.L=0;
L1.L=0;
L2.L=0;
L3.L=0;
L4.L=0;
L5.L=0;
L6.L=0;
L7.L=0;
L8.L=0;
Q.L=75;
C1=10;
C2=8;
C3=6;
C4=4;
C5=2;
K1=5;
K2=5;
K3=5;
K4=5;
K5=5;
B1=1.2;
B2=1.1;
B3=1.0;
B4=0.9;
B5=0.8;
GN=1.1;
LN=150;
GG=rpower(5000,(1/GN));

$ONECHO > "%lm.info%" 
* by default the convex hull reformulation is used 
disjunction * EQUAT6 else EQUAT7
disjunction * EQUAT8 else EQUAT9
disjunction * EQUAT10 else EQUAT11
disjunction * EQUAT12 else EQUAT13
disjunction * EQUAT14 else EQUAT15
disjunction * EQUAT16 else EQUAT17
disjunction * EQUAT18 else EQUAT19
disjunction * EQUAT20 else EQUAT21
$OFFECHO 
OPTION EMP = LOGMIP;
OPTION OPTCR=0.0; 
MODEL Gnash11 /ALL/;
SOLVE Gnash11 USING EMP MINIMIZING Z;
V=max(-min(0,X.L),-min(0,LN-X.L),-min(0,LN-Y1.L),-min(0,LN-Y2.L),-min(0,LN-Y3.L),-min(0,LN-Y4.L),
abs(X.L+Y1.L+Y2.L+Y3.L+Y4.L-Q.L),abs((C2+1/(rpower(K2,(1/B2)))*Y1.L)-(GG*1/(rpower(Q.L,(1/GN))))-Y1.L*(-1/GN*GG*1/(rpower(Q.L,(1+1/GN))))-(L1.L-L2.L)),
abs((C3+1/(rpower(K3,(1/B3)))*Y2.L)-(GG*1/(rpower(Q.L,(1/GN))))-Y2.L*(-1/GN*GG*1/(rpower(Q.L,(1+1/GN))))-(L3.L-L4.L)),abs((C4+1/(rpower(K4,(1/B4)))*Y3.L)-(GG*1/(rpower(Q.L,(1/GN))))-Y3.L*(-1/GN*GG*1/(rpower(Q.L,(1+1/GN))))-(L5.L-L6.L)),
abs((C5+1/(rpower(K5,(1/B5)))*Y4.L)-(GG*1/(rpower(Q.L,(1/GN))))-Y4.L*(-1/GN*GG*1/(rpower(Q.L,(1+1/GN))))-(L7.L-L8.L)),
abs(min(Y1.L,L1.L)),abs(min(LN-Y1.L,L2.L)),abs(min(Y2.L,L3.L)),abs(min(LN-Y2.L,L4.L)),abs(min(Y3.L,L5.L)),abs(min(LN-Y3.L,L6.L)),abs(min(Y4.L,L7.L)),abs(min(LN-Y4.L,L8.L)));
T=Gnash11.resusd*1000;
FILE results /Gnash11results.txt/;
PUT results;

PUT "Gnash11:"
Put /;
PUT "Optimal value: ";
PUT Z.L:12:8;
PUT /;

PUT "Time needed: ";
PUT T:12:2;  
PUT " ms";
PUT /;

PUT X.L, Y1.L, Y2.L, Y3.L, Y4.L, L1.L, L2.L, L3.L, L4.L, L5.L, L6.L, L7.L, L8.L;
PUT /;

PUT "MaxVio: ";
PUT V:12:8;