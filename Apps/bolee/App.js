import AsyncStorage from '@react-native-async-storage/async-storage';
import { Fredoka_400Regular } from '@expo-google-fonts/fredoka/400Regular';
import { Fredoka_500Medium } from '@expo-google-fonts/fredoka/500Medium';
import { Fredoka_600SemiBold } from '@expo-google-fonts/fredoka/600SemiBold';
import { useFonts } from 'expo-font';
import { StatusBar } from 'expo-status-bar';
import { useEffect, useRef, useState } from 'react';
import { Pressable, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { ALIMENTS } from './src/aliments';
import { apport, cle, ilYa } from './src/calcul';
import { Abonnement, Accueil, Ajout, Inscription, Jour, Profil, Semaine } from './src/ecrans';
import { C, T } from './src/ui';

const CLE = 'bolee.v1';
const VIDE = { profil: null, jours: {}, abo: null };
const nid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
function exemple() {
  const m = (repas, nom, portions = 1) => { const a = ALIMENTS.find((x) => x.nom === nom); return { id: nid(), repas, nom, mesure: a.mesure, portions, ...apport(a, portions) }; };
  const matin = () => [m('matin', 'Pain complet', 2), m('matin', 'Beurre'), m('matin', 'Orange')];
  const plats = [['Poulet rôti', 'Riz cuit', 1.5], ['Quiche lorraine', 'Salade verte', 1], ['Saumon', 'Lentilles cuites', 1.5], ['Galette complète', 'Tomates', 1], ['Couscous au poulet', 'Yaourt nature', 1], ['Pizza margherita', 'Salade verte', 2]];
  const jours = { [cle()]: [...matin(), m('midi', 'Poulet rôti'), m('midi', 'Riz cuit', 1.5), m('midi', 'Haricots verts'), m('midi', "Huile d'olive"), m('encas', 'Amandes')] };
  plats.forEach(([a, b, n], i) => { jours[cle(ilYa(i + 1))] = [...matin(), m('midi', a), m('midi', b, n), m('soir', 'Pâtes cuites', 1.5), m('soir', 'Jambon blanc', 2), m('soir', 'Comté', 2), m('soir', "Huile d'olive"), m('soir', 'Baguette'), m('encas', 'Banane')]; });
  return { profil: { prenom: 'Camille', email: 'camille@example.com', age: '34', taille: '168', poids: '66', sexe: 'f', activite: 1.375, but: 'garder' }, jours, abo: null };
}

export default function App() {
  const [police, erreurPolice] = useFonts({ Fredoka_400Regular, Fredoka_500Medium, Fredoka_600SemiBold });
  const [d, setD] = useState(null);
  const [onglet, setOnglet] = useState('jour');
  const [vue, setVue] = useState(null); // { nom, repas? }
  const [retire, setRetire] = useState(null);
  const pret = useRef(false);
  useEffect(() => {
    (async () => {
      let lu = null;
      try { lu = JSON.parse(await AsyncStorage.getItem(CLE)); } catch {}
      setD({ ...VIDE, ...(lu || {}) });
    })();
  }, []);
  useEffect(() => {
    if (!d) return;
    if (!pret.current) { pret.current = true; return; }
    (async () => { try { await AsyncStorage.setItem(CLE, JSON.stringify(d)); } catch {} })();
  }, [d]);
  if (!d || (!police && !erreurPolice)) return <View style={{ flex: 1, backgroundColor: C.bleu }} />;

  const auj = cle(), lignes = d.jours[auj] || [], hier = d.jours[cle(ilYa(1))] || [];
  const ecrire = (f) => setD((x) => ({ ...x, jours: { ...x.jours, [cle()]: f(x.jours[cle()] || []) } }));
  const fermer = () => setVue(null);
  const abonner = () => setVue({ nom: 'abo' });
  const abo = (a) => setD((x) => ({ ...x, abo: a }));

  let fond = C.blanc, ecran, onglets = false;
  if (!d.profil && !vue) { fond = C.bleu; ecran = <Accueil commencer={() => setVue({ nom: 'profil' })} exemple={() => setD(exemple())} />; }
  else if (vue?.nom === 'profil') ecran = <Inscription depart={d.profil} retour={fermer} valider={(p) => { setD((x) => ({ ...x, profil: p })); fermer(); }} />;
  else if (vue?.nom === 'ajout') ecran = <Ajout repas={vue.repas} fermer={fermer} valider={(l) => { ecrire((x) => [...x, { id: nid(), ...l }]); setRetire(null); fermer(); }} />;
  else if (vue?.nom === 'abo') { fond = C.jaune; ecran = <Abonnement abo={d.abo} actualiser={abo} fermer={fermer} />; }
  else {
    onglets = true;
    if (onglet === 'jour') {
      fond = C.bleu;
      ecran = <Jour profil={d.profil} lignes={lignes} hier={hier} ajouter={(repas) => setVue({ nom: 'ajout', repas })}
        supprimer={(id) => { setRetire(lignes.find((x) => x.id === id)); ecrire((x) => x.filter((y) => y.id !== id)); }}
        peutAnnuler={!!retire} annuler={() => { ecrire((x) => [...x, retire]); setRetire(null); }}
        recopier={() => ecrire(() => hier.map((x) => ({ ...x, id: nid() })))} />;
    } else if (onglet === 'semaine') ecran = <Semaine profil={d.profil} jours={d.jours} abo={d.abo} abonner={abonner} />;
    else ecran = <Profil profil={d.profil} abo={d.abo} abonner={abonner} arreter={() => abo(null)} modifier={() => setVue({ nom: 'profil' })}
      effacer={() => { setD(VIDE); setRetire(null); setOnglet('jour'); }} />;
  }
  return (
    <SafeAreaProvider>
      <StatusBar style={fond === C.bleu ? 'light' : 'dark'} />
      <View style={{ flex: 1, backgroundColor: fond === C.blanc ? C.lait : fond }}>
        <View style={{ flex: 1, width: '100%', maxWidth: 520, alignSelf: 'center' }}>
          <SafeAreaView edges={onglets ? ['top'] : ['top', 'bottom']} style={{ flex: 1, backgroundColor: fond }}>{ecran}</SafeAreaView>
          {onglets && (
            <SafeAreaView edges={['bottom']} style={{ backgroundColor: C.blanc, borderTopWidth: 1, borderColor: C.lait }}>
              <View accessibilityRole="tablist" style={{ flexDirection: 'row', padding: 8, gap: 6 }}>
                {[['jour', "Aujourd'hui"], ['semaine', 'Ma semaine'], ['profil', 'Profil']].map(([id, nom]) => (
                  <Pressable key={id} accessibilityRole="tab" aria-selected={onglet === id} onPress={() => setOnglet(id)}
                    style={{ flex: 1, minHeight: 46, borderRadius: 23, alignItems: 'center', justifyContent: 'center', backgroundColor: onglet === id ? C.lait : C.blanc }}>
                    <T s={15} w={onglet === id ? 'b' : 'm'} c={onglet === id ? C.bleu : C.gris}>{nom}</T>
                  </Pressable>
                ))}
              </View>
            </SafeAreaView>
          )}
        </View>
      </View>
    </SafeAreaProvider>
  );
}
