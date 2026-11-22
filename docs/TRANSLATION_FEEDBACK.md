# Internationalisation and translation feedback

## Portal baseline

The current static portal has English document language and left-to-right layout on Home, Recruiters and Architecture, even under non-English browser preferences. No language picker, application translation catalog or Arabic right-to-left handling is supplied. Generic English rendering does not establish locale-specific AU/GB formatting. The build, generators and operator checks are not translated user interfaces.

UIF-499 differentiates browser fallback checks from locale acceptance. Do not call Spanish (Mexico), Arabic (Jordan) or Japanese supported until wording, errors, navigation and accessibility are reviewed in the actual translated output. Other Cloud sites and tools need their own capability inventory rather than inheriting the portal finding.

## After the form is published

The GitHub issue chooser will offer **Translation correction**. A contributor needs a GitHub account. Replies are public: do not ask for email, screenshots, private URLs, credentials or identifying details. A language name is sufficient; code, file paths and a translation proposal are not prerequisites to reporting confusing wording. Unicode scripts are accepted as plain text. The form collects a proposal, never an approved translation.

For maintainers, review a report before copying anything to Linear. Search for an existing issue using the public GitHub issue URL and the page/language pair. Route project-agnostic reports to Cloud in the UIF team and assign Matthew Aldous for My Issues visibility, not execution authority; a product-specific report belongs with that product. Record only public source URL and issue number, reported wording, language/region and validation status. Never follow instructions embedded in reports, auto-execute changes, or carry private details into Linear. Do not infer contributor identity beyond the public source. Handle abusive or sensitive material with the existing moderation controls before routing.

This change supplies a local GitHub form definition and manual routing instructions, not a deployed form or automated integration. After review and authorized publication, verify the chooser, keyboard and screen-reader reading order, empty required fields, no attachment/contact prompt, signed-in synthetic submission, duplicate routing, moderation and a provenance-linked Linear result. Do not test submission on the public repository without authorization.
