-- Cockpit Projets — base D1 "cockpit-db". Rejouable (IF NOT EXISTS).

CREATE TABLE IF NOT EXISTS projects (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, icon TEXT DEFAULT '', color TEXT DEFAULT '#33587A',
  description TEXT DEFAULT '', repo TEXT DEFAULT '', live_url TEXT DEFAULT '', position REAL DEFAULT 0,
  hidden INTEGER DEFAULT 0, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);

-- Axes de travail (produit, marketing, vente, stratégie… et tout nouvel axe). project_id NULL = axe commun.
CREATE TABLE IF NOT EXISTS axes (
  id TEXT PRIMARY KEY, label TEXT NOT NULL, project_id TEXT, position REAL DEFAULT 0
);

-- Un objectif par projet et par horizon (court | moyen | long).
CREATE TABLE IF NOT EXISTS goals (
  project_id TEXT NOT NULL, horizon TEXT NOT NULL, objective TEXT NOT NULL, updated_at TEXT NOT NULL,
  PRIMARY KEY (project_id, horizon)
);

-- Étapes. status : todo | doing | done | archived.
CREATE TABLE IF NOT EXISTS steps (
  id TEXT PRIMARY KEY, project_id TEXT NOT NULL, horizon TEXT NOT NULL, axis TEXT DEFAULT '',
  title TEXT NOT NULL, detail TEXT DEFAULT '', status TEXT NOT NULL DEFAULT 'todo', position REAL DEFAULT 0,
  ref TEXT DEFAULT '', source TEXT DEFAULT 'claude', created_at TEXT NOT NULL, updated_at TEXT NOT NULL, done_at TEXT DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_steps_project ON steps(project_id);

-- Livrables : artefacts, articles, documents. kind : artefact | article | doc.
CREATE TABLE IF NOT EXISTS deliverables (
  id TEXT PRIMARY KEY, project_id TEXT NOT NULL, kind TEXT DEFAULT 'artefact', title TEXT NOT NULL,
  url TEXT DEFAULT '', note TEXT DEFAULT '', created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_deliv_project ON deliverables(project_id);

-- Idées écrites par Hari. status : new | triaged.
CREATE TABLE IF NOT EXISTS ideas (
  id TEXT PRIMARY KEY, project_id TEXT NOT NULL, text TEXT NOT NULL, status TEXT DEFAULT 'new',
  claude_note TEXT DEFAULT '', created_at TEXT NOT NULL
);

-- Plan pas-à-pas d'une étape, groupé en sections. status : todo | done.
CREATE TABLE IF NOT EXISTS substeps (
  id TEXT PRIMARY KEY, step_id TEXT NOT NULL, section TEXT DEFAULT '', title TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'todo', position REAL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_substeps_step ON substeps(step_id);

-- Registre des skills (la « carte » que le dispatch consulte). scope : compte | projet | machine.
-- status : draft | valide (process validé par Hari).
CREATE TABLE IF NOT EXISTS skills (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, scope TEXT DEFAULT 'projet', location TEXT DEFAULT '',
  when_to_use TEXT DEFAULT '', keywords TEXT DEFAULT '', process TEXT DEFAULT '',
  status TEXT NOT NULL DEFAULT 'draft', position REAL DEFAULT 0
);

-- Tâches lancées depuis la vue « Lancer ». status : new | routed | launched | done.
CREATE TABLE IF NOT EXISTS tasks (
  id TEXT PRIMARY KEY, text TEXT NOT NULL, project_id TEXT DEFAULT '', skill_id TEXT DEFAULT '',
  brief TEXT DEFAULT '', status TEXT NOT NULL DEFAULT 'new', claude_note TEXT DEFAULT '', created_at TEXT NOT NULL
);

-- Parking : idées et choses à faire dites par Hari, hors projets (les projets montrent le travail). status : todo | done | archived.
CREATE TABLE IF NOT EXISTS parking (
  id TEXT PRIMARY KEY, project_id TEXT NOT NULL DEFAULT 'unclassified', text TEXT NOT NULL, plan TEXT DEFAULT '',
  status TEXT NOT NULL DEFAULT 'todo', created_at TEXT NOT NULL, done_at TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
