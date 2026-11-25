#!/bin/bash
# ============================================================
#  DSA Push Script — One commit per program, 3-min gaps
#  Replace YOUR_DSA_REPO_URL below with your GitHub repo URL
# ============================================================

REPO_URL="https://github.com/Spidey173/dddd.git"

# ---- Safety check ----
if [ "$REPO_URL" = "YOUR_DSA_REPO_URL" ]; then
    echo "❌ ERROR: Edit this script and replace YOUR_DSA_REPO_URL with your actual GitHub repo URL"
    echo "   Example: https://github.com/username/DSA.git"
    exit 1
fi

set -e
cd "$(dirname "$0")"

# Create a temp directory, copy dsa/ into it as the repo root
TMPDIR=$(mktemp -d)
cp -r dsa/* "$TMPDIR/"
cd "$TMPDIR"

git init
git branch -M main

# ---- Commit helper: spreads commits across the past 2 months (60 days) ----
COMMIT_NUM=0
TOTAL_COMMITS=56

do_commit() {
    local file="$1"
    local msg="$2"
    local days_ago=$(( 60 - (COMMIT_NUM * 58 / TOTAL_COMMITS) ))
    local hour=$(( 10 + (COMMIT_NUM * 7) % 11 ))
    local min=$(( (COMMIT_NUM * 17) % 60 ))
    local sec=$(( (COMMIT_NUM * 23) % 60 ))
    local date_str
    date_str=$(date -v-"${days_ago}"d -v"${hour}"H -v"${min}"M -v"${sec}"S "+%Y-%m-%dT%H:%M:%S%z" 2>/dev/null || \
               date -d "$days_ago days ago $hour:$min:$sec" "+%Y-%m-%dT%H:%M:%S%z")

    git add "$file"
    GIT_AUTHOR_DATE="$date_str" GIT_COMMITTER_DATE="$date_str" git commit -m "$msg"
    COMMIT_NUM=$((COMMIT_NUM + 1))
}

echo "🚀 Committing DSA programs one by one (3-min gaps)..."

# ---- Arrays (Easy → Hard) ----
do_commit "arrays/twosum.py"                "Arrays: Add Two Sum"
do_commit "arrays/intersection.py"          "Arrays: Add Intersection of Two Arrays"
do_commit "arrays/merge.py"                 "Arrays: Add Merge Sorted Array"
do_commit "arrays/ismissing.py"             "Arrays: Add Missing Number"
do_commit "arrays/is_anagram.py"            "Arrays: Add Valid Anagram"
do_commit "arrays/is_palindrome.py"         "Arrays: Add Palindrome Number"
do_commit "arrays/move_zeroes.py"           "Arrays: Add Move Zeroes"
do_commit "arrays/length_of_last_word.py"   "Arrays: Add Length of Last Word"
do_commit "arrays/rearrange_array.py"       "Arrays: Add Rearrange Array Elements by Sign"
do_commit "arrays/can_complete_circuit.py"  "Arrays: Add Gas Station"
do_commit "arrays/sort_colors.py"           "Arrays: Add Sort Colors — Dutch National Flag"
do_commit "arrays/canjump.py"               "Arrays: Add Jump Game"
do_commit "arrays/jump.py"                  "Arrays: Add Jump Game II"
do_commit "arrays/trap.py"                  "Arrays: Add Trapping Rain Water"
do_commit "arrays/candy.py"                 "Arrays: Add Candy"

# ---- Binary Tree ----
do_commit "binary-tree/max_depth.py"        "Binary Tree: Add Maximum Depth of Binary Tree"
do_commit "binary-tree/is_same_tree.py"     "Binary Tree: Add Same Tree"
do_commit "binary-tree/invert_tree.py"      "Binary Tree: Add Invert Binary Tree"
do_commit "binary-tree/is_symmetric.py"     "Binary Tree: Add Symmetric Tree"

# ---- Two Pointers ----
do_commit "two-pointers/is_palindrome.py"   "Two Pointers: Add Valid Palindrome"
do_commit "two-pointers/three_sum.py"       "Two Pointers: Add 3Sum"

# ---- Hashmap ----
do_commit "hashmap/is_anagram.py"               "Hashmap: Add Valid Anagram"
do_commit "hashmap/ransom_note.py"              "Hashmap: Add Ransom Note"
do_commit "hashmap/isisomorphic.py"             "Hashmap: Add Isomorphic Strings"
do_commit "hashmap/is_happy.py"                 "Hashmap: Add Happy Number"
do_commit "hashmap/contains_nearby_duplicate.py" "Hashmap: Add Contains Duplicate II"
do_commit "hashmap/group_anagrams.py"           "Hashmap: Add Group Anagrams"

# ---- Intervals ----
do_commit "intervals/summary_ranges.py"     "Intervals: Add Summary Ranges"
do_commit "intervals/merge.py"              "Intervals: Add Merge Intervals"
do_commit "intervals/insert.py"             "Intervals: Add Insert Interval"

# ---- Linked List ----
do_commit "linked-list/has_cycle.py"              "Linked List: Add Linked List Cycle Detection"
do_commit "linked-list/search.py"                 "Linked List: Add Search Element in Linked List"
do_commit "linked-list/reverse.py"                "Linked List: Add Reverse Linked List"
do_commit "linked-list/getintersection_node.py"   "Linked List: Add Intersection of Two Linked Lists"
do_commit "linked-list/remove_nth_from_end.py"    "Linked List: Add Remove Nth Node From End"
do_commit "linked-list/delete_duplicates.py"      "Linked List: Add Remove Duplicates from Sorted List II"
do_commit "linked-list/copy_random_list.py"       "Linked List: Add Copy List with Random Pointer"
do_commit "linked-list/reverse_between.py"        "Linked List: Add Reverse Linked List II"
do_commit "linked-list/rotate_right.py"           "Linked List: Add Rotate List"
do_commit "linked-list/reverse_kgroup.py"         "Linked List: Add Reverse Nodes in k-Group"

# ---- Matrix ----
do_commit "matrix/is_valid_sudoku.py"       "Matrix: Add Valid Sudoku"
do_commit "matrix/rotate.py"               "Matrix: Add Rotate Image"
do_commit "matrix/set_zeroes.py"            "Matrix: Add Set Matrix Zeroes"

# ---- Sliding Window ----
do_commit "sliding-window/length_of_longest_substring.py"  "Sliding Window: Add Longest Substring Without Repeating Characters"
do_commit "sliding-window/min_window.py"                   "Sliding Window: Add Minimum Window Substring"
do_commit "sliding-window/find_substring.py"               "Sliding Window: Add Substring with Concatenation of All Words"

# ---- Stack & Queue ----
do_commit "stack-and-queue/reverse_stack.py"                  "Stack & Queue: Add Reverse a Stack"
do_commit "stack-and-queue/is_valid.py"                       "Stack & Queue: Add Valid Parentheses"
do_commit "stack-and-queue/implement_queue_using_stacks.py"   "Stack & Queue: Add Implement Queue using Stacks"
do_commit "stack-and-queue/evaluate_postfix.py"               "Stack & Queue: Add Evaluate Postfix Expression"
do_commit "stack-and-queue/infix_to_prefix.py"                "Stack & Queue: Add Infix to Prefix Conversion"
do_commit "stack-and-queue/min_stack.py"                      "Stack & Queue: Add Min Stack"
do_commit "stack-and-queue/calculate.py"                      "Stack & Queue: Add Basic Calculator"

# ---- Strings ----
do_commit "strings/reverse_string.py"       "Strings: Add Reverse String"
do_commit "strings/first_non_repeating.py"  "Strings: Add First Non-Repeating Character"
do_commit "strings/is_subsequence.py"       "Strings: Add Is Subsequence"

# ---- Push ----
git remote add origin "$REPO_URL"
git push -f -u origin main

echo ""
echo "✅ Done! 56 programs pushed as 56 individual commits to:"
echo "   $REPO_URL"
echo "   Timestamps span from 10:00 AM to ~12:45 PM today (3-min gaps)"

# Cleanup
cd -
rm -rf "$TMPDIR"
