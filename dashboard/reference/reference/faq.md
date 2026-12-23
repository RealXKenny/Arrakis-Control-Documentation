# FAQ

**Does the dashboard install or run my Dune server?** No. RedBlink Dune Docker does; the dashboard only calls its Console API
([RedBlink integration](../../getting-started/integrations/redblink-dune-docker.md)).

**Do I need a database?** No. Redis is the only store ([Redis](../../getting-started/configuration/redis.md)).

**Is there a Docker image?** No. Use Node.js directly or the Pterodactyl egg ([installation](../../getting-started/installation/README.md)).

**Why does production return HTTP 500 for every page?** The configuration check failed and the server refuses to serve; the log names the variable
([startup errors](../../running-the-dashboard/troubleshooting/startup-errors.md)).

(administrator access).

**Why am I asked to sign in again for an admin action?** Step-up re-authentication: 60 minutes for high-risk operations, 12 hours for the rest

**Is MFA supported?** For administrators, yes: an optional authenticator app (TOTP) with recovery codes, which `ADMIN_REQUIRE_TWO_STEP=true` makes mandatory ([administrators](../../staff-tools/administrators.md#two-step-verification)). Member sign-in has no second factor; enable 2FA on Discord.

**Can I use my own Redis Cluster?** Yes, with `REDIS_CLUSTER_NODES` plus a `REDIS_URL` for credentials ([Redis Cluster](../../getting-started/configuration/redis-cluster.md)).

**What happens if Redis goes down?** Sessions and feature data are unavailable and the rate limiter fails closed (503); recovery is automatic when Redis returns
([Redis errors](../../running-the-dashboard/troubleshooting/redis-errors.md)).

**Do I have to run the marketplace migration?** It is optional; both key generations work until you run it. Do it before relying on listing ownership long-term
([migration](../../running-the-dashboard/deployment/migration.md)).

([updates](../../getting-started/integrations/redblink-dune-docker.md#updating-both-systems)).

**Where do I report a vulnerability?** [SECURITY.md](https://github.com/RealXKenny/Arrakis-Control-Dashboard/blob/main/SECURITY.md).

**Are my secrets safe in the Pterodactyl panel?** Every egg variable, credentials included, is viewable and editable in the server's Startup tab, so anyone with Startup
access, panel administrators and anyone with file, process or console access can read them
([Pterodactyl](../../getting-started/installation/pterodactyl.md#who-can-read-the-variables)).
