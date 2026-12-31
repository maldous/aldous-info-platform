# Documentation inventory and upkeep

Use this guide to find maintained references and keep them aligned with source
changes. Start with [AGENTS.md](../AGENTS.md) and the
[instruction and decision index](agents/index.md). Read each document at the
revision being changed.

## References, audiences and upkeep

| Reference | Audience and purpose | Upkeep boundary |
| --- | --- | --- |
| [AGENTS.md](../AGENTS.md) | Agents and maintainers: source identity, checks, rights and publication controls. | Follow current task scope and applicable instructions. Tool availability alone does not establish ownership or publication authority. |
| [README.md](../README.md) | Users and contributors: application scope, setup, architecture and supported commands. | Update affected entrypoints and prerequisites with their source change. Keep independent-fork instructions separate from existing-site publication. |
| [Instruction index](agents/index.md) | Agents and reviewers: scoped instruction and decision lookup. | Maintain links when their source changes; consult the linked definitions rather than copying another active policy. |
| [SOURCE_MAP.md](SOURCE_MAP.md) | Code maintainers: pages, browser modules, data contracts and generation entrypoints. | Follow changed producers, consumers and affected checks. |
| [PUBLICATION.md](PUBLICATION.md) | Authorized operators: source-check and publication boundaries. | Reconcile the selected destination and current publisher before effects. Keep private bindings and raw receipts in their existing custody. |
| [EXPORT_SCOPE.md](EXPORT_SCOPE.md) | Reviewers and recreators: the active public-source boundary and exclusions. | Keep selected source scope distinct from historical published bytes and current hosting state. |
| [VALIDATION.md](../VALIDATION.md) | Reviewers: current check meanings and remaining acceptance boundaries. | Record what the selected checks establish. Source, DOM, browser and live-provider evidence have different scopes. |
| [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) | Reusers and maintainers: asset rights, licenses and attribution. | Preserve actual notices and selected-material rights; public source does not confer blanket asset or trademark rights. |
| [Public profile material](../recruiter-data/github-profile.md) | Content maintainers: retained public material supporting the evidence snapshot. | Treat it as content rather than agent instructions or a live project inventory. |
| [Archive index](archive/README.md) | Reviewers: entrypoint to dated evidence. | Preserve historical scope and consult active references for current requirements. |
| [Export history](archive/export-history.md) | Reviewers: earlier source and export provenance. | Retain original version/date bindings; historical publication claims do not establish current live state. |
| [Validation history](archive/validation-history.md) | Reviewers: earlier checks and their limitations. | Preserve failures and acceptance limits without relabelling them as current validation. |

Maintainers own these source documents. Documentation changes do not transfer
asset custody, source integration or live publishing authority. Update this
inventory when a reference is added, removed or superseded; keep live operational
status in its existing record.

## Source-defined contracts

- [package.json](../package.json) declares command names and the Node requirement.
  [package-lock.json](../package-lock.json) pins the optional Playwright closure;
  [requirements-dev.txt](../requirements-dev.txt) pins optional diagram tooling.
  Follow README for the prerequisites of the selected command.
- [source-assets.sha256.json](source-assets.sha256.json) binds selected editable
  source bytes. [published-assets.sha256.json](published-assets.sha256.json)
  records the separately documented publication baseline. Follow README and
  PUBLICATION before updating either manifest; neither proves current hosting.
- [Evidence data](../recruiter-data/evidence.json) and
  [technical content](../recruiter-data/technical-experience.html) supply recruiter
  content. The [matcher](../dist/recruiter-matcher.mjs) and
  [page controller](../dist/recruiters.mjs) define its consumed behavior.
  Keep citations, limitations and generated outputs aligned with those sources.
- [Build](../scripts/build.py), [regeneration](../scripts/regenerate.py),
  [lint](../scripts/lint.py) and [browser checks](../scripts/browser-test.mjs)
  implement distinct workflows. Document actual behavior and prerequisites,
  rather than substituting a generic framework or test claim.

## Change routing and review

1. Map the requested change to its maintained reference, source and consumers.
   Use current remote develop and an isolated task branch under the repository's
   Gitflow. Preserve unrelated work and existing source/publisher reservations.
2. Update documentation alongside the selected command, interface, content or
   publication-contract change. Link to canonical definitions instead of
   maintaining duplicate specifications.
3. Check the exact diff, relative links, named commands, rights and public-source
   scope. For prose-only changes, reuse accepted unaffected product evidence.
   Changed behavior needs its applicable source-bound checks.
4. Obtain author-distinct review of accuracy, usability and privacy at the exact
   candidate revision. Carry remaining dependencies to the existing owner and
   pull request. Follow the current protected integration route.
5. Record source integration, build/check results, deployment and rendered
   acceptance separately. Use PUBLICATION when an authorized live effect is
   actually selected.

## Coverage limits

README and SOURCE_MAP describe the static pages, internal browser contracts and
generation inputs. No independent backend API or public SDK is declared.
A documentation inventory does not establish missing historical design decisions,
wider unselected-material rights or complete private provider configuration.

Use the existing instruction index and archive for their respective purposes.
A documentation update adds no fresh browser, accessibility, mobile or live-host
acceptance. Missing provider inputs affect their consuming publication action;
they do not prevent independent authorized source documentation work.
