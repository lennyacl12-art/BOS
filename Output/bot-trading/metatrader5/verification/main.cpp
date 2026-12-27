#include "shim.h"
#include "ea.inc"
void px(double p,int dt){NOW=D[I].time+dt;PX=p;OnTick();}
int main(int c,char**v){string m=v[1];ifstream f(v[2]);string l;while(getline(f,l)){MqlRates r;sscanf(l.c_str(),"%lld,%lf,%lf,%lf,%lf",&r.time,&r.open,&r.high,&r.low,&r.close);D.push_back(r);}
 PX=D[0].open; if(m=="reel"){MODE=2;puts(OnInit()==INIT_FAILED?"compte reel refuse":"ERREUR");return 0;} if(m=="or"){_Symbol="XAUUSD";puts(OnInit()==INIT_FAILED?"autre marche refuse":"ERREUR");return 0;}
 if(m=="petit"){CASH=20;VMIN=STEP=.01;} if(OnInit()!=INIT_SUCCEEDED){puts("ERREUR init");return 1;}
 long n=0;for(I=125;I<(int)D.size();I++){auto&b=D[I]; if(m=="coupures"&&I%50<2){ if(QTY&&b.low<=SL)closeAt(min(b.open,SL),"stop"); continue;} if(m=="refus"&&I%3==0)FAIL=2;
  px(b.open,1);px(b.open,40);px(b.open,80);px(b.open,120); if(QTY&&b.low<=SL)closeAt(min(b.open,SL),"stop"); px(b.low,5000);px(b.high,9000);px(b.close,14000);
  if(m=="krach"&&QTY&&I>3000){CASH*=.6;px(b.close,14100);px(b.close,14200);for(int k=0;k<2000;k++){I++;px(D[I].open,1);if(QTY){puts("ERREUR");}}puts("coupe-circuit OK");return 0;}}
 fprintf(stderr,"%s final %.2f, achats ignores %ld\n",m.c_str(),EQ(),(long)count_if(LOGS.begin(),LOGS.end(),[](string s){return s.find("ignore")!=string::npos;}));}
