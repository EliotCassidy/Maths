set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
cat preamble.tex > "$d/report.tex"
pandoc --from markdown+tex_math_dollars+tex_math_single_backslash --to latex --wrap=none report.md >> "$d/report.tex"
printf '\n\\end{document}\n' >> "$d/report.tex"
echo "$d"
tectonic --only-cached --keep-logs "$d/report.tex"
cp "$d/report.pdf" report.pdf
