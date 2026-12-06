# Portfolio de MORIE Josue Hemerick

Portfolio bilingue réalisé avec React, TypeScript et Vite.

```sh
npm ci
npm run dev
npm run lint
npm run build
```

## Mettre à jour les CV

Remplacez les fichiers `public/cv/hemerick-morie-fr.pdf` et `public/cv/hemerick-morie-en.pdf`. La section CV utilise ces mêmes fichiers pour l’aperçu et le téléchargement.

Les versions adaptées par pays se régénèrent avec Python, ReportLab et python-docx.

```sh
python -m pip install reportlab python-docx
python scripts/build-resumes.py
```

Le contenu commun se trouve dans `scripts/build-resumes.py` et les profils ciblés dans `src/data/resume-markets.json`. Vérifiez les PDF et les fichiers Word générés dans `public/cv`. Un lien comme `/?lang=en&cv=us#cv` ouvre directement la version américaine.
