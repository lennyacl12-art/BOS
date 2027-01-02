import { useState } from 'react';
import { Pressable, ScrollView, useWindowDimensions, View } from 'react-native';
import { ALIMENTS } from './aliments';
import { acheter, MODE_TEST, OFFRES, restaurer } from './abonnement';
import { ACTIVITES, apport, BUTS, cle, ilYa, objectif, REPAS, simple, total, verifier } from './calcul';
import { Bol, Bouton, C, Champ, Choix, st, T } from './ui';

const fr = (n) => Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g, '\u202f');
const Page = ({ children, style }) => (
  <ScrollView keyboardShouldPersistTaps="handled" style={{ flex: 1, backgroundColor: C.blanc }}
    contentContainerStyle={[{ padding: 20, paddingBottom: 36, gap: 20 }, style]}>{children}</ScrollView>
);
const useBol = () => Math.min(useWindowDimensions().width - 48, 340);
const DEMO = [{ repas: 'matin', kcal: 420, p: 0, gl: 0, l: 0 }, { repas: 'midi', kcal: 690, p: 0, gl: 0, l: 0 }, { repas: 'soir', kcal: 380, p: 0, gl: 0, l: 0 }];

export function Accueil({ commencer, exemple }) {
  const largeur = useBol();
  return (
    <ScrollView style={{ backgroundColor: C.bleu }} contentContainerStyle={{ flexGrow: 1, padding: 24, justifyContent: 'space-between', gap: 24 }}>
      <T s={30} w="b" c={C.blanc}>Bolée</T>
      <View style={{ alignItems: 'center' }}><Bol lignes={DEMO} cible={2000} largeur={largeur} /></View>
      <View style={{ gap: 14 }}>
        <T s={38} w="b" c={C.blanc}>Mange, compte avec ta main, c'est noté.</T>
        <T s={17} c="#E3EAFF">Un poing de riz, une paume de poulet. Pas de balance, et ton bol se remplit au fil de la journée.</T>
        <Bouton clair titre="Créer mon bol" onPress={commencer} style={{ marginTop: 6 }} />
        <Pressable accessibilityRole="button" onPress={exemple} style={{ minHeight: 44, justifyContent: 'center' }}>
          <T w="m" c={C.blanc} style={{ textAlign: 'center', textDecorationLine: 'underline' }}>Essayer avec un exemple</T>
        </Pressable>
      </View>
    </ScrollView>
  );
}

export function Inscription({ depart, valider, retour }) {
  const [p, setP] = useState(depart || { prenom: '', email: '', age: '', taille: '', poids: '', sexe: 'f', activite: 1.375, but: 'garder' });
  const [erreur, setErreur] = useState(null);
  const maj = (k) => (v) => { setErreur(null); setP((x) => ({ ...x, [k]: v })); };
  return (
    <Page>
      <T s={32} w="b">{depart ? 'Mon profil' : 'Faisons ton bol'}</T>
      <Champ label="Prénom" value={p.prenom} onChangeText={maj('prenom')} autoComplete="given-name" />
      <Champ label="E-mail" value={p.email} onChangeText={maj('email')} keyboardType="email-address" autoCapitalize="none" autoComplete="email" />
      <View style={{ flexDirection: 'row', gap: 10 }}>
        <Champ label="Âge" value={p.age} onChangeText={maj('age')} inputMode="numeric" />
        <Champ label="Taille" unite="cm" value={p.taille} onChangeText={maj('taille')} inputMode="numeric" />
        <Champ label="Poids" unite="kg" value={p.poids} onChangeText={maj('poids')} inputMode="decimal" />
      </View>
      <View style={{ gap: 8 }}>
        <T s={15} w="m">Sexe, pour le calcul</T>
        <Choix options={[{ id: 'f', nom: 'Femme' }, { id: 'h', nom: 'Homme' }]} valeur={p.sexe} onChange={maj('sexe')} />
      </View>
      <View style={{ gap: 8 }}><T s={15} w="m">Mes journées</T><Choix options={ACTIVITES} valeur={p.activite} onChange={maj('activite')} /></View>
      <View style={{ gap: 8 }}><T s={15} w="m">Mon objectif</T><Choix options={BUTS} valeur={p.but} onChange={maj('but')} /></View>
      {erreur && <T w="m" c={C.rouge} accessibilityRole="alert">{erreur}</T>}
      <Bouton titre={depart ? 'Enregistrer' : 'Voir mon bol'} onPress={() => { const e = verifier(p); if (e) setErreur(e); else valider(p); }} />
      <Bouton discret titre="Retour" onPress={retour} />
      <T s={14} c={C.gris}>Version de test : tes réponses restent sur cet appareil, rien n'est envoyé.</T>
    </Page>
  );
}

export function Jour({ profil, lignes, hier, ajouter, supprimer, annuler, peutAnnuler, recopier }) {
  const largeur = useBol(), cible = objectif(profil), t = total(lignes), reste = cible - t.kcal;
  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.blanc }} contentContainerStyle={{ paddingBottom: 32 }}>
      <View style={{ backgroundColor: C.bleu, paddingTop: 20, paddingHorizontal: 20, paddingBottom: 22, alignItems: 'center' }}>
        <T s={17} w="m" c={C.blanc}>Bonjour {profil.prenom}</T>
        <T s={50} w="b" c={C.blanc} style={{ marginTop: 4 }}>{fr(Math.abs(reste))}</T>
        <T s={16} c="#E3EAFF" style={{ marginBottom: 12 }}>
          {reste >= 0 ? `kcal encore disponibles sur ${fr(cible)}` : `kcal au-dessus de ${fr(cible)}. Ça arrive, demain est un autre bol.`}
        </T>
        <Bol lignes={lignes} cible={cible} largeur={largeur} />
        <View style={{ flexDirection: 'row', marginTop: 12, alignSelf: 'stretch', justifyContent: 'space-around' }}>
          {[['Protéines', t.p], ['Glucides', t.gl], ['Lipides', t.l]].map(([n, v]) => (
            <View key={n} style={{ alignItems: 'center' }}><T s={20} w="b" c={C.blanc}>{fr(v)} g</T><T s={14} c="#E3EAFF">{n}</T></View>
          ))}
        </View>
      </View>
      <View style={{ padding: 20, gap: 22 }}>
        {peutAnnuler && <Bouton discret titre="Annuler la suppression" onPress={annuler} />}
        {!lignes.length && hier.length > 0 && <Bouton discret titre="Reprendre les repas d'hier" onPress={recopier} />}
        {REPAS.map((r) => {
          const du = lignes.filter((x) => x.repas === r.id);
          return (
            <View key={r.id} style={{ gap: 4 }}>
              <View style={st.ligne}>
                <View style={{ width: 18, height: 18, borderRadius: 9, backgroundColor: r.couleur }} />
                <T s={20} w="b" style={{ flex: 1 }}>{r.nom}</T>
                {du.length > 0 && <T w="m">{fr(total(du).kcal)} kcal</T>}
                <Pressable accessibilityRole="button" accessibilityLabel={`Ajouter : ${r.nom}`} onPress={() => ajouter(r.id)}
                  style={{ width: 44, height: 44, borderRadius: 22, backgroundColor: C.jaune, alignItems: 'center', justifyContent: 'center' }}>
                  <T s={24} w="b" style={{ lineHeight: 28 }}>+</T>
                </Pressable>
              </View>
              {du.map((x) => (
                <View key={x.id} style={[st.ligne, { paddingLeft: 30 }]}>
                  <View style={{ flex: 1, minWidth: 0 }}><T>{x.nom}</T><T s={14} c={C.gris}>{String(x.portions).replace('.', ',')} × {x.mesure}</T></View>
                  <T>{fr(x.kcal)}</T>
                  <Pressable accessibilityRole="button" accessibilityLabel={`Supprimer ${x.nom}`} onPress={() => supprimer(x.id)}
                    style={{ width: 44, height: 44, alignItems: 'center', justifyContent: 'center' }}><T s={22} c={C.gris}>×</T></Pressable>
                </View>
              ))}
            </View>
          );
        })}
      </View>
    </ScrollView>
  );
}

export function Ajout({ repas, valider, fermer }) {
  const [r, setR] = useState(repas), [q, setQ] = useState(''), [a, setA] = useState(null), [n, setN] = useState(1);
  const liste = ALIMENTS.filter((x) => simple(x.nom).includes(simple(q.trim())));
  if (a) return (
    <Page>
      <T s={32} w="b">{a.nom}</T>
      <T s={17} c={C.gris}>La mesure : {a.mesure}, environ {a.g} g</T>
      <View style={[st.ligne, { justifyContent: 'center', gap: 24 }]}>
        {[-0.5, 0.5].map((d, i) => (
          <Pressable key={d} accessibilityRole="button" accessibilityLabel={d < 0 ? 'Moins' : 'Plus'} onPress={() => setN(Math.min(10, Math.max(0.5, n + d)))}
            style={{ width: 60, height: 60, borderRadius: 30, backgroundColor: C.lait, alignItems: 'center', justifyContent: 'center' }}>
            <T s={28} w="b" c={C.bleu}>{d < 0 ? '−' : '+'}</T>
          </Pressable>
        )).flatMap((e, i) => i ? [<T key="n" s={56} w="b" style={{ minWidth: 90, textAlign: 'center' }}>{String(n).replace('.', ',')}</T>, e] : [e])}
      </View>
      <T s={24} w="b" c={C.bleu} style={{ textAlign: 'center' }}>{fr(apport(a, n).kcal)} kcal</T>
      <Choix options={REPAS} valeur={r} onChange={setR} />
      <Bouton titre="Mettre dans le bol" onPress={() => valider({ repas: r, nom: a.nom, mesure: a.mesure, portions: n, ...apport(a, n) })} />
      <Bouton discret titre="Choisir autre chose" onPress={() => { setA(null); setN(1); }} />
    </Page>
  );
  return (
    <Page>
      <T s={32} w="b">Qu'as-tu mangé ?</T>
      <Champ label="Chercher un aliment" value={q} onChangeText={setQ} placeholder="riz, poulet, quiche…" autoCorrect={false} />
      <View>
        {liste.map((x) => (
          <Pressable key={x.nom} accessibilityRole="button" onPress={() => setA(x)} style={[st.ligne, { minHeight: 60, borderBottomWidth: 1, borderColor: C.lait }]}>
            <View style={{ flex: 1, minWidth: 0 }}><T s={17} w="m">{x.nom}</T><T s={14} c={C.gris}>{x.mesure}</T></View>
            <T>{fr(apport(x, 1).kcal)} kcal</T>
          </Pressable>
        ))}
        {!liste.length && <T c={C.gris}>Rien à ce nom. Essaie un mot plus simple, comme « fromage blanc ».</T>}
      </View>
      <Bouton discret titre="Fermer" onPress={fermer} />
    </Page>
  );
}

export function Semaine({ profil, jours, abo, abonner }) {
  const cible = objectif(profil);
  const s = [6, 5, 4, 3, 2, 1, 0].map((n) => { const d = ilYa(n); return { nom: ['Dim', 'Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam'][d.getDay()], kcal: total(jours[cle(d)]).kcal }; });
  const notes = s.slice(0, 6).filter((x) => x.kcal), max = Math.max(cible * 1.15, ...s.map((x) => x.kcal));
  if (!abo) return (
    <Page style={{ flexGrow: 1, justifyContent: 'center' }}>
      <View style={{ alignItems: 'center' }}><Bol lignes={DEMO} cible={2000} largeur={220} /></View>
      <T s={32} w="b">Vois ta semaine d'un coup d'œil</T>
      <T s={17}>Tes sept derniers jours, ta moyenne et tes protéines sont dans Bolée Plus. Noter tes repas reste gratuit.</T>
      <Bouton clair titre="Découvrir Bolée Plus" onPress={abonner} />
    </Page>
  );
  const moy = (f) => notes.length ? f / notes.length : 0;
  const prot = [1, 2, 3, 4, 5, 6].reduce((t, n) => t + total(jours[cle(ilYa(n))]).p, 0);
  return (
    <Page>
      <T s={32} w="b">{notes.length ? `${fr(moy(notes.reduce((t, x) => t + x.kcal, 0)))} kcal par jour en moyenne` : 'Ta semaine commence ici'}</T>
      <T s={17} c={C.gris}>{notes.length} {notes.length > 1 ? 'jours notés' : 'jour noté'} sur les 6 précédents, {fr(moy(prot))} g de protéines par jour</T>
      <View style={{ height: 240, flexDirection: 'row', alignItems: 'flex-end', gap: 8 }}>
        <View style={{ position: 'absolute', left: 0, right: 0, bottom: 28 + (cible / max) * 180, borderTopWidth: 2, borderColor: C.nuit, borderStyle: 'dashed' }} />
        {s.map((x, i) => (
          <View key={i} style={{ flex: 1, alignItems: 'center' }}>
            <T s={13}>{x.kcal ? fr(x.kcal) : ''}</T>
            <View style={{ alignSelf: 'stretch', height: Math.max(3, (x.kcal / max) * 180), borderRadius: 8, backgroundColor: i === 6 ? C.jaune : C.bleu }} />
            <T s={14} w={i === 6 ? 'b' : 'r'} style={{ height: 24, marginTop: 4 }}>{x.nom}</T>
          </View>
        ))}
      </View>
      <T s={14} c={C.gris}>Ligne pointillée : ton repère de {fr(cible)} kcal. En jaune, aujourd'hui, pas compté dans la moyenne.</T>
    </Page>
  );
}

export function Abonnement({ abo, actualiser, fermer }) {
  const [o, setO] = useState('an'), [msg, setMsg] = useState(null);
  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.jaune }} contentContainerStyle={{ flexGrow: 1, padding: 24, gap: 18 }}>
      <T s={38} w="b">Bolée Plus</T>
      <T s={18}>Comprends tes habitudes, pas seulement ta journée.</T>
      <View style={{ gap: 8 }}>
        {['Les sept derniers jours en un graphique', 'Ta moyenne de calories et de protéines', 'Ton repère comparé à chaque journée'].map((x) => <T key={x} s={17} w="m">✓  {x}</T>)}
      </View>
      <View accessibilityRole="radiogroup" style={{ gap: 10 }}>
        {OFFRES.map((x) => (
          <Pressable key={x.id} accessibilityRole="radio" aria-checked={o === x.id} accessibilityState={{ checked: o === x.id }} onPress={() => setO(x.id)}
            style={[st.ligne, { padding: 18, borderRadius: 20, backgroundColor: C.blanc, borderWidth: 3, borderColor: o === x.id ? C.bleu : C.blanc }]}>
            <View style={{ flex: 1 }}><T s={19} w="b">{x.nom}</T><T s={15} c={C.gris}>{x.detail}</T></View><T s={22} w="b">{x.prix}</T>
          </Pressable>
        ))}
      </View>
      {MODE_TEST && <T w="b">Version de test : aucun paiement, aucun débit.</T>}
      <Bouton titre={MODE_TEST ? "Simuler l'abonnement" : "S'abonner"} onPress={async () => { actualiser(await acheter(o)); fermer(); }} />
      <Bouton discret titre="Continuer gratuitement" onPress={fermer} />
      <Bouton discret titre="Restaurer mes achats" onPress={async () => { const a = await restaurer(abo); if (a) { actualiser(a); fermer(); } else setMsg('Aucun achat à restaurer.'); }} />
      {msg && <T style={{ textAlign: 'center' }}>{msg}</T>}
      <T s={14}>Dans la version publiée, l'abonnement se renouvellera automatiquement sauf résiliation au moins 24 h avant la fin de la période, depuis les réglages du store.</T>
    </ScrollView>
  );
}

export function Profil({ profil, abo, modifier, abonner, arreter, effacer }) {
  const [sur, setSur] = useState(false);
  return (
    <Page>
      <T s={32} w="b">{profil.prenom}</T>
      <View><T s={17}>Repère quotidien</T><T s={40} w="b" c={C.bleu}>{fr(objectif(profil))} kcal</T></View>
      <T c={C.gris}>Estimation par l'équation de Mifflin-St Jeor (1990), ajustée à ton activité. C'est un repère et non un avis médical. En cas de grossesse, de maladie ou de trouble alimentaire, demande à un professionnel de santé.</T>
      <Bouton titre="Modifier mon profil" onPress={modifier} />
      {abo ? <Bouton discret titre="Arrêter Bolée Plus (simulation)" onPress={arreter} /> : <Bouton clair titre="Découvrir Bolée Plus" onPress={abonner} />}
      {sur ? (
        <View style={{ gap: 8 }}>
          <T w="m">Effacer ton profil et tous tes repas ? C'est définitif.</T>
          <Bouton titre="Oui, tout effacer" onPress={effacer} style={{ backgroundColor: C.rouge }} />
          <Bouton discret titre="Garder mon compte" onPress={() => setSur(false)} />
        </View>
      ) : <Bouton discret titre="Supprimer mon compte" onPress={() => setSur(true)} />}
      <T s={14} c={C.gris}>Valeurs nutritionnelles approximatives dans cette version de test.</T>
    </Page>
  );
}
