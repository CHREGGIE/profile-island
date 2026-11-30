# Profile Island landing page: handoff for Claude Code

Owner: Greg Grinman, Sharpcom (greg@sharpcom.net)
Written: 2026-11-30

## What this is

The marketing homepage for Profile Island, a product that turns a QR code into
a full professional profile page. It is a waitlist page: the product is not
built yet.

Audience, in Greg's order: consultants and freelancers, sales and networking
pros (realtors, brokers, reps), local business owners. Greg is deliberately
aiming at business people, not creators or musicians.

## Files

- `index.html`: the whole page. One static file, inline styles, no JavaScript,
  no build step. Fonts load from Google Fonts (Bricolage Grotesque for
  headings, DM Sans for body).
- `HANDOFF.md`: this file.

Open `index.html` in a browser to see it. It was checked once at 1280px and
390px wide: no sideways scroll at either width.

## What to do

1. Stand it up in whatever framework the Profile Island app uses, or deploy it
   as a static page. Ask Greg which, and which domain.
2. Move the inline styles into the project's styling system. Every style is
   inline because the page was exported from a design tool, not because that
   is how it should ship. Keep the look identical.
3. Wire the two waitlist forms (hero and bottom). Neither submits anywhere
   today. The bottom form also collects "What best describes you?" so Greg
   learns which audience is signing up; store that value with the email.
4. Add a confirmation state after sign-up and basic validation errors.
5. Add analytics, an Open Graph image and a favicon. None exist yet.

Ask Greg before deploying, buying a domain or creating a database.

## Design tokens

| Token | Value | Used for |
|---|---|---|
| Ground | `#F1F6F5` | Page background |
| Ground, tinted | `#E2ECEA` | How it works band |
| Ink | `#0F2A3D` | Text, dark bands, phone frame |
| Ink, soft | `#2C4558` | Body copy on light ground |
| Muted | `#4A6072` | Small print |
| Accent | `#C63D14` | Primary buttons, links on hover, highlights |
| Line | `#C9D8D6`, `#DCE6E4` | Card borders, dividers |
| On dark | `#F1F6F5`, `#D5E0E2` | Headings and body on Ink |

Radius: 8px on buttons and inputs, 12px on cards. Content width: 1120px.

## Decisions Greg has made. Do not undo these.

- Name: Profile Island.
- Main action everywhere: "Join the waitlist".
- No eyebrow labels above headings. "For people who do business in person."
  sits under the main headline as a subhead.
- The hero phone shows a made-up realtor, Dana Whitlock of Harbor & Pine
  Realty, labelled "Sample profile". She is fictional; keep the label.
- Its own brand, separate from Sharpcom's look.

## Known gaps

- The copy describes features that are not built yet (enquiry alerts,
  per-code tracking, print-ready codes, phone editing). Do not launch the page
  until Greg confirms those are committed.
- No pricing, testimonials or usage numbers. None are real yet, so none are
  shown. Do not invent any.
- The name and the sample realtor's name have not been checked for trademark,
  domain or real-person conflicts.
- Dana's headshot is a "DW" monogram and her cover and listing photos are grey
  placeholder boxes. Greg may supply or generate images.
- The QR code in the hero is a decorative drawing, not a scannable code.
- "Made by Sharpcom in Brooklyn" is in the footer. Greg may remove it.
- The comparison table says "Typical link-in-bio page". It does not name a
  competitor, on purpose.

## Related work

The product itself (profile pages, admin panel, QR codes, data model) is
described in a separate handoff, `qr-profile-pages/HANDOFF.md`, written
earlier the same day. This landing page is the front door to that product.
