# TP5 : Saturation de TF dans BM25 — Réponses

## Questions introductives (vidéo *A no nonsense intro to BM25*)
1. **Que devient le score quand un mot est répété ?**  
   Il augmente de plus en plus lentement et finit par **saturer** vers une borne maximale (rendements décroissants).
2. **Quel paramètre contrôle ce phénomène ?**  
   Le paramètre **$k_1$** (qui fixe la vitesse de saturation et la borne $k_1 + 1$).
3. **Quel défaut de TF-IDF est corrigé ?**  
   La **croissance linéaire (non bornée) du TF** dans TF-IDF, qui favorise abusivement les documents répétant un mot-clé (*keyword stuffing* / spam).

---

## Partie A

### A2. Tableau pour $k_1 = 1{,}2$ (borne $k_1 + 1 = 2{,}2$)
| $tf$ | $\text{TF}_{\text{sat}}$ | Gain | % de la borne |
|---:|---:|---:|---:|
| 1 | 1.0000 | — | 45.45% |
| 2 | 1.3750 | +0.3750 | 62.50% |
| 3 | 1.5714 | +0.1964 | 71.43% |
| 5 | 1.7742 | +0.2028 | 80.65% |
| 10 | 1.9643 | +0.1901 | 89.29% |
| 20 | 2.0755 | +0.1112 | 94.34% |
| 50 | 2.1484 | +0.0730 | 97.66% |

*(Valeurs conformes au tableau de la diapo 31 : passer de $tf=1$ à $2$ ajoute $+0{,}375$, alors que passer de $tf=20$ à $50$ n'ajoute plus que $+0{,}073$.)*

### A3. Courbes et comportement quand $k_1 \to 0$
Graphique généré dans [tf_sat_courbes.png](file:///c:/Users/gharb/Desktop/FIGL2/SEM1/Indexation/TP-indexation/tp5/tf_sat_courbes.png).
- **Courbe la plus proche du modèle booléen :** $k_1 = 0{,}5$ (elle atteint vite un plateau dès $tf \ge 1$).
- **Courbe la plus proche du TF brut :** $k_1 = 10$ (elle reste proche de $y = tf$ pour les faibles $tf$ et sature beaucoup plus haut, vers $11$).
- **Limite quand $k_1 \to 0$ (pour $tf \ge 1$) :**
  $$\lim_{k_1 \to 0} \frac{tf \cdot (k_1 + 1)}{tf + k_1} = \frac{tf}{tf} = 1$$
  On retrouve le **modèle booléen** ($0$ si absent, $1$ si présent).  
  Vérification avec $k_1 = 0{,}01$ : $tf=1 \mapsto 1{,}000000$, $tf=2 \mapsto 1{,}004975$, $tf=50 \mapsto 1{,}009798$.

### A4. Démonstration algébrique de la fraction de la borne
La borne est $B = k_1 + 1$. On cherche $tf$ tel que $\text{TF}_{\text{sat}} = p \cdot (k_1 + 1)$ pour $p \in [0, 1[$ :
$$\frac{tf \cdot (k_1 + 1)}{tf + K_D} = p \cdot (k_1 + 1) \iff \frac{tf}{tf + K_D} = p \iff tf = p \cdot tf + p \cdot K_D \iff tf \cdot (1 - p) = p \cdot K_D$$
D'où :
$$tf = K_D \cdot \frac{p}{1 - p}$$
- Pour $p = 0{,}5$ (moitié de la borne) : $tf = K_D \cdot \frac{0{,}5}{0{,}5} = K_D$. Avec $k_1 = 1{,}2$ ($|D| = \text{avgdl}$), $tf = 1{,}20 \implies \text{TF}_{\text{sat}} = 1{,}1000 = 0{,}5 \times 2{,}2$.
- Pour $p = 0{,}9$ : $tf = K_D \cdot \frac{0{,}9}{0{,}1} = 9 K_D = 10{,}80 \implies \text{TF}_{\text{sat}} = 1{,}9800 = 0{,}9 \times 2{,}2$.

### A5. Document court vs document long ($tf = 3$, $k_1 = 1{,}2$, $b = 0{,}75$, $\text{avgdl} = 100$)
- **Document court ($|D| = 50$) :** $K_D = 0{,}7500 \implies \text{TF}_{\text{sat}} = 1{,}7600$ ($80{,}00\%$ de la borne).
- **Document long ($|D| = 200$) :** $K_D = 2{,}1000 \implies \text{TF}_{\text{sat}} = 1{,}2941$ ($58{,}82\%$ de la borne).
- **Conclusion :** La saturation arrive **plus vite dans le document court** car $K_D$ est plus petit. C'est logique : 3 occurrences dans un texte de 50 mots (6 % du document) indiquent déjà une forte pertinence thématique, alors que 3 occurrences dans un texte de 200 mots (1,5 %) sont plus diluées.

---

## Partie B

### B2. Statistiques, TF-IDF vs BM25 ($k_1 = 1{,}2$, $b = 0{,}75$)
- Longueurs : $|D_1|=20$, $|D_2|=23$, $|D_3|=16$, $|D_4|=15$, $|D_5|=15$, $\text{avgdl} = 17{,}80$.
- $df(\text{blockchain}) = 2$, $df(\text{sécurité}) = 2 \implies \text{IDF}_{\text{BM25}} = 0{,}8755$ (et $\text{IDF}_{\text{TF-IDF}} = \ln(5/2) = 0{,}9163$).
- **Classement TF-IDF :** `D1 (18.3258) > D2 (3.6652) > D3 (0.9163) > D4 = D5 (0.0)` $\to$ **D1 en tête**.
- **Classement BM25 :** `D2 (2.2247) > D1 (1.8075) > D3 (0.9132) > D4 = D5 (0.0)` $\to$ **D2 en tête**.
- **Jugement humain :** **D2** est le vrai document pertinent (il traite à la fois de la blockchain et de la sécurité), tandis que D1 est du spam. BM25 corrige donc bien le biais de TF-IDF.

### B3. Effet de $k_1$ sur le classement BM25 ($b = 0{,}75$)
- Pour $k_1 \in \{0{,}01\,;\,0{,}5\,;\,1{,}2\}$ : **D2** reste devant D1.
- À partir de **$k_1 = 2$** ($D_1 = 2{,}3677 > D_2 = 2{,}3671$), le spam **D1 repasse devant D2**, et l'écart s'aggrave pour $k_1 \in \{5, 10, 50\}$.
- **Lien avec la partie A :** Quand $k_1$ augmente, la saturation s'affaiblit et la courbe $\text{TF}_{\text{sat}}$ se rapproche de la droite linéaire du TF brut ($y = tf$). Les 20 répétitions de D1 redeviennent alors prépondérantes face aux 2+2 occurrences de D2.

### B4. Variation du nombre $n$ de répétitions dans D1 ($k_1 = 1{,}2$, $b = 0{,}75$)
- Borne théorique de D1 : $\text{IDF}(\text{blockchain}) \times (k_1 + 1) = 0{,}8755 \times 2{,}2 = \mathbf{1{,}9260}$.
- Même pour $n = 1000$, $D_1 = 1{,}9174 < 1{,}9260$ : **le score de D1 ne dépasse jamais la borne** (car $\frac{n}{n + K_{D1}} < 1$).
- **Pourquoi le score de D2 change ($2{,}0389 \to 3{,}2143$) :** Modifier la taille de D1 fait augmenter la longueur moyenne **`avgdl`** ($14{,}00 \to 213{,}80$). D2 ($|D_2| = 23$) paraît alors de plus en plus court par rapport à `avgdl`, ce qui réduit $K_{D2}$ et augmente mécaniquement $\text{TF}_{\text{sat}}$ pour D2.

### B5. Effet de $b \in \{0\,;\,0{,}75\,;\,1\}$
- Pour $b = 0$ (pas de normalisation par la longueur) : D2 n'est pas pénalisé pour sa longueur ($23 > 17{,}8$) et résiste jusqu'à $k_1 = 2$ ($D_2 = 2{,}6264 > D_1 = 2{,}3876$) ; D1 ne repasse devant qu'à partir de **$k_1 = 5$**.
- Pour $b = 0{,}75$ et $b = 1$ : D1 repasse devant dès **$k_1 = 2$**.
- **Comparaison $b$ vs $k_1$ :** L'effet de **$b$ est nettement plus faible que celui de $k_1$** sur ce corpus, car les documents ont des longueurs très proches ($15$ à $23$ mots autour de $\text{avgdl} = 17{,}8$, soit $|D|/\text{avgdl} \in [0{,}84\,;\,1{,}29]$), alors que la fréquence $tf$ varie d'un facteur 10 entre D1 ($tf=20$) et D2 ($tf=2$), rendant le rôle de $k_1$ (plafond de saturation) dominant.
