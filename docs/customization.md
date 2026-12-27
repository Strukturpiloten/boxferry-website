# Customize the website

Presentation settings are intentionally split by responsibility.

| Change                                              | File                                                     |
| --------------------------------------------------- | -------------------------------------------------------- |
| Top navigation, feature flags, header logo, favicon | `zensical.toml`                                          |
| Content width, homepage layout, component styling   | `content/assets/stylesheets/site.css`                    |
| Dark and light color values, typography, spacing    | `content/assets/stylesheets/tokens.css`                  |
| BoxFerry mark and wordmark source vectors           | `content/assets/images/brand/`                           |
| GitHub and Strukturpiloten header icons             | `overrides/partials/source.html` and `overrides/.icons/` |

## Change the top navigation

Edit the `nav` array in `zensical.toml` to change the page hierarchy and labels. The `Docs`
and `Support` links displayed at the right of the header are rendered by
`overrides/partials/source.html`; their spacing and appearance use `.bf-header-links` and
`.bf-header-link--text` in `site.css`.

Keep `navigation.tabs` and `navigation.tabs.sticky` out of the theme `features` array. Those
features render top-level navigation in a separate row below the header instead of beside the
BoxFerry identity.

## Company referrals and private security reports

The company icon and footer Contact link use `project.extra.strukturpiloten_url` and
`project.extra.contact_url` in `zensical.toml`. The professional-support link belongs to
`content/support/index.md`.

Company links use `utm_source=boxferry.dev`, `utm_medium=referral` and `utm_campaign=boxferry`.
Distinguish placements with `utm_content=header_company`, `footer_contact` or
`support_professional`. These static labels contain no visitor identifier and load no Analytics
script. Keep email links unchanged.

Suspected BoxFerry vulnerabilities go directly to GitHub's private reporting form, not the company
contact form. Keep that security-reporting link free of campaign parameters.

## Change the homepage and supported formats

`content/index.md` selects `overrides/home.html` and retains the command example. The homepage
template owns the introduction, format diagram, input-guide entries, and community section. It
inherits the normal theme header, search, and footer.

Edit `project.extra.formats` in `zensical.toml` to update the homepage's supported format set. Each
record has a stable `id`, public `label`, short `description`, and site-relative input `guide` ending
in `/`. One record renders one chip and one guide entry. CSS wraps both grids without a fixed count;
five or six formats do not need additional template branches or a list of every possible route.

Add a format only after its behavior and input guide are published. Update the owning product or
library documentation, source mappings, and navigation first, then add the format record. Review
desktop and mobile rendering with longer labels. Required CI covers the complete gate for format
configuration changes. Keep planned formats and uncertain roadmap items out of the public registry.

## Change the content width

Edit the `.md-grid` rule near the top of `site.css`. Its `max-width` controls the shared page grid;
responsive sidebars and the main content column continue to use Zensical's layout. Use a CSS
length with a unit, such as `1620px`; a nonzero `max-width` without a unit is invalid. Paragraphs and lists
retain their separate readability limit.

## Change colors

Edit only literal colors in `tokens.css`, under the `slate` dark scheme and `default` light scheme.
Do not place a literal production color in `site.css` or an authored logo variant. Run the brand
generator after changing a brand color:

```console
uv run --frozen python scripts/generate_brand_assets.py
```

The complete check verifies contrast and rejects stale generated assets.

## Change the logo

Edit the monochrome source SVGs in `content/assets/images/brand/`, then run the generator. Generated
dark, light, favicon, and social-preview assets must not be edited by hand. `zensical.toml` selects
the favicon. `overrides/partials/logo.html` selects the generated mark for the active theme in the
header, drawer, and homepage diagram.

Review [`brand.md`](brand.md) before changing geometry, clear space, or minimum sizes.
