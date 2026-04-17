
create table users (
    id uuid primary key,
    name text
);

create table plots (
    id uuid primary key,
    user_id uuid,
    geojson jsonb,
    area numeric,
    land_type text
);

create table carbon_estimates (
    id uuid primary key,
    plot_id uuid,
    carbon numeric,
    created_at timestamp default now()
);

create table wallet (
    user_id uuid,
    balance numeric
);
