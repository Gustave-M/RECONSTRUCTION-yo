# Reconstruction Itérative en Imagerie Médicale

Travaux Pratiques d'IMT-A (A3) sur la reconstruction itérative d'images médicales.

| TP | Sujet | Auteur |
|----|-------|--------|
| TP1 | TDM (Tomodensitométrie / CT) | Gustave |
| TP2 | TEP (Tomographie par Émission de Positons / PET) | Alex |

---

## Prérequis

- **Python ≥ 3.14**
- **[uv](https://docs.astral.sh/uv/)** — gestionnaire de paquets Python

### Installer uv

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

> Si vous préférez pip, un guide alternatif est disponible en bas de page.

---

## Installation

```bash
# 1. Cloner le dépôt
git clone <url-du-repo>
cd reconstruction

# 2. Créer l'environnement virtuel et installer les dépendances
uv sync

# 3. Lancer Jupyter
uv run jupyter notebook
```

Les notebooks s'ouvrent dans le navigateur. Sélectionnez le kernel correspondant à l'environnement `.venv` créé par uv.

---

## Utilisation

### TP1 — TDM (CT)

**Fichier :** `iterative_tdm_torch.ipynb`

Implémentation d'algorithmes de reconstruction itérative pour la tomodensitométrie :

- Rétroprojection filtrée (FBP)
- Descente de gradient
- Transfert d'optimisation (OT)
- Accélération de Nesterov
- Pénalités quadratique et de Huber
- Implémentations GPU via PyTorch (optimiseur Adam)

### TP2 — TEP (PET)

**Fichier :** `iterative_tep_intro_numpy.ipynb`

Implémentation d'algorithmes de reconstruction statistique pour la tomographie par émission de positons :

- FBP avec et sans correction d'atténuation
- Algorithme EM (Expectation-Maximization)
- OSEM (Ordered Subset EM)
- OSL (One-Step-Late) avec régularisation
- Transfert d'optimisation avec pénalités quadratique et Huber

---

## Structure du projet

```
reconstruction/
├── iterative_tdm_torch.ipynb       # TP1 — TDM/CT
├── iterative_tep_intro_numpy.ipynb # TP2 — TEP/PET
├── gradient.py                     # Opérateur gradient 2D (différences finies)
├── src/
│   └── operators/
│       └── sparsifier.py           # Classe de base abstraite Sparsifier
├── main.py
├── pyproject.toml
└── uv.lock
```

---

## Dépendances

| Paquet | Version | Usage |
|--------|---------|-------|
| `numpy` | ≥ 2.5.5 | Calculs numériques |
| `scipy` | ≥ 1.18.1 | Lecture `.mat`, fonctions spéciales (`xlogy`) |
| `matplotlib` | ≥ 3.11.2 | Visualisation des reconstructions |
| `scikit-image` | ≥ 0.26.0 | Transformée de Radon, redimensionnement |
| `torch` | ≥ 2.16.0 | Accélération GPU, différentiation automatique |
| `tqdm` | ≥ 4.70.1 | Barres de progression |

---

## Alternative sans uv (pip)

```bash
# Créer un environnement virtuel
python -m venv .venv

# Activer l'environnement
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# Installer les dépendances
pip install numpy>=2.5.5 scipy>=1.18.1 matplotlib>=3.11.2 scikit-image>=0.26.0 torch>=2.16.0 tqdm>=4.70.1 jupyter

# Lancer Jupyter
jupyter notebook
```
