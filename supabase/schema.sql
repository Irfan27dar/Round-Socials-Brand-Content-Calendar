-- Round Social content calendar: shared status, edits, comments, team names and artwork uploads.
-- Only signed-in team members can read or write. Public sign-ups stay off: the owner invites each teammate
-- (Supabase dashboard > Authentication > Users > Invite user).

create table if not exists public.cal_posts (
  key text primary key,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
create table if not exists public.cal_edits (
  key text primary key,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
create table if not exists public.cal_comments (
  id uuid primary key default gen_random_uuid(),
  post text not null,
  author uuid references auth.users(id) on delete set null default auth.uid(),
  text text not null check (char_length(text) between 1 and 2000),
  created_at timestamptz not null default now()
);
create index if not exists cal_comments_post_idx on public.cal_comments(post);
create index if not exists cal_comments_author_idx on public.cal_comments(author);
create table if not exists public.cal_profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  name text not null default ''
);

-- a profile row for every team member, named from the invite (or the part of the email before @)
create or replace function public.cal_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.cal_profiles(id, name)
  values (new.id, coalesce(nullif(new.raw_user_meta_data->>'name',''), split_part(new.email,'@',1)))
  on conflict (id) do nothing;
  return new;
end $$;
revoke execute on function public.cal_new_user() from public, anon, authenticated;
drop trigger if exists cal_on_auth_user_created on auth.users;
create trigger cal_on_auth_user_created after insert on auth.users
  for each row execute function public.cal_new_user();
insert into public.cal_profiles(id, name)
  select id, split_part(email,'@',1) from auth.users on conflict (id) do nothing;

alter table public.cal_posts enable row level security;
alter table public.cal_edits enable row level security;
alter table public.cal_comments enable row level security;
alter table public.cal_profiles enable row level security;

create policy "team reads posts" on public.cal_posts for select to authenticated using (true);
create policy "team writes posts" on public.cal_posts for insert to authenticated with check (true);
create policy "team updates posts" on public.cal_posts for update to authenticated using (true) with check (true);
create policy "team deletes posts" on public.cal_posts for delete to authenticated using (true);

create policy "team reads edits" on public.cal_edits for select to authenticated using (true);
create policy "team writes edits" on public.cal_edits for insert to authenticated with check (true);
create policy "team updates edits" on public.cal_edits for update to authenticated using (true) with check (true);
create policy "team deletes edits" on public.cal_edits for delete to authenticated using (true);

create policy "team reads comments" on public.cal_comments for select to authenticated using (true);
create policy "write own comments" on public.cal_comments for insert to authenticated with check (author = (select auth.uid()));
create policy "delete own comments" on public.cal_comments for delete to authenticated using (author = (select auth.uid()));

create policy "team reads names" on public.cal_profiles for select to authenticated using (true);
create policy "edit own name" on public.cal_profiles for update to authenticated using (id = (select auth.uid())) with check (id = (select auth.uid()));

-- live updates
alter publication supabase_realtime add table public.cal_posts, public.cal_edits, public.cal_comments;

-- artwork uploads: public links (like the tiles already on GitHub), only team members can upload
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('calendar', 'calendar', true, 52428800, array['image/jpeg','image/png','image/webp','video/mp4','video/quicktime'])
on conflict (id) do nothing;
create policy "team uploads artwork" on storage.objects for insert to authenticated with check (bucket_id = 'calendar');

-- table access: signed-out visitors get nothing; RLS above decides what signed-in team members can do
revoke all on public.cal_posts, public.cal_edits, public.cal_comments, public.cal_profiles from anon;
revoke truncate, references, trigger on public.cal_posts, public.cal_edits, public.cal_comments, public.cal_profiles from authenticated;
grant select, insert, update, delete on public.cal_posts, public.cal_edits to authenticated;
grant select, insert, delete on public.cal_comments to authenticated;
grant select, update (name) on public.cal_profiles to authenticated;

-- invited people only: a self-made account (sign-up) is never a team member, even if sign-ups get switched on
create or replace function public.cal_is_member(uid uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists(select 1 from auth.users u where u.id = uid and u.invited_at is not null and u.deleted_at is null and (u.banned_until is null or u.banned_until < now()));
$$;
revoke execute on function public.cal_is_member(uuid) from public, anon;
grant execute on function public.cal_is_member(uuid) to authenticated;
-- every policy above is then re-created with (select public.cal_is_member(auth.uid())) added to its check;
-- cal_profiles rows are only visible for members; artwork upload also requires membership.
-- (applied as migration content_calendar_invited_only)
