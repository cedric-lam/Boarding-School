# Boarding School Profiles and Essays

Detailed, sourced profiles of U.S. boarding schools for an international applicant and her parents. Each profile covers the school's overview, history, culture, academics, arts, girls' sports, international admissions, honest caveats, a comparison with other schools, and interview preparation.

## Profiles

| School | Markdown | Word | HTML (print to PDF) |
|---|---|---|---|
| The Lawrenceville School (NJ) | [profile](profiles/lawrenceville-school/lawrenceville-school-profile.md) | [.docx](profiles/lawrenceville-school/lawrenceville-school-profile.docx) | [.html](profiles/lawrenceville-school/lawrenceville-school-profile.html) |

Figures from aggregators vary by source and year, so confirm them with each school.

## Building the Word and HTML versions

The Markdown file is the source. The builders use only the Python standard library.

```
python3 tools/build_docx.py profiles/<school>/<school>-profile.md profiles/<school>/<school>-profile.docx
python3 tools/build_html.py profiles/<school>/<school>-profile.md profiles/<school>/<school>-profile.html
```

To make a PDF, open the HTML file in a browser and print it to PDF.
