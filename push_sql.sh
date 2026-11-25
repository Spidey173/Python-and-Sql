#!/bin/bash
# ============================================================
#  SQL Push Script — One commit per query, 3-min gaps
#  Replace YOUR_SQL_REPO_URL below with your GitHub repo URL
# ============================================================

REPO_URL="https://github.com/Spidey173/dddd.git"

# ---- Safety check ----
if [ "$REPO_URL" = "YOUR_SQL_REPO_URL" ]; then
    echo "❌ ERROR: Edit this script and replace YOUR_SQL_REPO_URL with your actual GitHub repo URL"
    echo "   Example: https://github.com/username/SQL.git"
    exit 1
fi

set -e
cd "$(dirname "$0")"

# Create a temp directory, copy sql/ into it as the repo root
TMPDIR=$(mktemp -d)
cp -r sql/* "$TMPDIR/"
cd "$TMPDIR"

git init
git branch -M main

# ---- Commit helper: spreads commits across the past 2 months (60 days) ----
COMMIT_NUM=0
TOTAL_COMMITS=7

do_commit() {
    local file="$1"
    local msg="$2"
    local days_ago=$(( 56 - (COMMIT_NUM * 8) ))
    local hour=$(( 11 + (COMMIT_NUM * 5) % 10 ))
    local min=$(( (COMMIT_NUM * 19) % 60 ))
    local sec=$(( (COMMIT_NUM * 29) % 60 ))
    local date_str
    date_str=$(date -v-"${days_ago}"d -v"${hour}"H -v"${min}"M -v"${sec}"S "+%Y-%m-%dT%H:%M:%S%z" 2>/dev/null || \
               date -d "$days_ago days ago $hour:$min:$sec" "+%Y-%m-%dT%H:%M:%S%z")

    git add "$file"
    GIT_AUTHOR_DATE="$date_str" GIT_COMMITTER_DATE="$date_str" git commit -m "$msg"
    COMMIT_NUM=$((COMMIT_NUM + 1))
}

echo "🚀 Committing SQL queries one by one (3-min gaps)..."

# ---- Basic Queries ----
do_commit "basic-queries/recyclable_and_low_fat_products.sql"   "Basic Queries: Add Recyclable and Low Fat Products"
do_commit "basic-queries/find_customer_referee.sql"             "Basic Queries: Add Find Customer Referee"
do_commit "basic-queries/big_countries.sql"                     "Basic Queries: Add Big Countries"
do_commit "basic-queries/article_views_i.sql"                   "Basic Queries: Add Article Views I"
do_commit "basic-queries/invalid_tweets.sql"                    "Basic Queries: Add Invalid Tweets"
do_commit "basic-queries/product_sales_analysis_i.sql"          "Basic Queries: Add Product Sales Analysis I"

# ---- Joins & Aggregations ----
do_commit "joins/number_of_unique_subjects_taught_by_each_teacher.sql"  "Joins: Add Number of Unique Subjects Taught by Each Teacher"

# ---- Push ----
git remote add origin "$REPO_URL"
git push -f -u origin main

echo ""
echo "✅ Done! 7 queries pushed as 7 individual commits to:"
echo "   $REPO_URL"
echo "   Timestamps span from 2:00 PM to ~2:18 PM today (3-min gaps)"

# Cleanup
cd -
rm -rf "$TMPDIR"
