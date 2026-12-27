#include <bits/stdc++.h>
using namespace std; typedef long long datetime; typedef unsigned long long mt_ulong;
#define ulong mt_ulong
struct MqlRates{datetime time;double open,high,low,close;};
enum{ACCOUNT_TRADE_MODE,ACCOUNT_LOGIN,ACCOUNT_EQUITY,ACCOUNT_CURRENCY,POSITION_SYMBOL,POSITION_MAGIC,MQL_TESTER,SYMBOL_ASK,SYMBOL_VOLUME_STEP,SYMBOL_VOLUME_MIN,SYMBOL_VOLUME_MAX,ORDER_TYPE_BUY,PERIOD_H4};
enum{ACCOUNT_TRADE_MODE_DEMO=0}; enum{INIT_SUCCEEDED,INIT_FAILED,INIT_PARAMETERS_INCORRECT};
#define input
#define _Digits 2
vector<MqlRates> D; int I=0; double PX,CASH=10000,QTY=0,OPENP=0,SL=0,STEP=1e-6,VMIN=1e-6; long MODE=0; string _Symbol="BTCUSD"; int FAIL=0; bool removed=false; datetime NOW; map<string,double> GV; vector<string> LOGS; datetime TO;
double EQ(){return CASH+QTY*(PX-OPENP);}
void closeAt(double p,const char*w){CASH+=QTY*(p-OPENP);printf("%lld %lld %.2f %.2f %.8f %s\n",TO,D[I].time,OPENP,p,QTY,w);QTY=0;}
long AccountInfoInteger(int k){return k==ACCOUNT_TRADE_MODE?MODE:1;} double AccountInfoDouble(int){return EQ();} string AccountInfoString(int){return "USD";}
long MQLInfoInteger(int){return 1;} void SendNotification(string){} void Print(string m){LOGS.push_back(m);} void Alert(string m){LOGS.push_back(m);} template<class...A>void Comment(A...){} void ExpertRemove(){removed=true;}
string IntegerToString(long x){return to_string(x);} string DoubleToString(double x,int d){char b[50];snprintf(b,50,"%.*f",d,x);return b;} int StringFind(string a,string b){auto p=a.find(b);return p==string::npos?-1:(int)p;}
int PositionsTotal(){return QTY>0;} ulong PositionGetTicket(int){return 7;} string PositionGetString(int){return _Symbol;} long PositionGetInteger(int){return 27122026;}
bool OrderCalcProfit(int,string,double l,double a,double b,double&o){o=l*(b-a);return true;} double SymbolInfoDouble(string,int k){return k==SYMBOL_ASK?PX:k==SYMBOL_VOLUME_STEP?STEP:k==SYMBOL_VOLUME_MIN?VMIN:1e9;}
double MathMin(double a,double b){return min(a,b);} double MathMax(double a,double b){return max(a,b);} double MathFloor(double a){return floor(a);} double NormalizeDouble(double x,int d){double p=pow(10,d);return round(x*p)/p;}
datetime iTime(string,int,int s){return D[I-s].time;} int iBarShift(string,int,datetime t){int s=0;while(I-s>0&&D[I-s].time>t)s++;return s;} datetime TimeCurrent(){return NOW;}
int CopyRates(string,int,int st,int n,vector<MqlRates>&r){r.clear();if(I-st-n+1<0)return -1;for(int i=I-st-n+1;i<=I-st;i++)r.push_back(D[i]);return n;}
bool GlobalVariableCheck(string k){return GV.count(k);} double GlobalVariableGet(string k){return GV[k];} void GlobalVariableSet(string k,double v){GV[k]=v;}
struct CTrade{void SetExpertMagicNumber(long){}void SetTypeFillingBySymbol(string){}void SetDeviationInPoints(int){}string ResultRetcodeDescription(){return "refus";}
 bool PositionClose(ulong){if(FAIL>0){FAIL--;return false;}closeAt(PX,"tendance");return true;} bool Buy(double l,string,double,double sl,double,string){if(FAIL>0){FAIL--;return false;}QTY=l;OPENP=PX;SL=sl;TO=D[I].time;return true;}};
