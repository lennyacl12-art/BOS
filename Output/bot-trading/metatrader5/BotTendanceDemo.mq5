//+------------------------------------------------------------------+
//| BotTendanceDemo : tendance Bitcoin, bougies de 4 h                |
//| COMPTE DEMO UNIQUEMENT : refuse de demarrer sur un compte reel.   |
//| Achat  : cloture au-dessus du plus haut des 120 bougies d'avant.  |
//| Vente  : cloture sous le plus bas des 40 bougies d'avant, ou stop.|
//+------------------------------------------------------------------+
#property version   "1.00"
#property description "Bot de tendance Bitcoin (H4). Compte demo uniquement."
#include <Trade/Trade.mqh>

input int    Entree        = 120;     // Achat : plus haut de N bougies H4
input int    Sortie        = 40;      // Vente : plus bas de N bougies H4
input double StopATR       = 2.0;     // Distance du stop (x ATR 20)
input double RisquePct     = 1.0;     // Risque par operation (% du compte)
input double BaisseMaxPct  = 25.0;    // Coupe-circuit (% sous le sommet)
input bool   AlertesMobile = true;    // Notifications sur le telephone

const int  ATR_N = 20;
const long MAGIC = 27122026;
CTrade   trade;
datetime dernierEssai = 0;
string   info = "Demarrage...";

string Cle(string nom) { return "BTD_" + nom + "_" + IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + "_" + _Symbol; }

void Dire(string m)
  {
   info = m;
   Print(m);
   if(AlertesMobile && !MQLInfoInteger(MQL_TESTER)) SendNotification("Bot demo : " + m);
  }

// Position ouverte par ce robot (0 si aucune)
ulong MaPosition()
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong tk = PositionGetTicket(i);
      if(tk > 0 && PositionGetString(POSITION_SYMBOL) == _Symbol && PositionGetInteger(POSITION_MAGIC) == MAGIC) return tk;
     }
   return 0;
  }

int OnInit()
  {
   if(AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO)
     { Alert("Ce robot ne fonctionne que sur un compte DEMO."); return INIT_FAILED; }
   if(StringFind(_Symbol, "BTC") < 0 && StringFind(_Symbol, "XBT") < 0)
     { Alert("Mets ce robot sur un graphique Bitcoin (BTCUSD) : il n'a ete teste que sur le Bitcoin."); return INIT_FAILED; }
   if(Entree < ATR_N + 1 || Sortie < 1 || Sortie > Entree || StopATR <= 0 || RisquePct <= 0 || RisquePct > 2)
     { Alert("Reglages invalides (risque maximum : 2 %)."); return INIT_PARAMETERS_INCORRECT; }
   trade.SetExpertMagicNumber(MAGIC);
   trade.SetTypeFillingBySymbol(_Symbol);
   trade.SetDeviationInPoints(1000);
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int raison) { Comment(""); }

// Volume pour perdre RisquePct si le stop est touche, sans jamais depasser la valeur du compte (pas de levier)
double Volume(double prix, double dist)
  {
   double perte = 0, moitie = 0;
   if(!OrderCalcProfit(ORDER_TYPE_BUY, _Symbol, 1.0, prix, prix - dist, perte)) return 0;
   if(!OrderCalcProfit(ORDER_TYPE_BUY, _Symbol, 1.0, prix, prix * 0.5, moitie)) return 0;
   if(perte >= 0 || moitie >= 0) return 0;
   double cap  = AccountInfoDouble(ACCOUNT_EQUITY);
   double lots = MathMin(cap * RisquePct / 100.0 / -perte, cap / (-2.0 * moitie));
   double pas  = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   lots = MathFloor(lots / pas + 0.0000001) * pas;
   if(lots < SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN)) return 0;
   return NormalizeDouble(MathMin(lots, SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX)), 8);
  }

// Analyse les bougies terminees depuis la derniere fois. true = travail fini, false = a retenter
bool Analyser(datetime vue)
  {
   int ecoulees = iBarShift(_Symbol, PERIOD_H4, vue);          // bougies terminees depuis la derniere analyse
   int retard = (int)MathMax(1, MathMin(ecoulees, 60));
   int besoin = Entree + retard;
   MqlRates r[];
   if(CopyRates(_Symbol, PERIOD_H4, 1, besoin, r) != besoin)
     { info = "Historique H4 insuffisant : laisse le graphique charger."; return false; }
   int d = besoin - 1;                                            // derniere bougie terminee
   ulong tk = MaPosition();
   if(tk > 0)
     {
      bool sortir = false;
      for(int i = d - retard + 1; i <= d; i++)                    // rattrape aussi les bougies ratees
        {
         double bas = r[i - 1].low;
         for(int j = i - Sortie; j < i; j++) bas = MathMin(bas, r[j].low);
         if(r[i].close < bas) sortir = true;
         if(i == d) info = "En position. Vente si cloture H4 sous " + DoubleToString(bas, 0) + ".";
        }
      if(!sortir) return true;
      if(!trade.PositionClose(tk)) { info = "Vente refusee : " + trade.ResultRetcodeDescription(); return false; }
      Dire("VENTE : tendance terminee.");
      return true;
     }
   double haut = r[d - 1].high;
   for(int j = d - Entree; j < d; j++) haut = MathMax(haut, r[j].high);
   if(r[d].close <= haut) { info = "J'attends. Achat si cloture H4 au-dessus de " + DoubleToString(haut, 0) + "."; return true; }
   double atr = 0;
   for(int i = d - ATR_N + 1; i <= d; i++)
      atr += MathMax(r[i].high, r[i - 1].close) - MathMin(r[i].low, r[i - 1].close);
   double dist = StopATR * atr / ATR_N;
   double ask  = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double lots = Volume(ask, dist);
   if(lots <= 0) { Dire("Signal d'achat ignore : compte trop petit pour le lot minimum avec ce risque."); return true; }
   double stop = NormalizeDouble(ask - dist, _Digits);
   if(!trade.Buy(lots, _Symbol, 0.0, stop, 0.0, "tendance H4")) { info = "Achat refuse : " + trade.ResultRetcodeDescription(); return false; }
   Dire("ACHAT " + DoubleToString(lots, 2) + " lot, stop a " + DoubleToString(stop, 0) + ".");
   return true;
  }

void OnTick()
  {
   if(AccountInfoInteger(ACCOUNT_TRADE_MODE) != ACCOUNT_TRADE_MODE_DEMO) { ExpertRemove(); return; }
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   double sommet = GlobalVariableCheck(Cle("SOMMET")) ? MathMax(eq, GlobalVariableGet(Cle("SOMMET"))) : eq;
   GlobalVariableSet(Cle("SOMMET"), sommet);
   bool coupe = GlobalVariableCheck(Cle("COUPE"));
   if(!coupe && eq < sommet * (1.0 - BaisseMaxPct / 100.0))
     { GlobalVariableSet(Cle("COUPE"), 1); coupe = true; Dire("COUPE-CIRCUIT : le robot s'arrete de trader."); }

   datetime bougie = iTime(_Symbol, PERIOD_H4, 0);
   datetime vue = GlobalVariableCheck(Cle("VUE")) ? (datetime)GlobalVariableGet(Cle("VUE")) : 0;
   if(coupe)
     {
      ulong tk = MaPosition();
      if(tk > 0 && TimeCurrent() - dernierEssai >= 30) { dernierEssai = TimeCurrent(); trade.PositionClose(tk); }
      info = "Coupe-circuit actif : je ne trade plus.";
     }
   else if(bougie > 0 && vue == 0)
     { GlobalVariableSet(Cle("VUE"), (double)bougie); info = "Pret. Premiere analyse a la prochaine bougie de 4 h."; }
   else if(bougie > vue && TimeCurrent() - dernierEssai >= 30)
     {
      dernierEssai = TimeCurrent();
      if(Analyser(vue)) GlobalVariableSet(Cle("VUE"), (double)bougie);
     }
   Comment("BOT TENDANCE, COMPTE DEMO\n", info, "\nCompte : ", DoubleToString(eq, 2), " ", AccountInfoString(ACCOUNT_CURRENCY),
           "\nBaisse depuis le sommet : ", DoubleToString(100.0 * (1.0 - eq / sommet), 1), " % (arret a ", DoubleToString(BaisseMaxPct, 0), " %)");
  }
