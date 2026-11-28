# Deploying the site

thirdpartyaccess.org is served by a Cloudflare Worker (`thirdpartyaccess-site`)
that reads the files in `site/` from GitHub at one pinned commit. The Worker
source is [worker.js](worker.js). The workflow
[deploy-site.yml](../.github/workflows/deploy-site.yml) replaces `__COMMIT__`
with the commit pushed to `main` and uploads the Worker, so a merge to `main`
that changes `site/` is live about a minute later.

One-time setup by a repository admin:

1. In Cloudflare, create an API token with the permission
   **Account › Workers Scripts › Edit**, limited to the account that owns the
   Worker. No zone or DNS permissions are needed.
2. In GitHub, add two repository secrets (Settings › Secrets and variables ›
   Actions): `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
3. Run the workflow once by hand (Actions › Deploy site › Run workflow) and
   check that it ends with the smoke test passing.

Every file in `site/` must be listed in `FILES` in worker.js;
`verification/test_site_rules.py` fails otherwise.
