# QR profile pages: handoff for Claude Code

Owner: Greg Grinman, Sharpcom (greg@sharpcom.net)
Written: 2026-11-30

## What this is

A link-in-bio style product reached by QR code. A visitor scans, lands on a
mobile page, and sees a person's or business's links plus richer content than
a plain link list: bio, services, gallery, case studies, a save-contact button
and a lead form.

It is for Greg first, then his clients. Each client gets their own page and
their own QR codes, and content is edited through an admin panel.

## Where things stand

| Item | State |
|---|---|
| Greg's own page | Built as a static page in `site/`. Not deployed anywhere public. |
| Personal profile layout | Designed. `site/index.html` is the working version of it. |
| Business profile layout | Designed as a mockup only. Described below; no code yet. |
| Admin panel, database, QR generation, analytics | Not started. |

Nothing has been deployed, no domain is chosen, and no database exists yet.

## Files in this folder

- `site/index.html`: Greg's page. One self-contained file, no build step, no
  framework. Fonts load from Google Fonts.
- `site/cover.jpg`: Greg's cover image (800x200).
- `site/greg-grinman.vcf`: contact card behind the "Save contact" button.
- `HANDOFF.md`: this file.

## Phase 1: get Greg's page live

Goal: a public URL Greg can put on a QR code this week.

1. Deploy `site/` as a static site on Greg's Vercel account. Ask Greg before
   deploying, and ask which domain to use (see open questions).
2. Confirm `greg-grinman.vcf` is served as `text/vcard` so iOS and Android
   open it as a contact. Add a header rule in `vercel.json` if needed.
3. Generate the QR code against a short redirect path Greg controls (for
   example `/c/card`), never against the final page URL. The printed code must
   keep working if the page moves.
4. Export the QR as SVG and high-resolution PNG, with the short readable link
   printed underneath.

Known gaps on Greg's page, all waiting on Greg:

- No headshot. The page shows a "GG" monogram.
- No phone number on the page or in the contact card.
- Under 5'10 role reads "Dec 2017 – present". Greg may want an end date.
- No gallery or case-study sections, because there was no real content for
  them. Add them when Greg supplies photos and write-ups.
- The contact form opens a pre-filled draft in the visitor's email app. It
  does not store leads. Replace it in phase 2.
- Content was written from Greg's known career history, not read from his
  LinkedIn profile (it was behind a sign-in wall). Greg should check it.

Decisions Greg has made about his page. Do not undo these:

- The About leads with AI, software design and product management.
- Links are sharpcom.net and LinkedIn only. The portfolio link was removed.
- Only "Brooklyn, NY" is public. Never publish his street address.
- About sections are three concise sentences.

## Phase 2: the multi-client system

### Recommended stack

This is a recommendation, not something Greg has approved:

- Next.js on Vercel, since Greg already hosts there.
- Supabase for Postgres, auth and image storage, since Greg already uses it.
- One app serving every client page from a path or subdomain per client.

Check the current Next.js, Vercel and Supabase docs before scaffolding; do not
rely on remembered APIs.

### Data model (starting point)

- `accounts`: a client. Name, plan, status (active or paused).
- `users`: people who can log in, each tied to one or more accounts.
- `pages`: one profile page. Belongs to an account. Slug, layout
  (`personal` or `business`), theme tokens, published flag.
- `blocks`: ordered sections on a page. Type plus a JSON payload. Types:
  header, actions, links, pinned offer, about, featured, experience, services,
  gallery, case studies, video, reviews, lead form.
- `qr_codes`: one row per printed placement (business card, window, flyer).
  Short code, label, target page, optional override URL.
- `scans`: one row per QR hit. QR code id, timestamp, coarse location, device
  type, referrer.
- `link_clicks`: one row per outbound click. Page, block, link, timestamp.
- `leads`: form submissions. Page, QR code if known, name, email, message,
  marketing opt-in flag.

Row-level security: a user reads and writes only rows under their own
accounts. Greg's agency role sees all accounts.

### Features, in build order

1. Public page rendering from blocks, both layouts, fast on a weak signal.
   Name, photo and buttons must paint before the gallery loads.
2. QR codes per placement, with redirect, scan logging and a print-ready
   export.
3. Admin panel that works well on a phone: edit blocks, reorder, toggle
   sections, upload images.
4. Lead capture to the database, with an instant email or text alert to the
   page owner.
5. Analytics view: scans per QR code, top links, leads, over time. CSV export.
6. Save-contact vCard generated from page data.
7. UTM tagging on outbound links and optional ad pixels per page.
8. Scheduled content: a pinned offer or banner with start and end dates.
9. Sync leads to the client's email tool (Klaviyo first).
10. Weekly digest email to the page owner.

Later, only if Greg asks: AI-drafted page from a pasted website or LinkedIn
URL, templates per business type, NFC cards, wallet passes, a reviews block,
a language toggle with right-to-left support, Shopify product block, client
billing.

Left out on purpose: built-in checkout (link out to Shopify), comments,
follower counts, feeds, and anything that makes a visitor create an account.

### The two layouts

**Personal profile.** See `site/index.html`. Cover image, overlapping round
photo, name, headline, location, two buttons (Save contact, Message), a row of
contact icons, then stacked sections: About, Featured, Experience, Services,
Gallery, Case studies, lead form. Greg described it as "like a LinkedIn
profile". Borrow that structure only, not LinkedIn's colours or branding.

**Business profile.** For agencies and businesses, typically reached from an
Instagram link. Image-led and editorial: a tall full-bleed hero photo with the
business name set large over it, a short "we" voice intro, Book a call as the
main button with Save contact beside it, contact icons, a pinned offer, a
video block, a horizontally scrolling gallery, numbered case studies, a
two-column services list, links, and a lead form with underlined fields.

Each client page needs its own brand colours, fonts and imagery. Treat the
styling in `site/index.html` as Greg's theme, not the product's theme.

## Open questions for Greg

1. Which domain or subdomain do the pages live on?
2. Is the recommended stack acceptable?
3. Path per client (`domain/client`) or subdomain per client?
4. Will clients log in themselves, or will Greg edit every page at first?
5. Who is the first client after Greg?

## Working rules

- Ask Greg before deploying, buying a domain, creating a database or project,
  or sending anything on his behalf.
- Give direct, critical feedback. Greg does not want reflexive praise.
- Use real content. Leave a section out before filling it with placeholder
  text.
