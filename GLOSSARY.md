# Glossary

How terms are used in this specification. These are working definitions for
reading the suite, not definitions taken from any one standard. Where a term
has a normative meaning, POLICY.md governs.

| Term | Meaning here |
| --- | --- |
| Third party | Any person or automated caller outside the asset owner's organization that reaches the asset owner's systems: a vendor, OEM, integrator, managed service provider, contractor or their AI agent. |
| Asset owner | The organization that owns or operates the system being reached and is accountable for who may reach it. |
| Access path | Everything between the third party and the target: their device, the route, the access boundary and the target system. The site's diagram shows it as four stages. |
| Route | One way in: a VPN, a remote support tool, a modem, a port forward, a broker or gateway. A route not on the inventory is a back door. |
| Access boundary | The point the asset owner controls where a session is authenticated, approved, limited, recorded and stopped. |
| Grant | Permission for one person or caller to reach named targets, with named privilege, for a bounded time. |
| Approver | A person appointed by the asset owner who decides on a request. Not the requester, and not someone from the requester's own organization. |
| Session | One connection from a third party to a target through the access boundary, from sign-in to disconnection. |
| Shared account | An account on a target that more than one person uses. Common on controllers and appliances that support only one login. |
| Phishing-resistant MFA | Multi-factor sign-in that cannot be relayed or approved by a person who has been tricked, such as cryptographic authenticators bound to the site. |
| Lateral movement | Reaching systems beyond the approved target from inside an approved session. |
| Evidence | Records that show who did what, where, when and with what result, kept so that one person cannot silently change them. |
| Safe stop | The agreed way to end a session in OT so that the physical process stays safe, including who finishes any operation already started. |
| OT | Operational technology: systems that monitor or control physical processes, such as plants, utilities and machines. |
| Zone and conduit | A group of systems with the same security needs, and the controlled connection between two such groups. Used to say where an outside session lands. |
| Managed service provider (MSP) | A company that remotely runs part of a customer's IT or OT, usually with standing access to many customers. |
| AI agent | Software that uses a language model to decide on and take actions through tools, here on systems it does not own. |
| Human in the loop | A person must approve an agent's privileged action before it runs, and the approval is enforced outside the model. |
| Core test | One of the two tests per Top 10 item chosen to show the item's failure most directly. Passing the core tests is not passing the whole suite. |
| Profile | The set of requirements and tests that apply to a deployment: human access only, or human access with AI agents gated by people. |
| OT overlay | Extra requirements and tests that apply where access reaches OT. |
| PASS, FAIL, NOT_RUN, N/A | Test results. NOT_RUN means the evidence needed was not available, which is not a pass. |
