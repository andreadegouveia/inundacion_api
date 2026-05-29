CREATE EXTENSION IF NOT EXISTS postgis;

-- SCHEMA: inundaciones

-- DROP SCHEMA IF EXISTS inundaciones ;

CREATE SCHEMA IF NOT EXISTS inundaciones
    AUTHORIZATION postgres;

-- Table: inundaciones.refugios

-- DROP TABLE IF EXISTS inundaciones.refugios;

CREATE TABLE IF NOT EXISTS inundaciones.refugios
(
    id integer NOT NULL DEFAULT nextval('inundaciones.refugios_id_seq'::regclass),
    nombre text COLLATE pg_catalog."default" NOT NULL,
    tipo text COLLATE pg_catalog."default",
    capacidad integer,
    geom geometry(Point,25830),
    CONSTRAINT refugios_pkey PRIMARY KEY (id)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS inundaciones.refugios
    OWNER to postgres;

-- Table: inundaciones.rutas_evacuacion

-- DROP TABLE IF EXISTS inundaciones.rutas_evacuacion;

CREATE TABLE IF NOT EXISTS inundaciones.rutas_evacuacion
(
    id integer NOT NULL DEFAULT nextval('inundaciones.rutas_evacuacion_id_seq'::regclass),
    nombre text COLLATE pg_catalog."default" NOT NULL,
    tipo text COLLATE pg_catalog."default",
    estado text COLLATE pg_catalog."default",
    geom geometry(LineString,25830),
    CONSTRAINT rutas_evacuacion_pkey PRIMARY KEY (id)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS inundaciones.rutas_evacuacion
    OWNER to postgres;

-- Table: inundaciones.zonas_inundables

-- DROP TABLE IF EXISTS inundaciones.zonas_inundables;

CREATE TABLE IF NOT EXISTS inundaciones.zonas_inundables
(
    id integer NOT NULL DEFAULT nextval('inundaciones.zonas_inundables_id_seq'::regclass),
    nombre text COLLATE pg_catalog."default" NOT NULL,
    nivel_riesgo text COLLATE pg_catalog."default",
    periodo_retorno integer,
    geom geometry(Polygon,25830),
    CONSTRAINT zonas_inundables_pkey PRIMARY KEY (id)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS inundaciones.zonas_inundables
    OWNER to postgres;