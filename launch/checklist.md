# StoreStash Launch Checklist

## Pre-Launch (Day -7 to -1)

- [ ] Final test: `docker compose -f docker-compose.prod.yml up` on fresh VM
- [ ] All screenshots in README are current
- [ ] SECURITY.md, CODE_OF_CONDUCT.md, CONTRIBUTING.md in root
- [ ] `.env.example` has AUTH_ENABLED=false
- [ ] Dependabot configured
- [ ] GHCR workflow tested (push to beta branch first)

## Launch Day (Tuesday-Thursday, 08:00-10:00 CET)

- [ ] GitHub → Settings → Danger Zone → Change visibility to **Public**
- [ ] `git tag v0.12.0 && git push origin v0.12.0`
- [ ] Wait for CI: semantic-release + GHCR build (~10 min)
- [ ] GHCR: Set both package visibility to **Public** (GitHub → Your packages)
- [ ] Repo settings:
  - Description: "Modern, self-hosted inventory management — mobile-first alternative to Grocy"
  - Website: `https://storestash.app`
  - Topics: `inventory`, `self-hosted`, `pwa`, `sveltekit`, `fastapi`, `docker`, `grocy-alternative`, `household`, `pantry`, `barcode-scanner`
  - Upload Social Preview Image (1280×640)
- [ ] Post on r/selfhosted (use `launch/reddit-post.md`)
- [ ] Monitor comments for first 2 hours

## Week 2-3

- [ ] Post on r/selfhosted.de (use `launch/reddit-post-de.md`)
- [ ] Submit to selfh.st newsletter
- [ ] Set up demo instance (if not done)

## Week 4-6

- [ ] Submit Awesome-Selfhosted PR (use `launch/awesome-selfhosted-entry.md`)
- [ ] Submit AlternativeTo entry (use `launch/alternativeto-submission.md`)
- [ ] Hacker News "Show HN" post (optional, based on traction)
