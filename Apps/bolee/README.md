# Bolée (prototype)

Application iPhone et Android de suivi des repas, sans balance : les portions se comptent avec la main, et un bol se remplit dans la journée. Faite avec Expo / React Native.

## Lancer
Il faut un ordinateur avec Node.js.

    npm install
    npx expo start        # puis scanner le QR code avec Expo Go
    npm test              # calculs et données
    npx expo export -p web && node scripts/apercu.mjs   # aperçu web en une page

## Simulé ou provisoire
- **Paiement** : `src/abonnement.js` simule l'abonnement, aucun débit.
- **Compte** : profil et repas restent sur l'appareil. Ni serveur ni mot de passe.
- **Aliments** : valeurs approximatives, à remplacer par la table Ciqual (Anses).
- **Photo** : pas de reconnaissance d'image.
- **Nom et prix** : hypothèses. Vérifier « Bolée » à l'INPI et sur les stores.

## Avant publication
1. Valider la demande auprès de vrais utilisateurs.
2. Importer Ciqual ; brancher les achats intégrés (RevenueCat, par exemple), ce qui demande un « development build ».
3. Ajouter politique de confidentialité, conditions d'utilisation et vrais identifiants (`ios.bundleIdentifier`, `android.package`).
4. Construire et envoyer : `npx eas-cli@latest build`, puis `npx eas-cli@latest submit`.
