🎯 Concept : "Le Titrophone"

Une machine à fabriquer des titres choc en VR L’utilisateur se retrouve dans une pièce sombre avec un écran géant affichant un titre neutre (ex : "An incident happened in the city"). En cliquant sur des mots qui flottent autour de lui, il peut remplacer des termes pour transformer le titre en un buzz sensationnaliste (ex : "A GLOBAL SCANDAL shook the city!"). À chaque modification, l’écran change de couleur (du gris au rouge) et un son de "like" retentit, symbolisant la viralité croissante.

🔧 Fonctionnalités du Code

Environnement :
Une pièce sombre avec un sol gris et un titre initial neutre.
La caméra est contrôlable avec la souris (ou un casque VR).
Dans le navigateur, on clique sur les mots avec la souris ; sur Quest 3, on vise avec le laser d'une des deux manettes et on clique avec la gâchette.
Interactions :
3 mots cliquables (SCANDAL, GLOBAL, shook) flottent autour du joueur.
En cliquant sur un mot, le titre principal change et devient plus sensationnaliste.
La couleur du titre passe du gris au rouge (symbolisant la viralité).
Feedback sensoriel :
Un son de "like" (type jeu vidéo) se déclenche à chaque modification.
Les mots sont entourés d’un rectangle semi-transparent pour les rendre cliquables.
Extensible :
Vous pouvez ajouter d’autres mots (ex : SHOCKING, INCREDIBLE, SECRET) en dupliquant les <a-plane> existants.
Remplacez le son par un bruit de machine à imprimer ou un jingle de réseau social pour plus de réalisme.

▶️ Lancer le jeu

Dans un navigateur : ouvrir le dossier dans VS Code, puis clic droit sur index.html → "Open with Live Server" (extension Live Server).
Dans le casque (Quest 3) : le mode VR exige une adresse HTTPS. Lancer le serveur local fourni (nécessite Python 3 et openssl) :
python3 serve.py
Il affiche l'adresse à copier dans le navigateur du casque (ex : https://192.168.1.42:8443/). L'ordinateur et le casque doivent être sur le même réseau Wi-Fi. Le certificat étant auto-signé, le casque affiche un avertissement : choisir "Avancé" puis "Continuer vers le site".

🎨 Améliorations Possibles

Ajout d'un peu de Javascript pour animer les mots flottants, les faire tourner ou pulser légèrement pour attirer l’attention.