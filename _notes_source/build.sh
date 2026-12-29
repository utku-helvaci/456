#!/usr/bin/env bash
# Builds the lecture notes and copies each PDF into its topic folder, makes the two PDFs with
# all final topics and all midterm topics, then redraws the website.
# Usage:  ./build.sh                    (all topics)
#         ./build.sh 12_aes             (one topic)
# Needs pdflatex (TeX Live), python3 with pycryptodome, sympy, PyMuPDF and Pillow.
# Temporary files go to a temp dir, not into the topic folders. The PDFs are built side by side, one per processor core.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1     # fixed date: the same text gives the same PDF file
BUILD="${BUILD_DIR:-$(mktemp -d)}"
mkdir -p "$BUILD"
declare -A DEST                 # 12_aes -> 12_AES, from the list TOPICS in data.py
while IFS=$'\t' read -r name folder; do DEST[$name]="$folder"; done < <(python3 -c 'import data; [print(t[0], t[1], sep="\t") for t in data.TOPICS]')

python3 make_figures.py         # writes gen/*.tex (all step pictures and tables)
python3 check_answers.py        # every number is calculated a second time in another way; stops here if one is different

latex() {                       # latex NAME: three passes, the PDF lands in $BUILD
  for pass in 1 2 3; do
    if ! pdflatex -interaction=nonstopmode -halt-on-error -output-directory "$BUILD" "$1.tex" > "$BUILD/$1.stdout" 2>&1; then
      echo "FAILED: $1 (pass $pass) -- see $BUILD/$1.log"; grep -m5 -A3 '^!' "$BUILD/$1.log" || true; exit 1
    fi
  done
  grep -E '^(Overfull|LaTeX Warning: .*undefined)' "$BUILD/$1.log" | sed "s/^/    note: $1: /" || true
}
pages() { pdfinfo "$1" | awk '/^Pages:/{print $2}'; }

names=("$@")
[ ${#names[@]} -eq 0 ] && names=("${!DEST[@]}")
for i in "${!names[@]}"; do names[i]="$(basename "${names[i]%.tex}")"; done
readarray -t names < <(printf '%s\n' "${names[@]}" | sort)
for name in "${names[@]}"; do : "${DEST[$name]:?unknown topic $name}"; done

# all_final, all_midterm = all topics of one exam in one PDF, with a contents list and the list of exam questions.
# cards = the small pictures on the home page.
rm -f "$BUILD/failed"
for name in all_final all_midterm cards "${names[@]}"; do
  while (( $(jobs -rp | wc -l) >= $(nproc) )); do sleep 1; done
  ( latex "$name" ) || touch "$BUILD/failed" &
done
wait
if [ -e "$BUILD/failed" ]; then echo "Stopped: no PDF was changed."; exit 1; fi

for name in "${names[@]}"; do
  dest="${DEST[$name]}"; mkdir -p "../$dest"
  cp "$BUILD/$name.pdf" "../$dest/${dest}_Lecture_Notes.pdf"
  echo "OK  $name -> $dest/${dest}_Lecture_Notes.pdf ($(pages "$BUILD/$name.pdf") pages)"
done
for kind in Final Midterm; do
  cp "$BUILD/all_${kind,,}.pdf" "../00_Course_Info/CMPE455_All_${kind}_Topics_Lecture_Notes.pdf"
  echo "OK  all_${kind,,} -> 00_Course_Info/CMPE455_All_${kind}_Topics_Lecture_Notes.pdf ($(pages "$BUILD/all_${kind,,}.pdf") pages)"
done
cp "$BUILD/cards.pdf" gen/cards.pdf

# The website (index.html and notes/) shows the PDFs as pictures: redraw the ones just built.
python3 make_site.py "${names[@]}"
