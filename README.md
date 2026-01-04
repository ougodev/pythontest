# 🐍 PCEP Quiz Application

Application de quiz interactive pour la certification **Certified Python Programmer (PCEP)**

## 📚 Caractéristiques

- ✅ **10 Examens** complets (300 questions au total)
- ✅ **30 questions par examen** (format de l'examen réel)
- ✅ **Explications détaillées** pour chaque question
- ✅ **Interface moderne** style NotebookLM/Gemini
- ✅ **Feedback immédiat** sur les réponses
- ✅ **Barre de progression** interactive
- ✅ **Score final** avec pourcentage

## 🚀 Installation

### Prérequis
- Python 3.7 ou supérieur
- pip (gestionnaire de packages Python)

### Étapes d'installation

1. **Ouvrir un terminal** dans le dossier `pcep_quiz`

2. **Installer les dépendances:**
```bash
pip install flask
```

## 🎮 Utilisation

### Lancer l'application

1. **Ouvrir un terminal** dans le dossier `pcep_quiz`

2. **Exécuter l'application:**
```bash
python app.py
```

3. **Ouvrir votre navigateur** et aller à:
```
http://localhost:5000
```

### Utiliser le quiz

1. **Sélectionner un examen** (Examen 1 à 10)
2. **Répondre aux questions** en cliquant sur une option
3. **Voir l'explication** immédiatement après votre réponse
4. **Naviguer** entre les questions avec les boutons Précédent/Suivant
5. **Voir vos résultats** à la fin de l'examen

## 📁 Structure du projet

```
pcep_quiz/
├── app.py                  # Application Flask principale
├── questions.json          # Base de données des 300 questions
├── templates/
│   └── index.html         # Interface web
└── README.md              # Ce fichier
```

## 🎯 Format de l'examen PCEP

- **Durée:** 45 minutes
- **Questions:** 30 questions
- **Score de passage:** 70%
- **Format:** QCM (choix unique et multiple)

## 📊 Contenu des examens

Chaque examen couvre les 5 blocs du syllabus PCEP:

1. **Basic Concepts (17%)** - Concepts fondamentaux
2. **Data Types & I/O (20%)** - Types de données et E/S
3. **Flow Control (20%)** - Boucles et conditions
4. **Data Collections (23%)** - Listes, tuples, dictionnaires
5. **Functions (20%)** - Fonctions et générateurs

## 💡 Conseils pour l'examen

- ✅ Complétez tous les 10 examens pratiques
- ✅ Lisez attentivement les explications
- ✅ Visez au moins 85% pour être prêt
- ✅ Concentrez-vous sur vos points faibles
- ✅ Pratiquez le code en vrai (pas seulement mentalement)

## 🔧 Dépannage

### L'application ne démarre pas
```bash
# Vérifier que Flask est installé
pip list | findstr flask

# Réinstaller Flask si nécessaire
pip install --upgrade flask
```

### Port 5000 déjà utilisé
Modifier le port dans `app.py`:
```python
app.run(debug=True, port=5001)  # Changer 5000 à 5001
```

## 📝 Licence

Ce projet est créé à des fins éducatives pour la préparation à la certification PCEP.

## 🤝 Contribuer

Pour ajouter plus de questions ou améliorer l'application:
1. Modifier `questions.json` pour ajouter/modifier des questions
2. Suivre le format existant pour la cohérence

## 📞 Support

Pour toute question ou problème, consulter la documentation officielle PCEP:
- https://pythoninstitute.org/pcep

---

**Bonne chance pour votre certification PCEP! 🎉**
