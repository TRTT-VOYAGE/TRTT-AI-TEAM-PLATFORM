# Permission Boundaries

## Default posture
Read-only by default. Grant the minimum permission for one identified task and repository.

## Capability classes
- **Read:** inspect repository metadata and source.
- **Propose:** prepare changes on a feature branch and open a PR when authorized.
- **Merge:** only when a valid, applicable delegation and all repository/GitHub gates permit it.
- **Deploy:** requires separate explicit authorization for the exact target and release.
- **Administer:** account, organization, branch protection, secrets, billing, and security settings remain separately controlled.

## Prohibited assumptions
- Public repository does not mean unrestricted data use.
- A listed agent is not an authenticated principal.
- A workflow definition is not permission to execute it.
- GitHub Free availability does not remove usage quotas, security duties, or runtime costs.

## Cross-repository work
Every target repository must be named and independently checked. No wildcard write access or automatic propagation across the organization is implied.
