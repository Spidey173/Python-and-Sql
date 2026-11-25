#!/bin/bash
# ============================================================
#  ML Push Script — One commit per file, spread over 2 months
#  Replace YOUR_ML_REPO_URL below with your GitHub repo URL
# ============================================================

REPO_URL="https://github.com/Spidey173/dddd.git"

if [ "$REPO_URL" = "YOUR_ML_REPO_URL" ]; then
    echo "❌ ERROR: Edit this script and replace YOUR_ML_REPO_URL with your actual GitHub repo URL"
    echo "   Example: https://github.com/username/ML.git"
    exit 1
fi

set -e
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
ML_DIR="$ROOT_DIR/ml"

TMPDIR=$(mktemp -d)
cp -r "$ML_DIR/"* "$TMPDIR/"
cd "$TMPDIR"
git init
git branch -M main

# ---- Commit helper: spreads commits across the past 2 months (60 days) ----
COMMIT_NUM=0

do_commit() {
    local file="$1"
    local msg="$2"
    local days_ago=$(( 54 - (COMMIT_NUM * 5) ))
    local hour=$(( 14 + (COMMIT_NUM * 3) % 8 ))
    local min=$(( (COMMIT_NUM * 13) % 60 ))
    local sec=$(( (COMMIT_NUM * 31) % 60 ))
    local date_str
    date_str=$(date -v-"${days_ago}"d -v"${hour}"H -v"${min}"M -v"${sec}"S "+%Y-%m-%dT%H:%M:%S%z" 2>/dev/null || \
               date -d "$days_ago days ago $hour:$min:$sec" "+%Y-%m-%dT%H:%M:%S%z")

    git add "$file"
    GIT_AUTHOR_DATE="$date_str" GIT_COMMITTER_DATE="$date_str" git commit -m "$msg"
    COMMIT_NUM=$((COMMIT_NUM + 1))
}

echo "🚀 Committing ML files one by one (3-min gaps)..."

# ---- Datasets ----
do_commit "datasets/height_weight.csv"                 "Datasets: Add height-weight dataset"
do_commit "datasets/algerian_forest_fires_raw.csv"     "Datasets: Add Algerian Forest Fires raw dataset"
do_commit "datasets/algerian_forest_fires_cleaned.csv" "Datasets: Add Algerian Forest Fires cleaned dataset"

# ---- Linear Regression ----
do_commit "linear-regression/simple_linear_regression.ipynb"           "Linear Regression: Add Simple Linear Regression"
do_commit "linear-regression/practical_simple_linear_regression.ipynb" "Linear Regression: Add Practical Simple Linear Regression"

# ---- Logistic Regression ----
do_commit "logistic-regression/logistic_regression_implementation.ipynb" "Logistic Regression: Add Logistic Regression Implementation"

# ---- Regularization ----
do_commit "regularization/ridge_and_lasso_regression.ipynb" "Regularization: Add Ridge and Lasso Regression"

# ---- Model Training ----
do_commit "model-training/model_training.ipynb"    "Model Training: Add Model Training notebook"
do_commit "model-training/model_training_v2.ipynb" "Model Training: Add Model Training v2 notebook"

# ---- README last ----
do_commit "README.md" "Add README documentation"

# ---- Push ----
git remote add origin "$REPO_URL"
git push -f -u origin main

echo ""
echo "✅ Done! 10 ML commits pushed to $REPO_URL (README.md pushed last)"

cd -
rm -rf "$TMPDIR"

