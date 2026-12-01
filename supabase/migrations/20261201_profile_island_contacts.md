# profile_island contacts (applied 2026-12-01)

Applied to the Supabase project currently named "TrendWave" (ref
zjtjkdxunetenhjolpgx) as migration `profile_island_contacts`.

- Schema `profile_island` (not exposed by the API): `owner_keys`, `contacts`.
- `public.pi_add_contact(p_key, p_contact jsonb)` and
  `public.pi_recent_contacts(p_key, p_limit)`: SECURITY DEFINER, callable with
  the anon key, but every call must carry the owner key. Only its sha256 is
  stored. Retries are idempotent on `(owner, client_id)`.
- Contacts are read in the Supabase dashboard (table editor, schema
  `profile_island`) until an admin view exists.

The owner key is not in this repository. To rotate it, update
`profile_island.owner_keys.key_hash` with the sha256 hex of a new random key and
open `/scan#k=<new key>` on the phone.
