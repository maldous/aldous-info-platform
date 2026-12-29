# Working on the aldous.info platform

Read README.md, docs/EXPORT_SCOPE.md and THIRD_PARTY_NOTICES.md before changes. Verify repository identity, branch, full commit/tree and dirty state, and preserve existing work. The current source is a static versioned export, not proof of exact live hosting state or authority over every asset.

## Source, checks and publication

Editable application source is dist/. The standard-library build copies it into ignored build/. Use the scripts declared in package.json and the README's exact scope: npm run build, npm test, the separate architecture suite, and optional pinned Playwright browser checks. A DOM harness is not browser QA; source/export checks do not establish DNS, TLS or deployment. No npm or Python dependencies are needed for the ordinary build. Do not install tools or regenerate assets merely to orient yourself.

Make authorized changes on a task branch and preserve review history. Verify the intended full commit on the actual GitHub branch before remote build/test execution. Use an available, source-bound deterministic helper only when its deployed catalog includes this repository and target. Otherwise report that precise gap and use the repository's supported authorized executor, rather than inventing a helper binding. Treat run submission, terminal test result, review, publication and live verification as separate evidence.

Use current remote `develop` for ordinary source work; `main` remains the published infrastructure baseline, not the source-work target. At intake, map the requested outcomes and exact changed scope to existing checks in [the source/check and publication guide](docs/PUBLICATION.md). Reuse accepted unaffected evidence. Record what each applicable check establishes: build stages the static bytes; lint and lint-contract tests cover syntax and checker behavior; the default test suite covers source/static/search/DOM/export contracts. Architecture and real-browser outcomes need their corresponding separate suites. Record missing or failed checks and the remaining affected acceptance rather than interpreting a passing source check as publication or live behavior.

Carry the existing issue through its authorized handoff: complete independently actionable source corrections within the assigned infrastructure scope, record their exact revisions and checks, and carry remaining dependencies and limits into the existing issue and pull request. When an unavailable helper, capability or publisher blocks a particular action, preserve that boundary and continue unrelated authorized source work. Keep source integration, original publication custody, and live verification separate; use the existing publication guide's typed outcome and original-operation reconciliation rather than inventing a new workflow, check, route or authority.

Reconcile the existing site and publisher before any public effect. This repository deliberately omits original hosting identities, credentials and deployment bindings. Do not overwrite newer live changes from this export, create a replacement Site or change DNS, hosting, authentication or service state as a side effect of a source/documentation task. Preserve each asset's actual rights and existing notices. Source changes do not authorize release or data disclosure.

## Tooling and White Room verification

At startup or recovery, verify the selected executor's actual installed files, versions/digests, current skill discovery or explicit supported paths, authenticated destination/scope, safe invocation and original execution receipts separately. An available connector is not proof of CLI authentication, provider entitlement, deployed capability or a successful build. Cloud and Foo do not share local paths or network namespaces.

Use the environment's verified repository-docs-review workflow for documentation when available; otherwise use Git tracked-file enumeration and scoped source retrieval, recording the distribution gap. Use verified Impeccable guidance for relevant visual work while preserving the approved design. Static design detectors do not prove rendered mobile, keyboard or accessibility behavior. Consult available Context7 or authoritative upstream documentation for current third-party APIs, without sending private project source to a new service.

Select HTML/CSS/JavaScript/Python, format, testing and security skills for the actual boundary. Provider operations use the applicable Cloudflare/Netlify guidance and the existing project configuration; do not migrate CLI families, change credentials or infer permission from a skill. Optional shared tools and disposable documentation indexes are not shipped runtime dependencies or blanket delivery gates. Report missing capabilities narrowly and continue independent authorized work.

Record exact changed paths, source revision, purpose, actual checks and limitations in the existing project issue/handoff. This public repository may contain public-safe Cloudflare/Netlify configuration, domain information, public certificates and deployable assets. Repository presence does not require rendering those materials on the main page. Keep secrets, private Cloudflare/Netlify account details, private logs and raw operational payloads out of public source and served assets. Operational telemetry and shared coordination records belong to their existing private custody, not product source.

## Documentation lookup

Use the [instruction and decision index](docs/agents/index.md) for scoped references.
All applicable project requirements and holds remain in force.
