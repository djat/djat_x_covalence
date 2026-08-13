#!/usr/bin/env python3
"""Generate shared substrate pathways and 18 use-case Application Playbook crystals from applications/INDEX.yaml."""
from __future__ import annotations

import pathlib
import textwrap

try:
    import yaml
except ImportError:
    raise SystemExit("PyYAML required")

ROOT = pathlib.Path(__file__).resolve().parents[2]
INDEX_PATH = ROOT / "applications/INDEX.yaml"
SHARED = ROOT / "applications/_shared"


def clean_md(text: str) -> str:
    lines = text.splitlines()
    nonempty = [ln for ln in lines if ln.strip()]
    if not nonempty:
        return text if text.endswith("\n") else text + "\n"
    spaced = [len(ln) - len(ln.lstrip(" ")) for ln in nonempty if ln.startswith(" ")]
    if not spaced:
        body = "\n".join(lines).strip() + "\n"
        return body
    m = min(spaced)
    out = [(ln[m:] if ln.startswith(" " * m) else ln) for ln in lines]
    return "\n".join(out).strip() + "\n"


def dump(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".md":
        text = clean_md(text)
    path.write_text(text if text.endswith("\n") else text + "\n")


def pathway_yaml(
    template_id: str,
    display: str,
    description: str,
    agents: list[str],
    steps: list[dict],
    *,
    inputs: dict | None = None,
    outputs: dict | None = None,
    compose: list[str] | None = None,
    autonomy: str = "A2",
    boundary: str = "deterministic",
    narrative: str = "chapter:1",
) -> str:
    domain, rest = template_id.split(".", 1)
    # CapTable.Round.Configure@v1 -> subdomain Round, action Configure
    body = rest.replace("@v1", "")
    parts = body.split(".")
    if len(parts) == 1:
        subdomain, action = parts[0], parts[0]
    else:
        action = parts[-1]
        subdomain = ".".join(parts[:-1])
    lines = [
        f"# pathway: {template_id}",
        f"# bound_agents: [{', '.join(agents)}]",
        f"# requires_appendix_F: [{', '.join(agents)}]",
        f"# narrative_anchor: {narrative}",
        "",
        f"domain: {domain}",
        f"subdomain: {subdomain}",
        f"action: {action}",
        "version: 1",
        f'display_name: "{display}"',
        "description: |",
        f"  {description}",
        f"autonomy_band: {autonomy}",
        f"boundary_class: {boundary}",
    ]
    if inputs:
        lines.append("input_contract:")
        for k, v in inputs.items():
            lines.append(f"  {k}: {v}")
    if outputs:
        lines.append("output_contract:")
        for k, v in outputs.items():
            lines.append(f"  {k}: {v}")
    if compose:
        lines.append("compose:")
        for c in compose:
            lines.append(f"  - {c}")
    lines.append("steps:")
    for i, step in enumerate(steps, 1):
        lines.append(f"  - agent_id: {step['agent']}")
        lines.append(f"    order: {i}")
        lines.append(f"    skill: {step['skill']}")
        if step.get("config"):
            lines.append("    config:")
            for k, v in step["config"].items():
                lines.append(f"      {k}: {v}")
        if step.get("expected"):
            lines.append(f'    expected_output: "{step["expected"]}"')
    lines.append('tags: ["covalence", "playbook"]')
    return "\n".join(lines) + "\n"


SHARED_PATHWAYS = [
    dict(
        id="Covalence.Identity.Register@v1",
        display="Register a local user",
        description="Create a user row and mint a session. Passwords hashed (PBKDF2 or argon2id).",
        agents=["auth", "persist"],
        inputs={"email": "string", "password": "string"},
        outputs={"user_id": "string", "session_id": "string"},
        steps=[
            {"agent": "auth", "skill": "register", "config": {"email": "{{input.email}}"}},
            {"agent": "persist", "skill": "insert", "config": {"table": "users"}},
        ],
        narrative="chapter:5",
    ),
    dict(
        id="Covalence.Identity.Login@v1",
        display="Log in",
        description="Verify credentials and mint an HTTP-only session cookie.",
        agents=["auth", "persist"],
        inputs={"email": "string", "password": "string"},
        outputs={"session_id": "string"},
        steps=[{"agent": "auth", "skill": "login", "config": {}}],
        narrative="chapter:5",
    ),
    dict(
        id="Covalence.Identity.Logout@v1",
        display="Log out",
        description="Invalidate the active session.",
        agents=["auth"],
        steps=[{"agent": "auth", "skill": "logout", "config": {}}],
        narrative="chapter:5",
    ),
    dict(
        id="Covalence.Identity.DidBind@v1",
        display="Bind a DID to the local user",
        description="Attach did:key (or local-stub) to the user for Aqua genesis.",
        agents=["attestation", "persist"],
        inputs={"user_id": "string", "did": "string"},
        outputs={"did": "string"},
        steps=[{"agent": "attestation", "skill": "bind_did", "config": {}}],
        narrative="chapter:5",
        autonomy="A0",
    ),
    dict(
        id="Covalence.CoTable.Roster.Upsert@v1",
        display="Upsert a CoTable roster row",
        description="Add or update a stakeholder without writing private compensation.",
        agents=["cotable", "persist"],
        inputs={"party_id": "string", "roles": "list", "entity_id": "string"},
        outputs={"roster_digest": "string"},
        steps=[{"agent": "cotable", "skill": "upsert_roster", "config": {"table": "roster"}}],
        narrative="chapter:6",
    ),
    dict(
        id="Covalence.CoTable.Tranche.Configure@v1",
        display="Configure seven-tranche weights",
        description="Set CoTable tranche weights that MUST sum to 100%.",
        agents=["cotable"],
        inputs={"weights": "object"},
        outputs={"tranche_digest": "string"},
        steps=[{"agent": "cotable", "skill": "configure_tranches", "config": {"must_sum_pct": "100"}}],
        narrative="chapter:6",
        autonomy="A0",
    ),
    dict(
        id="Covalence.CoTable.Waterfall.Project@v1",
        display="Project the CoTable waterfall",
        description="Deterministic projection of distribution given roster, tranches, and optional CCDP weights.",
        agents=["cotable", "ccdp_valuation"],
        inputs={"roster_digest": "string", "tranche_digest": "string", "ccdp_weights": "object"},
        outputs={"projection": "json", "projection_digest": "string"},
        steps=[{"agent": "cotable", "skill": "project_waterfall", "config": {}}],
        narrative="chapter:6",
    ),
    dict(
        id="Covalence.CoTable.Holder.View@v1",
        display="Holder view of own position",
        description="Derived-only view of the caller's grants. MUST NOT leak other holders.",
        agents=["cotable", "privacy"],
        inputs={"holder_id": "string"},
        outputs={"position": "json"},
        steps=[
            {"agent": "cotable", "skill": "holder_view", "config": {}},
            {"agent": "privacy", "skill": "assert_derived_only", "config": {}},
        ],
        narrative="chapter:6",
    ),
    dict(
        id="Covalence.Interface.Page.Home@v1",
        display="Home page",
        description="Dashboard: recent runs, suggested pathways, identity, peering inbox.",
        agents=["session", "application", "pathway"],
        steps=[
            {"agent": "session", "skill": "ensure", "config": {}},
            {"agent": "application", "skill": "render_page", "config": {"route": "/"}},
        ],
        narrative="chapter:1",
    ),
    dict(
        id="Covalence.Interface.Page.Workbench@v1",
        display="Domain workbench",
        description="Primary work surface for the bound playbook's domain object.",
        agents=["session", "application"],
        steps=[{"agent": "application", "skill": "render_page", "config": {"route": "/workbench"}}],
        narrative="chapter:2",
    ),
    dict(
        id="Covalence.Interface.Page.Mechanisms@v1",
        display="Mechanisms tab — search and combinability",
        description="Search the Mechanism Institute palette; compose purpose recipes; bind to this playbook.",
        agents=["session", "application", "mechanism_palette", "pathway"],
        steps=[
            {"agent": "application", "skill": "render_page", "config": {"route": "/mechanisms"}},
            {
                "agent": "pathway",
                "skill": "invoke",
                "config": {"template": "Covalence.Mechanism.Search@v1"},
            },
        ],
        narrative="chapter:3",
    ),
    dict(
        id="Covalence.Interface.Page.RunViewer@v1",
        display="Pathway run viewer",
        description="Replay a PathwayRun from the ledger.",
        agents=["session", "application"],
        inputs={"run_id": "string"},
        steps=[{"agent": "application", "skill": "render_page", "config": {"route": "/runs/:id"}}],
        narrative="chapter:4",
    ),
    dict(
        id="Covalence.Interface.Page.Picker@v1",
        display="Pathway picker",
        description="Discover pathways beyond the suggested list.",
        agents=["session", "application", "pathway"],
        steps=[{"agent": "application", "skill": "render_page", "config": {"route": "/picker"}}],
        narrative="chapter:4",
    ),
    dict(
        id="Covalence.Interface.Page.Settings@v1",
        display="Settings",
        description="Identity, substrate choice, export, logout.",
        agents=["session", "application"],
        steps=[{"agent": "application", "skill": "render_page", "config": {"route": "/settings"}}],
        narrative="chapter:4",
    ),
    dict(
        id="Covalence.Mechanism.Search@v1",
        display="Search Mechanism Institute palette",
        description="Match slug, name, alias, MI function, Artlery pillar, CoTable tranche, and bound book_ids. No MI prose copied.",
        agents=["mechanism_palette"],
        inputs={"query": "string", "filters": "object", "book_id": "string"},
        outputs={"hits": "list", "total": "int"},
        steps=[{"agent": "mechanism_palette", "skill": "search", "config": {"index": "applications/INDEX.yaml"}}],
        narrative="chapter:3",
    ),
    dict(
        id="Covalence.Mechanism.Compose@v1",
        display="Compose a purpose-specific mechanism_set",
        description="Check compatibility, applicable_contexts, and anti_patterns; emit mechanism_set digest.",
        agents=["mechanism_palette", "privacy"],
        inputs={"recipe_id": "string", "mechanism_set": "list", "book_id": "string"},
        outputs={"mechanism_set_digest": "string", "refused": "bool"},
        compose=["Artlery.Ownership.DynamicMechanism@v1"],
        steps=[
            {"agent": "mechanism_palette", "skill": "compose", "config": {"refuse_misapplication": "true"}},
            {"agent": "privacy", "skill": "assert_no_private_rates", "config": {}},
        ],
        narrative="chapter:3",
    ),
    dict(
        id="Covalence.Mechanism.BindPlaybook@v1",
        display="Bind mechanisms to a playbook",
        description="Record this book's bound slugs and compose recipe in the build manifest.",
        agents=["mechanism_palette", "attestation"],
        inputs={"book_id": "string", "mechanism_slugs": "list", "recipe_id": "string"},
        outputs={"binding_digest": "string"},
        steps=[{"agent": "mechanism_palette", "skill": "bind_playbook", "config": {}}],
        narrative="chapter:3",
    ),
    dict(
        id="Covalence.Mechanism.Explain@v1",
        display="Explain a mechanism binding",
        description="Derived explanation of why a slug is bound — Covalence/Artlery fields only, no MI prose.",
        agents=["mechanism_palette"],
        inputs={"slug": "string", "book_id": "string"},
        outputs={"explanation": "json"},
        steps=[{"agent": "mechanism_palette", "skill": "explain", "config": {}}],
        narrative="chapter:3",
        boundary="synthesis",
    ),
    dict(
        id="Covalence.Test.Backend.Suite@v1",
        display="Backend test suite",
        description="Run backend tests; one expected, one edge, one failure per domain pathway.",
        agents=["test_runner"],
        outputs={"report_path": "string"},
        steps=[{"agent": "test_runner", "skill": "backend", "config": {"out": "artifacts/backend-test-results.json"}}],
        narrative="chapter:8",
    ),
    dict(
        id="Covalence.Test.Frontend.Suite@v1",
        display="Frontend test suite",
        description="Playwright/Vitest smoke of interface pages including Mechanisms search.",
        agents=["test_runner"],
        steps=[{"agent": "test_runner", "skill": "frontend", "config": {}}],
        narrative="chapter:8",
    ),
    dict(
        id="Covalence.Test.Conformance.Suite@v1",
        display="Conformance suite",
        description="NT fixtures plus canon MT/ST; write conformance-test-results.json.",
        agents=["test_runner"],
        steps=[
            {
                "agent": "test_runner",
                "skill": "conformance",
                "config": {"out": "artifacts/conformance-test-results.json"},
            }
        ],
        narrative="chapter:8",
    ),
    dict(
        id="Covalence.Build.Orchestration.Root@v1",
        display="Build orchestration root",
        description="Bootstrap → tests → conformance → sign manifest → VARIATIONS.md.",
        agents=["pathway", "test_runner", "application"],
        steps=[
            {"agent": "pathway", "skill": "invoke", "config": {"template": "Covalence.Test.Backend.Suite@v1"}},
            {"agent": "pathway", "skill": "invoke", "config": {"template": "Covalence.Test.Frontend.Suite@v1"}},
            {"agent": "pathway", "skill": "invoke", "config": {"template": "Covalence.Test.Conformance.Suite@v1"}},
            {"agent": "application", "skill": "sign_build_manifest", "config": {"manifest_path": "artifacts/build-manifest.yaml"}},
        ],
        narrative="chapter:14",
    ),
]


def write_shared_pathways() -> list[str]:
    ids = []
    for spec in SHARED_PATHWAYS:
        ids.append(spec["id"])
        dump(
            SHARED / "pathways" / f"{spec['id']}.yaml",
            pathway_yaml(
                spec["id"],
                spec["display"],
                spec["description"],
                spec["agents"],
                spec["steps"],
                inputs=spec.get("inputs"),
                outputs=spec.get("outputs"),
                compose=spec.get("compose"),
                autonomy=spec.get("autonomy", "A2"),
                boundary=spec.get("boundary", "deterministic"),
                narrative=spec.get("narrative", "chapter:1"),
            ),
        )
    return ids


def write_shared_package(ids: list[str]) -> None:
    dump(
        SHARED / "pathways-index.yaml",
        yaml.safe_dump(
            {
                "package": "covalence-application-substrate",
                "version": "1.0.0",
                "book_id": "COVALENCE_APPLICATION_SUBSTRATE@v1",
                "channel": "djat-covalence-usecase-playbooks-20260812",
                "pathways": ids,
                "compose": [
                    "Artlery.Ownership.DynamicMechanism@v1",
                    "Covalence.Valuation.CCDP@v1",
                ],
            },
            sort_keys=False,
        ),
    )
    dump(
        SHARED / "PACKAGE.yaml",
        yaml.safe_dump(
            {
                "package_version": "1.0",
                "package_id": "covalence-application-substrate",
                "book_id": "COVALENCE_APPLICATION_SUBSTRATE@v1",
                "title": "Covalence Application Substrate — inherited canon for use-case crystals",
                "channel": "djat-covalence-usecase-playbooks-20260812",
                "conformance_target_default": "S",
                "pathways_index": "pathways-index.yaml",
                "playbook": "COVALENCE_APPLICATION_SUBSTRATE@v1.md",
                "inherits": {
                    "spec": "legal-services-crew/PATHWAYS_REFERENCE_IMPLEMENTATION_SPEC.md@1.2.0",
                    "ember_bundle_contract": "SEALED_EMERGENCE@v1 §6",
                    "novella_media_bundle": "MEDIA_BUNDLE_TECHNIQUE.md",
                    "artlery_dynamic_mechanism": "Artlery.Ownership.DynamicMechanism@v1",
                    "ccdp": "Covalence.Valuation.CCDP@v1",
                },
            },
            sort_keys=False,
        ),
    )
    write_shared_agents()
    write_shared_fixtures()


SHARED_AGENTS = [
    "persist",
    "auth",
    "session",
    "application",
    "pathway",
    "test_runner",
    "cotable",
    "ccdp_valuation",
    "fhe_aggregate",
    "privacy",
    "attestation",
    "mechanism_palette",
]

NT_FIXTURES = [
    ("NT-1", "Covalence.Identity.Login@v1", "Login / session"),
    ("NT-2", "Covalence.Interface.Page.Workbench@v1", "Workbench loads domain object"),
    ("NT-3", "Covalence.Mechanism.Search@v1", "Mechanisms search returns bound slugs"),
    ("NT-4", "Covalence.Mechanism.Compose@v1", "Compose recipe succeeds in applicable_contexts"),
    ("NT-5", "Covalence.Mechanism.Compose@v1", "Compose refuses anti_patterns"),
    ("NT-6", None, "Primary domain pathway happy path"),
    ("NT-7", None, "Primary domain pathway failure case"),
    ("NT-8", "Covalence.CoTable.Waterfall.Project@v1", "Waterfall or allocation digest is deterministic"),
    ("NT-9", "Covalence.CoTable.Holder.View@v1", "Privacy floor: no private rates in export"),
    ("NT-10", "Covalence.Build.Orchestration.Root@v1", "Build orchestration writes conformance JSON"),
]


def write_shared_agents() -> None:
    dump(
        SHARED / "agents.yaml",
        yaml.safe_dump(
            {
                "appendix": "F",
                "agents": [
                    {"id": a, "role": a, "bound_by": "COVALENCE_APPLICATION_SUBSTRATE@v1"}
                    for a in SHARED_AGENTS
                ],
            },
            sort_keys=False,
        ),
    )


def write_shared_fixtures() -> None:
    rows = []
    for fid, pathway, asserts in NT_FIXTURES:
        row = {
            "fixture_id": fid,
            "asserts": asserts,
            "expect": "pass",
            "inherited_by": "all child books",
        }
        if pathway:
            row["pathway"] = pathway
        dump(
            SHARED / "fixtures" / f"{fid}.yaml",
            yaml.safe_dump(row, sort_keys=False),
        )
        rows.append(fid)
    dump(
        SHARED / "fixtures" / "INDEX.yaml",
        yaml.safe_dump({"fixtures": rows, "count": len(rows)}, sort_keys=False),
    )


def write_book_fixtures(book: dict, index: dict) -> None:
    recipe = next(r for r in index["compose_recipes"] if r["id"] == book["compose_recipe"])
    primary = book["pathways"][0]
    root = ROOT / book["dir"] / "fixtures"
    for fid, pathway, asserts in NT_FIXTURES:
        row = {
            "fixture_id": fid,
            "book_id": book["book_id"],
            "asserts": asserts,
            "expect": "pass",
            "inherits": f"applications/_shared/fixtures/{fid}.yaml",
        }
        if fid == "NT-3":
            row["pathway"] = "Covalence.Mechanism.Search@v1"
            row["bound_slugs"] = book["mechanism_slugs"]
            row["expect"] = "every bound slug is a hit"
        elif fid == "NT-4":
            row["pathway"] = "Covalence.Mechanism.Compose@v1"
            row["compose_recipe"] = recipe["id"]
            row["applicable_contexts"] = recipe["applicable_contexts"]
            row["expect"] = "compose succeeds"
        elif fid == "NT-5":
            row["pathway"] = "Covalence.Mechanism.Compose@v1"
            row["anti_patterns"] = recipe["anti_patterns"]
            row["expect"] = "compose refuses"
        elif fid == "NT-6":
            row["pathway"] = primary
            row["expect"] = "happy path"
        elif fid == "NT-7":
            row["pathway"] = primary
            row["expect"] = "failure case"
        elif pathway:
            row["pathway"] = pathway
        dump(root / f"{fid}.yaml", yaml.safe_dump(row, sort_keys=False))


def write_shared_playbook(ids: list[str]) -> None:
    catalog = "\n".join(f"- [`pathway:{i}`](pathways/{i}.yaml)" for i in ids)
    dump(
        SHARED / "COVALENCE_APPLICATION_SUBSTRATE@v1.md",
        textwrap.dedent(
            f"""\
            # Covalence Application Substrate

            **Document type:** Application Playbook (unified-form; inherited parent for use-case crystals)
            **Book id:** `COVALENCE_APPLICATION_SUBSTRATE@v1`
            **Channel:** `djat-covalence-usecase-playbooks-20260812`
            **Conformance target:** S (Level-F stretch via peering / FHE / Ember ceremony)
            **Machine index:** [`../INDEX.yaml`](../INDEX.yaml)

            > Shared identity, CoTable, Mechanisms search/compose, interface pages, tests, and
            > build orchestration. Child books inherit Appendices A/B/C/H/L by pointer and
            > override Parts 1–2 plus Appendix D domain pathways.

            ## §0 Front Matter

            ### §0.1 Identity & Lineage

            ```yaml
            book_id: COVALENCE_APPLICATION_SUBSTRATE@v1
            parent_books: []
            peer_books:
              - PERSONAL_NOTES@v1
              - DECISION_INTELLIGENCE@v2
              - SEALED_EMERGENCE@v1
              - Covalence.Valuation.CCDP@v1
              - Artlery.Ownership.DynamicMechanism@v1
            namespace: covalence
            ```

            Inherited canon (not inlined): Pathways RIS 1.2.0, Architecture 1.2.0, Ember
            `SEALED_EMERGENCE@v1` sibling-bundle contract (§6), Novella Media Bundle technique,
            CCDP PDF hash `4bd48bd16fae2e0be264bc067b6c53e99e64b71a9aa7147561eb3d3472a56123`.

            ### §0.2 Conformance, substrates, mechanisms

            Ember studio profiles are valid **bindings**, not the only stacks:
            `python-fastapi-react-sqlite`, `typescript-fetch-rest`, `javascript-fetch-rest`,
            `typescript-websocket`, `html-inline-minimal`. Child books add domain stacks
            (fhEVM, Safe, Snapshot, `novella_hybrid`, `openreel_mit`, `mediabunny_client`).

            CCDP inherited mechanism slugs: `peer-review`, `fair-ranking`, `schelling-game`.
            Compose (do not copy) [`pathway:Artlery.Ownership.DynamicMechanism@v1`].

            ### §0.3 Pointer legend

            `[pathway:…]`, `[agent:…]`, `[book:…]`, `[external_name:mechanism:institute/<slug>]`,
            `[chapter:N]`, `[fixture:NT-N]`.

            ## Part 1 — Application Surface

            ### Chapter 1 — Home (`/`)

            **Mode:** NARRATIVE. Mounts [`pathway:Covalence.Interface.Page.Home@v1`].

            ### Chapter 2 — Workbench (`/workbench`)

            **Mode:** NARRATIVE. Child books specialize the domain object.

            ### Chapter 3 — Mechanisms (`/mechanisms`)

            **Mode:** NARRATIVE + NORMATIVE.

            The Mechanisms tab is first-class. Search the palette via
            [`pathway:Covalence.Mechanism.Search@v1`] (slug, name, alias, MI function, Artlery
            pillar, CoTable tranche, bound `book_id`). Combinability via
            [`pathway:Covalence.Mechanism.Compose@v1`]: a named purpose recipe with
            `applicable_contexts` and `anti_patterns`. Silent misapplication MUST be refused.
            Evaluation composes [`pathway:Artlery.Ownership.DynamicMechanism@v1`].
            Bindings recorded by [`pathway:Covalence.Mechanism.BindPlaybook@v1`].

            **Variation invited:** swap a sibling mechanism (e.g. `blind-auction` ↔
            `vickrey-auction`) and log it in `VARIATIONS.md`.

            ### Chapter 4 — Run viewer, picker, settings

            [`pathway:Covalence.Interface.Page.RunViewer@v1`],
            [`pathway:Covalence.Interface.Page.Picker@v1`],
            [`pathway:Covalence.Interface.Page.Settings@v1`].

            ## Part 2 — Cross-Cutting

            ### Chapter 5 — Identity & session

            Register / login / logout / DID bind. All mutating UX goes through the executor.

            ### Chapter 6 — CoTable & CCDP

            Roster, tranche configure (A0), waterfall project, holder view (derived-only).
            CCDP compose is hash-linked; do not copy paper prose.

            ### Chapter 7 — Privacy floor & Ember bundle

            Sibling-build members: `RESULT.md`, `VARIATIONS.md`, `BUILD_LOG.md`,
            `build-manifest.yaml`, `genesis-attestation.json`,
            `artifacts/conformance-test-results.json`, `artifacts/pathway-binding-map.json`,
            `pathways/*.yaml`.

            ### Chapter 8 — Tests as pathways

            Backend, frontend, conformance, then
            [`pathway:Covalence.Build.Orchestration.Root@v1`].

            ## Part 3 — Pathway Catalog

            Canonical YAML in [`pathways/`](pathways/):

            {catalog}

            ## Part 4 — Substrate

            Pick ONE stack from the child book's §0.2. Record in `VARIATIONS.md`.
            Ember studio: `POST /build/start` with Appendix I as `instructions`.

            ## Part 5 — Conformance

            MT-1..MT-6 always. NT fixtures in [`fixtures/`](fixtures/) and each child book.
            Mechanism search MUST return this book's bound slugs. Compose MUST refuse listed anti_patterns.

            ## Appendix E — Registry seed

            Kinds: `composite_domain`, `context_lens`, `abstract_capability`, `agent_role`,
            `external_name` (`mechanism:institute/*`).

            ## Appendix F — Agent contracts

            `persist`, `auth`, `session`, `application`, `pathway`, `test_runner`, `cotable`,
            `ccdp_valuation`, `fhe_aggregate`, `privacy`, `attestation`, `mechanism_palette`.

            ## Appendix I — Invocation (shared nucleus)

            1. Read §0; pick ONE substrate; write `VARIATIONS.md`.
            2. Seed registry (Appendix E); load this catalog plus the child Appendix D.
            3. Implement surface so mutations only go through the executor.
            4. Run `Covalence.Build.Orchestration.Root@v1`.
            5. Emit Ember §6 sibling-bundle members.

            ## Appendix J — Prior art

            Covalence genesis `djat-covalence-20260812`, CCDP, Ember `SEALED_EMERGENCE@v1`,
            Artlery DynamicMechanism, Novella instances 8 and 9 (hash-linked, no merge).
            """
        ).replace("{catalog}", catalog),
    )


def split_triple(template_id: str) -> tuple[str, str, str]:
    core = template_id.replace("@v1", "")
    parts = core.split(".")
    domain = parts[0]
    action = parts[-1]
    subdomain = ".".join(parts[1:-1]) if len(parts) > 2 else (parts[1] if len(parts) > 1 else domain)
    return domain, subdomain, action


def write_book_pathways(book: dict) -> None:
    dest = ROOT / book["dir"] / "pathways"
    for tid in book.get("pathways") or []:
        domain, subdomain, action = split_triple(tid)
        display = action.replace("_", " ")
        dump(
            dest / f"{tid}.yaml",
            pathway_yaml(
                tid,
                f"{domain} {subdomain} {display}",
                f"Domain pathway for {book['book_id']}: {book['thesis']}",
                ["application", "persist", "cotable"],
                [
                    {
                        "agent": "application",
                        "skill": action.lower(),
                        "config": {"book_id": book["book_id"]},
                        "expected": f"{tid} completed",
                    }
                ],
                inputs={"book_id": "string"},
                outputs={"digest": "string"},
                compose=book.get("compose_external"),
                narrative="chapter:2",
            ),
        )


def render_book(book: dict, index: dict) -> str:
    recipe = next(r for r in index["compose_recipes"] if r["id"] == book["compose_recipe"])
    cat = next(c for c in index["categories"] if c["id"] == book["category"])
    stacks = book["stacks"]
    exp = book["experimental_stack"]
    mechs = ", ".join(f"`{s}`" for s in book["mechanism_slugs"])
    path_list = "\n".join(f"- [`pathway:{p}`](pathways/{p}.yaml)" for p in book["pathways"])
    inherited = "\n".join(
        f"- [`pathway:{p}`](../../_shared/pathways/{p}.yaml)" for p in [s["id"] for s in SHARED_PATHWAYS]
    )
    ext = book.get("compose_external") or []
    ext_list = "\n".join(f"- `{e}` (hash-linked compose, not vendored)" for e in ext) or "- _(none)_"
    novella = book.get("novella_peers") or []
    novella_list = "\n".join(f"- `{n}`" for n in novella) or "- _(none; optional)_"
    stack_rows = "\n".join(f"{i}. **{s['name']}** — {s['note']}" for i, s in enumerate(stacks, 1))
    surface = ", ".join(book.get("surface") or [])
    fixtures = "\n".join(
        f"| NT-{i} | {label} |"
        for i, label in enumerate(
            [
                "Login / session",
                "Workbench loads domain object",
                "Mechanisms search returns bound slugs",
                "Compose recipe succeeds in applicable_contexts",
                "Compose refuses anti_patterns",
                "Primary domain pathway happy path",
                "Primary domain pathway failure case",
                "Waterfall or allocation digest is deterministic",
                "Privacy floor: no private rates in export",
                "Build orchestration writes conformance JSON",
            ],
            1,
        )
    )
    media_part2 = ""
    if book["category"] == "music-movies":
        media_part2 = """
        ### Chapter 7b — Novella division of labor (normative)

        OTIO = cuts. Pathways = policy and `consent_scope`. CoTable = who is paid.
        Lockbox/FHE = essence and private rates. Hash-link Novella YAML; do not vendor
        the guarded timeline/compositor. Media bytes never enter OTIO markers or CoTable YAML.
        """
    return textwrap.dedent(
        f"""\
        # {book['book_id']} — Application Playbook

        **Document type:** Application Playbook (unified-form; Notes crystal + DI richness)
        **Book id:** `{book['book_id']}`
        **Parent:** [`COVALENCE_APPLICATION_SUBSTRATE@v1`](../../_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md)
        **Use case:** {cat['use_case']}
        **User type:** {book['user_type']}
        **Conformance target:** S
        **Compose recipe:** `{recipe['id']}`
        **Channel:** `djat-covalence-usecase-playbooks-20260812`

        > {book['thesis']}

        ## §0 Front Matter

        ### §0.1 Identity

        ```yaml
        book_id: {book['book_id']}
        parent_books: [COVALENCE_APPLICATION_SUBSTRATE@v1]
        category: {book['category']}
        user_type: {book['user_type']!r}
        mechanism_slugs: {book['mechanism_slugs']}
        compose_recipe: {recipe['id']}
        sdg_nodes: {book['sdg_nodes']}
        ```

        ### §0.2 Substrates (pick ONE)

        {stack_rows}
        4. **Experimental:** `{exp['name']}` — {exp['note']}

        Record the choice in `VARIATIONS.md`.

        ### §0.3 Mechanisms (required)

        Bound slugs (Mechanism Institute, hash-linked Artlery mirror; no prose copied):
        {mechs}

        Recipe `{recipe['id']}` — {recipe['purpose']}.
        Applicable: {', '.join(recipe['applicable_contexts'])}.
        Anti-patterns (Compose MUST refuse): {', '.join(recipe['anti_patterns'])}.

        Pointers: `[external_name:mechanism:institute/<slug>]`,
        [`pathway:Covalence.Mechanism.Search@v1`],
        [`pathway:Covalence.Mechanism.Compose@v1`],
        [`pathway:Artlery.Ownership.DynamicMechanism@v1`].

        ## Part 1 — Application Surface

        ### Chapter 1 — Home

        **Mode:** NARRATIVE. [`pathway:Covalence.Interface.Page.Home@v1`].
        Orients {book['user_type']} to recent runs and this book's suggested pathways.

        ### Chapter 2 — Workbench

        **Mode:** NARRATIVE. Surface: {surface}.
        Mutations go through the domain pathways in Appendix D.

        ### Chapter 3 — Mechanisms

        **Mode:** NARRATIVE + NORMATIVE. [`pathway:Covalence.Interface.Page.Mechanisms@v1`].

        Search is scoped to this book's `applicable_contexts`. Bound slugs are pinned.
        One-click compose of `{recipe['id']}` previews CoTable/CCDP effect and records a
        PathwayRun. Variation invited: swap a sibling slug and log it in `VARIATIONS.md`.

        ### Chapter 4 — Run viewer, picker, settings

        Shared interface pathways from the parent substrate.

        ## Part 2 — Cross-Cutting

        Session, CoTable/CCDP compose, privacy floor. Peering/ceremony when the stack
        includes Ember dual-release or PTP.
        {media_part2}

        ## Part 3 — Pathway Catalog

        Inherited:

        {inherited}

        Book-specific:

        {path_list}

        External compose (hash-linked):

        {ext_list}

        ## Part 4 — Substrate

        Ember studio: Appendix I as `instructions`; `substrate_profile` when the chosen
        stack includes an Ember pole. Non-Ember stacks are bindings in `build-manifest.yaml`.

        Sibling-build members match Ember `SEALED_EMERGENCE@v1` §6 so two stacks of this
        `book_id` can be sealed-submitted to EmergenceCompare.

        ## Part 5 — Conformance & variation

        | Fixture | Asserts |
        |---|---|
        {fixtures}

        ## Appendix D — Book pathway YAML

        Canonical files live in [`pathways/`](pathways/). Do not duplicate shared substrate YAML.

        ## Appendix E — Registry seed

        Inherit parent Appendix E. Add `external_name` rows for each bound slug under
        `mechanism:institute/<slug>`.

        ## Appendix F — Extra agents

        Inherit parent agents. This book may bind `fhe_aggregate` and `privacy` when the
        stack includes FHE or sealed queries.

        ## Appendix G — Fixtures

        NT-1..NT-10 as table above. Canonical YAML in [`fixtures/`](fixtures/).
        Mechanism search MUST hit every bound slug.

        ## Appendix I — Invocation

        Copy into a single LLM session that already contains this playbook and the parent substrate:

        1. Pick ONE stack from §0.2; write `VARIATIONS.md`.
        2. Seed registry; load parent catalog + this Appendix D.
        3. Implement surface (Home, Workbench, Mechanisms, Run viewer, Settings).
        4. Wire mutations through the executor only.
        5. Run `Covalence.Build.Orchestration.Root@v1`.
        6. Emit Ember §6 sibling-bundle members.

        ## Appendix J — Lineage

        Parent `COVALENCE_APPLICATION_SUBSTRATE@v1`. CCDP. Artlery DynamicMechanism.
        Novella peers:
        {novella_list}

        ## Appendix K — Agentic team

        Same as parent. Primary LLM with tool use; file_io and shell required.
        """
    )


def write_book_meta(book: dict, index: dict) -> None:
    root = ROOT / book["dir"]
    dump(root / "APPLICATION_PLAYBOOK.md", render_book(book, index))
    dump(
        root / "PACKAGE.yaml",
        yaml.safe_dump(
            {
                "package_version": "1.0",
                "package_id": book["book_id"].replace("@", "-").lower(),
                "book_id": book["book_id"],
                "parent": "COVALENCE_APPLICATION_SUBSTRATE@v1",
                "channel": "djat-covalence-usecase-playbooks-20260812",
                "conformance_target_default": "S",
                "playbook": "APPLICATION_PLAYBOOK.md",
                "pathways_index": "pathways-index.yaml",
                "mechanism_slugs": book["mechanism_slugs"],
                "compose_recipe": book["compose_recipe"],
            },
            sort_keys=False,
        ),
    )
    dump(
        root / "playbook-manifest.yaml",
        yaml.safe_dump(
            {
                "manifest_version": "1.0",
                "playbook_id": book["book_id"],
                "display_name": book["book_id"],
                "user_type": book["user_type"],
                "category": book["category"],
                "conformance_target": "S",
                "thesis": book["thesis"],
                "mechanism_slugs": book["mechanism_slugs"],
                "compose_recipe": book["compose_recipe"],
                "sdg_nodes": book["sdg_nodes"],
                "stacks": book["stacks"],
                "experimental_stack": book["experimental_stack"],
                "chapters": [
                    {"id": "home", "title": "Home", "mode": "NARRATIVE", "pathway_refs": ["Covalence.Interface.Page.Home@v1"]},
                    {"id": "workbench", "title": "Workbench", "mode": "NARRATIVE", "pathway_refs": ["Covalence.Interface.Page.Workbench@v1"]},
                    {
                        "id": "mechanisms",
                        "title": "Mechanisms",
                        "mode": "NORMATIVE",
                        "pathway_refs": [
                            "Covalence.Interface.Page.Mechanisms@v1",
                            "Covalence.Mechanism.Search@v1",
                            "Covalence.Mechanism.Compose@v1",
                        ],
                    },
                    {"id": "runs", "title": "Run viewer", "mode": "NARRATIVE", "pathway_refs": ["Covalence.Interface.Page.RunViewer@v1"]},
                ],
            },
            sort_keys=False,
        ),
    )
    dump(
        root / "pathways-index.yaml",
        yaml.safe_dump(
            {
                "package": book["book_id"],
                "parent": "COVALENCE_APPLICATION_SUBSTRATE@v1",
                "pathways": book["pathways"],
                "compose_external": book.get("compose_external") or [],
            },
            sort_keys=False,
        ),
    )
    write_book_fixtures(book, index)


def main() -> None:
    index = yaml.safe_load(INDEX_PATH.read_text())
    ids = write_shared_pathways()
    write_shared_package(ids)
    write_shared_playbook(ids)
    for book in index["books"]:
        write_book_pathways(book)
        write_book_meta(book, index)
        print(f"wrote {book['book_id']}")
    print(f"shared pathways: {len(ids)}; books: {len(index['books'])}")


if __name__ == "__main__":
    main()
