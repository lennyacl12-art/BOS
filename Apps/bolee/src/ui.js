import { useId } from 'react';
import { Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import Svg, { ClipPath, Defs, Ellipse, G, Path, Rect } from 'react-native-svg';
import { REPAS, total } from './calcul';

export const C = { bleu: '#1B3FAB', nuit: '#12245E', jaune: '#FFC93C', blanc: '#FFFFFF', lait: '#EAF0FF', gris: '#55608A', rouge: '#B3261E' };
export const F = { r: 'Fredoka_400Regular', m: 'Fredoka_500Medium', b: 'Fredoka_600SemiBold' };

export const T = ({ s = 16, w = 'r', c = C.nuit, style, ...p }) => (
  <Text {...p} style={[{ fontFamily: F[w], fontSize: s, lineHeight: s * (s > 24 ? 1.12 : 1.4), color: c }, style]} />
);
export function Bouton({ titre, onPress, clair, discret, style }) {
  const fond = discret ? 'transparent' : clair ? C.jaune : C.bleu;
  const texte = discret ? C.bleu : clair ? C.nuit : C.blanc;
  return (
    <Pressable accessibilityRole="button" onPress={onPress}
      style={({ pressed }) => [st.bouton, { backgroundColor: fond, opacity: pressed ? 0.75 : 1 }, style]}>
      <T s={17} w="b" c={texte} style={{ textAlign: 'center' }}>{titre}</T>
    </Pressable>
  );
}
export const Choix = ({ options, valeur, onChange }) => (
  <View accessibilityRole="radiogroup" style={st.rang}>
    {options.map((o) => {
      const actif = o.id === valeur;
      return (
        <Pressable key={o.id} accessibilityRole="radio" accessibilityState={{ checked: actif }} aria-checked={actif}
          onPress={() => onChange(o.id)} style={[st.puce, actif && { backgroundColor: C.bleu }]}>
          <T w="m" c={actif ? C.blanc : C.nuit}>{o.nom}</T>
        </Pressable>
      );
    })}
  </View>
);
export const Champ = ({ label, unite, style, ...p }) => (
  <View style={[{ flex: 1, minWidth: 0 }, style]}>
    <T s={15} w="m" style={{ marginBottom: 6 }}>{label}{unite ? ` (${unite})` : ''}</T>
    <TextInput accessibilityLabel={label} placeholderTextColor={C.gris} {...p} style={st.champ} />
  </View>
);

// Le bol : il se remplit dans la journée, une couche par repas.
const BORD = 'M14 26 H306 C302 118 244 176 160 176 C76 176 18 118 14 26 Z';
const CREUX = 'M28 26 H292 C286 108 236 160 160 160 C84 160 34 108 28 26 Z';
export function Bol({ lignes = [], cible = 1, largeur = 320 }) {
  const id = 'creux' + useId().replace(/[^a-zA-Z0-9]/g, '');
  const mange = total(lignes).kcal;
  const echelle = 126 / Math.max(cible, mange, 1);
  let y = 160;
  const couches = REPAS.map((r) => {
    const h = total(lignes.filter((x) => x.repas === r.id)).kcal * echelle;
    y -= h;
    return { ...r, y, h };
  }).filter((c) => c.h > 0);
  const haut = couches.length ? couches[couches.length - 1] : null;
  return (
    <Svg width={largeur} height={largeur * 0.64} viewBox="0 0 320 205"
      accessibilityLabel={`Bol rempli à ${Math.round((mange / cible) * 100)} %`}>
      <Defs><ClipPath id={id}><Path d={CREUX} /></ClipPath></Defs>
      <Ellipse cx="160" cy="196" rx="112" ry="8" fill={C.nuit} opacity="0.35" />
      <Path d="M112 168 H208 L200 196 H120 Z" fill="#D5DEF7" />
      <Path d={BORD} fill={C.blanc} />
      <Path d="M19 62 C32 126 82 168 160 168 C238 168 288 126 301 62" fill="none" stroke="#3E63D6" strokeWidth="4" />
      <Path d={CREUX} fill="#DCE5FC" />
      <G clipPath={`url(#${id})`}>
        {couches.map((c) => <Rect key={c.id} x="0" y={c.y} width="320" height={c.h + 1} fill={c.couleur} />)}
        {haut && <Rect x="0" y={haut.y} width="320" height="5" fill="#fff" opacity="0.35" />}
        <Path d="M262 26 C258 84 236 124 196 146 L226 150 L300 90 V26 Z" fill={C.nuit} opacity="0.1" />
      </G>
      <Rect x="6" y="18" width="308" height="13" rx="6.5" fill={C.blanc} />
      <Rect x="14" y="23" width="292" height="3.5" rx="1.75" fill="#3E63D6" />
    </Svg>
  );
}
export const st = StyleSheet.create({
  bouton: { minHeight: 54, borderRadius: 27, paddingHorizontal: 22, paddingVertical: 12, justifyContent: 'center' },
  rang: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  puce: { minHeight: 44, paddingHorizontal: 16, borderRadius: 22, backgroundColor: C.lait, justifyContent: 'center' },
  champ: { fontFamily: F.m, fontSize: 17, color: C.nuit, backgroundColor: C.lait, borderRadius: 14, minHeight: 50, paddingHorizontal: 14, width: '100%' },
  ligne: { flexDirection: 'row', alignItems: 'center', gap: 12 },
});
