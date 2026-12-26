---
name: sla-cv-maker
description: Tailor the user's own Word CV to a job description, role or topic as a two-page .docx, and optionally build a matching interactive web page. Use when the user pastes a job description or asks to tailor, curate or rewrite their CV or resume.
---

# CV Maker

By SuccessLabs Academy. Works with any person's CV, in any profession.

Use when the user gives a job description, role title or topic and asks for a CV. Output:

1. One tailored, two-page `.docx`, made by editing the user's own CV in place so their design survives.
2. If the user wants it, an interactive web page (one HTML file) with the same content.

## 1. Inputs

- **Master CV (`.docx`), required.** Use the file attached in the conversation. If none is attached, ask for it.
- **Target role, topic or job description, required.** If only a title is given, infer the focus areas and say what you assumed.
- **Years of experience, optional.** Use the user's number. If it does not match the dates on the CV, say so in one line at delivery.
- **Lens, optional.** The angle to take on every role, such as architect, people leader, hands-on specialist or career changer. If none is given, take it from the target role.

## 2. Content rules

- Keep every employer, job title, date, client, qualification, certification and membership from the master CV. Reorder and add emphasis, but do not distort.
- Use only the user's own facts. Never invent employers, clients, metrics, percentages, tools or certifications.
- Keep the master CV's section order. Add a section only if the user asks.
- If the master CV is too long for two pages, ask before removing any role.

## 3. Tailoring rules

1. **Title line:** `<Seniority> <Role> - <Topic keywords>`, two lines at most.
2. **Topic first:** put the job's main skills first in the summary, first in the competencies, and in the first one or two bullets of each role. Keep other skills lower down.
3. **Keywords:** use the job description's own terms so applicant tracking systems can match them, but only where the user's history supports them.
4. **Lens:** add bullets that show the chosen angle, again only where the history supports it.
5. **Weak matches:** where the job asks for something the history only loosely supports, describe the related work modestly. List those bullets for the user to verify.
6. **Bullets:** start with an action verb, one idea each, bold the key terms.
7. **Length:** exactly two pages, with page 2 about 80 percent full or more. If it overflows, shorten the summary and competencies first. If it is short, add relevant bullets drawn from the user's history. If the history is too thin for two pages, such as for a fresher, deliver one full page.

## 4. Build the Word file

Edit the original file. Do not recreate it, because banners, photos and grouped drawings are easily lost.

1. Work on a copy. Unzip it and read `word/document.xml`.
2. Change the title text. If it sits in a drawing, it may appear twice, in `mc:Choice` and `mc:Fallback`. Change both. Escape `&` as `&amp;`.
3. Replace the body text from the summary heading onward. Keep the final `<w:sectPr>`.
4. Copy the paragraph and run formatting already used in the file for headings, date lines and bullets. Set `keepNext` on headings so none is left alone at the bottom of a page.
5. If bullets are pictures and look too large, replace them in `word/numbering.xml` with a text bullet (U+2022) and remove `lvlPicBulletId`.
6. Zip it again, convert it to PDF, check the page count, and look at every page.
7. Name it `<First>_<Last>_<Role>_CV.docx`.

If the environment cannot run code, give the tailored text section by section for the user to paste into their CV.

## 5. Optional web page

Build this only if the user wants it.

1. Generate one self-contained HTML file from the final `.docx`, so the two always match.
2. Include a header with name and role, key facts taken from the CV, skill filters, search, expandable roles, light and dark themes, and a Save as PDF button.
3. **Privacy:** leave out phone, email, home address and client names unless the user says to include them.
4. Test the filters, search, theme and a 390 px phone width. There should be no sideways scrolling and no console errors.
5. Publish only where the user tells you to, such as their own GitHub Pages site, and after they agree. Open the live link before handing it over.

## 6. Delivery

Send the `.docx`, and the page if one was made. In three or four lines, say:

- what changed and what now leads the CV
- which bullets to verify before sending
- any gap between stated years and dates

## 7. Common mistakes

- Rebuilding the CV from scratch and losing its design or photo.
- Changing only one copy of a title inside a drawing.
- Inventing numbers or certifications to match the job.
- Dropping roles or clients to save space without asking.
- Ending on a third page or a nearly empty second page.
- Putting contact details or client names on a public page.

## How to use this file

1. Add this `SKILL.md` as a skill in Claude, or paste its text at the start of a chat.
2. Attach your CV as a Word file.
3. Paste the job description and write: "Tailor my CV for this role."
