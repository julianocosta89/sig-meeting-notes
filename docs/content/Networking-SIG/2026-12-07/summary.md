## Key Topics
- **Host identity for network devices:** Discussed how to identify SNMP/network devices as OTel hosts, since host.id is not reliable across collection methods. Consensus leaned toward treating network devices as hosts, using a compound identifier (IP, sys name, serial number, etc.) built in a resource detector, with the backend handling global unification.
- **Entity relationships and process/interface modeling:** Braydon noted process entities currently rely on undocumented resource-detection behavior. Agreed to model network interfaces like process entities (attached to a host or network namespace), which may deprecate system.network metrics. Semantic conventions need a way to express entities that depend on another entity.
- **Oracle Cloud network group:** Braydon and Sven registered accounts; Antonio proposed opening a discussion or GitHub issue in the group, with Josh expected to lead next week.
- **Pending PRs and proposals:** Sven is waiting on one more approval for a PR (Ludmila to merge). Antonio proposed representing network flows as traces via eBPF instrumentation. Giuseppe was asked to split a large network-metrics issue into smaller ones.
- **Attribute renaming and flow conventions:** Sven plans to propose flow semantic conventions and an entity model this week, with porting Mermin to OBI likely slipping into next year.

## Action Items
- Braydon: ask Ludmila and Josh about expressing dependent entities in semantic conventions; report back in the Slack channel; raise the system.metrics deprecation with the system metrics SIG.
- Sven: draft and share the network device entity model this week; revisit the GitHub issue on network interface attributes; propose flow semantic conventions; follow up on the eBPF flow-trace discussion.
- Antonio: fix and refine the host.id definition PR based on feedback; check on the pending merge; follow up with Josh on Oracle Cloud next Monday.
- Giuseppe: open separate GitHub issues for network TCP and UDP metrics, linked to Antonio's network.io issue.
- Matthieu: consider providing a schema for network device identifiers.

## Participants
Giuseppe Ognibene, Antonio Martinez, Matthieu Noirbusson, Sven Cowart, Colin Wood, Braydon Kains, Rob
