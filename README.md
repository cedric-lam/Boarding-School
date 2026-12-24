# Boarding School Profiles and Essays

Detailed, sourced profiles of U.S. boarding schools for an international applicant and her parents. Each profile covers the school's overview, history, culture, academics, arts, girls' sports, international admissions, honest caveats, a comparison with other schools, and interview preparation.

## Profiles

| Document | Markdown | Word | HTML (print to PDF) |
|---|---|---|---|
| The Lawrenceville School (NJ) | [profile](profiles/lawrenceville-school/lawrenceville-school-profile.md) | [.docx](profiles/lawrenceville-school/lawrenceville-school-profile.docx) | [.html](profiles/lawrenceville-school/lawrenceville-school-profile.html) |
| The Lawrenceville School (NJ): essays and parent statement | [drafts](profiles/lawrenceville-school/lawrenceville-essays-and-parent-statement.md) | [.docx](profiles/lawrenceville-school/lawrenceville-essays-and-parent-statement.docx) | [.html](profiles/lawrenceville-school/lawrenceville-essays-and-parent-statement.html) |
| Choate Rosemary Hall (CT) | [profile](profiles/choate-rosemary-hall/choate-rosemary-hall-profile.md) | [.docx](profiles/choate-rosemary-hall/choate-rosemary-hall-profile.docx) | [.html](profiles/choate-rosemary-hall/choate-rosemary-hall-profile.html) |
| Choate Rosemary Hall (CT): essays and parent statement | [drafts](profiles/choate-rosemary-hall/choate-essays-and-parent-statement.md) | [.docx](profiles/choate-rosemary-hall/choate-essays-and-parent-statement.docx) | [.html](profiles/choate-rosemary-hall/choate-essays-and-parent-statement.html) |
| The Hotchkiss School (CT) | [profile](profiles/hotchkiss-school/hotchkiss-school-profile.md) | [.docx](profiles/hotchkiss-school/hotchkiss-school-profile.docx) | [.html](profiles/hotchkiss-school/hotchkiss-school-profile.html) |
| The Hotchkiss School (CT): essays and parent statement | [drafts](profiles/hotchkiss-school/hotchkiss-essays-and-parent-statement.md) | [.docx](profiles/hotchkiss-school/hotchkiss-essays-and-parent-statement.docx) | [.html](profiles/hotchkiss-school/hotchkiss-essays-and-parent-statement.html) |
| St. Paul's School (NH) | [profile](profiles/st-pauls-school/st-pauls-school-profile.md) | [.docx](profiles/st-pauls-school/st-pauls-school-profile.docx) | [.html](profiles/st-pauls-school/st-pauls-school-profile.html) |
| St. Paul's School (NH): short answers and parent statement | [drafts](profiles/st-pauls-school/st-pauls-essays-and-parent-statement.md) | [.docx](profiles/st-pauls-school/st-pauls-essays-and-parent-statement.docx) | [.html](profiles/st-pauls-school/st-pauls-essays-and-parent-statement.html) |
| Phillips Academy Andover (MA) | [profile](profiles/phillips-academy-andover/phillips-academy-andover-profile.md) | [.docx](profiles/phillips-academy-andover/phillips-academy-andover-profile.docx) | [.html](profiles/phillips-academy-andover/phillips-academy-andover-profile.html) |
| Phillips Academy Andover (MA): essay, video response, and parent statement | [drafts](profiles/phillips-academy-andover/andover-essays-and-parent-statement.md) | [.docx](profiles/phillips-academy-andover/andover-essays-and-parent-statement.docx) | [.html](profiles/phillips-academy-andover/andover-essays-and-parent-statement.html) |
| The Webb Schools (CA) | [profile](profiles/webb-schools/webb-schools-profile.md) | [.docx](profiles/webb-schools/webb-schools-profile.docx) | [.html](profiles/webb-schools/webb-schools-profile.html) |
| The Webb Schools (CA): short answers and parent statement | [drafts](profiles/webb-schools/webb-essays-and-parent-statement.md) | [.docx](profiles/webb-schools/webb-essays-and-parent-statement.docx) | [.html](profiles/webb-schools/webb-essays-and-parent-statement.html) |
| Deerfield Academy (MA) | [profile](profiles/deerfield-academy/deerfield-academy-profile.md) | [.docx](profiles/deerfield-academy/deerfield-academy-profile.docx) | [.html](profiles/deerfield-academy/deerfield-academy-profile.html) |
| Deerfield Academy (MA): essays and parent statement | [drafts](profiles/deerfield-academy/deerfield-essays-and-parent-statement.md) | [.docx](profiles/deerfield-academy/deerfield-essays-and-parent-statement.docx) | [.html](profiles/deerfield-academy/deerfield-essays-and-parent-statement.html) |

Figures from aggregators vary by source and year, so confirm them with each school.

## Building the Word and HTML versions

The Markdown file is the source. The builders use only the Python standard library.

```
python3 tools/build_docx.py profiles/<school>/<school>-profile.md profiles/<school>/<school>-profile.docx
python3 tools/build_html.py profiles/<school>/<school>-profile.md profiles/<school>/<school>-profile.html
```

To make a PDF, open the HTML file in a browser and print it to PDF.
