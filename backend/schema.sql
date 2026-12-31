-- Apply to a dedicated, owner-authorized Supabase project before configuring clients.
begin;
create table if not exists public.steam_web_hosts (
    owner_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
    host_id uuid not null,
    label text not null check (char_length(label) between 1 and 64),
    sharing boolean not null default false,
    steam_installed boolean not null default false,
    steam_running boolean not null default false,
    cpu_percent real check (cpu_percent between 0 and 100),
    ram_percent real check (ram_percent between 0 and 100),
    last_seen timestamptz not null default now(),
    primary key (owner_id, host_id)
);
alter table public.steam_web_hosts enable row level security;
revoke all on public.steam_web_hosts from public, anon, authenticated;
grant select, insert, update, delete on public.steam_web_hosts to authenticated;
drop policy if exists owner_select on public.steam_web_hosts;
drop policy if exists owner_insert on public.steam_web_hosts;
drop policy if exists owner_update on public.steam_web_hosts;
drop policy if exists owner_delete on public.steam_web_hosts;
create policy owner_select on public.steam_web_hosts for select to authenticated using ((select auth.uid()) = owner_id);
create policy owner_insert on public.steam_web_hosts for insert to authenticated with check ((select auth.uid()) = owner_id);
create policy owner_update on public.steam_web_hosts for update to authenticated using ((select auth.uid()) = owner_id) with check ((select auth.uid()) = owner_id);
create policy owner_delete on public.steam_web_hosts for delete to authenticated using ((select auth.uid()) = owner_id);

create or replace function public.steam_web_touch_host()
returns trigger language plpgsql set search_path = '' as $$
begin
    new.last_seen := statement_timestamp();
    return new;
end;
$$;
drop trigger if exists steam_web_touch on public.steam_web_hosts;
create trigger steam_web_touch before insert or update on public.steam_web_hosts
for each row execute function public.steam_web_touch_host();
commit;
